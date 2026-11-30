"""Project Context inputs: direct per-project source intake.

Powers the Project Context page: a source timeline for one project plus
text/file/audio inputs. Efficiency contract:

- Hash dedupe first: the SHA-256 of the normalized text (or of the raw
  file bytes) becomes the pipeline source_event_id, so re-submitting the
  same content is an idempotent no-op and never reaches an LLM.
- Incremental only: each accepted input runs the shared pipeline exactly
  once, scoped to this project. Nothing is reprocessed on reads.
- Transcribe-once: audio files are checked against the dedupe hash of
  their bytes BEFORE any transcription call, so the same recording is
  never transcribed twice.
"""

import hashlib
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool

from app.models.evidence import Evidence
from app.models.intelligence import CandidateKnowledge
from app.models.project import Project
from app.models.project_state import ProjectState
from app.models.source_event import SourceEvent
from app.services.source_intelligence_pipeline import SourceIntelligencePipeline

logger = logging.getLogger(__name__)

AUDIO_EXTENSIONS = {".mp3", ".wav", ".webm", ".m4a", ".ogg", ".flac", ".mp4", ".oga"}
TEXT_EXTENSIONS = {".txt", ".md", ".csv", ".json", ".log", ".rst"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
MAX_FILE_BYTES = 25 * 1024 * 1024


def content_hash(text: str) -> str:
    return hashlib.sha256((text or "").strip().encode("utf-8")).hexdigest()


def bytes_hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


class ProjectContextService:
    def __init__(self, pipeline: Optional[SourceIntelligencePipeline] = None):
        self.pipeline = pipeline or SourceIntelligencePipeline()

    # ------------------------------------------------------------------
    # Timeline (read-only; never triggers processing)
    # ------------------------------------------------------------------
    def timeline(
        self, project_id: str, db: Session, limit: int = 100
    ) -> Dict[str, Any]:
        evidence = (
            db.query(Evidence)
            .filter(Evidence.project_id == project_id)
            .order_by(Evidence.occurred_at.desc(), Evidence.created_at.desc())
            .limit(limit)
            .all()
        )
        candidates = (
            db.query(CandidateKnowledge)
            .filter(CandidateKnowledge.project_id == project_id)
            .order_by(CandidateKnowledge.created_at.desc())
            .limit(limit)
            .all()
        )
        state = (
            db.query(ProjectState)
            .filter(ProjectState.project_id == project_id)
            .first()
        )
        return {
            "project_id": project_id,
            "state_version": state.current_version if state else 1,
            "evidence": [
                {
                    "id": e.id,
                    "source": e.source,
                    "actor_id": e.actor_id,
                    "meeting_id": e.meeting_id,
                    "content": e.content or "",
                    "occurred_at": e.occurred_at.isoformat() if e.occurred_at else None,
                    "created_at": e.created_at.isoformat() if e.created_at else None,
                }
                for e in evidence
            ],
            "candidates": [
                {
                    "id": c.id,
                    "category": c.category,
                    "classification": getattr(c.classification, "value", c.classification),
                    "title": c.title,
                    "content": c.content,
                    "status": c.status,
                    "meeting_id": c.meeting_id,
                    "created_at": c.created_at.isoformat() if c.created_at else None,
                }
                for c in candidates
            ],
        }

    # ------------------------------------------------------------------
    # Inputs
    # ------------------------------------------------------------------
    def _already_ingested(self, source: str, source_event_id: str, db: Session) -> bool:
        return (
            db.query(SourceEvent)
            .filter(
                SourceEvent.source == source,
                SourceEvent.source_event_id == source_event_id,
            )
            .first()
            is not None
        )

    def add_text_input(
        self,
        project: Project,
        text: str,
        db: Session,
        actor_id: str,
        tenant_id: str = "default_tenant",
        title: Optional[str] = None,
    ) -> Dict[str, Any]:
        normalized = (text or "").strip()
        if not normalized:
            raise ValueError("Text input is empty.")
        digest = content_hash(normalized)
        source_event_id = f"ctx_{digest[:32]}"
        if self._already_ingested("manual", source_event_id, db):
            return {
                "outcome": "duplicate",
                "project_id": project.id,
                "content_hash": digest,
                "reason": "Identical text already ingested for this project (hash dedupe).",
            }
        outcome = self.pipeline.process(
            source="manual",
            payload={"text": normalized, "title": title or "Manual context input"},
            db=db,
            tenant_id=tenant_id,
            actor_id=actor_id,
            project_id=project.id,
            source_event_id=source_event_id,
            metadata={"input_kind": "text", "content_hash": digest},
        )
        return {
            "outcome": outcome.outcome,
            "project_id": project.id,
            "evidence_id": outcome.evidence_id,
            "candidates_created": outcome.candidates_created,
            "content_hash": digest,
            "reason": outcome.reason,
        }

    async def add_file_input(
        self,
        project: Project,
        filename: str,
        data: bytes,
        db: Session,
        actor_id: str,
        tenant_id: str = "default_tenant",
    ) -> Dict[str, Any]:
        if not data:
            raise ValueError("Uploaded file is empty.")
        if len(data) > MAX_FILE_BYTES:
            raise ValueError("Uploaded file exceeds the 25 MB limit.")
        digest = bytes_hash(data)
        source_event_id = f"ctxfile_{digest[:32]}"
        # Transcribe-once: identical bytes short-circuit before any STT call.
        if self._already_ingested("manual_upload", source_event_id, db):
            return {
                "outcome": "duplicate",
                "project_id": project.id,
                "file_hash": digest,
                "filename": filename,
                "reason": "Identical file already ingested (hash dedupe); not re-transcribed.",
            }

        suffix = Path(filename or "").suffix.lower()
        transcription: Dict[str, Any] = {}
        if suffix in AUDIO_EXTENSIONS:
            text, transcription = await self._transcribe_audio(data, filename)
        elif suffix in TEXT_EXTENSIONS:
            text = data.decode("utf-8-sig", errors="replace")
        elif suffix == ".pdf":
            text = self._extract_pdf_text(data, filename)
            transcription = {"input_kind_detail": "pdf_text_extraction"}
        elif suffix in IMAGE_EXTENSIONS:
            text = self._extract_image_text(data, filename, suffix)
            transcription = {"input_kind_detail": "image_analysis"}
        else:
            raise ValueError(
                f"Unsupported file type '{suffix or '(none)'}'. "
                f"Supported text: {sorted(TEXT_EXTENSIONS)}; PDF: ['.pdf']; "
                f"image: {sorted(IMAGE_EXTENSIONS)}; audio: {sorted(AUDIO_EXTENSIONS)}."
            )

        normalized = (text or "").strip()
        if not normalized:
            raise ValueError("No usable text could be extracted from the file.")

        outcome = await run_in_threadpool(
            self.pipeline.process,
            source="manual_upload",
            payload={"text": normalized, "filename": filename},
            db=db,
            tenant_id=tenant_id,
            actor_id=actor_id,
            project_id=project.id,
            source_event_id=source_event_id,
            metadata={
                "input_kind": "audio" if suffix in AUDIO_EXTENSIONS else "file",
                "filename": filename,
                "file_hash": digest,
                "content_hash": content_hash(normalized),
                **transcription,
            },
        )
        return {
            "outcome": outcome.outcome,
            "project_id": project.id,
            "evidence_id": outcome.evidence_id,
            "candidates_created": outcome.candidates_created,
            "file_hash": digest,
            "filename": filename,
            "transcription": transcription,
            "reason": outcome.reason,
        }

    @staticmethod
    def _extract_pdf_text(data: bytes, filename: str) -> str:
        try:
            from pypdf import PdfReader
        except ImportError as exc:
            raise ValueError(
                "PDF support is unavailable on this server (pypdf not installed)."
            ) from exc
        import io

        try:
            reader = PdfReader(io.BytesIO(data))
            pages = [(page.extract_text() or "").strip() for page in reader.pages]
        except Exception as exc:
            raise ValueError(f"Could not read PDF '{filename}': {exc}") from exc
        return "\n\n".join(p for p in pages if p)

    @staticmethod
    def _extract_image_text(data: bytes, filename: str, suffix: str) -> str:
        from app.services.multimodal_service import MultimodalService

        mime = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
                ".webp": "image/webp"}.get(suffix, "image/png")
        result = MultimodalService().extract_from_image(data, mime_type=mime)
        if not isinstance(result, dict) or result.get("error"):
            raise ValueError(
                f"Image analysis unavailable for '{filename}': "
                f"{(result or {}).get('error', 'no vision provider configured')}"
            )
        parts: List[str] = []
        if result.get("summary"):
            parts.append(f"Image summary: {result['summary']}")
        if result.get("ocr_text"):
            parts.append(f"Text in image:\n{result['ocr_text']}")
        components = result.get("components") or []
        if components:
            parts.append(
                "Components: " + ", ".join(
                    str(c.get("name") if isinstance(c, dict) else c) for c in components
                )
            )
        relationships = result.get("relationships") or []
        if relationships:
            parts.append(
                "Relationships: " + "; ".join(
                    f"{r.get('source')} -> {r.get('target')} ({r.get('label', '')})"
                    if isinstance(r, dict) else str(r)
                    for r in relationships
                )
            )
        for key in ("decisions", "requirements"):
            values = result.get(key) or []
            if values:
                parts.append(f"{key.capitalize()}: " + "; ".join(str(v) for v in values))
        return "\n".join(parts)

    async def _transcribe_audio(
        self, data: bytes, filename: str
    ) -> tuple[str, Dict[str, Any]]:
        """Sarvam primary, local Whisper fallback - same providers as Meet."""
        from app.core.config import settings
        from app.services.vexa_sarvam_service import VexaSarvamService
        from app.services.whisper_transcription_service import (
            WhisperTranscriptionService,
        )

        service = VexaSarvamService()
        if service.sarvam_api_key:
            result, job_id = await service.transcribe_with_sarvam(
                data, filename, "application/octet-stream"
            )
            segments = service.extract_sarvam_entries(result)
            text = "\n".join(
                str(s.get("text") or "").strip() for s in segments if s.get("text")
            ).strip()
            if text:
                return text, {
                    "transcription_provider": "sarvam_saaras",
                    "transcription_model": settings.SARVAM_STT_MODEL,
                    "transcription_job_id": job_id,
                }
            logger.warning("project_context_sarvam_empty_using_whisper: file=%s", filename)

        result, job_id = await WhisperTranscriptionService().transcribe(data, filename)
        segments = list(result.get("segments") or [])
        text = "\n".join(
            str(s.get("text") or "").strip() for s in segments if s.get("text")
        ).strip()
        return text, {
            "transcription_provider": "whisper_faster_whisper",
            "transcription_model": settings.WHISPER_MODEL,
            "transcription_job_id": job_id,
        }

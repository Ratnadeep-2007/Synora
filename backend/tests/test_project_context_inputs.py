"""Task 6: Project Context inputs - timeline, hash dedupe, transcribe-once."""
import pytest
from sqlalchemy.orm import Session

from app.models.evidence import Evidence
from app.models.project import Project
from app.services.project_context_service import ProjectContextService


def _project(db: Session) -> Project:
    project = Project(id="proj_ctx", name="Ctx", workspace_id="ws_default", is_system=False)
    db.add(project)
    db.commit()
    return project


def test_text_input_ingests_once_and_dedupes(db_session: Session):
    project = _project(db_session)
    service = ProjectContextService()

    first = service.add_text_input(
        project, "We decided to adopt Redis for session caching.",
        db_session, actor_id="usr_test_user_001",
    )
    assert first["outcome"] == "resolved"
    assert first["evidence_id"]

    second = service.add_text_input(
        project, "We decided to adopt Redis for session caching.",
        db_session, actor_id="usr_test_user_001",
    )
    assert second["outcome"] == "duplicate"

    evidence = (
        db_session.query(Evidence)
        .filter(Evidence.project_id == "proj_ctx")
        .all()
    )
    assert len(evidence) == 1

    timeline = service.timeline("proj_ctx", db_session)
    assert timeline["evidence"][0]["id"] == first["evidence_id"]
    assert timeline["state_version"] >= 2  # memory promoted by the pipeline


@pytest.mark.asyncio
async def test_file_input_dedupes_before_transcription(db_session: Session, monkeypatch):
    project = _project(db_session)
    service = ProjectContextService()

    calls = {"count": 0}

    async def fake_transcribe(self, data, filename):
        calls["count"] += 1
        return "We decided to ship the mobile beta next week.", {
            "transcription_provider": "fake"
        }

    monkeypatch.setattr(
        ProjectContextService, "_transcribe_audio", fake_transcribe
    )

    first = await service.add_file_input(
        project, "notes.txt", b"We decided to ship the mobile beta next week.",
        db_session, actor_id="usr_test_user_001",
    )
    assert first["outcome"] == "resolved"

    again = await service.add_file_input(
        project, "notes.txt", b"We decided to ship the mobile beta next week.",
        db_session, actor_id="usr_test_user_001",
    )
    assert again["outcome"] == "duplicate"

    audio = await service.add_file_input(
        project, "standup.webm", b"fake-audio-bytes",
        db_session, actor_id="usr_test_user_001",
    )
    assert audio["outcome"] in {"resolved", "duplicate"}
    assert calls["count"] == 1  # transcribed only for the new audio file

    audio_again = await service.add_file_input(
        project, "standup.webm", b"fake-audio-bytes",
        db_session, actor_id="usr_test_user_001",
    )
    assert audio_again["outcome"] == "duplicate"
    assert calls["count"] == 1  # transcribe-once: identical bytes never re-transcribed


@pytest.mark.asyncio
async def test_pdf_upload_extracts_text(db_session: Session):
    from pathlib import Path

    pdf_path = (
        Path(__file__).resolve().parents[2]
        / "artifacts" / "harbor_context_pack" / "Harbor_Inventory_Demo_Context.pdf"
    )
    if not pdf_path.exists():
        pytest.skip("Harbor context pack PDF not present")
    project = _project(db_session)
    service = ProjectContextService()
    result = await service.add_file_input(
        project, pdf_path.name, pdf_path.read_bytes(),
        db_session, actor_id="usr_test_user_001",
    )
    assert result["outcome"] == "resolved"
    timeline = service.timeline("proj_ctx", db_session)
    contents = " ".join(e["content"] for e in timeline["evidence"])
    assert "reconciliation" in contents.lower()


@pytest.mark.asyncio
async def test_image_upload_uses_vision_analysis(db_session: Session, monkeypatch):
    from app.services import project_context_service as pcs

    def fake_extract(self, data, filename, suffix):
        return "Image summary: workflow diagram. Text in image: Upload CSV, Preview, Approval, Commit. Components: CSV Import, Manager Approval"

    monkeypatch.setattr(pcs.ProjectContextService, "_extract_image_text", fake_extract)
    project = _project(db_session)
    service = ProjectContextService()
    result = await service.add_file_input(
        project, "workflow.png", b"\x89PNG-fake", db_session, actor_id="usr_test_user_001"
    )
    assert result["outcome"] == "resolved"
    timeline = service.timeline("proj_ctx", db_session)
    assert any("workflow diagram" in e["content"] for e in timeline["evidence"])


@pytest.mark.asyncio
async def test_unsupported_file_type_rejected(db_session: Session):
    project = _project(db_session)
    service = ProjectContextService()
    with pytest.raises(ValueError):
        await service.add_file_input(
            project, "payload.exe", b"MZ", db_session, actor_id="usr_test_user_001"
        )

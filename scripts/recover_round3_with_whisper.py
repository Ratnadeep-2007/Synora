"""Resume normal Vexa processing for the round-3 Meet test using Whisper.

The capture runner container has WHISPER_ENABLED=false, so the Sarvam 402
failure left no fallback. This worker reprocesses the REAL finalized Vexa
recording (never a fixture transcript) with the local small.en model.
Cache is round-3 specific so the earlier 20-minute test cache is untouched.
"""
import asyncio
import hashlib
import json
import logging
import os
from pathlib import Path

from app.core.database import SessionLocal
from app.services.vexa_sarvam_service import VexaSarvamService

logging.basicConfig(level=logging.INFO)

MEETING_ID = os.environ.get("ROUND3_MEETING_ID", "mtg_66b6068333f6")
CACHE = Path("/results/round3_whisper_transcription.json")


class AuditedVexaService(VexaSarvamService):
    async def _transcribe_with_fallback(self, audio_bytes, filename, content_type, meeting_id, **kwargs):
        digest = hashlib.sha256(audio_bytes).hexdigest()
        if CACHE.exists():
            saved = json.loads(CACHE.read_text(encoding="utf-8"))
            if saved.get("recording_sha256") == digest:
                print("Reusing saved round-3 actual recording transcription", flush=True)
                return tuple(saved["result"])
        result = await super()._transcribe_with_fallback(audio_bytes, filename, content_type, meeting_id, **kwargs)
        CACHE.write_text(
            json.dumps({"meeting_id": meeting_id, "recording_sha256": digest, "result": result}, indent=2),
            encoding="utf-8",
        )
        print("Round-3 actual recording transcription saved before ingestion", flush=True)
        return result


async def main():
    session = SessionLocal()
    try:
        result = await AuditedVexaService().process_meeting(MEETING_ID, session)
        Path("/results/round3_recovery_result.json").write_text(
            json.dumps(result, indent=2, default=str), encoding="utf-8"
        )
        print(json.dumps(result, default=str))
    finally:
        session.close()


asyncio.run(main())

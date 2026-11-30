"""Resume the normal Vexa processing service using its real finalized recording."""
import asyncio
import json
import logging
import hashlib
from pathlib import Path
from app.core.database import SessionLocal
from app.services.vexa_sarvam_service import VexaSarvamService

logging.basicConfig(level=logging.INFO)

class AuditedVexaService(VexaSarvamService):
    async def _transcribe_with_fallback(self, audio_bytes, filename, content_type, meeting_id, **kwargs):
        cache = Path("/results/actual_whisper_transcription.json")
        digest = hashlib.sha256(audio_bytes).hexdigest()
        if cache.exists():
            saved = json.loads(cache.read_text(encoding="utf-8"))
            if saved.get("recording_sha256") == digest:
                print("Reusing saved actual recording transcription", flush=True)
                return tuple(saved["result"])
        result = await super()._transcribe_with_fallback(audio_bytes, filename, content_type, meeting_id, **kwargs)
        cache.write_text(json.dumps({"meeting_id":meeting_id,"recording_sha256":digest,"result":result},indent=2),encoding="utf-8")
        print("Actual recording transcription saved before ingestion", flush=True)
        return result

async def main():
    session = SessionLocal()
    try:
        result = await AuditedVexaService().process_meeting("mtg_140ba8e25682", session)
        Path("/results/fallback_recovery_result.json").write_text(json.dumps(result,indent=2,default=str),encoding="utf-8")
        print(json.dumps(result,default=str))
    finally:
        session.close()

asyncio.run(main())

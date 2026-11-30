"""Save and inspect Vexa's actual captured media, never a supplied fixture."""
import asyncio
import io
import json
import logging
from pathlib import Path
import av
from app.services.vexa_sarvam_service import VexaSarvamService

logging.getLogger("httpx").setLevel(logging.WARNING)

async def main():
    service = VexaSarvamService()
    recording = await service.get_completed_recording("dei-ubns-dup")
    if not recording:
        raise RuntimeError("Real Vexa recording is not finalized yet")
    recording_id, content, content_type = await service.download_recording(recording)
    Path("/tmp/actual_vexa_recording.webm").write_bytes(content)
    container = av.open(io.BytesIO(content))
    streams = list(container.streams.audio)
    if not streams:
        raise RuntimeError("Captured media contains no audio stream")
    samples = 0
    sample_rate = streams[0].codec_context.sample_rate
    peak = 0.0
    frames_with_signal = 0
    frame_count = 0
    for frame in container.decode(audio=0):
        values = frame.to_ndarray()
        current_peak = float(abs(values).max())
        peak = max(peak, current_peak)
        frames_with_signal += int(current_peak > 0.001)
        frame_count += 1
        samples += frame.samples
    result = {"source":"actual_vexa_recording","recording_id":recording_id,"bytes":len(content),"content_type":content_type,"sample_rate":sample_rate,"decoded_duration_seconds":samples/sample_rate,"peak_sample":peak,"frames_with_signal":frames_with_signal,"frame_count":frame_count}
    Path("/tmp/actual_audio_metadata.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps(result))

asyncio.run(main())

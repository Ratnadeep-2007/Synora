"""One explicit saved-canvas refresh; never reimports sources or updates memory."""
import json
from datetime import datetime, timezone
from pathlib import Path

import requests
from retest_render_saved_meeting import auth_headers, BASE, MEETING

OUT = Path(__file__).resolve().parents[1] / "artifacts/structured_meeting_notes_20261019"
OUT.mkdir(parents=True, exist_ok=True)


def main():
    headers = auth_headers()
    url = f"{BASE}/meetings/{MEETING}/canvas"
    before = requests.get(url, headers=headers, timeout=60)
    before.raise_for_status()
    (OUT / "before_canvas.json").write_text(json.dumps(before.json(), ensure_ascii=False, indent=2), encoding="utf-8")
    response = requests.get(url, params={"refresh": "true"}, headers=headers, timeout=240)
    response.raise_for_status()
    data = response.json()
    if data.get("reason") == "refresh_cooldown":
        print(json.dumps({"refreshed": False, "reason": "refresh_cooldown", "retry_after_seconds": data.get("retry_after_seconds")}))
        return
    (OUT / "after_canvas.json").write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    scene = data.get("artifact", {}).get("elements", [])
    meta = data.get("artifact", {}).get("app_state", {}).get("meeting_canvas", {})
    sections = [e.get("text") for e in scene if e.get("customData", {}).get("visual", {}).get("type") == "note_section_header"]
    report = {"checked_at": datetime.now(timezone.utc).isoformat(), "http": response.status_code,
              "version": data.get("artifact", {}).get("version"), "ai_status": meta.get("ai_status"),
              "notes_structure_version": meta.get("notes_structure_version"), "refresh_reason": data.get("reason"),
              "sections": sections, "elements": len(scene),
              "checklists": sum(e.get("customData", {}).get("visual", {}).get("block_type") == "checklist" for e in scene),
              "wrapped_text": all(e.get("autoResize") is False for e in scene if e.get("type") == "text"),
              "arrows": sum(e.get("type") == "arrow" for e in scene)}
    (OUT / "verification.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=True))
    if meta.get("notes_structure_version") != "meeting-notes-v2":
        raise RuntimeError("Expected current meeting-note structure was not generated")


if __name__ == "__main__":
    main()

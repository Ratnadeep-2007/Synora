"""Repeatable local integration test; real adapters/providers, fixed synthetic input.

No external messages are sent. Provider failures remain failures, not fixture text.
"""
import argparse
import base64
import hashlib
import json
import logging
import os
from pathlib import Path
import socket
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
import uuid
import webbrowser

BUNDLE_ROOT = Path(__file__).resolve().parents[1]
ROOT = BUNDLE_ROOT.parent / "Synora"
FILES_ROOT = Path(os.environ.get("SYNORA_TEST_FILES_ROOT", str(BUNDLE_ROOT))).resolve()
FIX = FILES_ROOT / "fixtures/fixed_sources"
ART = FILES_ROOT / "artifacts/fixed_sources_test"
BASE = "http://127.0.0.1:8000"
USER = "usr_synora_fixed_sources_test"
HEADERS = {"X-User-ID": USER}
PROJECT_NAME = "ClearDesk - Fixed Sources Test"
MARKER = "Owned by test_all_sources.bat. Synthetic fixed fixtures."


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, default=str), encoding="utf-8")


def fixtures():
    """Generate media once; subsequent runs use the exact same stored bytes."""
    FIX.mkdir(parents=True, exist_ok=True)
    manifest = FIX / "sources.json"
    if not manifest.exists():
        turns = [
            ("SPEAKER_00", "ClearDesk Service Portal manages support tickets, ticket status and the audit history."),
            ("SPEAKER_01", "For ClearDesk, we agreed that the React ticket page calls the FastAPI ticket API over HTTPS. FastAPI reads and writes tickets in PostgreSQL. The browser must not connect to the database directly."),
            ("SPEAKER_02", "ClearDesk requires sign-in and a backend workspace membership check before any ticket update. A route guard in the browser is not sufficient."),
            ("SPEAKER_00", "I propose using a spreadsheet instead of PostgreSQL for ClearDesk ticket storage."),
            ("SPEAKER_01", "We reject the spreadsheet replacement for ClearDesk. PostgreSQL remains the approved ticket store for this release."),
            ("SPEAKER_02", "I, SPEAKER_02, will implement the ClearDesk ticket API and authorization checks by November 2, 2026."),
            ("SPEAKER_01", "I, SPEAKER_01, will implement the React ticket list, loading state and retry button by November 3, 2026."),
            ("SPEAKER_00", "ClearDesk has one unresolved question: should ticket updates use polling or server-sent events? Neither option is approved yet. A user may delete a ticket only after explicit confirmation."),
        ]
        save(manifest, {"meeting": turns,
            "slack": {"user": "SPEAKER_01", "text": "ClearDesk requires a retry button when the ticket API fails.", "ts": "1793095200.000001"},
            "whatsapp": {"sender_name": "SPEAKER_02", "group_jid": "fixed-test@g.us", "group_name": "ClearDesk test group", "text": "ClearDesk ticket updates must record the old status, new status and actor in an audit log."},
            "manual_text": "ClearDesk requires an empty state when a workspace has no support tickets.",
            "audio_reference": "ClearDesk service portal requires an audit log for every ticket update. The backend must check workspace membership.",
            "scene": {"artifact_id": "fixed_cleardesk_input", "version": 1, "name": "ClearDesk source architecture", "elements": [
                {"id": "input_react", "type": "text", "text": "ClearDesk React ticket page"},
                {"id": "input_api", "type": "text", "text": "FastAPI ticket API"},
                {"id": "input_db", "type": "text", "text": "PostgreSQL ticket storage"}]}})
    data = json.loads(manifest.read_text(encoding="utf-8"))
    document = FIX / "requirements.md"
    if not document.exists():
        document.write_text("# ClearDesk requirements\n\nTicket updates require backend workspace membership validation.\nTicket deletion requires explicit confirmation.\nAudit entries retain the previous status, new status and actor.\n", encoding="utf-8")
    csv = FIX / "sample_tickets.csv"
    if not csv.exists():
        csv.write_text("ticket_id,project,title,status\nTEST-001,ClearDesk,API retry button,open\nTEST-002,ClearDesk,Audit history,in_progress\n", encoding="utf-8")
    image = FIX / "shared_whiteboard.png"
    if not image.exists():
        from PIL import Image, ImageDraw, ImageFont
        canvas = Image.new("RGB", (1200, 400), "white")
        draw = ImageDraw.Draw(canvas)
        font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 28)
        draw.text((36, 24), "ClearDesk service portal - source whiteboard", fill="black", font=font)
        for x, title in ((40, "React ticket page"), (440, "FastAPI ticket API"), (840, "PostgreSQL")):
            draw.rounded_rectangle((x, 120, x + 310, 230), radius=12, outline="#22396f", width=3)
            draw.text((x + 15, 155), title, fill="black", font=font)
        for x in (350, 750):
            draw.line((x, 175, x + 90, 175), fill="black", width=4)
            draw.polygon([(x + 90, 175), (x + 75, 166), (x + 75, 184)], fill="black")
        draw.text((36, 300), "Every ticket update requires an audit log.", fill="black", font=font)
        canvas.save(image)
    audio = FIX / "voice_note.wav"
    if not audio.exists():
        # Native Windows speech makes a real audio fixture; reference text is
        # never substituted for a failed STT provider result.
        ps = ("Add-Type -AssemblyName System.Speech; "
              "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
              "$s.SetOutputToWaveFile('" + str(audio).replace("'", "''") + "'); "
              "$s.Speak('" + data["audio_reference"].replace("'", "''") + "'); $s.Dispose()")
        subprocess.run(["powershell.exe", "-NoProfile", "-Command", ps], check=True, capture_output=True)
    return data


def api(method, path, **kwargs):
    import requests
    response = requests.request(method, BASE + path, headers=HEADERS, timeout=600, **kwargs)
    response.raise_for_status()
    return response.json()


def launch_local(log_dir):
    import requests
    import psutil
    for connection in psutil.net_connections(kind="tcp"):
        if connection.status == "LISTEN" and connection.laddr.port in (8000, 3002):
            cwd = Path(psutil.Process(connection.pid).cwd()).resolve()
            if ROOT != cwd and ROOT not in cwd.parents:
                raise RuntimeError(f"Port {connection.laddr.port} belongs to another checkout. Start Synora's services first.")
    try:
        requests.get(BASE + "/health", timeout=3).raise_for_status()
    except requests.RequestException:
        env = {**os.environ, "PYTHONPATH": str(ROOT / "backend")}
        for key in ("DATABASE_URL", "AUTH_REQUIRED"):
            # Preserve operator config; never disable authentication for tests.
            if key in os.environ:
                env[key] = os.environ[key]
        stdout = (log_dir / "backend.log").open("w", encoding="utf-8")
        subprocess.Popen([sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8000"],
                         cwd=ROOT / "backend", env=env, stdout=stdout, stderr=subprocess.STDOUT,
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        stdout.close()
        for _ in range(60):
            try:
                requests.get(BASE + "/health", timeout=2).raise_for_status()
                break
            except requests.RequestException:
                time.sleep(1)
        else:
            raise RuntimeError("Backend did not start; see backend.log")
    sock = socket.socket()
    frontend_running = sock.connect_ex(("127.0.0.1", 3002)) == 0
    sock.close()
    if not frontend_running:
        stdout = (log_dir / "frontend.log").open("w", encoding="utf-8")
        subprocess.Popen(["node", "node_modules/next/dist/bin/next", "dev", "--port", "3002", "--hostname", "127.0.0.1"],
                         cwd=ROOT / "frontend", stdout=stdout, stderr=subprocess.STDOUT,
                         creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        stdout.close()


def run(args, out, report):
    os.environ.setdefault("GROQ_MODEL", "openai/gpt-oss-20b")
    sys.path.insert(0, str(ROOT / "backend"))
    from app.core.config import settings
    if not settings.DATABASE_URL.startswith("sqlite:") or settings.AUTH_REQUIRED:
        raise RuntimeError("This local fixture runner requires a local SQLite development workspace. Production/auth configuration is never bypassed.")
    from sqlalchemy.engine import make_url
    database_file = Path(make_url(settings.DATABASE_URL).database).resolve()
    if ROOT not in database_file.parents:
        raise RuntimeError("Test database must be inside the supported Synora checkout")
    report["database_file"] = str(database_file)
    launch_local(out)
    f = fixtures()
    report["fixture_hashes"] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in FIX.iterdir() if p.is_file() and p.name != "README.md"}
    initial_projects = api("GET", "/projects")
    protected_ids = {p["id"] for p in initial_projects if p["name"] != PROJECT_NAME}
    previous = [p for p in initial_projects if p["name"] == PROJECT_NAME]
    for project in previous:
        if project.get("description") != MARKER:
            raise RuntimeError("Matching project is not owned by this runner; refusing to delete it")
        api("DELETE", "/projects/" + project["id"], params={"workspace_id": project["workspace_id"]})
    project = api("POST", "/projects", json={"name": PROJECT_NAME, "description": MARKER, "sources": ["google_meet", "whatsapp", "excalidraw"]})
    pid = project["id"]
    report["project"] = project
    save(out / "project.json", project)
    print("Project: " + pid, flush=True)
    from app.core.database import SessionLocal
    from app.models.project import Project
    with SessionLocal() as db:
        if not db.query(Project).filter(Project.id == pid).first():
            raise RuntimeError("Backend and test runner use different databases; refusing to ingest")
    from app.schemas.source_event import SourceEventCreate
    from app.connectors.slack import SlackConnector
    from app.connectors.baileys import WhatsAppBaileysConnector as BaileysConnector
    from app.connectors.excalidraw import ExcalidrawConnector
    from app.services.multimodal_service import MultimodalService
    from app.services.direct_input_service import extract_upload
    from app.services.pipeline_coordinator import PipelineCoordinator
    events = []
    run_id = uuid.uuid4().hex[:12]

    def record(name, source, payload, normalized=None):
        payload = dict(payload)
        if "text" not in payload and payload.get("summary"):
            # Canonical event ingestion accepts text/content. Excalidraw's
            # normalizer supplies summary; retain it and its original fields.
            payload["text"] = payload["summary"]
        event = normalized or SourceEventCreate(source=source, source_event_id=f"fixed:{run_id}:{name}", payload=payload)
        event.project_id = pid
        event.tenant_id = "default_tenant"
        event.source_event_id = f"fixed:{run_id}:{name}"
        event.actor_id = "SPEAKER_00"
        event.payload = {**payload, "fixture_case": name, "synthetic_fixture": True}
        events.append(event)
        report["cases"].append({"case": name, "source": source, "status": "normalized"})

    def failed(name, error):
        report["cases"].append({"case": name, "status": "FAIL", "error": str(error)[:400]})

    slack = SlackConnector().normalize(f["slack"], "channel_message", project_id=pid, tenant_id="default_tenant")
    record("slack_message", "slack", slack.payload, slack)
    wa = BaileysConnector().normalize(f["whatsapp"], project_id=pid, tenant_id="default_tenant")
    record("whatsapp_text", "whatsapp", wa.payload, wa)
    scene = ExcalidrawConnector().normalize(f["scene"], "diagram_update", project_id=pid, tenant_id="default_tenant")
    record("excalidraw_input", "excalidraw", scene.payload, scene)
    record("manual_text", "manual_text", {"text": f["manual_text"]})
    for filename in ("requirements.md", "sample_tickets.csv", "shared_whiteboard.png"):
        print("Extracting " + filename, flush=True)
        try:
            source, payload = extract_upload(filename, (FIX / filename).read_bytes())
            if payload.get("media_pending"):
                raise RuntimeError("Image analysis unavailable; no substitute fixture text used")
            if filename.endswith(".png") and not all(word in payload["text"].lower() for word in ("fastapi", "postgres")):
                raise RuntimeError("Image extraction missed the fixed API/database labels")
            record(filename, source, payload)
            if filename.endswith(".png"):
                wa_image = BaileysConnector().normalize({**f["whatsapp"], "text": payload["text"]}, project_id=pid)
                record("whatsapp_image", "whatsapp", {**wa_image.payload, **payload, "media_type": "image", "extractor_reused": "same actual whiteboard extraction"}, wa_image)
        except Exception as exc:
            failed(filename, exc)
            if filename.endswith(".png"):
                failed("whatsapp_image", exc)
    print("Transcribing actual fixed voice_note.wav", flush=True)
    try:
        audio = MultimodalService().transcribe_audio((FIX / "voice_note.wav").read_bytes(), "voice_note.wav")
        save(out / "audio_result.json", audio)
        if not audio.get("processed") or not audio.get("text"):
            raise RuntimeError(audio.get("error") or "No transcription returned")
        if not all(word in audio["text"].lower() for word in ("audit", "workspace")):
            raise RuntimeError("Voice transcription missed the fixed audit/workspace requirements")
        media = {"text": audio["text"], "audio_transcription": audio,
                 "audio_base64": base64.b64encode((FIX / "voice_note.wav").read_bytes()).decode("ascii"), "filename": "voice_note.wav"}
        record("uploaded_audio", "manual_audio", media)
        wa_audio = BaileysConnector().normalize({**f["whatsapp"], "text": audio["text"]}, project_id=pid)
        record("whatsapp_audio", "whatsapp", {**wa_audio.payload, **media, "media_type": "audio", "extractor_reused": "same actual voice extraction"}, wa_audio)
    except Exception as exc:
        failed("uploaded_audio", exc)
        failed("whatsapp_audio", exc)
    save(out / "cases.json", report["cases"])
    print("Running canonical multi-source evidence/knowledge/memory pipeline", flush=True)
    with SessionLocal() as db:
        result = PipelineCoordinator().process_source_events(events, pid, db, actor_id=USER, source_name="fixed_source_integration_test")
        save(out / "source_pipeline.json", result.model_dump())
    for case in report["cases"]:
        if case["status"] == "normalized":
            case["status"] = "ingested"
    start = datetime(2026, 10, 27, 10, 0, tzinfo=timezone.utc)
    entries = [{"speaker": speaker, "text": text, "start_time": (start + timedelta(seconds=i * 35)).isoformat(),
                "end_time": (start + timedelta(seconds=i * 35 + 30)).isoformat()} for i, (speaker, text) in enumerate(f["meeting"])]
    meeting = api("POST", "/meetings/ingest-transcript", json={"project_id": pid, "title": "ClearDesk - Fixed sources architecture meeting", "provider": "google_meet", "entries": entries, "auto_process": False})
    report["meeting_id"] = meeting["meeting_id"]
    save(out / "meeting_receipt.json", meeting)
    print("Processing meeting and both Excalidraw projections", flush=True)
    result = api("POST", f"/projects/{pid}/meetings/{meeting['meeting_id']}/process")
    save(out / "meeting_pipeline.json", result)
    report["cases"].append({"case": "meet_transcript", "source": "google_meet", "status": "ingested", "live_capture": False})
    # Explicit final projections include every source, independent of whether
    # a background worker is running. Never inject handcrafted output scenes.
    from app.services.visual_sync_service import VisualSyncService
    from app.services.workspace_atlas_service import WorkspaceAtlasService
    with SessionLocal() as db:
        visual = VisualSyncService().sync_project(pid, db, actor_id=USER)
        save(out / "final_visual_sync.json", visual)
        WorkspaceAtlasService().get_or_sync(db=db, tenant_id="default_tenant", workspace_id="ws_default", force=True)
    for name, endpoint in {"project_canvas": f"/projects/{pid}/excalidraw", "meeting_canvas": f"/meetings/{meeting['meeting_id']}/canvas", "atlas": "/workspace/atlas"}.items():
        data = api("GET", endpoint)
        save(out / (name + ".json"), data)
        artifact = data.get("artifact", data)
        elements = [e for e in artifact.get("elements", []) if not e.get("isDeleted")]
        assets = {e["fileId"]: e["customData"]["diagramAsset"] for e in elements
                  if e.get("type") == "image" and e.get("fileId") == e.get("customData", {}).get("diagramAsset", {}).get("id")}
        agent_diagrams = sum(e.get("type") == "image" and e.get("fileId") in assets
                             and e.get("customData", {}).get("visual", {}).get("has_connections") is True for e in elements)
        report[name] = {"elements": len(elements), "arrows": sum(e["type"] == "arrow" for e in elements), "agent_images": len(assets), "agent_diagrams": agent_diagrams, "version": artifact.get("version")}
        save(out / (name + ".excalidraw"), {"type": "excalidraw", "version": 2, "source": "Synora fixed-source integration test", "elements": elements, "appState": {"viewBackgroundColor": "#ffffff"}, "files": assets})
    from app.models.evidence import Evidence
    from app.models.intelligence import CandidateKnowledge
    from app.models.source_event import SourceEvent
    with SessionLocal() as db:
        evidence = db.query(Evidence).filter(Evidence.project_id == pid).all()
        counts = {}
        for e in evidence:
            counts[e.source] = counts.get(e.source, 0) + 1
        report["evidence_by_source"] = counts
        report["candidates"] = db.query(CandidateKnowledge).filter(CandidateKnowledge.project_id == pid).count()
        for case in report["cases"]:
            if case["status"] == "ingested" and case["case"] != "meet_transcript":
                event = db.query(SourceEvent).filter(SourceEvent.source_event_id == f"fixed:{run_id}:{case['case']}", SourceEvent.project_id == pid).first()
                if not event or not db.query(Evidence).filter(Evidence.source_event_id == event.event_id).first():
                    case["status"] = "FAIL"
                    case["error"] = "No evidence linked to this fixture's source event"
                else:
                    case["status"] = "PASS"
            elif case["case"] == "meet_transcript":
                count = db.query(Evidence).filter(Evidence.meeting_id == meeting["meeting_id"]).count()
                case["status"] = "PASS" if count == len(entries) else "FAIL"
        report["model"] = settings.GROQ_MODEL
        report["memory_versions"] = {"sources": json.loads((out / "source_pipeline.json").read_text(encoding="utf-8")).get("authoritative_version_after"), "meeting": result.get("authoritative_version_after")}
    expected_sources = {e.source for e in events} | {"google_meet"}
    if expected_sources - set(report["evidence_by_source"]):
        raise RuntimeError("Evidence missing for sources: " + str(sorted(expected_sources - set(counts))))
    if not report["candidates"] or not report["project_canvas"]["elements"] or not report["meeting_canvas"]["elements"]:
        raise RuntimeError("Candidate extraction or an Excalidraw output is empty")
    for name in ("project_canvas", "meeting_canvas"):
        if not report[name]["arrows"] and not report[name]["agent_diagrams"]:
            raise RuntimeError(name + " has no diagram connections")
    atlas = json.loads((out / "atlas.json").read_text(encoding="utf-8"))
    if not any(e.get("customData", {}).get("atlas", {}).get("project_id") == pid for e in atlas["artifact"]["elements"]):
        raise RuntimeError("Project output is missing from the Atlas")
    verify_browser(out, report)
    remaining_ids = {p["id"] for p in api("GET", "/projects")}
    if not protected_ids <= remaining_ids:
        raise RuntimeError("An unrelated project disappeared during the test")
    report["preserved_project_ids"] = sorted(protected_ids)
    report["status"] = "FAIL" if any(c["status"] == "FAIL" for c in report["cases"]) else "PASS"


def verify_browser(out, report):
    from playwright.sync_api import sync_playwright
    print("Checking actual meeting/project canvases in Edge", flush=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": 1600, "height": 1100})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)[:200]))
        page.add_init_script("localStorage.setItem('synesis_user_id', " + json.dumps(USER) + ")")
        try:
            page.goto("http://127.0.0.1:3002", wait_until="domcontentloaded", timeout=120000)
            page.get_by_role("button", name="Open meetings", exact=True).wait_for(timeout=90000)
            page.get_by_role("button", name="Open meetings", exact=True).click()
            page.get_by_placeholder("Search meetings by title or ID...").fill(report["meeting_id"])
            page.get_by_text("Inspect Memory", exact=True).click(timeout=45000)
            page.locator(".excalidraw canvas").first.wait_for(timeout=60000)
            page.wait_for_timeout(1500)
            turns = page.locator("#meeting-transcript article").count()
            page.screenshot(path=str(out / "meeting_canvas.png"), full_page=True)
            page.get_by_text("Atlas", exact=True).click()
            page.locator(".excalidraw canvas").first.wait_for(timeout=60000)
            page.wait_for_timeout(1500)
            page.screenshot(path=str(out / "project_canvas.png"), full_page=True)
            report["browser"] = {"transcript_turns": turns, "errors": errors,
                                 "project_canvas_layers": page.locator(".excalidraw canvas").count()}
            if turns != 8 or errors:
                raise RuntimeError("Browser check failed; see screenshots and browser errors")
        except Exception:
            page.screenshot(path=str(out / "browser_failure.png"), full_page=True)
            raise
        finally:
            browser.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--no-open", action="store_true", help="Do not open the browser/output folder")
    args = parser.parse_args()
    out = ART / datetime.now().strftime("%Y%m%d_%H%M%S")
    out.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(filename=out / "run.log", level=logging.INFO, encoding="utf-8")
    report = {"started_at": datetime.now(timezone.utc).isoformat(), "status": "FAIL", "cases": [],
              "scope": "Fixed synthetic source adapters plus real configured AI/media extraction. No live Slack/WhatsApp delivery, Google OAuth, Vexa admission or diarization is claimed."}
    lock = None
    try:
        import msvcrt
        lock = (ART / "run.lock").open("a+b")
        if lock.tell() == 0:
            lock.write(b"0")
            lock.flush()
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        run(args, out, report)
    except Exception as exc:
        logging.exception("Fixed-source test failed")
        report["error"] = str(exc)[:500]
        print("ERROR: " + str(exc)[:500], flush=True)
    finally:
        save(out / "report.json", report)
        lines = ["# Synora fixed-source pipeline test", "", "Verdict: **" + report["status"] + "**", "", report["scope"], "",
                 "Project: " + str(report.get("project", {}).get("name", "not created")),
                 "Meeting: " + str(report.get("meeting_id", "not created")), "", "| Source case | Result |", "|---|---|"]
        lines += [f"| {case['case']} | {case['status']} |" for case in report["cases"]]
        lines += ["", "Evidence counts: `" + json.dumps(report.get("evidence_by_source", {})) + "`", "",
                  "Project canvas: `" + json.dumps(report.get("project_canvas", {})) + "`",
                  "Meeting canvas: `" + json.dumps(report.get("meeting_canvas", {})) + "`",
                  "Extracted candidates: " + str(report.get("candidates", 0)),
                  "Browser verification: `" + json.dumps(report.get("browser", {})) + "`", "",
                  "Open http://127.0.0.1:3002 -> select ClearDesk - Fixed Sources Test -> Atlas for project output; Meetings -> Inspect Memory for meeting output.",
                  "Local test session: `" + USER + "` (restore in Settings if the meeting is hidden).", "",
                  "Excalidraw exports: project_canvas.excalidraw and meeting_canvas.excalidraw. Original fixed inputs: fixtures/fixed_sources/.", "",
                  "Only the runner-owned project is replaced on reruns. Production and other user projects are never deleted.", "",
                  "Failure: " + str(report.get("error", "none"))]
        (out / "REPORT.md").write_text("\n".join(lines), encoding="utf-8")
        latest = ART / "latest"
        latest.mkdir(parents=True, exist_ok=True)
        # Keep each run intact; latest is just a small pointer/report copy.
        (latest / "REPORT.md").write_text((out / "REPORT.md").read_text(encoding="utf-8") + "\n\nFull run folder: " + str(out), encoding="utf-8")
        save(latest / "report.json", report)
        print(report["status"] + " - " + str(out / "REPORT.md"), flush=True)
        if not args.no_open:
            webbrowser.open("http://127.0.0.1:3002")
            os.startfile(str(out))
        if lock:
            lock.close()
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())

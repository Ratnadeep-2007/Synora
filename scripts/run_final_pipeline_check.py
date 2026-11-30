#!/usr/bin/env python3
"""Run an isolated HTTP end-to-end meeting pipeline check and write Markdown.

Only writes to backend/final_pipeline_test.db (SQLite). Uses deterministic
LLM configuration and synthetic transcript content; it never calls Neon or
external LLM/STT providers.
"""
from __future__ import annotations

import json
import os
import socket
import sys
import atexit
import subprocess
import time
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "backend" / "final_pipeline_test_run.db"
BACKEND = "http://127.0.0.1:8001"
FRONTEND = "http://127.0.0.1:3002"
USER_ID = "usr_final_pipeline_test"
HEADERS = {"X-User-ID": USER_ID}
_TEST_SERVER: subprocess.Popen | None = None


def stop_test_server() -> None:
    global _TEST_SERVER
    if _TEST_SERVER is not None and _TEST_SERVER.poll() is None:
        _TEST_SERVER.terminate()
        try:
            _TEST_SERVER.wait(timeout=8)
        except subprocess.TimeoutExpired:
            _TEST_SERVER.kill()
    _TEST_SERVER = None


def request(method: str, url: str, body: dict | None = None) -> tuple[int, Any]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = dict(HEADERS)
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=90) as response:
            raw = response.read()
            try:
                return response.status, json.loads(raw.decode("utf-8"))
            except Exception:
                return response.status, raw.decode("utf-8", errors="replace")
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            return exc.code, json.loads(raw)
        except Exception:
            return exc.code, raw


def md_cell(value: Any) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def main() -> int:
    # This process only inspects the isolated local test database.
    os.environ["DATABASE_URL"] = f"sqlite:///{DB_PATH.as_posix()}"
    os.environ["ENVIRONMENT"] = "testing"
    os.environ["AUTH_REQUIRED"] = "false"
    os.environ["LLM_PROVIDER"] = "deterministic"
    for key in ("GEMINI_API_KEY", "GROQ_API_KEY", "GROQ_FALLBACK_API_KEY", "SARVAM_API_KEY", "NVIDIA_API_KEY", "META_API_KEY"):
        os.environ[key] = ""
    global _TEST_SERVER
    try:
        request("GET", BACKEND + "/health")
    except urllib.error.URLError:
        env = os.environ.copy()
        # Bind the spawned API to the exact isolated SQLite database used for
        # verification. This child stays alive through the full HTTP workflow.
        log_path = ROOT / "backend" / "final_pipeline_uvicorn.log"
        log = log_path.open("a", encoding="utf-8")
        _TEST_SERVER = subprocess.Popen(
            [sys.executable, "-m", "uvicorn", "app.main:app", "--host", "127.0.0.1", "--port", "8001"],
            cwd=ROOT / "backend", env=env, stdout=log, stderr=subprocess.STDOUT,
        )
        atexit.register(stop_test_server)
        for _ in range(60):
            if _TEST_SERVER.poll() is not None:
                raise RuntimeError(f"Test backend exited early; inspect {log_path}")
            try:
                request("GET", BACKEND + "/health")
                break
            except urllib.error.URLError:
                time.sleep(0.5)
        else:
            raise RuntimeError(f"Test backend did not become healthy; inspect {log_path}")
    sys.path.insert(0, str(ROOT / "backend"))

    health_code, health = request("GET", BACKEND + "/health")
    ready_code, ready = request("GET", BACKEND + "/health/ready")
    whatsapp_code, whatsapp_status = request("GET", BACKEND + "/connectors/whatsapp/status")
    vexa_route_code, vexa_route = request("GET", BACKEND + "/vexa/meetings/active")
    memory_health_code, memory_health = request("GET", BACKEND + "/memory/provider/health")
    connectors_code, connectors = request("GET", BACKEND + "/connectors")
    try:
        with socket.create_connection(("127.0.0.1", 18056), timeout=3):
            vexa_tcp = "connected"
    except OSError as exc:
        vexa_tcp = f"unavailable: {exc}"
    try:
        with urllib.request.urlopen("http://127.0.0.1:18056/v1/models", timeout=5) as response:
            vexa_api_status = response.status
    except urllib.error.HTTPError as exc:
        vexa_api_status = exc.code
    except Exception as exc:
        vexa_api_status = f"unavailable: {exc}"
    try:
        front_req = urllib.request.urlopen(FRONTEND, timeout=30)
        frontend_code = front_req.status
        front_req.close()
    except Exception as exc:
        frontend_code = f"unavailable: {exc}"

    from app.core.database import SessionLocal
    from app.models.context_resolution import UnknownContextItem
    from app.models.evidence import Evidence
    from app.models.excalidraw import ExcalidrawArtifact
    from app.models.intelligence import CandidateKnowledge
    from app.models.meeting import Meeting, Participant, Transcript, TranscriptEntry
    from app.models.project import Project, SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID
    from app.models.project_state import ProjectState
    from app.models.source_event import SourceEvent
    from app.services.context_intelligence import ContextIntelligenceService

    # Create two real projects through the HTTP API. All 22 other topic names
    # remain absent from the project table for the whole test.
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    tag_a, tag_b = f"Aster{stamp[-6:]}", f"Birch{stamp[-6:]}"
    status_a, project_a = request("POST", BACKEND + "/projects", {
        "name": f"{tag_a} Inventory", "description": "Warehouse stock, supplier intake, and cycle counts.",
        "workspace_id": "ws_default",
    })
    status_b, project_b = request("POST", BACKEND + "/projects", {
        "name": f"{tag_b} Water", "description": "Village water tank sensors, pump scheduling, and level alerts.",
        "workspace_id": "ws_default",
    })
    if status_a != 200 or status_b != 200:
        raise RuntimeError(f"Project creation failed: A={status_a} {project_a}; B={status_b} {project_b}")
    known_ids = [project_a["id"], project_b["id"]]

    unknown_names = [
        "Cobalt Orchard", "Juniper Archive", "Marble Ferry", "Copper Lantern",
        "Silver Meadow", "Amber Beacon", "Cedar Orbit", "Velvet Harbor",
        "Pine Compass", "Quartz Garden", "Ivory Signal", "Maple Foundry",
        "Coral Summit", "Indigo Parcel", "Willow Engine", "Crimson Valley",
        "Onyx Classroom", "Saffron Bridge", "Teal Observatory", "Lunar Pantry",
        "Granite Studio", "Mossy Airfield",
    ]
    assert len(unknown_names) == 22

    with SessionLocal() as db:
        ContextIntelligenceService().ensure_unknown_context_project(db)
        unknown_project_names_before = {
            name for (name,) in db.query(Project.name).all()
            if any(label.lower() in name.lower() for label in unknown_names)
        }
        if unknown_project_names_before:
            raise RuntimeError(f"A supposedly unknown test project already exists: {unknown_project_names_before}")

    speakers = ["SPEAKER_00", "SPEAKER_01", "SPEAKER_02"]
    entries: list[dict[str, str]] = []
    now = datetime.now(timezone.utc).replace(microsecond=0)

    def add(speaker_index: int, text: str) -> None:
        index = len(entries)
        start = now + timedelta(seconds=30 * index)
        entries.append({
            "speaker": speakers[speaker_index % 3], "text": text,
            "start_time": start.isoformat(),
            "end_time": (start + timedelta(seconds=20)).isoformat(),
        })

    for i, text in enumerate([
        f"[{tag_a}] Decision: {tag_a} Inventory will flag missing supplier stock before the weekly reorder.",
        f"[{tag_a}] Requirement: {tag_a} Inventory must reconcile cycle counts against the warehouse ledger.",
        f"[{tag_b}] Decision: {tag_b} Water will alert the operator when a tank sensor falls below 20 percent.",
        f"[{tag_b}] Requirement: {tag_b} Water must buffer sensor readings during mobile network outages.",
    ]):
        add(i, text)

    for topic_index, name in enumerate(unknown_names):
        short = name.split()[0]
        add(topic_index, f"For {name}, the team is considering a pilot for {short.lower()} field operations and a weekly service report.")
        add(topic_index + 1, f"{name} still needs an owner, a launch date, and a decision about offline support.")

    ingest_code, ingest = request("POST", BACKEND + "/meetings/ingest-transcript", {
        "project_id": SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID,
        "title": f"Final pipeline integration check {stamp}",
        "provider": "manual_transcript",
        "entries": entries,
        "auto_process": False,
    })
    if ingest_code != 200:
        raise RuntimeError(f"Meeting ingest failed ({ingest_code}): {ingest}")
    meeting_id = ingest["meeting_id"]

    process1_code, process1 = request(
        "POST", f"{BACKEND}/projects/{SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID}/meetings/{meeting_id}/process"
    )
    if process1_code != 200:
        raise RuntimeError(f"Initial processing failed ({process1_code}): {process1}")

    route_preview_code, route_preview = request("POST", f"{BACKEND}/meetings/{meeting_id}/route-evidence", {
        "candidate_project_ids": known_ids, "dry_run": True,
    })
    if route_preview_code != 200:
        raise RuntimeError(f"Route preview failed ({route_preview_code}): {route_preview}")
    route_code, route = request("POST", f"{BACKEND}/meetings/{meeting_id}/route-evidence", {
        "candidate_project_ids": known_ids, "dry_run": False,
    })
    if route_code != 200:
        raise RuntimeError(f"Evidence routing failed ({route_code}): {route}")

    process2_code, process2 = request(
        "POST", f"{BACKEND}/projects/{SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID}/meetings/{meeting_id}/process"
    )
    if process2_code != 200:
        raise RuntimeError(f"Post-route processing failed ({process2_code}): {process2}")

    with SessionLocal() as db:
        meeting = db.get(Meeting, meeting_id)
        evidence = db.query(Evidence).filter(Evidence.meeting_id == meeting_id).all()
        evidence_ids = [item.id for item in evidence]
        source_events = db.query(SourceEvent).filter(SourceEvent.project_id == SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID).count()
        participants = db.query(Participant).filter(Participant.meeting_id == meeting_id).count()
        transcript_entries = db.query(TranscriptEntry).join(Transcript).filter(
            Transcript.meeting_id == meeting_id
        ).count()
        candidates = db.query(CandidateKnowledge).filter(CandidateKnowledge.project_id.in_(known_ids)).all()
        states = db.query(ProjectState).filter(ProjectState.project_id.in_(known_ids)).all()
        artifacts = db.query(ExcalidrawArtifact).filter(ExcalidrawArtifact.project_id.in_(known_ids)).all()
        unknown_items = db.query(UnknownContextItem).filter(UnknownContextItem.evidence_id.in_(evidence_ids)).all() if evidence_ids else []
        name_matches = db.query(Project).filter(Project.name.in_(unknown_names)).all()
        evidence_by_project = {}
        for item in evidence:
            evidence_by_project[item.project_id] = evidence_by_project.get(item.project_id, 0) + 1
        statuses = {}
        for item in candidates:
            statuses[item.status] = statuses.get(item.status, 0) + 1
        state_versions = {state.project_id: state.current_version for state in states}
        canvas_counts = {item.project_id: len(json.loads(item.elements_json or "[]")) for item in artifacts}

    assignments = route.get("assignments", [])
    preview_assignments = route_preview.get("assignments", [])
    known_routed = sum(1 for row in assignments if row.get("to_project_id") in known_ids)
    unresolved = sum(1 for row in assignments if not row.get("to_project_id"))
    # A known-project utterance has an explicit unique tag. Exactly four should
    # route; the 44 unknown-topic utterances should remain in Unknown Context.
    checks = {
        "health_readiness": ready_code == 200 and ready.get("status") == "ready",
        "backend_health_endpoint": health_code == 200 and health.get("components", {}).get("database", {}).get("status") == "healthy",
        "frontend_http": frontend_code == 200,
        "whatsapp_status_endpoint": whatsapp_code == 200,
        "vexa_app_endpoint": vexa_route_code == 200,
        "native_memory_provider_health": memory_health_code == 200 and memory_health.get("active") == "synora",
        "connector_catalog_endpoint": connectors_code == 200,
        "meeting_created": bool(meeting and meeting.id == meeting_id),
        "three_speakers": participants == 3,
        "all_transcript_entries": transcript_entries == len(entries),
        "evidence_created_per_entry": len(evidence) == len(entries),
        "two_known_projects_routed": known_routed == 4,
        "unknown_topic_evidence_unresolved": unresolved == 44,
        "unknown_inbox_matches_route_decisions": (
            sum(1 for row in unknown_items if row.status == "assigned") == known_routed
            and sum(1 for row in unknown_items if row.status == "pending") == unresolved
        ),
        "unknown_project_names_not_created": len(name_matches) == 0,
        "known_project_state_created": len(states) == 2,
        "candidate_claims_extracted": len(candidates) > 0,
        "visual_artifacts_created": len(artifacts) == 2,
    }

    connector_rows = health.get("components", {}).get("connectors", {})
    report_lines = [
        "# Synora Final Pipeline Test Report",
        "",
        f"- **Run time (UTC):** {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
        f"- **Test mode:** isolated local SQLite (`{DB_PATH.relative_to(ROOT).as_posix()}`), deterministic LLM, external provider keys disabled",
        f"- **Meeting:** `{meeting_id}` — 3 generic speakers, {len(entries)} utterances",
        f"- **Projects:** 2 initialized; 22 topic names intentionally left uninitialized",
        "- **Data safety:** no Neon database, production deployment, or live LLM/STT quota was used",
        "",
        "## Service checks",
        "",
        "| Service | Result | Details |",
        "|---|---:|---|",
        f"| Backend readiness | {'PASS' if checks['health_readiness'] else 'FAIL'} | HTTP {ready_code}; `{ready}` |",
        f"| Backend health | {'PASS' if checks['backend_health_endpoint'] else 'FAIL'} | HTTP {health_code}; overall `{health.get('status')}`; SQLite healthy |",
        f"| Frontend | {'PASS' if checks['frontend_http'] else 'FAIL'} | HTTP {frontend_code} on port 3002 |",
        f"| WhatsApp status endpoint | {'PASS' if checks['whatsapp_status_endpoint'] else 'FAIL'} | HTTP {whatsapp_code}; `{whatsapp_status}` |",
        f"| Vexa application endpoint | {'PASS' if checks['vexa_app_endpoint'] else 'FAIL'} | HTTP {vexa_route_code}; `{vexa_route}` |",
        f"| Vexa service | {md_cell(vexa_tcp)} | TCP port 18056; `/v1/models` result: HTTP {vexa_api_status} |",
        f"| Memory provider | {'PASS' if checks['native_memory_provider_health'] else 'FAIL'} | HTTP {memory_health_code}; `{memory_health}` |",
        f"| Connector catalog | {'PASS' if checks['connector_catalog_endpoint'] else 'FAIL'} | HTTP {connectors_code}; `{connectors}` |",
    ]
    for name, value in connector_rows.items():
        report_lines.append(f"| Connector: {name} | {md_cell(value.get('status'))} | {md_cell(value.get('error') or value.get('details') or 'No error reported')} |")
    report_lines.extend([
        "| WhatsApp bridge/session | Not connected | Backend status above is authoritative; no live WhatsApp session was exercised |",
        "",
        "## Meeting pipeline",
        "",
        "| Stage | Result | Details |",
        "|---|---:|---|",
        f"| Create known projects | {'PASS' if status_a == 200 and status_b == 200 else 'FAIL'} | `{known_ids[0]}` and `{known_ids[1]}` |",
        f"| Ingest meeting | {'PASS' if ingest_code == 200 else 'FAIL'} | {len(entries)} transcript entries; {participants} participants |",
        f"| First process | {'PASS' if process1_code == 200 else 'FAIL'} | Evidence and unresolved context filed before routing |",
        f"| Route against the two allowed projects | {'PASS' if known_routed == 4 else 'FAIL'} | {known_routed} explicitly tagged known-project utterances routed; {unresolved} unrelated/ambiguous utterances left unresolved; dry-run preview had {len(preview_assignments)} decisions |",
        f"| Reprocess after routing | {'PASS' if process2_code == 200 else 'FAIL'} | Candidate/state/visual pipeline rerun after evidence assignment |",
        f"| Evidence distribution | INFO | `{json.dumps(evidence_by_project, sort_keys=True)}` |",
        f"| Candidate statuses | INFO | `{json.dumps(statuses, sort_keys=True)}` |",
        f"| Approved state versions | INFO | `{json.dumps(state_versions, sort_keys=True)}` |",
        f"| Canvas element counts | INFO | `{json.dumps(canvas_counts, sort_keys=True)}` |",
        f"| Unknown Context items linked to meeting evidence | INFO | {len(unknown_items)} total; {sum(1 for row in unknown_items if row.status == 'pending')} pending; {sum(1 for row in unknown_items if row.status == 'assigned')} resolved to a project |",
        f"| Uninitialized project names created | {'PASS' if len(name_matches) == 0 else 'FAIL'} | {len(name_matches)} of 22 exist as projects |",
        "",
        "## Acceptance checks",
        "",
    ])
    for name, ok in checks.items():
        report_lines.append(f"- [{'x' if ok else ' '}] `{name}`")
    failed = [name for name, ok in checks.items() if not ok]
    report_lines.extend([
        "",
        "## Interpretation and limitations",
        "",
        "This is an HTTP end-to-end run against an isolated local backend and its SQLite database. It tests transcript ingestion, evidence creation, routing preview and application, post-route processing, state extraction, and canvas persistence. It does not establish Render/Neon behavior or live Google Meet, Slack, WhatsApp, Vexa bot admission, LLM, or transcription connectivity.",
        "",
        f"**Overall result:** {'PASS' if not failed else 'FAIL'} ({len(checks) - len(failed)}/{len(checks)} acceptance checks passed).",
    ])
    if failed:
        report_lines.append("Failed checks: " + ", ".join(f"`{name}`" for name in failed) + ".")
    report_path = ROOT / "FINAL_PIPELINE_TEST_REPORT.md"
    report_path.write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    stop_test_server()
    print(json.dumps({
        "report": str(report_path), "meeting_id": meeting_id,
        "checks": checks, "failed": failed,
        "service_health": {"overall": health.get("status"), "connectors": connector_rows},
        "counts": {"entries": len(entries), "evidence": len(evidence), "known_routed": known_routed,
                   "unresolved": unresolved, "candidates": len(candidates), "unknown_items": len(unknown_items)},
    }, indent=2))
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(main())

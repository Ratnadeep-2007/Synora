"""Read-only, meeting-scoped inspection of the actual Vexa pipeline output."""
import json
from collections import Counter
from pathlib import Path
from sqlalchemy import text
from app.core.database import engine

MEETING = "mtg_140ba8e25682"
PROJECT = "proj_154a8ec4"

def rows(connection, sql, **parameters):
    return [dict(row) for row in connection.execute(text(sql), parameters).mappings()]

with engine.connect() as connection:
    evidence = rows(connection, "SELECT id,project_id,source,source_event_id,transcript_entry_id,actor_id,content FROM evidence WHERE meeting_id=:meeting ORDER BY created_at,id", meeting=MEETING)
    candidates = rows(connection, "SELECT id,project_id,classification,status,title,content,evidence_ids_json FROM candidate_knowledge WHERE meeting_id=:meeting ORDER BY created_at,id", meeting=MEETING)
    unknown = rows(connection, "SELECT id,project_id,evidence_id,status,assigned_project_id,content FROM unknown_context_items WHERE meeting_id=:meeting ORDER BY created_at,id", meeting=MEETING)
    entries = rows(connection, "SELECT e.id,e.participant_id,e.start_time,e.end_time,e.text FROM transcript_entries e JOIN transcripts t ON t.id=e.transcript_id WHERE t.meeting_id=:meeting ORDER BY e.start_time,e.id", meeting=MEETING)
    events = rows(connection, "SELECT DISTINCT s.event_id,s.project_id,s.source,s.source_event_id,s.status FROM source_events s JOIN evidence e ON e.source_event_id=s.event_id WHERE e.meeting_id=:meeting", meeting=MEETING)
    runs = rows(connection, "SELECT agent_run_id,project_id,model,status,error,latency_ms FROM agent_runs WHERE meeting_id=:meeting", meeting=MEETING)
    history = rows(connection, "SELECT version_number,reason,actor_id,created_at FROM project_state_versions WHERE project_id=:project ORDER BY version_number", project=PROJECT)
    evidence_ids = {row["id"] for row in evidence}
    provenance_checks = []
    for item in candidates:
        references = json.loads(item.pop("evidence_ids_json") or "[]")
        item["evidence_ids"] = references
        provenance_checks.append({"candidate_id": item["id"], "has_evidence": bool(references), "all_evidence_from_this_meeting": set(references).issubset(evidence_ids)})
    result = {
        "meeting_id": MEETING,
        "counts": {"evidence": len(evidence), "candidates": len(candidates), "unknown_items": len(unknown), "transcript_entries": len(entries), "source_events": len(events)},
        "evidence_by_project": dict(Counter(item["project_id"] for item in evidence)),
        "evidence": evidence, "candidates": candidates, "unknown_items": unknown,
        "entries": entries, "source_events": events, "agent_runs": runs,
        "candidate_provenance": provenance_checks, "known_project_history": history,
        "duplicate_entry_links": [key for key,count in Counter(item["transcript_entry_id"] for item in evidence if item["transcript_entry_id"]).items() if count > 1],
    }
    artifacts = rows(connection, "SELECT id,project_id,name,version,elements_json,app_state_json FROM excalidraw_artifacts WHERE project_id=:canvas", canvas="meeting_canvas:"+MEETING)
    if artifacts:
        artifact = artifacts[0]
        artifact["elements"] = json.loads(artifact.pop("elements_json") or "[]")
        artifact["app_state"] = json.loads(artifact.pop("app_state_json") or "{}")
        Path("/tmp/persisted_canvas_snapshot.json").write_text(json.dumps({"meeting_id":MEETING,"reason":"read_only_database_snapshot","artifact":artifact},indent=2),encoding="utf-8")
    Path("/tmp/vexa_20min_database_results.json").write_text(json.dumps(result,indent=2,default=str),encoding="utf-8")
    print(json.dumps({"meeting_id": MEETING,"counts": result["counts"],"evidence_by_project": result["evidence_by_project"]}))

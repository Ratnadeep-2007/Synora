import json
from datetime import datetime, timezone

import pytest

from app.api.projects import delete_project
from app.models import (
    Project, ProjectAgent, ProjectState, ProjectStateVersion, Meeting,
    Participant, Transcript, TranscriptEntry, Evidence, SourceEvent,
    ExcalidrawArtifact, ExcalidrawProposal, VisualWorkspace, VisualRevision,
    VisualOperation, UnknownContextItem, PossibleProjectMatch,
    ProjectSemanticProfile, ContextFeedback, UnknownCluster, VisualPatchModel,
)
from app.models.audit_log import AuditLog
from app.models.whatsapp_batch import WhatsAppBatch, WhatsAppBatchItem
from app.services.project_agent_service import ProjectAgentService
from app.services.visual_revision_service import VisualRevisionService
from app.services.workspace_atlas_service import WorkspaceAtlasService
from app.services.context_builder import ContextBuilder


@pytest.mark.asyncio
async def test_delete_purges_project_sources_memory_and_canvas(db_session, test_user):
    db = db_session
    service = ProjectAgentService()
    target = service.get_or_create_project("proj_delete_all", db, name="Delete All")
    survivor = service.get_or_create_project("proj_keep_all", db, name="Keep All")
    meeting = Meeting(id="mtg_delete_all", project_id=target.id, user_id=test_user.id,
                      provider="google", provider_conference_id="delete-all")
    db.add(meeting)
    db.flush()
    participant = Participant(meeting_id=meeting.id, provider_participant_id="speaker", display_name="Speaker")
    transcript = Transcript(meeting_id=meeting.id, provider="google", provider_transcript_id="delete-transcript")
    db.add_all([participant, transcript])
    db.flush()
    entry = TranscriptEntry(transcript_id=transcript.id, provider="google", provider_entry_id="delete-entry", participant_id=participant.id, text="Delete this meeting content")
    db.add(entry)
    db.flush()
    event = SourceEvent(project_id=target.id, source="google_meet", source_event_id="delete-entry", payload_json="{}")
    db.add(event)
    db.flush()
    evidence = Evidence(project_id=target.id, source="google_meet", source_event_id=event.event_id,
                        meeting_id=meeting.id, transcript_id=transcript.id, transcript_entry_id=entry.id, content=entry.text)
    db.add(evidence)
    db.flush()
    item = UnknownContextItem(project_id="proj_unknown_context", assigned_project_id=target.id,
                              source="google_meet", meeting_id=meeting.id, evidence_id=evidence.id, content=entry.text, status="assigned")
    db.add(item)
    db.flush()
    db.add_all([
        PossibleProjectMatch(unknown_item_id=item.id, candidate_project_id=target.id),
        ProjectSemanticProfile(project_id=target.id, name=target.name),
        ContextFeedback(selected_project_id=target.id, evidence_id=evidence.id, action="assigned"),
        UnknownCluster(title="Assigned", assigned_project_id=target.id, item_ids_json=json.dumps([item.id])),
        VisualPatchModel(project_id=target.id),
        AuditLog(actor_id=test_user.id, action="assign", resource_type="project", resource_id=target.id),
    ])
    now = datetime.now(timezone.utc)
    batch = WhatsAppBatch(group_jid="cleanup@g.us", window_started_at=now, due_at=now)
    db.add(batch)
    db.flush()
    db.add(WhatsAppBatchItem(batch_id=batch.id, message_id="queued-delete", payload_json=json.dumps({"project_id":target.id,"text":"Delete this queued message"})))
    db.commit()
    art_t = ExcalidrawArtifact(project_id=target.id, name="target-art")
    art_s = ExcalidrawArtifact(project_id=survivor.id, name="survivor-art")
    db.add_all([art_t, art_s])
    db.flush()
    db.add_all([
        ExcalidrawProposal(project_id=target.id, artifact_id=art_t.id,
                           derived_from_state_version=1, reason="cleanup test",
                           proposed_elements_json="[]", status="pending"),
        ExcalidrawProposal(project_id=survivor.id, artifact_id=art_s.id,
                           derived_from_state_version=1, reason="cleanup test",
                           proposed_elements_json="[]", status="pending"),
    ])
    db.commit()
    canvas_id = f"meeting_canvas:{meeting.id}"
    VisualRevisionService().commit_revision(canvas_id, [{"id":"meeting-note","type":"text","text":"Delete this note"}], db)
    WorkspaceAtlasService().get_or_sync(db)
    result = await delete_project(target.id, workspace_id="ws_default", db=db, current_user=test_user)
    assert result["success"]
    for model in (ProjectAgent, ProjectState, ProjectStateVersion, SourceEvent, Evidence,
                  ExcalidrawArtifact, ExcalidrawProposal, VisualWorkspace, VisualRevision,
                  ProjectSemanticProfile, VisualPatchModel):
        assert db.query(model).filter(model.project_id.in_([target.id,canvas_id])).count() == 0, model.__name__
    for model in (Meeting, Participant, Transcript, TranscriptEntry, UnknownContextItem,
                  PossibleProjectMatch, ContextFeedback, UnknownCluster, WhatsAppBatchItem, WhatsAppBatch):
        assert db.query(model).count() == 0, model.__name__
    assert db.query(AuditLog).filter(AuditLog.resource_id == target.id).count() == 0
    # The survivor's own proposal is untouched by the target's deletion.
    assert db.query(ExcalidrawProposal).filter(ExcalidrawProposal.project_id == survivor.id).count() == 1
    assert db.query(Project).filter(Project.id == survivor.id).first()
    atlas = WorkspaceAtlasService().get_or_sync(db)
    assert [p["id"] for p in atlas["projects"]] == [survivor.id]
    assert target.id not in json.dumps(atlas, default=str)


def test_agent_receives_whatsapp_meet_and_current_memory_without_other_project(db_session):
    service = ProjectAgentService()
    project = service.get_or_create_project("proj_context_both", db_session, name="Both Sources", sources=["whatsapp"])
    other = service.get_or_create_project("proj_other_context", db_session, name="Other")
    for pid, source, text in [(project.id,"whatsapp","Offline billing is needed"),
                              (project.id,"google_meet","Ship billing on Friday"),
                              (other.id,"whatsapp","Other project secret")]:
        event = SourceEvent(project_id=pid, source=source, source_event_id=f"{pid}:{source}", payload_json="{}")
        db_session.add(event)
        db_session.flush()
        db_session.add(Evidence(project_id=pid, source=source, source_event_id=event.event_id, content=text))
    db_session.commit()
    service.update_agent_memory(project.id,db_session,priorities=["Offline billing first"])
    agent = service.get_or_provision_project_agent(project.id, db_session)
    assert json.loads(agent.connected_tools_json) == ["whatsapp"]
    context = ContextBuilder().build_agent_context(project.id,"ba_agent",db_session)
    assert {row["source"] for row in context["evidence"]} == {"whatsapp","google_meet"}
    assert "Other project secret" not in json.dumps(context)
    assert context["project_agent"]["working_memory"]["active_priorities"] == ["Offline billing first"]
    assert context["project"]["name"] == "Both Sources"
    execution = service.dispatch_capability(project.id,"ba_agent",db_session)
    assert execution.status == "completed"
    references = json.loads(execution.input_references_json)
    assert all(f"evidence:{row['id']}" in references for row in context["evidence"])


def test_native_agent_drawing_preserves_geometry_and_fits_project_column(db_session):
    from app.schemas.visual_plan import VisualPlan
    from app.services.excalidraw_compiler import ExcalidrawCompiler
    from app.services.workspace_atlas_service import COLUMN_WIDTH
    sketch = {"id":"custom_sketch", "type":"freedraw", "x":-300, "y":250,
              "width":2400, "height":500, "points":[[0,0],[1200,500],[2400,0]],
              "pressures":[], "simulatePressure":True, "strokeColor":"#ff6600"}
    scene = ExcalidrawCompiler().compile(VisualPlan(canvas_elements=[sketch]))
    drawn = next(el for el in scene if el["id"] == "custom_sketch")
    for key, value in sketch.items():
        assert drawn[key] == value
    project = ProjectAgentService().get_or_create_project("proj_free_drawing",db_session,name="Free")
    artifact = db_session.query(ExcalidrawArtifact).filter(ExcalidrawArtifact.project_id == project.id).first()
    artifact.elements_json = json.dumps(scene)
    db_session.commit()
    column = WorkspaceAtlasService()._project_column(project, db_session,"default_tenant",100)
    projected = next(el for el in column if el.get("type") == "freedraw")
    assert 100 <= projected["x"]
    assert projected["x"] + projected["width"] <= 100 + COLUMN_WIDTH
    assert projected["strokeColor"] == sketch["strokeColor"]


def test_deleted_project_requests_cannot_recreate_data(client, db_session):
    project = ProjectAgentService().get_or_create_project("proj_no_resurrect",db_session,name="Delete Me")
    response = client.delete(f"/projects/{project.id}",headers={"X-User-ID":"usr_test_lead"})
    assert response.status_code == 200, response.text
    for path in ("agent","state","excalidraw"):
        response = client.get(f"/projects/{project.id}/{path}",headers={"X-User-ID":"usr_test_lead"})
        assert response.status_code == 404
    assert not db_session.query(Project).filter(Project.id == project.id).first()
    assert not db_session.query(ProjectState).filter(ProjectState.project_id == project.id).first()


@pytest.mark.asyncio
async def test_delete_removes_only_owned_discussion_from_shared_meeting(db_session, test_user):
    service = ProjectAgentService()
    target = service.get_or_create_project("proj_shared_remove",db_session,name="Remove")
    survivor = service.get_or_create_project("proj_shared_retain",db_session,name="Retain")
    meeting = Meeting(id="mtg_shared_cleanup",project_id="proj_unknown_context",user_id=test_user.id,
                      provider="google",provider_conference_id="shared-cleanup",
                      metadata_json=json.dumps({"session_intelligence":{"summary":"Deleted project discussion"}}))
    db_session.add(meeting)
    db_session.flush()
    transcript = Transcript(meeting_id=meeting.id,provider="google",provider_transcript_id="shared-cleanup-transcript")
    db_session.add(transcript)
    db_session.flush()
    for project, text in [(target,"Deleted project discussion"),(survivor,"Surviving project discussion")]:
        entry = TranscriptEntry(transcript_id=transcript.id,provider="google",provider_entry_id=project.id,text=text)
        event = SourceEvent(project_id=project.id,source="google_meet",source_event_id=project.id,payload_json=json.dumps({"text":text}))
        db_session.add_all([entry,event])
        db_session.flush()
        db_session.add(Evidence(project_id=project.id,source="google_meet",source_event_id=event.event_id,
                                meeting_id=meeting.id,transcript_id=transcript.id,transcript_entry_id=entry.id,content=text))
    db_session.commit()
    canvas_id = f"meeting_canvas:{meeting.id}"
    VisualRevisionService().commit_revision(canvas_id,[{"id":"shared","type":"text","text":"Deleted project discussion"}],db_session)
    await delete_project(target.id,workspace_id="ws_default",db=db_session,current_user=test_user)
    db_session.expire_all()
    assert db_session.query(Meeting).filter(Meeting.id == meeting.id).first()
    assert [row.text for row in db_session.query(TranscriptEntry).all()] == ["Surviving project discussion"]
    assert [row.content for row in db_session.query(Evidence).all()] == ["Surviving project discussion"]
    assert "session_intelligence" not in json.loads(meeting.metadata_json)
    assert not db_session.query(ExcalidrawArtifact).filter(ExcalidrawArtifact.project_id == canvas_id).first()

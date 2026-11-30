"""Task 5 wiring: meeting-unresolved evidence reaches the Unknown Context
inbox, and assigning an inbox item to a project runs extraction + memory
promotion so project State and canvases adapt.
"""
from types import SimpleNamespace

from sqlalchemy.orm import Session

from app.models.context_resolution import UnknownContextItem, UnknownItemStatus
from app.models.evidence import Evidence
from app.models.intelligence import CandidateKnowledge
from app.models.meeting import Meeting
from app.models.project import SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID, Project
from app.models.project_state import ProjectState
from app.services.meeting_evidence_router import MeetingEvidenceRouter
from app.services.unknown_context_service import UnknownContextService


class _NoMatchResolver:
    def resolve_context(self, **kwargs):
        return SimpleNamespace(
            project_id=None, decision="unresolved", confidence=0.1, reason="no match"
        )


def _project(db: Session, pid: str, name: str) -> Project:
    project = Project(id=pid, name=name, workspace_id="ws_default", is_system=False)
    db.add(project)
    db.commit()
    return project


def test_router_unresolved_evidence_lands_in_unknown_inbox(db_session: Session):
    _project(db_session, "proj_t5_alpha", "Alpha")
    db_session.add(
        Meeting(id="mtg_t5", user_id="usr_test_user_001", provider="google",
                provider_conference_id="t5-conf", title="T5 meeting", status="ENDED")
    )
    db_session.add(
        Evidence(
            id="ev_t5_1",
            project_id=SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID,
            source="google_meet",
            source_event_id="evt_t5_1",
            meeting_id="mtg_t5",
            content="Quarterly billing sync with no project named.",
        )
    )
    db_session.commit()

    router = MeetingEvidenceRouter(resolver=_NoMatchResolver())
    result = router.route_meeting_evidence(
        meeting_id="mtg_t5", candidate_project_ids=["proj_t5_alpha"], db=db_session
    )
    assert result["unresolved"] == 1
    assert result["unknown_context_items"] == 1

    item = (
        db_session.query(UnknownContextItem)
        .filter(UnknownContextItem.evidence_id == "ev_t5_1")
        .first()
    )
    assert item is not None
    assert item.status == UnknownItemStatus.PENDING.value
    assert item.meeting_id == "mtg_t5"
    assert item.project_id == SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID

    # Idempotent: re-routing never duplicates the inbox item.
    again = router.route_meeting_evidence(
        meeting_id="mtg_t5", candidate_project_ids=["proj_t5_alpha"], db=db_session
    )
    assert again["unknown_context_items"] == 1
    assert (
        db_session.query(UnknownContextItem)
        .filter(UnknownContextItem.evidence_id == "ev_t5_1")
        .count()
        == 1
    )

    # Dry runs must not write inbox items.
    db_session.add(
        Evidence(
            id="ev_t5_2",
            project_id=SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID,
            source="google_meet",
            source_event_id="evt_t5_2",
            meeting_id="mtg_t5",
            content="Another unscoped remark.",
        )
    )
    db_session.commit()
    router.route_meeting_evidence(
        meeting_id="mtg_t5", candidate_project_ids=["proj_t5_alpha"],
        db=db_session, dry_run=True,
    )
    assert (
        db_session.query(UnknownContextItem)
        .filter(UnknownContextItem.evidence_id == "ev_t5_2")
        .first()
        is None
    )


def test_clusters_endpoint_serializes_item_count(client, db_session: Session):
    from app.models.unknown_cluster import UnknownCluster

    cluster = UnknownCluster(
        id="uclust_t4", title="T4", summary="s", status="pending",
        tenant_id="default_tenant",
    )
    cluster.set_item_ids(["unk_1", "unk_2", "unk_3"])
    db_session.add(cluster)
    db_session.commit()

    resp = client.get(
        "/api/v1/unknown-context/clusters",
        headers={"X-User-ID": "usr_test_user_001"},
    )
    assert resp.status_code == 200
    rows = {c["id"]: c for c in resp.json()}
    assert rows["uclust_t4"]["item_count"] == 3
    assert rows["uclust_t4"]["item_ids"] == ["unk_1", "unk_2", "unk_3"]


def _unknown_item(db_session: Session, item_id: str, evidence_id: str, ev_project: str):
    from app.models.source_event import SourceEvent

    event = SourceEvent(
        project_id=ev_project, source="google_meet",
        source_event_id=f"evt_{item_id}", payload_json="{}",
    )
    db_session.add(event)
    db_session.flush()
    db_session.add(
        Evidence(
            id=evidence_id, project_id=ev_project, source="google_meet",
            source_event_id=event.event_id, content=f"content for {item_id}",
        )
    )
    item = UnknownContextItem(
        id=item_id, project_id=SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID,
        tenant_id="default_tenant", source="google_meet",
        evidence_id=evidence_id, content=f"content for {item_id}",
        status=UnknownItemStatus.PENDING.value,
    )
    db_session.add(item)
    db_session.commit()
    return item


def test_delete_unknown_item_removes_unassigned_content(client, db_session: Session):
    _unknown_item(db_session, "unk_del_1", "ev_del_1", SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID)

    resp = client.delete(
        "/api/v1/unknown-context/items/unk_del_1",
        headers={"X-User-ID": "usr_test_user_001"},
    )
    assert resp.status_code == 200
    assert resp.json()["deleted_items"] == 1
    assert resp.json()["deleted_evidence"] == 1
    assert db_session.query(UnknownContextItem).filter_by(id="unk_del_1").first() is None
    assert db_session.query(Evidence).filter_by(id="ev_del_1").first() is None

    again = client.delete(
        "/api/v1/unknown-context/items/unk_del_1",
        headers={"X-User-ID": "usr_test_user_001"},
    )
    assert again.status_code == 404


def test_delete_unknown_item_keeps_assigned_project_evidence(db_session: Session):
    _project(db_session, "proj_t5_keep", "Keep")
    _unknown_item(db_session, "unk_del_2", "ev_del_2", "proj_t5_keep")

    result = UnknownContextService().delete_item(
        "unk_del_2", db_session, actor_id="usr_test_user_001"
    )
    assert result["deleted_items"] == 1
    assert result["deleted_evidence"] == 0  # project memory is never deleted here
    assert db_session.query(Evidence).filter_by(id="ev_del_2").first() is not None


def test_delete_unknown_items_bulk_clears_pending(client, db_session: Session):
    _unknown_item(db_session, "unk_bulk_1", "ev_bulk_1", SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID)
    _unknown_item(db_session, "unk_bulk_2", "ev_bulk_2", SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID)

    resp = client.delete(
        "/api/v1/unknown-context/items?status=pending",
        headers={"X-User-ID": "usr_test_user_001"},
    )
    assert resp.status_code == 200
    assert resp.json()["deleted_items"] >= 2
    assert (
        db_session.query(UnknownContextItem)
        .filter(UnknownContextItem.status == UnknownItemStatus.PENDING.value)
        .count()
        == 0
    )


def test_assign_to_project_promotes_memory(db_session: Session):
    _project(db_session, "proj_t5_beta", "Beta")
    db_session.add(
        Meeting(id="mtg_t5b", user_id="usr_test_user_001", provider="google",
                provider_conference_id="t5b-conf", title="T5B meeting", status="ENDED")
    )
    db_session.add(
        Evidence(
            id="ev_t5b_1",
            project_id=SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID,
            source="google_meet",
            source_event_id="evt_t5b_1",
            meeting_id="mtg_t5b",
            content="We decided to use PostgreSQL for the billing service.",
        )
    )
    db_session.commit()

    service = UnknownContextService()
    item = service.create_item(
        source="google_meet",
        payload={"text": "We decided to use PostgreSQL for the billing service."},
        db=db_session,
        source_event_id="evt_t5b_1",
        evidence_id="ev_t5b_1",
        meeting_id="mtg_t5b",
        content="We decided to use PostgreSQL for the billing service.",
    )

    assigned = service.assign_to_project(
        item.id, "proj_t5_beta", db_session, actor_id="usr_test_user_001"
    )
    assert assigned.status == UnknownItemStatus.ASSIGNED.value

    # Evidence re-homed, candidates extracted, and memory promoted to State.
    evidence = db_session.query(Evidence).filter(Evidence.id == "ev_t5b_1").first()
    assert evidence.project_id == "proj_t5_beta"
    candidates = (
        db_session.query(CandidateKnowledge)
        .filter(CandidateKnowledge.project_id == "proj_t5_beta")
        .all()
    )
    assert len(candidates) >= 1
    state = (
        db_session.query(ProjectState)
        .filter(ProjectState.project_id == "proj_t5_beta")
        .first()
    )
    assert state is not None
    assert state.current_version >= 2
    assert "PostgreSQL" in (state.decisions_json or "")

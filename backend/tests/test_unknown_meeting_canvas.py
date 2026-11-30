"""Three-speaker Hindi/Hinglish discussion before any real projects exist."""
from datetime import datetime, timezone

from app.models.context_resolution import UnknownContextItem
from app.models.evidence import Evidence
from app.models.meeting import Meeting, Participant, TranscriptEntry
from app.models.project import Project, SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID
from app.services.vexa_sarvam_service import VexaSarvamService
from app.services.workspace_atlas_service import WorkspaceAtlasService


def test_three_speakers_two_unknown_projects_visible_on_canvas(db_session, test_user):
    meeting = Meeting(
        id="mtg_unknown_hindi_check",
        user_id=test_user.id,
        project_id=SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID,
        provider="google",
        provider_conference_id="unknown-hindi-check",
        title="दो नए प्रोजेक्ट पर चर्चा",
        start_time=datetime.now(timezone.utc),
    )
    db_session.add(meeting)
    db_session.commit()
    dialogue = [
        ("SPEAKER_00", "Project NayiDukaan में दुकानदार अपना stock देख सकेगा।"),
        ("SPEAKER_01", "NayiDukaan के लिए offline billing चाहिए, internet हमेशा नहीं रहता।"),
        ("SPEAKER_02", "मैं NayiDukaan का billing prototype शुक्रवार तक बनाऊँगा।"),
        ("SPEAKER_00", "दूसरा project JalSetu है, इसमें गाँव की पानी की supply track करेंगे।"),
        ("SPEAKER_01", "JalSetu में पानी कम होने पर SMS alert जाना चाहिए।"),
        ("SPEAKER_02", "JalSetu का sensor integration मैं देखूँगा, dashboard सीमा बनाएगी।"),
    ]
    segments = VexaSarvamService.extract_sarvam_entries({
        "language_code": "hi-IN",
        "diarized_transcript": {"entries": [
            {"speaker_id": speaker, "transcript": text,
             "start_time_seconds": index * 5, "end_time_seconds": index * 5 + 4}
            for index, (speaker, text) in enumerate(dialogue)
        ]},
    })
    service = VexaSarvamService(vexa_api_key="", sarvam_api_key="")
    kwargs = dict(
        meeting=meeting, segments=segments,
        transcription_provider="sarvam_saaras",
        transcription_model="saaras:v4",
        transcription_job_id="fixture-not-live-sarvam",
        transcription_language_code="hi-IN",
        recording_id="fixture-not-live-vexa", db=db_session,
    )
    result = service._persist_transcript(**kwargs)
    assert result["resolved_projects"] == []
    assert db_session.query(Project).filter(Project.is_system.is_(False)).count() == 0
    assert db_session.query(Participant).filter(Participant.meeting_id == meeting.id).count() == 3
    assert db_session.query(TranscriptEntry).count() == 6
    evidence = db_session.query(Evidence).filter(Evidence.meeting_id == meeting.id).all()
    assert len(evidence) == 6
    assert all(row.project_id == SYSTEM_UNKNOWN_CONTEXT_PROJECT_ID for row in evidence)
    items = db_session.query(UnknownContextItem).filter(UnknownContextItem.meeting_id == meeting.id).all()
    assert len(items) == 6
    assert {item.content for item in items} == {text for _, text in dialogue}
    assert {item.actor_id for item in items} == {speaker for speaker, _ in dialogue}
    assert {item.evidence_id for item in items} == {row.id for row in evidence}
    atlas = WorkspaceAtlasService().get_or_sync(db_session)
    assert atlas["unknown_context"]["pending"] == 6
    assert atlas["projects"] == []
    canvas_text = " ".join(element.get("text", "") for element in atlas["artifact"]["elements"])
    assert all(text in canvas_text for _, text in dialogue)
    # Retry must preserve one note per utterance.
    service._persist_transcript(**kwargs)
    assert db_session.query(UnknownContextItem).filter(UnknownContextItem.meeting_id == meeting.id).count() == 6

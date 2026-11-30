# Synora fixed-source pipeline test

Verdict: **FAIL**

Fixed synthetic source adapters plus real configured AI/media extraction. No live Slack/WhatsApp delivery, Google OAuth, Vexa admission or diarization is claimed.

Project: ClearDesk - Fixed Sources Test
Meeting: mtg_2c9b37862828

| Source case | Result |
|---|---|
| slack_message | ingested |
| whatsapp_text | ingested |
| excalidraw_input | ingested |
| manual_text | ingested |
| requirements.md | ingested |
| sample_tickets.csv | ingested |
| shared_whiteboard.png | ingested |
| whatsapp_image | ingested |
| uploaded_audio | ingested |
| whatsapp_audio | ingested |
| meet_transcript | ingested |

Evidence counts: `{"slack": 1, "whatsapp": 3, "excalidraw": 1, "manual_text": 1, "file_upload": 2, "image_upload": 1, "manual_audio": 1, "google_meet": 8}`

Open http://127.0.0.1:3002 -> select ClearDesk - Fixed Sources Test -> Atlas for project output; Meetings -> Inspect Memory for meeting output.
Local test session: `usr_synora_fixed_sources_test` (restore in Settings if the meeting is hidden).

Excalidraw exports: project_canvas.excalidraw and meeting_canvas.excalidraw. Original fixed inputs: fixtures/fixed_sources/.

Only the runner-owned project is replaced on reruns. Production and other user projects are never deleted.

Failure: Candidate extraction or an Excalidraw output is empty
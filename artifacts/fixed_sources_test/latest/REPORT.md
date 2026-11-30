# Synora fixed-source pipeline test

Verdict: **FAIL**

Fixed synthetic source adapters plus real configured AI/media extraction. No live Slack/WhatsApp delivery, Google OAuth, Vexa admission or diarization is claimed.

Project: ClearDesk - Fixed Sources Test
Meeting: mtg_7076d322f9c5

| Source case | Result |
|---|---|
| slack_message | PASS |
| whatsapp_text | PASS |
| excalidraw_input | PASS |
| manual_text | PASS |
| requirements.md | PASS |
| sample_tickets.csv | PASS |
| shared_whiteboard.png | PASS |
| whatsapp_image | PASS |
| uploaded_audio | PASS |
| whatsapp_audio | PASS |
| meet_transcript | PASS |

Evidence counts: `{"slack": 1, "whatsapp": 3, "excalidraw": 1, "manual_text": 1, "file_upload": 2, "image_upload": 1, "manual_audio": 1, "google_meet": 8}`

Project canvas: `{"elements": 49, "arrows": 7, "version": 2}`
Meeting canvas: `{"elements": 46, "arrows": 0, "version": 2}`
Extracted candidates: 16
Browser verification: `{}`

Open http://127.0.0.1:3002 -> select ClearDesk - Fixed Sources Test -> Atlas for project output; Meetings -> Inspect Memory for meeting output.
Local test session: `usr_synora_fixed_sources_test` (restore in Settings if the meeting is hidden).

Excalidraw exports: project_canvas.excalidraw and meeting_canvas.excalidraw. Original fixed inputs: fixtures/fixed_sources/.

Only the runner-owned project is replaced on reruns. Production and other user projects are never deleted.

Failure: meeting_canvas has no diagram connections

Full run folder: E:\webstack\trikaal\Synora\artifacts\fixed_sources_test\20261027_134247
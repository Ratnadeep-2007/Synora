# Local project reset and sample pipeline

Checked 2026-10-27T03:34:55.614660+00:00.

## Completed

Deleted all six user projects from the previously running local workspace through its project-delete API: react_routing, MediQueue, WorkSimplified, ShopSphere, FreshCart and Dinein. Each returned HTTP 200 with deletion counts; a final GET /projects returned an empty list. Reserved system projects and shared/system evidence were preserved according to the deletion service.

After switching to the supported checkout, its one existing user project CampusAttend-1027-0301-7US2 was also deleted through the API. There is now exactly one visible user project: the fresh sample below. Deletion receipts for all 7 projects are saved next to this report. Render/Neon projects were not deleted.

Local services now run from E:/webstack/trikaal/Synora/backend (:8000) and E:/webstack/trikaal/Synora/frontend (:3002). The authoritative local SQLite database is E:/webstack/trikaal/Synora/synora.db. The stale service trees were stopped.

## New sample

- Project: RoutePilot Portal - Sample 2026-10-27 (proj_2feb46e3).
- Meeting: mtg_a3dbb38ba47b.
- Local browser session identity: usr_muj84tlniw01yh5w.
- Input: synthetic English discussion, three generic speakers, 12 timestamped turns, approximately five minutes.
- Flow: React Router frontend -> FastAPI project API -> PostgreSQL. Includes sign-in/workspace checks, loading/error states, two assigned tasks/deadlines, a rejected Firebase proposal, a conditional delete rule, and an unresolved polling/SSE question.
- Input was submitted through POST /meetings/ingest-transcript, then the canonical POST /projects/{project}/meetings/{meeting}/process endpoint. No canvas scene or source evidence was manually injected as a substitute for pipeline output.

## Verified results

- Pipeline HTTP 200; success=true.
- Source events: 12; evidence: 12; candidates: 12.
- Memory version advanced from 1 to 2 under existing approval policy. No approval gate was bypassed. 8 proposals were created; these should not all be described as approved memory.
- Meeting canvas: 109 visible elements, 12 arrows, AI status ai, all nine note sections.
- Project canvas: 57 visible elements, 7 arrows, version 2.
- Both canvases rendered in a real headless Edge browser. Meeting and Atlas requests returned HTTP 200; browser errors: 0.
- Frontend TypeScript check passed after the local viewport correction.

## View output

Open http://127.0.0.1:3002 and select the RoutePilot project. Use Meetings -> RoutePilot Portal - architecture and delivery sample -> Inspect Memory for the transcript, notes and meeting diagram. Use Atlas for the project canvas. If another local browser identity hides the meeting, restore session usr_muj84tlniw01yh5w in Settings.

The visual check revealed Atlas initially framing the large retained Unknown Context backlog instead of the selected project. A local UI correction now focuses the selected project's elements on entry, selection changes, center, and fullscreen. Periodic refreshes do not repeatedly reset the camera. This correction is local and has not been deployed to Render.

## Limits

This tests pasted transcript ingestion onward, not Vexa capture, audio transcription, translation or diarization. Speakers are generic. Notes remain drafts; element counts and browser rendering do not prove every semantic relationship correct. The import endpoint sets meeting start/end to import time, so the metadata header can show zero duration despite the fixture's five-minute timestamp span. The existing Unknown Context backlog remains reserved system data and was not part of the requested project deletion.

## Evidence files

sample_transcript.txt and sample_fixture.json contain the synthetic input. pipeline_result.json contains the full response. verification.json and browser_verification.json contain measured results. meeting_canvas.png and project_canvas.png show the local UI. Both .excalidraw files are exports of actual persisted API output.

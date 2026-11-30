# ClearDesk: reference PDF versus actual agent canvas

Date: 2026-10-27. Local implementation only; no Render deployment or GitHub push was performed.

**Capability result: working. Visual-quality result: partial.** The planner now designs its own SVG image and section composition. Actual generated images are persisted in both the meeting and project canvases. The output still does not match the editorial quality of the reference PDF.

## Reference and scope

Reference: `../../output/pdf/ClearDesk_Expected_Notes_and_Canvas_Reference.pdf` (six-page editorial reference).
The PDF combines all fixed-source cases. The meeting canvas must use only its eight transcript turns; importing WhatsApp audit fields or unrelated document facts into that meeting would be incorrect. The project canvas may combine its own sources.
The PDF was inspected as a reference, never ingested or copied into generated evidence or artwork.

## What changed

- AI meeting section names/order survive assembly; the fixed reading-order template remains a deterministic fallback.
- The agent can create its own SVG composition: geometry, graph form, typography, cards, timelines and notes inside an image. Outer workspace placement remains compiler-owned and project boundaries remain enforced.
- SVG images are native Excalidraw image elements with persisted file assets, source IDs and source SVG. Exports include their assets, so they are self-contained.
- Safe presentation styles are flattened to SVG attributes; scripts, external resources, HTML, entities and non-English note text are rejected. Bare ampersands/comments/XML headers are normalized safely.
- Text no longer inherits thick shape strokes or unreadable white fills by default.
- The text inside images participates in the existing lexical faithfulness check. That check is not semantic proof.
- Meeting UI recognizes generated visual notebooks and exposes their source-linked summary when present.
- The fixed-source runner now exports image files and distinguishes native arrows, image assets and structurally connected image diagrams. A decorative image alone is not a passing graph check.
- Project cache inputs include planner version so upgraded designs can refresh. Explicit forced regeneration is available to the service; ordinary reads still do not trigger inference.

## Actual saved output

Project: `proj_4b738d72`, ClearDesk - Fixed Sources Test.
Meeting: `mtg_4bf3a8dfa4dc`.
Local browser session: `usr_synora_fixed_sources_test`.

The selected meeting output has 18 elements including one generated image and seven separately readable sourced note blocks. It retains the React/FastAPI/PostgreSQL relationship, backend membership requirement, conditional delete confirmation, both explicit assignments/deadlines, spreadsheet rejection and the unresolved polling/SSE choice.
The project output has seven elements including one generated image. It depicts ticket UI/API/storage, audit, confirmation and empty-state concepts. These are illustrative policy/component relationships, not proof of deployed services.

Several real AI variants were produced during debugging. A later cards-only meeting variant omitted the graph; the earlier graph-plus-notes variant (`vrev_f07ed1d53e40`) was selected and appended as revision 7. The source transcript and evidence were not changed. Typography corrections were replayed through the renderer from saved actual AI output without additional inference. This is a selected real output, not proof that every future generation meets the same design quality.

## Comparison

| Criterion | PDF reference | Actual canvas |
|---|---|---|
| Immediate overview | Clear title, summary, architecture, next steps | More compact than the old utterance dump, but summary and diagram hierarchy remain weaker |
| Notes | Concise decisions, owners, deadlines, rejected/open choices | Meeting retains these facts in seven linked note blocks |
| Architecture | Three components, clean labels and boundaries | Actual agent-generated connected SVG; spacing and edge labels need improvement |
| Policy versus service | Checks and UI states clearly annotated | Some policy concepts still look like independent components |
| Source traceability | Human-friendly M/S/W references and source ledger | Persisted transcript/evidence IDs plus clickable native-note sources; raw IDs are visually noisy |
| Readability | Consistent padding, wrapping, calibrated page density | Some labels overflow, connectors crowd labels, and images retain excessive blank space |
| Completeness | Six-page cross-source narrative | Meeting limited correctly to its own evidence; project image omits some useful rejected/open discussion |
| Editing | Static PDF | Image moves/resizes as one object; native notes remain individually editable. SVG internal shapes are not native editable Excalidraw nodes |

**Do not call this PDF-quality parity.** Remaining design gaps are label fitting, collision checks, compact framing, and a bounded visual/semantic repair step. SVG generation gives the agent freedom; it does not guarantee design judgment. Generated notes remain drafts, and evidence-linked lexical checks do not establish factual entailment or task ownership.

## Validation and failures

- The last complete all-source run is `../fixed_sources_test/20261027_145920/REPORT.md`. Its FAIL result is preserved: artwork validation/provider failures prevented the graph check from passing at that point.
- All eleven fixed-source ingestion cases reached their evidence checks; follow-up work regenerated only canvas projections from saved evidence. No new live Vexa capture, Slack delivery, WhatsApp delivery or diarization is claimed.
- Groq token-per-minute limits and malformed model output occurred; one configured key also returned 401. No exhausted-provider fallback is described as successful AI design.
- Follow-up persisted meeting and project SVG assets were decoded and loaded by Edge. Real application pages were inspected with eight transcript turns and no browser page errors; screenshots and browser_results.json accompany this report.
- Backend full-suite run: 549 passed, one obsolete prompt-string assertion failed. That assertion was updated for the new internal-SVG geometry contract. Final focused regression run: **53 passed** across the affected planner/compiler/verification/sync paths. The full ten-minute suite was not repeated after that assertion update.
- Frontend TypeScript check passed.
- Source scopes and memory approval rules remain unchanged. Canvas regeneration is not a claim of new approved memory.

## Files to inspect

- [Actual meeting image](meeting_agent_image.png)
- [Actual project image](project_agent_image.png)
- [Actual meeting UI screenshot](meeting_canvas.png)
- [Actual project UI screenshot](project_canvas.png)
- [Meeting Excalidraw export with image assets](meeting_canvas.excalidraw)
- [Project Excalidraw export with image assets](project_canvas.excalidraw)
- [Stored meeting API snapshot](meeting_snapshot.json)
- [Stored project API snapshot](project_snapshot.json)
- [Browser results](browser_results.json)

Open http://127.0.0.1:3002 and choose ClearDesk - Fixed Sources Test. Use Meetings for the graph plus transcript/notes, or Atlas for the project output. Restore the test session in Settings if its meeting is hidden.

## Missing-image follow-up

The initial browser check did not assert that Excalidraw actually decoded its SVG file. A user screenshot exposed the placeholder. Fixed initialData.files hydration and eager persisted-asset hydration before dirty-scene/async guards. Verified the actual Atlas image loaded at 1200x800 on both initial navigation and reload; no image errors were recorded. See asset_fix_results.json and atlas_asset_fix_first_load.png / atlas_asset_fix_reload.png. TypeScript check passed. This correction is local only.

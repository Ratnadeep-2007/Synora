# Structured meeting notes implementation

Verified 2026-10-19T06:58:21.197441+00:00.

## Deployed

- Backend: adc20b3af22ddd4e47f544878022c9a998245a26 (live).
- Frontend: 77503aab3f528e6b33dc110d55d25faa1bfcb1e9 (live; later commits affect backend/tests only).
- Template: meeting-notes-v2. No database schema migration.
- Actual saved meeting: mtg_1e3590b49b4b. This was saved-source canvas regeneration, not a new recording, transcription, or diarization test.

## Implemented behavior

The meeting notebook now defaults to metadata, summary, decisions, next steps, topics, discussed/rejected proposals, open questions, details, and a secondary source appendix. Empty optional sections can be omitted. The meeting canvas remains unconstrained; the agent chooses diagram form freely.

AI batch plans are consolidated into one document. Extracted intelligence supplies the deterministic fallback, with source excerpts retained when extraction is unavailable or misses discussion. Formatting does not approve candidates or modify canonical project memory. No additional consolidation LLM call was added.

Known and unknown project discussion remains available regardless of routing. Every generated claim must reference sources from this meeting. The assembler rejects unrelated citations using a conservative lexical check, preserves adjacent approval conditions, and keeps rejected outcomes out of Decisions. This is not comprehensive semantic verification.

Both canvas and readable notes use the same persisted document metadata. Checklist, callout, heading, key/value, paragraph, and bullet formatting survive rendering. Source buttons highlight transcript turns. All source references are retained, including blocks citing more than four turns. Long decisions/next-step lists can be expanded.

Canvas text remains wrapped, autoResize=false, with height following actual line count. Pages use cumulative offsets; the muted source appendix sits separately to the right. User-drawn elements remain preserved. Ordinary canvas reads stay cached. Explicit refresh has a cooldown; a new template permits one claimed upgrade attempt, after which retries also respect cooldown. Failed refresh claims do not invoke providers.

## Live verification

- HTTP 200, actual persisted canvas version 9.
- AI status: ai; template: meeting-notes-v2.
- All nine sections present, 175 elements, 17 arrows, one checklist block.
- Manager-approval condition preserved in notes.
- MongoDB proposal appears as rejected for this release, with five source references.
- Nimbus remains separate in the summary; its 50,000-rupee budget is pending approval.
- Browser saw version 9, 43 transcript turns, 27 source buttons, 9 highlights after selecting the summary.
- No browser page errors. Auth/workspace/meeting/canvas requests were HTTP 200. Mobile horizontal overflow: False.
- Frontend TypeScript check passed.
- Final full backend suite: 538 passed, one existing Starlette/httpx deprecation warning (131.54 seconds).

## Issues found and corrected during verification

Initial version 7 still lost a condition split across transcript turns and omitted later discussion. Version 8 corrected the condition and preserved Nimbus, but the rejected proposal was only present in supporting details. Version 9 adds the explicit rejected section. Earlier snapshots are preserved as initial_refresh_canvas.json and version8_canvas.json; neither is the final result.

The broader suite also exposed an older recovered-recording test that did not bind its worker session to the isolated test database. Its fixture was corrected; production capture behavior was not changed for that fix.

## Limits

Speech-recognition ambiguities remain in the underlying recording, including terms such as Supplier Derivory, Passed API and Parastav. Source excerpts can retain unclear spoken terms; these are not validated technical specifications. Lexical grounding cannot prove every paraphrase, owner, or diagram relationship correct. Notes remain drafts requiring review. Some discussion is conservatively retained as supporting source excerpts rather than distilled claims. Diagrams from multiple batches can still repeat components. No new speaker identification or fresh live-capture test is claimed.

Other saved meetings retain their cached scenes until explicitly refreshed or processed again; new generations use the new default structure.

## Local evidence

- after_canvas.json: actual live API response for version 9.
- verification.json: final canvas measurements.
- browser_verification.json: actual desktop/mobile browser results.
- meeting_workflow.png and meeting_workflow_mobile.png: live UI screenshots.
- meeting_canvas.excalidraw: exported actual version 9 scene.
- ENGLISH_NOTES.md: readable text from that scene.
- offline_reassembled_plan.json / offline_reassembled_notes.excalidraw: diagnostic local reconstruction only, not a live API response.

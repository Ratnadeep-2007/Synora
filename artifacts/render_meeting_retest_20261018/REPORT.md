# Render meeting retest — 18 October 2026

## Verdict

**Functional output verified; semantic quality still requires review.** This verifies recovery of the saved Render meeting, not a fresh Vexa recording or a new diarization test.

- Meeting: `mtg_1e3590b49b4b`; recording: `250675296384`.
- Frontend: https://synora-frontend.onrender.com
- Backend: https://synora-oduz.onrender.com
- Backend code deployed: `3f11571588df37d64a11693eb8402a9a05075621`.
- Reasoning/translation fallback: `openai/gpt-oss-20b`. Sarvam still has no credits; it was not restored.

## Before and after

| Check | Before | Final saved result |
|---|---|---|
| Original transcript / evidence | 43 / 43 | 43 / 43, source hashes unchanged |
| English presentation | Translation missing; pending markers | 0 pending canvas entries; no detected Indic or recognized Roman Hindi/Marathi in canvas text |
| Canvas | Deterministic; 39 elements | v6, `ai`, 233 elements |
| AI canvas batches | 0 | 3 / 3 |
| Bullet notes / connectors | Stacked transcript fallback | 26 bullet blocks; 40 arrows |
| Session projection | No decisions / requirements / actions | 7 decisions, 1 requirements, 0 actions, 0 questions |
| Known project evidence | 1 Harbor row; 42 unknown | 25 Harbor; 18 unknown |
| Explicit unknown-project discussion | Not safely recognized | All 13 entries quarantined; misfiled: 0 |
| Current Harbor memory | v1, empty | v3; Nimbus contamination absent |
| Browser | User reported transcript-only output | Sign-in, workspace access, meeting and canvas returned 200; no JS exceptions; v6 rendered |

## Fixes deployed

1. Independent English translation fallback after Sarvam quota failure, including recognized Roman Hindi/Marathi and regional English STT tags. Partial malformed model items no longer discard the valid batch.
2. Saved-transcript reanalysis without repeating STT or importing a fixture. Accepted translations are reused on routing retries.
3. Routing consumes English text, honors explicit project exclusions, and carries a project switch across short fragments until a known project is explicitly reintroduced.
4. Misplaced automatic assignments can be corrected. Derived candidates are superseded, affected claims are retracted into a new memory version, and prior versions remain available.
5. Short fragments and later rejection context are preserved for canvas planning. Meeting notes request concise English bullets and diagrams grounded in the actual discussion.
6. Project canvas sync consumes English evidence and reuses unchanged inputs, with a bounded retry window after fallback output.

## Honest findings during repair

The first fallback implementation rejected a whole translation batch because the provider returned bare empty strings for unclear fragments. A subsequent routing pass then incorrectly filed Nimbus budget/success/automation content under Harbor, and two Nimbus heading/sensor entries still slipped through a later pass. These were real failures discovered by auditing actual source IDs, not passing runs.

The final boundary test checks the entire 13-entry unknown discussion, not only the word “Nimbus.” Active candidate evidence scopes also agree with their assigned project. Incorrect derived rows remain in the historical ledger as superseded. No Nimbus project was initialized. Transcript/evidence content remained unchanged throughout.

## Remaining limits

- Automated canvas verification: 61 / 62 checked items; 1 flagged. This checks source overlap, not semantic proof. Flagged items:

- triggers email to manager

- Source STT contains ambiguous phrases such as “temporary sensor,” “Passed API,” and “inventory connection.” Generated diagrams and action classification still need human review; do not silently substitute the original script for captured speech.
- Manual review found a qualification error: the canvas says “No manual stock correction allowed,” while adjacent translated source fragments say **without warehouse-manager approval**. Treat this as an approval requirement, not an unconditional ban. The automated overlap check did not catch that loss of meaning. The exported scene is left unchanged so this report does not disguise the generated result.
- The dashboard deadline appears in the canvas, but the final structured action-item list is empty. Structured action extraction therefore remains incomplete. Repeated bullets across chronological batches are not distinct verified facts.
- Native-script and known phonetic markers are checked. A script detector cannot prove every Latin-script fragment is fluent English. The original transcript intentionally remains in its captured language.
- Decisions and requirements remain subject to the existing approval policy. This test did not force approval or claim that every extracted note became authoritative memory.
- Historical candidates from retries can overlap. The 44 ledger rows are not a count of distinct verified facts; statuses: `{"proposed": 27, "candidate": 10, "approved": 1, "superseded": 6}`.
- The initial canvas overview fits the full scene at a small zoom. Zoom in or use fullscreen to read individual notes. Layout remains dense across three chronological batches.
- No new call was joined and no fresh audio/STT/three-speaker diarization test was performed in this repair. The saved capture has generic speaker labels.
- Initial browser verification timed out during deployment; the final stable browser verification passed. Free-tier availability and provider quotas are not guaranteed by one retest.

## Evidence and outputs

- [English notes](ENGLISH_NOTES.md): exported from actual canvas blocks with their section headings.
- [Excalidraw scene](meeting_canvas.excalidraw): exported from the live cached API response.
- [Rendered canvas screenshot](render_meeting_canvas.png), [intelligence screenshot](render_meeting_intelligence.png).
- [Evaluation](evaluation.json), [database audit before](audit-before.json), [database audit after](audit-after.json).
- [Original meeting snapshot](before_meeting.json), [final meeting snapshot](after_meeting.json), [English metadata](english_translations.json).
- [Final capture status](latest_status.json), [browser requests](browser_verification.json), [deployment verification](deployment_verified.json).
- [Focused tests](focused_tests.txt): **82 passed**, one existing Starlette/httpx deprecation warning. External provider calls are mocked in unit tests; the live outputs above are separate evidence.

## View it

Open Synora → Meetings → the captured Google Meet → **Meeting Canvas**. Use **Meeting Intelligence** for the source transcript and extracted candidates. Nimbus material belongs in Unknown Context until you explicitly initialize or assign that project.

# Capture status recovery — 18 October 2026

Deployed commit: `8305509acf3fa7fccd3de4c56c8d17326d8b9b13`.

- Backend deployment `dep-dbae1l2vcj2c73a4fkhg`: live.
- Frontend deployment `dep-dbae1lavcj2c73a4fl2g`: live.

## Findings

Before the change, health and both capture-status endpoints returned HTTP 502 without Access-Control-Allow-Origin. Browser CORS errors therefore accompanied an unavailable upstream backend, not just an origin allowlist problem. Render application logs showed repeated process startups approximately 90 seconds apart while the existing meeting was being processed. The synchronous post-transcription pipeline was invoked directly from the API event loop, preventing that loop from serving health and status during its blocking work.

Sarvam returned HTTP 402 with no credits. Hosted Whisper fallback was selected. Groq reasoning logs also showed daily token quota warnings; deployment does not replenish those quotas.

## Changes

- Synchronous translation/routing/memory/canvas persistence now runs via asyncio.to_thread with its own database session. No ORM meeting object is passed between threads.
- One authenticated capture snapshot supplies both the main console and active list, including the selected meeting's final status.
- One frontend polling loop waits for each response before scheduling the next check. Healthy updates use a four-second delay; failures back off to a maximum thirty-second delay. Capture polling requests have a twenty-second request timeout.
- Responses begun before a start/stop action cannot restore an older capture state.
- Live check timestamps advance; failed checks show a reconnecting warning and the last confirmed time instead of silently leaving stale status.
- Bot completion and hosted Whisper provider metadata are updated accurately. Stop controls are hidden during post-recording processing.
- Provider fallback explanations are displayed; obsolete action errors clear when the capture progresses.

## Existing meeting result

Read-only checks for `mtg_1e3590b49b4b` after rollout reported consistently:

- status: completed
- processed: true
- transcript entries: 43
- transcription provider: whisper_groq_api
- bot status: completed
- error: null
- active captures: 0

The final capture update was 2026-10-18T15:10:16.284350Z. Startup recovery resumed existing work; no new meeting was started or audio manually submitted by the diagnostic.

## Verification

Three consecutive health and capture snapshot checks returned HTTP 200 with the correct frontend CORS origin. Health latency was 0.79–1.32 seconds; snapshot latency was 2.74–3.65 seconds. The signed-in browser's live timestamp advanced, status requests returned HTTP 200, and no JavaScript page errors were recorded. Independent detail polling requests were absent.

TypeScript, backend syntax/import checks and Git whitespace checks passed. No automated test suite was run.

The meeting had already completed by browser verification, so two status panels transitioning together during a live recording were not separately observed. API completion does not establish correct semantic routing, approved memory advancement, English translation accuracy, or complete AI canvas reasoning. Provider quotas remain a separate limitation.

Evidence: `verification.json`, `live_capture_status.png`.

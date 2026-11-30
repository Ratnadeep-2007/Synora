# Render deployment check — 18 October 2026

## Result

The deployed core application is working. This was a read-only check using the existing demo owner account.

- Frontend and runtime configuration: HTTP 200; backend and Neon Auth URLs are correctly configured.
- Real browser sign-in: passed; workspace opens and session survives a page reload.
- Authenticated workspace access, projects, and active-meetings endpoints: HTTP 200.
- Unauthenticated projects request: HTTP 401 as expected.
- CORS preflight and backend response headers: correct frontend origin.
- Browser navigation through Open meetings to Project Context: passed; context input controls render. Uploading or processing content was not tested.
- Browser recorded no failed requests, HTTP errors, or JavaScript page errors during the flow.
- Database health: healthy PostgreSQL.

## Limits

Backend health is `degraded`: Google OAuth credentials are incomplete, Slack requires authentication, and WhatsApp reports degraded. These connectors are not confirmed operational.

The first backend health request took about 44 seconds; a subsequent health request took 1.5 seconds. Authenticated API checks took about 5–6 seconds.

No meeting was started, no source content was uploaded, and no transcription, semantic routing, memory update, or AI canvas generation was exercised. This check does not establish that provider credits or earlier pipeline failures are resolved.

## Evidence

- `results.json`: HTTP, authentication, CORS, and browser results.
- `workspace.png`: signed-in workspace.
- `project_context.png`: rendered Project Context page.

The initial diagnostic attempted to find Project Context directly on the full-page Home view. Home intentionally hides the sidebar. The corrected check followed Open meetings to enter the app shell before opening Project Context.

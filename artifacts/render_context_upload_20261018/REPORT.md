# Context upload and project deletion deployment

Date: 18 October 2026. Final deployed commit: `0b46411364d17b6a3e5f2819710d7c5d628aba6f`.

Both Render services reported live:

- Backend: `dep-dbacvpu1egvs73di1630`
- Frontend: `dep-dbacvpu1egvs73di15kg`

## Upload UI

One upload area accepts multiple supported documents, images, transcripts and audio files by browsing or drag/drop. A single Add to project action processes them sequentially, with per-file outcomes and retry errors. Optional pasted text is available in the same panel. Maximum file size remains 10 MB per file; unsupported formats are identified rather than silently accepted. Completed audio transcription is reused if the subsequent save needs a retry. Changing projects clears pending UI inputs.

The mobile sidebar now opens as an overlay. Project Context receives the full screen width. Memory briefing refreshes depend on source/status changes rather than every replacement of the same fetched arrays.

## Project deletion

Project cleanup now runs atomically and removes registered project-owned records in foreign-key dependency order, including retained upload blobs, memory indexes and terms, claim history, semantic profiles, routing feedback, proposals, conflicts, tasks, project canvases and synthetic canvases for exclusive meetings. Assigned context is deleted rather than reintroduced into Unknown Context. Related structured references are scrubbed from current and historical shared board snapshots.

Shared meetings remain when another project still has evidence or candidates in them. Transcript entries exclusively backed by deleted project evidence are removed; generated shared meeting views are invalidated while user drawings are preserved. A related active capture blocks deletion with a clear stop/wait instruction. Unknown Context remains protected as a system project. Workspace access is checked. Failed cleanup rolls back rather than committing partial removal.

Frontend deletion invalidates older refresh responses and clears stale project, meeting, canvas and evidence-drawer state. The dialog explains the permanent scope. A later view refresh is independent of a completed deletion.

## Checks

- TypeScript type check: passed.
- Backend syntax and module imports using an in-memory database configuration: passed.
- Git whitespace check: passed.
- Live browser sign-in, health, projects, readiness and CORS: passed.
- Exactly one upload file input; multiple selection enabled: passed.
- Browsing and synthetic file drag/drop both populate the queue: passed.
- Empty submit disabled; selected-file submit enabled: passed.
- Optional text editor: passed.
- 390 px viewport has no horizontal overflow: passed.
- No failed browser requests, frontend/backend HTTP errors, or JavaScript page errors recorded.

## Limits

No file was submitted to the backend, no AI processing was invoked, and no existing project or source data was deleted during verification. The deletion transaction has not been exercised with a populated disposable project in this deployment check. No automated test suite was run. Existing launcher edits in start.bat were preserved and left out of these commits.

Vexa remains unreachable from the deployed backend; this upload UI deployment does not restore the local capture connection or provider credits.

Evidence: `verification.json`, `context_desktop.png`, `context_files_queued.png`, `context_mobile.png`.

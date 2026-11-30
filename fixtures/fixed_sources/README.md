> Bundle location: `synora_2`. Run its `test_all_sources.bat`; the supported application runs from sibling `Synora`, while fixtures and new reports stay here.

# Fixed-source pipeline test

Double-click `test_all_sources.bat` in the Synora project root.
For unattended execution: `test_all_sources.bat --no-open`.

Requires the configured local backend Python environment, frontend npm dependencies,
Microsoft Edge, Python Playwright, Pillow, psutil, and valid configured AI credentials.
The launcher starts local services when their ports are free. It refuses a backend
running from a different checkout or a production/auth-required workspace; it never
disables authentication. Use the supported `Synora` checkout, not `synora_2`.

## Fixed inputs

- `sources.json`: three-speaker Meet transcript, Slack message, WhatsApp group
  message, manual note, Excalidraw input scene and the audio reference.
- `requirements.md`: requirements document.
- `sample_tickets.csv`: sample structured source.
- `shared_whiteboard.png`: actual PNG input for image extraction and WhatsApp sharing.
- `voice_note.wav`: actual WAV input for speech recognition and WhatsApp voice notes.

The first run creates missing fixtures. Media is then reused unchanged; SHA-256
hashes in each report establish the exact tested bytes. The WAV is synthesized
with Windows System.Speech, independently of the transcription provider. Its
reference text is never substituted for failed STT. The same actual media extraction
is reused for the identical uploaded and WhatsApp attachments to conserve credits.

## Execution and output

Each run replaces only the project named `ClearDesk - Fixed Sources Test` whose
description exactly matches the runner ownership marker. It preserves every other
project. A process lock prevents overlapping test runs.

Fixed raw events use the real connector normalizers, followed by the canonical
source-event pipeline with an explicitly bound test project. Document/image parsing
and audio recognition use real services. The Meet fixture is ingested through the
HTTP transcript API and processed through the canonical meeting endpoint. Project
and Atlas projections are synchronized through their actual services; the runner
does not manufacture output diagrams or bypass approval gates.

Results go to `artifacts/fixed_sources_test/<timestamp>/`:

- `REPORT.md`, `report.json`, `run.log`, stage receipts and fixture hashes.
- `project_canvas.excalidraw`, `meeting_canvas.excalidraw`, `atlas.excalidraw`.
- `project_canvas.png` and `meeting_canvas.png` from actual browser rendering.

`artifacts/fixed_sources_test/latest/REPORT.md` points to the most recent run.
Exit code 0 means the source/media/evidence/candidate/canvas/browser checks passed;
exit code 1 means at least one stage failed. Other successful stage outputs remain
available for diagnosis. Failures are never replaced with fabricated transcripts or
vision content. Internet and provider credits/quota are necessary for AI extraction.

The local UI is http://127.0.0.1:3002. Select the test project and open Atlas,
or Meetings -> Inspect Memory. Restore local session `usr_synora_fixed_sources_test`
in Settings if the meeting is hidden under your browser's separate local identity.

## Scope

This is a fixed-source integration test, not live Google Meet/Vexa capture,
Google/Slack OAuth, Slack webhook-signature verification, external message delivery,
WhatsApp pairing, or speaker diarization. It exercises source adapter normalization,
real media extraction, explicitly targeted ingestion, evidence, candidates, configured
memory policy, and Excalidraw projections. It does not test ambiguous project routing
or every supported document extension. Generated semantic accuracy still needs review.

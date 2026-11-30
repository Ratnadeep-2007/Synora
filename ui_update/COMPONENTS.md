# Current frontend component inventory

Inspected the live frontend on port 3002 and the current Shell, app page, Atlas, Context Inbox, Meetings, Project Context, Source Inputs, State, Sources and Settings components. Screenshots of six actual screens are in current_frontend/.

These eight images explore the **same Atlas screen** for direct comparison. They are not replacements for all app screens. Other routes remain in navigation; their functions must be preserved in any later implementation. Generated mockup text and diagrams are illustrative, not evidence. Pixel images cannot establish behavior or guarantee feature preservation; this checklist is the implementation requirement.

## Shared shell

- Brand and navigation: Home, State, Project Context, Atlas, Meetings, Sources, Settings, How Synora works.
- Project selection/search, project create flow and confirmed project delete flow.
- Current state/version and live status, global search/command palette, agent status/activity, notifications and user menu.
- Responsive navigation and agent/help sheet.

## Atlas (shown in all eight designs)

- Workspace canvas version, synchronization, mapped-project count, pending-inquiry count, active-project focus.
- One project column per project; user-authored canvas elements remain preserved.
- Canvas title/version, Preview, Save, center/zoom, fullscreen; native drawing tools, Library, undo/redo, pan/zoom, edit status.
- Context Inbox: Refresh, Delete all pending, evidence list, original evidence, hold reason, project suggestions/selection and conditional Assign, Keep unknown, new-project input/Create, Dismiss, individual permanent delete.
- Boundary/preservation guidance stays accessible; explanatory chrome may be consolidated.

## Other screens: retain in later implementation

- Home: project selection, memory/version overview, decisions, evidence, review count, extracted insights, meeting/atlas shortcuts.
- State: version replay/timeline, architecture/topology, authoritative decisions, confirmed requirements, constraints, open questions and evidence links.
- Project Context: ONE upload panel with drag/drop and file browsing for documents/images/audio/transcripts; paste-text option; file queue/progress/removal and errors; Add to project; memory summary, recent evidence and extracted proposals; conflict review controls.
- Meetings: capture readiness/check-again, meeting URL, start/stop capture, active-capture status/actions, search/list/inspect/delete, capture-to-memory stage feedback.
- Meeting detail: original transcript, English notes with source links, editable meeting canvas, evidence inspection, extracted-item review, back/delete actions.
- Sources: Google Meet connection and sync controls/status, WhatsApp bridge/group/media status, source/evidence inspection and existing review flows.
- Settings: workspace identity/members/assignment, account controls when applicable, copy/restore browser session identity, operating-model information.

## Files

01 clean utility; 02 warm editorial; 03 slate workbench; 04 Swiss grid; 05 olive stone; 06 monochrome desk; 07 charcoal studio; 08 ink blueprint.

Open index.html to compare. Full prompts and reference paths are saved in prompts.json. Images were generated with the built-in image_gen tool. No app source, configuration, database, or deployment was changed for this exploration.

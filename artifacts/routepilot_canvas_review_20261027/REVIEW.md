# RoutePilot project canvas review

Source: provided_canvas.png, supplied by the user in this review. This is a screenshot-based design review, not an interactive accessibility audit. No implementation changes made during this review.

## Reading steps and findings

1. Orient to the project: partially clear. The title is visible, but the large full-width header contributes little beyond the repeated project name. Reduce it to a title, one-sentence purpose, and concise state/source indicators. Do not label draft proposals as approved.
2. Understand the architecture: needs correction. Components are arranged in stacked groups rather than following their actual relationships. Use React frontend -> FastAPI -> PostgreSQL as the main left-to-right flow. Show nested routes as frontend structure, backend sign-in/workspace checks as API policy, and delete confirmation as a separate conditional workflow. A separate deployed authentication service must not be invented from the source requirement for authentication checks.
3. Follow connections: poor. Several connectors share a vertical path through intervening boxes; annotation text intersects nearby links. Route connectors around obstacles with separate attachment ports, short labels and visible arrowheads. Keep supporting statements in details, not tiny paragraphs under nodes. Keep inferred relationships visibly distinguished from explicit source claims.
4. Read decisions and work: poor at the supplied overview scale. Use clear sans-serif node labels (roughly 16-18 scene units), larger headings (20-24), and concise connector labels. The right-hand design-actions card has two tiny rows inside a largely empty tall container. Its height should follow content; use two owner/task/due-date rows below or beside the main diagram. Keep rejected Firebase and unresolved polling/SSE in separate labeled cards; the latter must not appear as an approved architecture dependency.
5. Navigate detail: limited from screenshot. Keep a compact architecture overview and put fuller notes and source excerpts in a second region, with provenance available on selection. Fit the selected project's meaningful content rather than the empty frame or the workspace backlog. Never reposition user-drawn elements merely to improve automatic layout.

## Implementation order

P0: validate relationship meaning and distinguish implementation components from requirements, actions and unresolved choices.
P1: relationship-aware graph layout that respects horizontal/vertical intent, followed by obstacle-aware edge routing and readable labels.
P2: remove empty card height, improve type hierarchy and use restrained semantic tones with text labels as well as color.
P3: add framing/zoom checks and regression scenes for long names, conditional rules, loops, disconnected nodes, dense graphs and multiple projects.

## Code evidence

excalidraw_compiler.py:_layout currently lays multiple semantic groups into successive vertical lanes and returns before layout_direction is applied. Its cross-lane connectors calculate elbow bends but do not check intervening node obstacles. This explains why additional generic spacing alone will not resolve the visible diagram.

## Acceptance checks for implementation

At normal desktop size, the architecture and two next steps should be readable without immediate zooming. Arrows should avoid unrelated boxes and labels. Every claim keeps its source links. A conditional delete rule remains conditional. Firebase stays rejected and polling/SSE stays unresolved. Metadata, speech evidence and canonical memory remain unchanged by presentation-only layout work. Text remains wrapped, autoResize=false, and heights grow with content. The canvas stays free-form within each project boundary.

Keyboard navigation, screen-reader behavior, interactive source panels and exact contrast ratios were not evaluated from this screenshot.

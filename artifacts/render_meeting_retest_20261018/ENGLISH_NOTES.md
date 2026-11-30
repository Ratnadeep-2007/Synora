# Notes from the deployed meeting canvas

Exported from the actual Render scene; these are generated notes, not approved project memory.

## Key Decisions

- Postgres SQL remains the primary inventory database for Harbor Inventory Demo.

- MongoDB proposal rejected; Postgres will be used for this release.

- Postgres SQL remains the primary inventory database; MongoDB proposal rejected.

- Supplier Derivory CSV preview will be shown before any stock change.

- Shipping is blocked until Inventory Connection API passes.

- Hard rule: No manual stock correction; submitter cannot approve own correction.

- Audit log must record old/new qty, submitter, approver, reason.

- Low‑stock alert emails manager immediately.

- Stock dashboard due 30 Oct 2026.

- Frappe agent will handle approvals.

## Process Flow

- Supplier Derivory CSV preview is shown before stock changes.

- Inventory Connection API must pass before shipping is unblocked.

- Audit log records old/new quantity, submitter, approver, and reason.

- Low‑stock alert emails manager immediately.

## Rules & Constraints

- No manual stock correction allowed.

- Submitter cannot approve their own correction.

## Nimbus Cold Chain Notes

- Project separate from Harbor; trucks need temporary sensors for refrigerated delivery.

- Budget 50,000 rupees, not yet approved.

## Harbor Inventory Demo – Key Points

- Postgres SQL chosen as primary inventory database (confirmed, not replaced by MongoDB).

- React used for frontend, API exposes inventory data.

- Supplier Derivory CSV preview will be shown before stock changes.

- Shipping is blocked until inventory connection passes – hard rule.

- Audit log records old/new quantity, submitter, approver, reason.

- Low‑stock alert emails manager immediately.

- Frappe agent handles approvals; submitter cannot approve own correction.

- MongoDB proposal rejected; Postgres remains for this release.

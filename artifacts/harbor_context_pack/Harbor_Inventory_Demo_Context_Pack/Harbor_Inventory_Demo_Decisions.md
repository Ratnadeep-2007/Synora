# Harbor Inventory Demo - decisions and open questions

Document ID: HBR-CTX-02
Prepared: 2026-10-17
Status: SYNTHETIC SAMPLE CONTEXT - USER REVIEW REQUIRED
Project: Harbor Inventory Demo
Project ID: proj_154a8ec4

## Source and authority

This context pack is a sample upload, not a signed stakeholder specification or a fresh production database export. It combines two facts from the saved project-state v4 snapshot with clearly identified draft details and synthetic discussion. Uploading a sample must not be interpreted as approving every proposal in it.

## Saved baseline facts

- B01: Block shipping until inventory reconciliation passes.
- B02: Supplier delivery CSV import requires a preview before stock adjustments are committed.

Source: saved local baseline.json for project proj_154a8ec4, project-state version 4, last updated 2026-10-15. These are the only items in this document described as saved authoritative baseline facts.

## Synthetic discussion outcomes - require user confirmation

- S01: Retain PostgreSQL for the current release. A MongoDB migration was discussed and rejected in the generated sample conversation. This is NOT verified as an approved production technology decision.
- S02: Manager approval should precede a stock adjustment. This is a proposed acceptance criterion consistent with the sample conversation, not a newly approved rule.
- S03: Store an audit reference for each accepted import and adjustment. Exact retention, permissions, and audit schema need review.

## Proposed acceptance checks

- D01: Uploading a CSV displays validation and preview information without changing stock.
- D02: Missing required fields, unknown SKU, invalid quantity, and duplicate import lines produce clear row-specific errors.
- D03: Retrying the same accepted supplier delivery must not apply the stock change twice. A candidate idempotency key is supplier_code + delivery_reference + line_number; its uniqueness policy is unapproved.
- D04: Each committed stock movement and its audit entry should succeed together or roll back together.
- D05: An unapproved adjustment should leave the recorded balance unchanged.
- D06: Failed reconciliation must leave shipping blocked. The mismatch and resolution reason should remain inspectable.

## Open questions - do not convert these into approved decisions

1. Should a file with one invalid row be rejected as a whole, or may valid rows be imported separately?
2. Who may approve an adjustment, and may a person approve their own request?
3. Does reconciliation require exact equality, or an explicitly authorized tolerance?
4. How long should audit history be retained? No retention period is approved here.
5. Which supplier identifiers and delivery-number rules are authoritative?
6. What low-stock thresholds and notification channels are needed?
7. Is the initial release limited to one warehouse? No warehouse-count commitment is approved here.

## Scope boundary

This document describes warehouse inventory and supplier delivery processing only. Language-learning lessons, pronunciation recordings, clinic transport booking, and vehicle accessibility are outside this project's scope. No new project is created by this file.

## Sample data boundary

The accompanying CSV contains invented deliveries, suppliers, and product identifiers. It illustrates a proposed format. It is not a real shipment, purchase order, stock ledger, or instruction to update quantities.

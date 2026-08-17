---
title: PAT-009 Idempotent Rollback
type: pattern
tags:
  - pattern
  - loyalty-points
  - backend
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/reviews/loyalty-points-review.md
  - docs/designs/loyalty-points-spec.md
  - docs/plans/loyalty-points-system.md
---

# PAT-009: Idempotent Rollback

## The pattern

Rollback functions must be idempotent. The review report records the rule
added to the Builder prompt: "Rollback functions must be idempotent -- a second
call with the same arguments must be a no-op, not a second rollback." The
design spec states the same requirement as an edge case: "rollback called
twice for same orderId -- Second call is a no-op. No second rollback row."

## The failure it prevents

The review report records a resolved Medium-1 finding: "rollback was not
idempotent in sling 1." The failure consequence: calling rollback twice on
the same order would insert a second compensating rollback row, doubling the
deduction and producing a negative balance that does not reflect the original
award. The design spec's edge-case table is explicit about the correct
behavior: "Idempotent: calling it twice inserts only one rollback row."

## How to comply

- Before inserting a rollback row, check whether an `award_rollback` row
  already exists for that `orderId`. If one exists, return early.
- The design spec's `rollback(phone, orderId)` signature: find the original
  `award` row for that `orderId` and insert a compensating `award_rollback`
  row with the negated points value. Guard the insert with an existence
  check.
- Throw if no original award is found -- the API layer catches the error
  for idempotency.

## Enforcement

The test plan requires a test: "rollback is idempotent for the same order"
(`docs/designs/loyalty-points-spec.md`). The Reviewer flagged it as
Medium severity in prior slings. Nothing automated.

## Sources

- `docs/reviews/loyalty-points-review.md` — Resolved Medium-1 finding
- `docs/designs/loyalty-points-spec.md` — Module 1 behavior, edge cases
- `docs/plans/loyalty-points-system.md` — Requirement 4 in Tests section
- Related: `../Concepts/CON-001-Fired-Up-Pizza-Product-Concept.md`
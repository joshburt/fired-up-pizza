---
title: CON-010 Loyalty Points System
type: concept
tags:
  - concept
  - loyalty-points
  - money
  - domain
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/plans/loyalty-points-system.md
  - docs/designs/loyalty-points-spec.md
  - docs/factory-wiring.md
---

# CON-010: Loyalty Points System

## What it is

The loyalty-points feature gives customers points for every order they place
and shows the running balance on the order confirmation page. It is defined in
three documents that flow through the factory: the work package
(`docs/plans/loyalty-points-system.md`), the design spec
(`docs/designs/loyalty-points-spec.md`), and the factory wiring
(`docs/factory-wiring.md`).

The point formula is in the work package's Story 1, Acceptance Criterion 2:
"The point formula is `floor(order.total_cents / 100)` — 1 point per whole
dollar of order total." The design spec repeats it in the data-layer module:
"`award(phone, orderId, totalCents)` computes points as
`Math.floor(totalCents / 100)`." `docs/factory-wiring.md` (Success Criteria)
states the same rate in words: "Points awarded on order placement with correct
rate (1 point per $1 of order total, rounded down)."

Points are keyed by phone number. The work package (Story 1, AC 3): "Points
are associated with the customer's phone number (the project's existing
identity key)." Cancellation triggers a rollback (Story 1, AC 4): "If the
order is later cancelled (status transitions to `cancelled`), the points are
rolled back." The wiring's Success Criteria makes the rollback a required
test: "No points awarded for cancelled orders (rollback path tested)."

Redemption is explicitly out of scope. The work package (Goal): "Redemption
(spending points) is explicitly out of scope for this work package — a future
work package will handle the redemption flow." The scope OUT section lists
redemption, historical backfill, admin UI, and anti-abuse as future work.

> [!attention] NOT IMPLEMENTED
> The loyalty feature is specified but not implemented. The source tree
> contains only `src/main.tsx` (25 lines, a static "coming soon" placeholder).
> The files named in the design spec (`src/db/pointsLedger.ts`,
> `src/components/LoyaltyBalance.tsx`, `src/api/loyalty.ts`) and in the
> factory wiring's Integration Points do not exist. See
> [DISC-002](../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md).

## Why it matters

Loyalty points are the reference project's worked example: the only feature
with a full artifact chain (plan → ADR → design → review → release gate) in
the `docs/` tree. The factory pipeline documented in CON-006 and CON-007 is
demonstrated end-to-end on this feature. The feature also exercises two
cross-cutting rules: money as integer cents (CON-005) and phone number as
identity (CON-004). `docs/feedback/2026-04-18.md` later surfaced an external
customer-reported points discrepancy, which became the seed of the External
feedback loop (CON-009).

## Rules that follow from it

- "The point formula is `floor(order.total_cents / 100)` — 1 point per whole
  dollar of order total." (docs/plans/loyalty-points-system.md, Story 1, AC 2)
- "Points are associated with the customer's phone number (the project's
  existing identity key)." (docs/plans/loyalty-points-system.md, Story 1, AC 3)
- "If the order is later cancelled (status transitions to `cancelled`), the
  points are rolled back." (docs/plans/loyalty-points-system.md, Story 1, AC 4)
- "The balance value shown equals the sum of all awards minus the sum of all
  redemptions for that phone number." (docs/plans/loyalty-points-system.md,
  Story 2, AC 4)
- "Points awarded on order placement with correct rate (1 point per $1 of order
  total, rounded down)" and "No points awarded for cancelled orders (rollback
  path tested)." (docs/factory-wiring.md, Success Criteria)

## Sources

- `docs/plans/loyalty-points-system.md`: defines the two stories, the point
  formula, the rollback rule, the balance semantics, and the out-of-scope
  items.
- `docs/designs/loyalty-points-spec.md`: defines the data-layer module and UI
  component the Builder must build, including the `Math.floor(totalCents / 100)`
  computation.
- `docs/factory-wiring.md`: Success Criteria and Integration Points name the
  wiring, the allowed files, and the required tests.

Related notes: [CON-011](CON-011-Append-Only-Points-Ledger.md),
[CON-005](CON-005-Money-As-Integer-Cents.md),
[CON-004](CON-004-Phone-Number-As-Customer-Identity.md).
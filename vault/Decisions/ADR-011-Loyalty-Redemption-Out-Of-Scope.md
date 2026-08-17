---
title: ADR-011 Loyalty Redemption Out of Scope
type: decision
tags:
  - decision
  - loyalty-points
  - domain
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/plans/loyalty-points-system.md
  - docs/architecture/loyalty-points-storage.md
---

> [!info] Backfilled record
> This ADR is a backfill written on 2026-08-17 documenting a scope decision
> made in the Planner stage and recorded in
> `docs/plans/loyalty-points-system.md` § Scope. The architectural
> accommodation for the deferred feature is recorded in
> `docs/architecture/loyalty-points-storage.md`.

# ADR-011: Loyalty Redemption Out of Scope

## Context

The loyalty points work package awarded points on order placement and
displayed a running balance. The question of spending those points
(redemption) was raised in Story 2's acceptance criteria and explicitly
deferred to a future work package.

## Decision

Redemption is out of scope for this work package. Quoted verbatim from
`docs/plans/loyalty-points-system.md` § Goal:

> Redemption (spending points) is explicitly out of scope for this work
> package — a future work package will handle the redemption flow.

The plan's Scope section confirms it under **OUT**:

> - Redemption flow (customer spending points) — future work package

The plan is explicit that the balance math must account for redemption even
though redemption is never exercised in this work package. Story 2, AC 4:

> The balance value shown equals the sum of all awards minus the sum of all
> redemptions for that phone number. Redemptions are always 0 in this work
> package but the query must account for them so later features don't
> require re-implementing the balance math.

## Consequences

- **Easier**: the work package stays focused on award + balance display. No
  redemption UI, no discount application, no points-spending transaction
  semantics to design.
- **Harder**: the deferred feature is a standing integration obligation. The
  balance query and storage model must accommodate redemption semantics
  from day one, even though no code exercises them in this work package.
- **Harder (honest)**: all four Scope-OUT items remain untracked — there is
  no ticket, bead, or backlog item capturing the redemption flow, the
  historical backfill script, the staff dashboard, or the anti-abuse
  concern. See
  `../Discoveries/DISC-019-Loyalty-Out-Of-Scope-Items-Untracked.md`
  (referenced discovery; file not yet present in this tree as of
  2026-08-17).

## Alternatives Considered

### Alternative 1: Include redemption in the MVP

Rejected. The plan records this as a deliberate scope split, but no source
records the reasoning behind it. The plan's phrase "a future work package
will handle the redemption flow" implies the decision was made to keep this
package bounded, but the rationale (e.g., UI complexity, discount
semantics, anti-abuse) is not documented.

## Revisit Trigger

Revisit when the future redemption work package is planned. The
architectural work has already been done to make this a storage-model
non-event: the append-only ledger's `type` CHECK constraint includes
`'redeem'`, so redemption requires only a new `type = 'redeem'` row, no
schema change. The source ADR documents this explicitly:

> Future redemption features require no schema changes — only a new
> `type = 'redeem'` row.

## Sources

- `docs/plans/loyalty-points-system.md` § Goal and § Scope — the OUT
  statement and Story 2 AC 4
- `docs/architecture/loyalty-points-storage.md` § Decision and §
  Consequences — the `'redeem'` type in the CHECK constraint and the
  "no schema changes" statement
- `../Discoveries/DISC-019-Loyalty-Out-Of-Scope-Items-Untracked.md`
  (referenced discovery)
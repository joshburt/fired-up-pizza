---
title: ADR-014 An Unfiltered SUM Is the Loyalty Balance Formula; Correct the Plan
type: decision
tags:
  - decision
  - loyalty-points
  - domain
  - money
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/plans/loyalty-points-system.md
  - docs/designs/loyalty-points-spec.md
  - docs/architecture/loyalty-points-storage.md
  - .specify/memory/constitution.md
  - vault/Discoveries/DISC-007-Balance-Formula-Conflict-Plan-Vs-Design.md
  - vault/Concepts/CON-011-Append-Only-Points-Ledger.md
---

# ADR-014: An Unfiltered SUM Is the Loyalty Balance Formula; Correct the Plan

## Context

[DISC-007](../Discoveries/DISC-007-Balance-Formula-Conflict-Plan-Vs-Design.md)
found that two artifacts in the same feature chain defined the loyalty balance
incompatibly.

The plan (`docs/plans/loyalty-points-system.md`, Story 2 AC 4 and Test 3) said
the balance is the sum of awards minus the sum of redemptions:

> `balance(phone)` returns `SUM(points) WHERE phone = ? AND type = 'award'`
> minus `SUM(points) WHERE phone = ? AND type = 'redeem'`, handling the
> empty-ledger case as 0.

The design spec (`docs/designs/loyalty-points-spec.md`) said it is an
unfiltered sum:

> `balance(phone)` returns `SUM(points)` where `phone = ?`, summed across all
> `type` values. Rollbacks are negative, so the sum naturally produces the
> correct balance.

The ledger's `type` column has three legal values, fixed by
`docs/architecture/loyalty-points-storage.md`: `award`, `redeem`, and
`award_rollback`. The plan's formula names two of them and silently drops the
third. Because `rollback` inserts a compensating `award_rollback` row carrying
the negated points, the plan's formula cannot see the row that cancels an
award.

Worked from the plan's own numbers: a 950-cent order awards
`Math.floor(950 / 100)` = 9 points. Cancelling it writes an `award_rollback`
row of `-9`. The plan's formula returns `9 - 0 = 9`. The design's returns
`9 + (-9) = 0`.

The plan also contradicts itself. Its Test 4 requires that "Cancelling an order
writes a compensating row (`type = 'award_rollback'`) and the balance reflects
the rollback" — a requirement its own Test 3 formula cannot satisfy.

## Decision

The **unfiltered `SUM(points)`** is the balance formula. The design spec was
right and the plan was wrong, so the plan is corrected rather than the design.

Story 2 AC 4 and Test 3 in `docs/plans/loyalty-points-system.md` were rewritten
to specify a sum across all `type` values, with the rollback case called out
explicitly so the next reader cannot re-introduce the filter. A dated
correction notice was added to the plan's header pointing at this ADR.

Rationale for correcting the upstream artifact rather than the downstream one:

1. **The design agrees with the schema.** The ledger is append-only with three
   `type` values by ADR-005. Any formula that enumerates a subset of them
   breaks the moment a new type is added, which is precisely what the
   append-only design was chosen to allow.
2. **The plan's own Test 4 demands it.** Correcting Test 3 makes the plan
   self-consistent; correcting the design would have required also deleting the
   plan's Test 4.
3. **Filtering buys nothing.** An unfiltered sum is simpler, faster against the
   `phone` index, and needs no revision when redemption ships. That last point
   is what the plan's AC 4 said it wanted.
4. **The failure mode is a money bug.** Constitution Article III names silent
   price corruption a category of failure "this project cannot tolerate."
   Overstating a loyalty balance is customer-visible and, once points are
   redeemable, financially material.

## Consequences

- **Easier**: one balance definition across the chain. A Builder implementing
  `balance()` from either the plan or the design now writes the same query, and
  the query survives the arrival of `redeem` rows unchanged.
- **Easier**: the plan is now internally consistent, so its Test 3 and Test 4
  can both pass.
- **Harder**: this edits a committed Planner artifact after the fact, which
  Article I's file-based handoff model does not really contemplate. The
  correction notice in the plan header and this ADR are the audit trail that
  keeps the edit from looking like undisclosed drift.
- **Harder**: it sets a precedent that a downstream artifact can win a conflict
  against its upstream input. That is correct here only because the design
  agreed with the schema the Architect had already fixed. It is not a general
  license for a Designer to overrule a Planner.
- No code changed, because none exists. `src/` still contains only
  `main.tsx` (see
  [DISC-002](../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)).
  The fix is to the specification before any implementation reads it.

## Alternatives Considered

### Alternative 1: Change the design spec to match the plan

Rejected. It would require `balance()` to enumerate `award` and `redeem` and
then also subtract `award_rollback`, or to filter on two of three types and
special-case the third. Both are more complex than an unfiltered sum, both
break when a fourth `type` is added, and both leave the plan's Test 4
unsatisfiable without further edits.

### Alternative 2: Store rollbacks as positive points with a sign convention in code

Rejected. It moves the sign out of the data and into every reader of the
ledger, so any query that forgets the convention silently returns a wrong
balance. Negated points in the row keep the invariant in one place, which is
what `docs/architecture/loyalty-points-storage.md` already specified.

### Alternative 3: Record the conflict and leave both documents alone

This was the prior state, deliberately chosen for the vault-subsumption round
so that DISC-007 documented reality. Rejected now on the owner's instruction to
fix it. Leaving a known money bug in a specification that a Builder stage is
expected to implement verbatim is a worse outcome than editing a historical
artifact.

## Revisit Trigger

Revisit if a `type` value is added to `points_ledger` whose points should *not*
count toward the balance. That would break the unfiltered sum and require an
explicit inclusion list, at which point the reasoning above no longer holds.

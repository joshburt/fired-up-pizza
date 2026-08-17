---
title: DISC-007 Balance-Formula Conflict — Plan vs. Design
type: discovery
tags:
  - discovery
  - conflict
  - loyalty-points
  - domain
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/plans/loyalty-points-system.md
  - docs/designs/loyalty-points-spec.md
  - docs/architecture/loyalty-points-storage.md
  - vault/Decisions/ADR-014-Unfiltered-Sum-Is-The-Loyalty-Balance-Formula.md
---

# DISC-007: Balance-Formula Conflict — Plan vs. Design

> [!success] RESOLVED 2026-08-17
> The conflict below was fixed, not merely recorded.
> `docs/plans/loyalty-points-system.md` Story 2 AC 4 and Test 3 now specify an
> unfiltered `SUM(points)`, matching the design spec. The reasoning and the
> alternatives weighed are in
> [ADR-014](../Decisions/ADR-014-Unfiltered-Sum-Is-The-Loyalty-Balance-Formula.md).
> The record below describes the pre-fix state and is retained as the account
> of what was wrong and why it mattered.

> [!attention] CONFLICT (historical — resolved, see above)
> The plan's balance formula and the design spec's balance formula produce
> different results for customers with cancelled orders. This is a genuine
> logic bug, not just a wording difference.

## What was found

The plan defines the balance as `SUM(points) WHERE type = 'award'` minus
`SUM(points) WHERE type = 'redeem'`. The design spec defines the balance as
`SUM(points)` across ALL `type` values, relying on `award_rollback` rows
carrying negative points. Because `award_rollback` is neither `award` nor
`redeem`, the plan's formula would ignore rollback rows and overstate the
balance of any customer whose order was cancelled.

## Evidence

### Plan definition

`docs/plans/loyalty-points-system.md` Test 3 (lines 49-50):

> `balance(phone)` returns `SUM(points) WHERE phone = ? AND type = 'award'`
> minus `SUM(points) WHERE phone = ? AND type = 'redeem'`, handling the
> empty-ledger case as 0.

Story 2 AC 4 (line 42):

> The balance value shown equals the sum of all awards minus the sum of all
> redemptions for that phone number.

### Design spec definition

`docs/designs/loyalty-points-spec.md` (line 46):

> `balance(phone)` returns `SUM(points)` where `phone = ?`, summed across
> all `type` values. Rollbacks are negative, so the sum naturally produces
> the correct balance. Returns 0 for phones with no ledger entries.

### ADR definition

`docs/architecture/loyalty-points-storage.md` schema (line 38):

```sql
type TEXT NOT NULL CHECK (type IN ('award', 'redeem', 'award_rollback')),
```

Type values are `award`, `redeem`, and `award_rollback`. The `award_rollback`
type is neither `award` nor `redeem`.

### Worked example

A customer places a 950-cent order. Using the plan's formula (Test 2, line 49):
`Math.floor(950 / 100)` = 9 points. An `award` row with `points = 9` is
inserted. The order is later cancelled; a compensating `award_rollback` row
with `points = -9` is inserted (per the design spec rollback behavior, line 45).

- **Plan formula**: `SUM(points) WHERE type = 'award'` minus
  `SUM(points) WHERE type = 'redeem'` = `9` minus `0` = **9 points**.
  The `award_rollback` row is invisible to this formula.

- **Design formula**: `SUM(points)` across all types = `9 + (-9)` = **0 points**.

The plan's own Test 4 (line 51) requires that "Cancelling an order writes a
compensating row (`type = 'award_rollback'`) and the balance reflects the
rollback." The plan's formula in Test 3 contradicts this requirement.

## Why it matters

If a coder implements the plan's formula literally, any customer with a
cancelled order will see an inflated balance. The design spec's formula is
correct given the `award_rollback` convention. This is a bug in the plan
that would lead to incorrect balance display and potentially enable a
cancel-and-reorder points-farming exploit (since the plan's formula never
subtracts rollback points).

## Resolution — APPLIED 2026-08-17

The recommendation below was carried out on the project owner's instruction.

`docs/plans/loyalty-points-system.md` Story 2 AC 4 and Test 3 were rewritten to
specify `SUM(points)` across all `type` values, with the rollback case stated
explicitly ("a ledger holding a `+9` award and its `-9` `award_rollback` must
return 0, not 9") so the filter cannot be reintroduced by a later reader. A
dated correction notice was added to the plan's header pointing at ADR-014.

The design spec and the architecture note were **not** changed; they were
already correct. No code changed, because none exists.

Original recommendation, for the record:

> Update `docs/plans/loyalty-points-system.md` Test 3 and Story 2 AC 4 to
> match the design spec's formula: `SUM(points)` across all `type` values,
> with `award_rollback` rows carrying negative points. The ADR's schema is
> correct; only the plan's balance formula needs fixing.

## Sources

- `docs/plans/loyalty-points-system.md` lines 49-50 — Test 3 formula
- `docs/plans/loyalty-points-system.md` line 42 — Story 2 AC 4 formula
- `docs/designs/loyalty-points-spec.md` line 46 — design spec formula
- `docs/architecture/loyalty-points-storage.md` line 38 — valid type values
  include `award_rollback`, which is neither `award` nor `redeem`
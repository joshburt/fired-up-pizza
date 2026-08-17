---
title: CON-011 Append-Only Points Ledger
type: concept
tags:
  - concept
  - loyalty-points
  - architecture
  - backend
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/architecture/loyalty-points-storage.md
  - docs/designs/loyalty-points-spec.md
  - docs/plans/loyalty-points-system.md
---

# CON-011: Append-Only Points Ledger

## What it is

The loyalty points system stores every award, redemption, and rollback event as
a row in an append-only `points_ledger` table. The table is defined in
`docs/architecture/loyalty-points-storage.md` (Option A, the chosen decision):

```sql
CREATE TABLE points_ledger (
  id         INTEGER PRIMARY KEY AUTOINCREMENT,
  phone      TEXT NOT NULL,
  type       TEXT NOT NULL CHECK (type IN ('award', 'redeem', 'award_rollback')),
  points     INTEGER NOT NULL,
  order_id   INTEGER REFERENCES orders(id),
  created_at INTEGER NOT NULL,
  note       TEXT
);
CREATE INDEX idx_points_ledger_phone ON points_ledger(phone);
```

The `type` column has a CHECK constraint allowing exactly three values:
`'award'`, `'redeem'`, and `'award_rollback'`. The index on `phone` supports
balance lookups without a table scan. The ADR's decision rationale: "The audit
trail and the natural handling of rollbacks and future redemptions outweigh the
one-time cost of adding a table."

The design spec (`docs/designs/loyalty-points-spec.md`) defines the three
functions that operate on the ledger:

- `award(phone, orderId, totalCents)`: inserts a row with `type = 'award'`,
  returns the points awarded.
- `rollback(phone, orderId)`: finds the original award row and inserts a
  compensating `award_rollback` row with the negated points value. Idempotent.
- `balance(phone)`: returns `SUM(points)` where `phone = ?`, summed across
  all `type` values. Returns 0 for phones with no ledger entries.

The ledger is append-only. The ADR (Consequences, Positive): "Cancelled-order
rollback produces a compensating `award_rollback` row; the original award
remains in history." No row is ever updated or deleted.

## Why it matters

The ledger is the architectural answer to the question the work package posed
as an open question: "Where does the ledger live?" The ADR considered three
options (new table, denormalized column, materialized view) and chose the
append-only table. The decision is the reference project's example of how the
Architect stage resolves an open question before the Designer and Builder commit
to a storage shape. The ledger also exercises the phone-number-as-identity
concept (CON-004) and the cents convention (CON-005). `points` is an integer,
and the award computation is `Math.floor(totalCents / 100)`.

## Rules that follow from it

- "CREATE TABLE points_ledger (id INTEGER PRIMARY KEY AUTOINCREMENT, phone TEXT
  NOT NULL, type TEXT NOT NULL CHECK (type IN ('award', 'redeem',
  'award_rollback')), points INTEGER NOT NULL, order_id INTEGER REFERENCES
  orders(id), created_at INTEGER NOT NULL, note TEXT);"
  (docs/architecture/loyalty-points-storage.md, Option A schema)
- "CREATE INDEX idx_points_ledger_phone ON points_ledger(phone);"
  (docs/architecture/loyalty-points-storage.md, Option A schema)
- "`balance(phone)` returns `SUM(points)` where `phone = ?`, summed across all
  `type` values. Rollbacks are negative, so the sum naturally produces the
  correct balance. Returns 0 for phones with no ledger entries."
  (docs/designs/loyalty-points-spec.md, Behavior)
- "`rollback(phone, orderId)` finds the original `award` row for that `orderId`
  and inserts a compensating `award_rollback` row with the negated points
  value. Idempotent: calling it twice inserts only one rollback row."
  (docs/designs/loyalty-points-spec.md, Behavior)

> [!attention] CONFLICT
> The balance formula differs between the plan and the design. The work package
> (Story 2, AC 4) says: "The balance value shown equals the sum of all awards
> minus the sum of all redemptions for that phone number." The design spec
> (Behavior) says: "`balance(phone)` returns `SUM(points)` where `phone = ?`,
> summed across all `type` values. Rollbacks are negative, so the sum naturally
> produces the correct balance." The plan describes a two-step subtraction
> (awards minus redemptions); the design describes a single SUM over all types
> where rollbacks are negative. Both produce the same result for the MVP (no
> redemptions exist), but the formulas are structurally different. See
> [DISC-007](../Discoveries/DISC-007-Balance-Formula-Conflict-Plan-Vs-Design.md).

## Sources

- `docs/architecture/loyalty-points-storage.md`: defines the table schema,
  the CHECK constraint, the index, and the decision rationale for Option A.
- `docs/designs/loyalty-points-spec.md`: defines the three exported functions
  and their behavior on the ledger.
- `docs/plans/loyalty-points-system.md`: Story 2, AC 4 defines the balance
  semantics (awards minus redemptions).

Related notes: [CON-010](CON-010-Loyalty-Points-System.md),
[CON-004](CON-004-Phone-Number-As-Customer-Identity.md),
[CON-005](CON-005-Money-As-Integer-Cents.md).
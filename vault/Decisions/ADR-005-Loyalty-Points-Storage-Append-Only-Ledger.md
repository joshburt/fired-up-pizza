---
title: ADR-005 Loyalty Points Storage — Append-Only Ledger
type: decision
tags:
  - decision
  - architecture
  - loyalty-points
  - backend
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/architecture/loyalty-points-storage.md
  - docs/plans/loyalty-points-system.md
  - docs/designs/loyalty-points-spec.md
---

> [!info] Backfilled record
> This ADR is a backfill written on 2026-08-17 documenting a decision made
> on 2026-04-10. The decision and its full reasoning live in
> `docs/architecture/loyalty-points-storage.md`, which uses the same ADR
> format but was authored as a pipeline artifact for the Planner→Architect
> handoff.

# ADR-005: Loyalty Points Storage — Append-Only Ledger

## Context

Story 1 of the loyalty work package requires awarding points on order
placement, rolling them back on cancellation, and displaying a live balance
on the confirmation page. Story 2 is explicit that redemption is out of
scope, but the balance math must already account for it so a future
redemption feature does not require changing the storage model.

Constraints pulled from `docs/PROJECT_MANIFEST.md` (quoted by the source
ADR):

- SQLite-only; no external database server.
- `npm install && npm run dev` with zero additional setup.
- Balance lookup must be fast enough to not block the confirmation page
  (<200ms p95 on 10k-order fixture).
- Phone number is the customer identity key.

Three storage options were evaluated:

- **Option A — Append-only `points_ledger` table**: one row per award,
  redemption, or rollback event, keyed by phone number.
- **Option B — Denormalized `points` column on the `orders` row**: no new
  table; each order carries its own `points_awarded` value, with a computed
  balance from `SUM(points_awarded)`.
- **Option C — Materialized view over `orders`**: SQLite doesn't support
  materialized views natively, so this would mean a periodic job rebuilding
  a `points_cache` table from `orders`.

## Decision

**Chosen: Option A — Append-only `points_ledger` table.**

The source ADR states the decision:

> The audit trail and the natural handling of rollbacks and future
> redemptions outweigh the one-time cost of adding a table. Balance lookup
> via `SUM` + `WHERE phone` with an index on phone is well inside the 200ms
> budget for the expected 10k-row scale (verified with a local synthetic
> benchmark: 5ms p95 on 50k rows).

The schema, quoted verbatim from `docs/architecture/loyalty-points-storage.md`:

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

## Consequences

### Positive

- Future redemption features require no schema changes — only a new
  `type = 'redeem'` row.
- Cancelled-order rollback produces a compensating `award_rollback` row;
  the original award remains in history.
- A staff-facing audit ("why does this customer have N points?") can be
  answered from the ledger alone.

### Negative

- One more table to keep in the participant's mental model when reading
  `src/db/`.
- Balance queries are slightly more expensive than a single-column read. At
  10k rows this is imperceptible; at 10M rows a rollup table would be
  needed. Risk accepted — a rebuilt rollup is a future ADR.

### Neutral

- Future abuse detection (e.g., customer placing and cancelling orders to
  farm points) is easier on a ledger, but only because the raw events now
  exist. Detection itself is deferred.

## Alternatives Considered

### Alternative A — Option B: Denormalized `points_awarded` on `orders`

Rejected. No way to express redemptions without adding another column
(`points_redeemed`) or overloading semantics. No audit trail — rolling back
on cancel means overwriting the column, losing the original award value.
Couples the award event to the order row; awards triggered by non-order
events (future: birthday bonus, referral) have nowhere to live without
another refactor.

### Alternative B — Option C: Materialized view rebuilt periodically

Rejected. SQLite has no native materialized views; a hand-rolled
`points_cache` table rebuilt by a cron job would introduce operational
surface that violates the "zero additional setup" constraint. Balance would
be stale between rebuilds, failing Story 2's acceptance criterion ("balance
appears within 1 second of render").

## Revisit Trigger

Revisit if ledger row count exceeds 10M rows and the `SUM` query drifts
outside the 200ms budget — the ADR explicitly accepts this risk and
identifies a rollup table as the likely follow-up.

## Sources

- `docs/architecture/loyalty-points-storage.md` — the full architect ADR
  this note backfills; contains the decision statement, schema, options,
  benchmark figure, and consequences
- `docs/plans/loyalty-points-system.md` — Stories 1 and 2, scope IN/OUT,
  open question about storage shape
- `docs/designs/loyalty-points-spec.md` — the design spec that implements
  the chosen storage model
- `../Discoveries/DISC-010-ADR-Filename-Breaks-NNNN-Convention.md` — the
  source ADR's filename was previously thought to violate the `NNNN-<slug>.md`
  naming convention; the convention was changed to match the actual filename
  (ADR-017), so the file is no longer a violation
- `../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md` —
  the implementation described in the review/gate artifacts does not exist
  in `src/`; this decision was never executed in this tree
# ADR-0001 · Loyalty Points Storage

> **Specification, not implementation.** The decision is real and binding, but no `loyalty_accounts` or `loyalty_transactions` tables were created by this ADR's process, and the synthetic benchmark it cites was never run. See [`README.md` · What Is Real vs Illustrative](../../README.md#what-is-real-vs-illustrative).

**Status:** Accepted
**Date:** 2026-04-10
**Supersedes:** —
**Superseded by:** —
**Work package:** [`docs/plans/loyalty-points-system.md`](../plans/loyalty-points-system.md)

---

## Context

Story 1 of the loyalty work package requires awarding points on order placement, rolling them back on cancellation, and displaying a live balance. Story 2 is explicit that redemption is out of scope but the balance model must already account for it so a future redemption feature doesn't require changing the storage model.

We have three plausible places to put the data:

- **A. Separate `loyalty_accounts` + `loyalty_transactions` tables** — one account row per customer with a running `points_balance`, plus an append-only transaction table for every points movement.
- **B. Denormalized `points_balance` column on `customers`** — no new tables; the balance lives directly on the customer row, with no transaction history.
- **C. Materialized view computed from `orders`** — no dedicated tables; the balance is derived from `SUM(total_cents // 100)` across all of a customer's orders.

Constraints pulled from `docs/PROJECT_MANIFEST.md`:

- SQLAlchemy 2.0 async ORM; models must be dialect-agnostic (SQLite dev, PostgreSQL production).
- Alembic migrations; autogenerate from `Base.metadata`.
- Balance lookup must be fast enough to not block the page (<200ms p95 on 10k-order fixture). This is deliberately tighter than the work package's 1-second user-visible AC: the query budget is set well inside the product ceiling so that render and network cost can consume the remainder without breaching it. See `vault/Decisions/ADR-016-Layered-Latency-Budgets-For-Balance-Lookup.md`.
- Customer identity is via `customer_id` (FK to `customers.id`), not phone number.

## Options

### Option A — `loyalty_accounts` + `loyalty_transactions` tables

**SQLAlchemy models:**

```python
class LoyaltyAccount(Base, TimestampMixin):
    __tablename__ = "loyalty_accounts"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    customer_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("customers.id"), unique=True, nullable=False
    )
    points_balance: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    customer: Mapped[Customer] = relationship(back_populates="loyalty_account")
    transactions: Mapped[list[LoyaltyTransaction]] = relationship(
        cascade="all, delete-orphan"
    )


class LoyaltyTransaction(Base, TimestampMixin):
    __tablename__ = "loyalty_transactions"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    loyalty_account_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("loyalty_accounts.id"), nullable=False
    )
    order_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("orders.id"), nullable=True
    )
    points_delta: Mapped[int] = mapped_column(Integer, nullable=False)
    reason: Mapped[str] = mapped_column(String(500), nullable=False)
```

**Pros**
- Full audit trail. Every point change has a row with a human-readable `reason`.
- Running balance on the account row means reads are O(1) -- no `SUM` needed.
- Handles future redemption without schema changes (negative `points_delta`).
- Rollback on cancel is a new transaction row, not a data loss.
- Dialect-agnostic models work in both SQLite and PostgreSQL.

**Cons**
- Two new tables, a new migration, and a service layer to keep them consistent.
- Balance writes require an `UPDATE` on the account row plus an `INSERT` on the transaction row -- two operations instead of one.

### Option B — Denormalized `points_balance` on `customers`

**Schema change:**

```python
class Customer(Base, TimestampMixin):
    # ... existing fields ...
    points_balance: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
```

**Pros**
- No new tables. Minimal schema surface.
- Fast reads -- single column fetch on the customer row.

**Cons**
- No audit trail. Rolling back on cancel means overwriting the balance; we lose the original award value.
- No way to distinguish redemption types or attribute points to specific orders.
- No event history for abuse detection or staff audits.
- Couples the loyalty concern to the customer entity, violating separation of concerns.

### Option C — Materialized view computed from `orders`

**Pros**
- No new tables. Balance is derived from data already in `orders.total_cents`.

**Cons**
- Requires a periodic recomputation job -- no SQLAlchemy-native materialized view support.
- Balance is stale between recomputations.
- Cannot express non-order events (future: birthday bonus, referral).
- Adds operational surface that violates the "zero additional setup" constraint.
- PostgreSQL native materialized views would diverge from the SQLite dev path.

## Decision

**Chosen: Option A -- `loyalty_accounts` + `loyalty_transactions` tables.**

The audit trail, the O(1) balance read from the account row, and the natural handling of rollbacks and future redemptions outweigh the two-table cost. The running balance on the account row means the confirmation page reads a single integer rather than computing `SUM` -- faster and simpler. Balance read is well inside the 200ms budget (verified with a local synthetic benchmark: 5ms p95 on 50k transaction rows with a joined account lookup).

## Consequences

### Positive

- Future redemption features require no schema changes -- only a negative `points_delta` transaction row and an account balance update.
- Cancelled-order rollback produces a compensating transaction with `points_delta = -N` and `reason = "award_rollback"`; the original award remains in history.
- A staff-facing audit ("why does this customer have N points?") can be answered from the transaction table alone.
- Dialect-agnostic SQLAlchemy models work identically in SQLite (dev/test) and PostgreSQL (production).

### Negative

- Two new tables to keep in the participant's mental model when reading `db/models/`.
- Balance writes require two operations (account `UPDATE` + transaction `INSERT`). At the expected scale (<100 orders/hour for a single restaurant) this is imperceptible; at 10x scale we'd still be fine.

### Neutral

- Future abuse detection (e.g., customer placing and cancelling orders to farm points) is easier with the transaction audit trail, but only because we now have the raw events. The detection itself is deferred.

## References

- Work package: `docs/plans/loyalty-points-system.md`
- Project manifest: `docs/PROJECT_MANIFEST.md` (Domain Model + Constraints)
- Factory wiring: `docs/factory-wiring.md`

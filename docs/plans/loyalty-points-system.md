# Work Package · Loyalty Points System

> **Specification, not implementation.** Nothing implements this work package as described. The actual codebase has `LoyaltyService`, `LoyaltyAccount`, and `LoyaltyTransaction` implementations, but the specific feature workflow described here (award-on-placement, rollback-on-cancel, balance display) was implemented differently. See [`README.md` · What Is Real vs Illustrative](../../README.md#what-is-real-vs-illustrative).

**Bead:** `fup-loyalty-2026-04-10`
**Planner run:** sling 2 (first run rejected for vague ACs -- see `feedback-loops/aggregate-vague-acceptance-criteria.md`)
**Author agent:** planner
**Generated:** 2026-04-10
**Re-grounded:** 2026-08-17 -- updated file paths, API routes, and identity key from
phone number to email to match the actual Python/FastAPI implementation. The
balance computation rule was already corrected in the prior edit (see ADR-014).

---

## Goal

Customers earn points for every order they place and can see their running balance. Redemption (spending points) is explicitly out of scope for this work package -- a future work package will handle the redemption flow.

## User Stories

### Story 1 -- Award points on order placement

**As a** customer who has just placed an order
**I want** my order to earn loyalty points proportional to the amount I spent
**So that** I'm rewarded for continuing to order from Fired Up Pizza

**Acceptance Criteria**

1. Points are awarded immediately after the `orders` row is inserted with status `placed`.
2. The point formula is `total_cents // 100` -- 1 point per whole dollar of order total (integer division).
3. Points are credited to the customer's `LoyaltyAccount` via their `customer_id` (the project's identity key).
4. If the order is later cancelled (status transitions to `cancelled`), the points are rolled back via a compensating `LoyaltyTransaction` with a negative `points_delta`.
5. Awarded points persist across app restarts.
6. The API response for `POST /v1/orders` includes a `points_earned` field whose value is the award for this order.

### Story 2 -- Display running balance

**As a** customer on the order confirmation page
**I want** to see my running loyalty points balance
**So that** I know how close I am to future rewards

**Acceptance Criteria**

1. The confirmation page fetches the customer's balance using their `customer_id` from the order just placed.
2. The balance appears within 1 second of the confirmation page render (p95 on an SQLite store with 10k ledger rows). This is the product-facing ceiling. The Architect set a tighter internal budget of `<200ms` p95 for the ledger query itself (`docs/architecture/loyalty-points-storage.md`), and the Designer set `>3s` as the point at which the component gives up rather than showing a skeleton (`docs/designs/loyalty-points-spec.md`). The three are layered, not competing: 200ms is the query budget, 1s is the user-visible requirement, 3s is the abandon threshold. See `vault/Decisions/ADR-016-Layered-Latency-Budgets-For-Balance-Lookup.md`.
3. If the balance lookup fails, the page renders without the balance and logs the error -- it does not block the confirmation.
4. The balance value shown equals the `points_balance` field on the customer's `LoyaltyAccount`, which is updated atomically on each transaction. The `LoyaltyTransaction` table records every points movement (awards, rollbacks, and future redemptions) as an append-only audit trail.

## Tests

Required tests the Coder must write (enforced by the Reviewer):

1. `LoyaltyService.record_transaction()` creates a `LoyaltyTransaction` row with the correct `points_delta`, `reason`, and `loyalty_account_id`.
2. Points are computed correctly from `total_cents`: 950 cents -> 9 points, 1234 cents -> 12 points, 100 cents -> 1 point, 99 cents -> 0 points.
3. `LoyaltyService.get_account()` returns the current `points_balance` reflecting all transactions. An account with a `+9` award and a `-9` rollback must have balance 0.
4. Cancelling an order writes a compensating transaction with negative `points_delta` and `reason = "award_rollback"`, and the balance reflects the rollback.
5. `LoyaltyService.create_account()` raises `ConflictError` if the customer already has an account.

## Scope

**IN**

- New `loyalty_accounts` and `loyalty_transactions` tables and Alembic migration
- New `src/fired_up_pizza/services/loyalty_service.py` with `LoyaltyService` class
- New `src/fired_up_pizza/db/repositories/loyalty.py` with `LoyaltyAccountRepository` and `LoyaltyTransactionRepository`
- New `src/fired_up_pizza/api/routers/loyalty.py` with `POST /v1/loyalty/accounts`, `GET /v1/loyalty/accounts/{account_id}`, `GET /v1/loyalty/by-customer/{customer_id}`
- Modification of `src/fired_up_pizza/services/order_service.py` to award points on order placement
- Update to `docs/PROJECT_MANIFEST.md` to add `LoyaltyAccount` and `LoyaltyTransaction` to the Domain Model section

**OUT**

- Redemption flow (customer spending points) -- future work package
- Historical backfill for orders placed before this feature ships -- separate one-off script, not a feature
- Admin UI for viewing all customers' balances -- a staff-facing dashboard story, out of scope
- Anti-abuse (points awarded for a cancelled-and-reordered flow) -- acknowledged as a future concern in the ADR

## Dependencies

- None from prior work packages. This is an independent feature.
- Blocked on the Architect ADR (the `loyalty_accounts` / `loyalty_transactions` storage shape is an open question).

## Open Questions

1. **Where does the ledger live?** Options: separate `loyalty_accounts` + `loyalty_transactions` tables, denormalized balance column on `customers`, materialized view. This is the architectural decision the Architect will resolve in `docs/architecture/loyalty-points-storage.md`.
2. **Retention policy?** Not addressed here; the transaction table is append-only for the foreseeable future.

## References

- Manifest: `docs/PROJECT_MANIFEST.md`
- Tickets: `tickets.md` (there is no existing loyalty ticket; this work package was created from a bead initiated by the founder)
- Factory wiring: `docs/factory-wiring.md`

# Work Package · Loyalty Points System

> **Specification, not implementation.** Nothing implements this work package; `src/` contains only `main.tsx`. See [`README.md` · What Is Real vs Illustrative](../../README.md#what-is-real-vs-illustrative).

**Bead:** `fup-loyalty-2026-04-10`
**Planner run:** sling 2 (first run rejected for vague ACs — see `feedback-loops/aggregate-vague-acceptance-criteria.md`)
**Author agent:** planner
**Generated:** 2026-04-10
**Corrected:** 2026-08-17 — Story 2 AC 4 and Test 3 previously defined the
balance as awards minus redemptions, which silently ignored `award_rollback`
rows and overstated the balance of any cancelled order. Both now specify an
unfiltered `SUM(points)`, matching `docs/designs/loyalty-points-spec.md`. See
`vault/Decisions/ADR-014-Unfiltered-Sum-Is-The-Loyalty-Balance-Formula.md`.

---

## Goal

Customers earn points for every order they place and can see their running balance on the order confirmation page. Redemption (spending points) is explicitly out of scope for this work package — a future work package will handle the redemption flow.

## User Stories

### Story 1 — Award points on order placement

**As a** customer who has just placed an order
**I want** my order to earn loyalty points proportional to the amount I spent
**So that** I'm rewarded for continuing to order from Fired Up Pizza

**Acceptance Criteria**

1. Points are awarded immediately after the `orders` row is inserted with status `placed`.
2. The point formula is `floor(order.total_cents / 100)` — 1 point per whole dollar of order total.
3. Points are associated with the customer's phone number (the project's existing identity key).
4. If the order is later cancelled (status transitions to `cancelled`), the points are rolled back.
5. Awarded points persist across app restarts.
6. The API response for `POST /api/v1/orders` includes a `points_earned` field whose value is the award for this order.

### Story 2 — Display running balance on confirmation page

**As a** customer on the order confirmation page
**I want** to see my running loyalty points balance
**So that** I know how close I am to future rewards

**Acceptance Criteria**

1. The confirmation page fetches the customer's balance using their phone number from the order just placed.
2. The balance appears within 1 second of the confirmation page render (p95 on an SQLite store with 10k ledger rows). This is the product-facing ceiling. The Architect set a tighter internal budget of `<200ms` p95 for the ledger query itself (`docs/architecture/loyalty-points-storage.md`), and the Designer set `>3s` as the point at which the component gives up rather than showing a skeleton (`docs/designs/loyalty-points-spec.md`). The three are layered, not competing: 200ms is the query budget, 1s is the user-visible requirement, 3s is the abandon threshold. See `vault/Decisions/ADR-016-Layered-Latency-Budgets-For-Balance-Lookup.md`.
3. If the balance lookup fails, the page renders without the balance and logs the error — it does not block the confirmation.
4. The balance value shown equals `SUM(points)` over every ledger row for that phone number, summed across all `type` values without filtering. `award_rollback` rows carry negated points and future `redeem` rows will carry negative points, so one unfiltered sum yields the correct balance and will not need re-implementing when redemption ships. Redemptions are always 0 in this work package.

## Tests

Required tests the Coder must write (enforced by the Reviewer):

1. `award(phone, points)` writes a row to `points_ledger` with the correct `type = 'award'`, `points`, and timestamp.
2. `award` computes points correctly from a given `order.total_cents`: 950¢ → 9 points, 1234¢ → 12 points, 100¢ → 1 point, 99¢ → 0 points.
3. `balance(phone)` returns `SUM(points) WHERE phone = ?` summed across all `type` values, handling the empty-ledger case as 0. A ledger holding a `+9` award and its `-9` `award_rollback` must return 0, not 9 — the sum must not filter by `type`.
4. Cancelling an order writes a compensating row (`type = 'award_rollback'`) and the balance reflects the rollback.
5. The confirmation page component renders `LoyaltyBalance` and `LoyaltyBalance` calls `balance(phone)` with the order's phone number.

## Scope

**IN**

- New `points_ledger` table and migration
- New `src/db/pointsLedger.ts` with `award`, `balance`, and `rollback` functions
- New `src/components/LoyaltyBalance.tsx` component
- Modification of `src/api/orders.ts` to call `award` on placement and `rollback` on cancel
- Modification of `src/pages/OrderConfirmation.tsx` to mount `LoyaltyBalance`
- Update to `docs/PROJECT_MANIFEST.md` to add `points_ledger` to the Domain Model section

**OUT**

- Redemption flow (customer spending points) — future work package
- Historical backfill for orders placed before this feature ships — separate one-off script, not a feature
- Admin UI for viewing all customers' balances — a staff-facing dashboard story, out of scope
- Anti-abuse (points awarded for a cancelled-and-reordered flow) — acknowledged as a future concern in the ADR

## Dependencies

- None from prior work packages. This is an independent feature.
- Blocked on the Architect ADR (the `points_ledger` storage shape is an open question).

## Open Questions

1. **Where does the ledger live?** Options: new table, denormalized column, materialized view. This is the architectural decision the Architect will resolve in `docs/architecture/0001-loyalty-points-storage.md`.
2. **Retention policy?** Not addressed here; the ledger is append-only for the foreseeable future.

## References

- Manifest: `docs/PROJECT_MANIFEST.md`
- Tickets: `tickets.md` (there is no existing loyalty ticket; this work package was created from a bead initiated by the founder)
- Factory wiring: `docs/factory-wiring.md`

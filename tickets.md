# Initial Ticket Set — Fired Up Pizza

These tickets form the backlog for the Fired Up Pizza software factory. Import them as beads with `bd create` or use them as feature requests for the Planner agent.

Tickets are ordered by dependency — earlier tickets should be completed first.

---

## FUP-1: Menu display page

**Priority:** P0

Display the restaurant menu grouped by category (Pizzas, Sides, Drinks, Desserts). Each item shows name, description, price, and an image placeholder. Items marked unavailable appear grayed out.

**Acceptance Criteria:**
- Menu items load from the API and render grouped by category
- Unavailable items are visually distinct (grayed out, not hidden)
- Prices display as dollars with two decimal places (e.g., $12.99)

---

## FUP-2: Pizza customization

**Priority:** P0

When a customer selects a pizza, they can choose size (small/medium/large), crust type (thin/regular/thick), and add/remove toppings. The price updates live as options change.

**Acceptance Criteria:**
- Size selection adjusts base price (small 1x, medium 1.3x, large 1.6x)
- Crust selection is available with no price impact
- Toppings can be added/removed with per-topping pricing
- Total price updates without page reload

---

## FUP-3: Shopping cart

**Priority:** P0

Customers can add customized items to a cart, adjust quantities, remove items, and see the running total. Cart persists across page navigation.

**Acceptance Criteria:**
- Items can be added, quantity adjusted, and removed
- Cart total updates on every change
- Cart state persists during a browser session
- Empty cart shows a clear "your cart is empty" state

---

## FUP-4: Order placement

**Priority:** P1

Customers enter their name and phone number and place the order. The system confirms with an order number. No payment processing — pay at counter.

**Acceptance Criteria:**
- Name and phone are required fields with validation
- Order is saved to the database with status "placed"
- Confirmation page shows order number and estimated time
- Cart is cleared after successful placement

---

## FUP-5: Order status tracking

**Priority:** P1

Customers can look up their order by phone number and see current status (placed, preparing, ready, delivered). Staff can update order status from an admin view.

**Acceptance Criteria:**
- Customer lookup by phone number returns matching orders
- Order status displays with a visual progress indicator
- Staff admin page lists orders and allows status updates
- Status transitions follow the allowed flow (placed → preparing → ready → delivered)

---

## FUP-6: Order history page

**Priority:** P2

Customers can view their past orders by phone number. Each order shows items, total, date, and final status. This is the capstone feature used in C1.

**Acceptance Criteria:**
- Orders display in reverse chronological order
- Each order shows full item list with customizations
- Order total and status are visible
- Empty state shows "no orders found" when phone number has no history

---

# Follow-On Backlog (filed 2026-08-17)

Unlike FUP-1 through FUP-6, these are **not** dependency-ordered against each
other. They were recovered from work that had been decided or recommended but
never tracked anywhere, found during the vault subsumption pass. Each names the
artifact it came from.

Provenance: `vault/Discoveries/DISC-018-Untracked-Low-Severity-Findings.md`,
`DISC-019-Loyalty-Out-Of-Scope-Items-Untracked.md`, and
`DISC-020-Stale-Harvest-Cycle-2026-04-17.md`.

---

## FUP-7: Accessibility and style sweep — five Low review findings

**Priority:** P2

Five Low-severity findings across two review reports were each deferred to "a
future accessibility sweep" or "Style task" that was never created. Resolve them
as one pass.

**Acceptance Criteria:**
- `award`'s JSDoc documents parameters, return value, and throw conditions, matching the convention used elsewhere in the module
- `LoyaltyBalance` announces balance changes to assistive technology via `aria-live`
- Fetch-in-progress states expose `aria-busy`
- The `points_earned`-when-zero choice is recorded as a documented decision rather than left as a bare review note (the reviewer already ruled "leave as-is; explicit zero is easier to consume than a missing field")
- Every one of the five findings ends either fixed or explicitly declined with a stated reason

**Source:** `docs/reviews/loyalty-points-review.md` Low-1, Low-2, Low-3; `factory-run-report.md` order-history row (2 findings); `docs/feedback/2026-04-18.md` Draft 2.

---

## FUP-8: Loyalty points redemption flow

**Priority:** P2

Customers spend accumulated points. Explicitly deferred by the loyalty work
package, which shipped earn-and-display only.

**Acceptance Criteria:**
- Redeeming writes a row with `type = 'redeem'` and negative points to `points_ledger`
- The balance query needs no change to account for redemptions, because it already sums across all `type` values (see ADR-014)
- A customer cannot redeem more points than their current balance
- Redemption against a phone number with no ledger history is rejected, not treated as a zero balance

**Source:** `docs/plans/loyalty-points-system.md` Scope → OUT; `docs/architecture/loyalty-points-storage.md` (the `redeem` type was reserved for this).

---

## FUP-9: Historical points backfill for pre-loyalty orders

**Priority:** P2

One-off script awarding points for orders placed before the loyalty feature
shipped. The work package called this out as "a separate one-off script, not a
feature."

**Acceptance Criteria:**
- The script is idempotent: running it twice does not double-award any order
- Every backfilled row is attributable as a backfill via its `note` field
- A dry-run mode reports what would be written without writing anything
- Points are computed with the same `Math.floor(total_cents / 100)` rule as live awards, not a reimplementation

**Source:** `docs/plans/loyalty-points-system.md` Scope → OUT.

---

## FUP-10: Admin dashboard for customer point balances

**Priority:** P2

Staff-facing view of balances across customers. Called out in the work package
as "a staff-facing dashboard story, out of scope."

**Acceptance Criteria:**
- Lists customers by phone number with current balance
- Balances are recomputed from the ledger, never read from a cached column
- Phone numbers do not appear in client-side logs or error messages
- Access is gated behind the staff role

**Source:** `docs/plans/loyalty-points-system.md` Scope → OUT.

---

## FUP-11: Anti-abuse for cancel-and-reorder point farming

**Priority:** P1

The loyalty ADR acknowledged that a cancel-and-reorder cycle is a points-farming
vector and deferred it. This is a money-integrity concern, so it is filed above
the other deferred loyalty items.

**Acceptance Criteria:**
- Repeated cancel-and-reorder cycles on the same order cannot net positive points
- Detection reads the append-only ledger, which already retains the full award and rollback history
- The rule is written into `docs/PROJECT_MANIFEST.md` or an ADR before code is written, so the Reviewer has something to check against

**Source:** `docs/plans/loyalty-points-system.md` Scope → OUT; `docs/architecture/loyalty-points-storage.md` Consequences → Neutral.

---

## FUP-12: Define the prompt-edit to feedback-loop promotion threshold

**Priority:** P2

Two prompt edits from 2026-04-16 live only in `DECISIONS.md`. No written rule
says when a repeated correction graduates into a `feedback-loops/` rule, so the
decision is made ad hoc each time.

**Acceptance Criteria:**
- A written threshold states when a prompt correction becomes a feedback-loop rule
- The threshold distinguishes reactive loops (one occurrence) from aggregate loops (N occurrences across M features in a window), matching the categories the existing loops already use
- The two 2026-04-16 prompt edits are evaluated against the new threshold retroactively and either promoted or explicitly left as prompt-only

**Source:** `docs/feedback/2026-04-18.md` Draft 1; `docs/feedback/2026-04-18.raw.md` signal A1.

---

## FUP-13: Audit agent prompts for aspirational rather than imperative lines

**Priority:** P2

The retrospective committed to flagging prompt lines phrased as preferences
rather than commands. `DECISIONS.md` 2026-04-07 already recorded the lesson that
rules must read as imperatives ("NEVER X. Use Y instead.") to be followed.

**Acceptance Criteria:**
- Every agent prompt is reviewed for non-imperative phrasing
- Each aspirational line is either rewritten as an imperative or removed
- Findings are recorded so the audit is not repeated from scratch next time

**Source:** `docs/feedback/2026-04-18.md` Draft 4; `retrospective-card.md` Change section; `DECISIONS.md` 2026-04-07.

---

## FUP-14: Require revalidateOnMount on customer-facing balance displays

**Priority:** P2

A customer reported a stale points balance on 2026-04-16. The root cause was a
designer spec omitting `revalidateOnMount: true`. The fix was applied to the
confirmation page only and never generalized, so the next balance display can
reintroduce it.

**Acceptance Criteria:**
- The rule is stated in the project conventions, not only in one component's spec
- It covers every customer-facing balance or points display, including order history, not just the confirmation page
- The `LoyaltyBalance` design spec is updated to reference the general rule rather than restating it

**Source:** `docs/feedback/2026-04-18.md` Draft 5; `feedback-loops/external-customer-points-discrepancy.md`; `docs/feedback/2026-04-18.raw.md` User feedback section.

---

## FUP-15: Create the build configuration so the app actually runs

**Priority:** P0

`package.json` declares `tailwindcss`, `postcss`, `autoprefixer`, `vite`,
`eslint`, `prettier`, and `vitest`, but no config file exists for any of them,
and `node_modules/` has never been installed. `src/main.tsx` uses Tailwind
utility classes while importing no CSS file, so those classes cannot compile.
This blocks FUP-1 and every feature after it, and it contradicts the
constitution's Article V promise that the app runs with
`npm install && npm run dev` and nothing else.

**Acceptance Criteria:**
- `npm install && npm run dev` serves the app with zero additional setup steps
- A Tailwind config and PostCSS config exist, and a stylesheet with the Tailwind
  directives is imported by the app entry point, so the utility classes already
  in `src/main.tsx` render
- `npm run lint` exits 0 (ESLint v9 requires a flat `eslint.config.js`; none exists today)
- `npm test` exits 0 on an empty or trivial suite rather than erroring on missing config
- `npm run build` exits 0, with `tsc` passing under `strict` and `noUncheckedIndexedAccess`
- The verification ladder from constitution Article IV runs clean in order: lint, test, build

**Source:** `vault/Discoveries/DISC-003-Missing-Build-Config-Files.md`; `vault/Discoveries/DISC-001-Source-Tree-Is-Scaffold-Only.md`.

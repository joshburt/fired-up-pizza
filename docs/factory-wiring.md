# Factory Wiring · Loyalty Points

The W2 deliverable for Fired Up Pizza. This document is the single piece of paper every agent reads before touching the loyalty-points feature. It exists to answer, in one page, *"what does the factory look like for this feature?"*

---

## Architecture Diagram

```mermaid
graph LR
    FR[Feature Request<br/>bd create] --> P[Planner]
    P -->|docs/plans/loyalty-points-system.md| A[Architect]
    A -->|docs/architecture/loyalty-points-storage.md| D[Designer]
    D -->|docs/designs/loyalty-points-spec.md| C[Coder]
    C -->|branch loyalty-points-ledger + src/ code| R[Reviewer]
    R -->|docs/reviews/loyalty-points-review.md| DP[Deployer]
    DP -->|docs/releases/loyalty-points-gate.md| DONE[Release Gate PASS]
```

---

## Per-Agent Table

| Agent      | Reads                                                             | Produces                                                                 |
|------------|-------------------------------------------------------------------|--------------------------------------------------------------------------|
| Planner    | bead description, `docs/PROJECT_MANIFEST.md`                       | `docs/plans/loyalty-points-system.md` — stories, AC, tests, scope     |
| Architect  | work package, project manifest, prior ADRs, `AGENTS.md`            | `docs/architecture/0001-loyalty-points-storage.md` — `loyalty_accounts` + `loyalty_transactions` vs column |
| Designer   | work package + ADR, project manifest                               | `docs/designs/loyalty-points-spec.md` — `LoyaltyService` + order service integration |
| Builder    | design spec + work package + project manifest                      | `src/fired_up_pizza/services/loyalty_service.py`, `src/fired_up_pizza/db/repositories/loyalty.py`, tests |
| Reviewer   | code diff + design spec + review standards                         | `docs/reviews/loyalty-points-review.md` — findings + severity          |
| Deployer   | review report + release criteria                                   | `docs/releases/loyalty-points-gate.md` — binary PASS/FAIL per criterion  |

---

## Integration Points

Files the feature is allowed to modify:

- `src/fired_up_pizza/services/order_service.py` — award points on order placement after order creation
- `src/fired_up_pizza/services/loyalty_service.py` — **new** file exposing `LoyaltyService` with account management
- `src/fired_up_pizza/db/repositories/loyalty.py` — **new** file exposing `LoyaltyAccountRepository` and `LoyaltyTransactionRepository`
- `src/fired_up_pizza/api/routers/loyalty.py` — **new** router with `POST /v1/loyalty/accounts`, `GET /v1/loyalty/accounts/{id}`, `GET /v1/loyalty/by-customer/{id}`
- `src/fired_up_pizza/api/schemas/loyalty.py` — **new** Pydantic schemas for loyalty API
- `src/fired_up_pizza/api/providers.py` — add loyalty repository and service providers
- `docs/PROJECT_MANIFEST.md` — add `LoyaltyAccount` and `LoyaltyTransaction` to the Domain Model section

Files the feature must NOT modify:

- Anything outside the list above. In particular, the Reviewer should reject any touch to `src/fired_up_pizza/api/routers/pizzas.py`, `src/fired_up_pizza/api/routers/customers.py`, or `src/fired_up_pizza/api/routers/health.py` -- the feature is order-and-loyalty scoped, not menu-scoped.

---

## Architectural Question the Architect Must Resolve

Where does the loyalty data live?

- **Option A:** separate `loyalty_accounts` + `loyalty_transactions` tables with a running balance and full audit trail
- **Option B:** denormalized `points_balance` column on `customers` (no transaction history)
- **Option C:** materialized view computed from `orders` (no new tables)

Constraints: SQLAlchemy 2.0 async, dialect-agnostic (SQLite dev + PostgreSQL production), must survive app restart, must support balance lookup by customer_id, must accept future redeem operations.

The ADR is where this decision lands. Downstream agents act on the decision — they do not re-open it.

---

## Handoff Contracts

| From → To | Artifact path | File MUST contain |
|-----------|---------------|-------------------|
| bead → Planner | bead description | feature ask + one architectural question |
| Planner -> Architect | `docs/plans/loyalty-points-system.md` | Stories with numbered ACs, Scope (IN/OUT), Tests, Open Questions |
| Architect -> Designer | `docs/architecture/loyalty-points-storage.md` | Context, Options with trade-offs, Decision, Consequences |
| Designer -> Coder | `docs/designs/loyalty-points-spec.md` | Module locations, class/method signatures, edge cases, data flow |
| Builder -> Validator -> Reviewer | feature branch + all files in Integration Points | Tests that reference the work package's Test section |
| Reviewer -> Deployer | `docs/reviews/loyalty-points-review.md` | Verdict (APPROVE/REQUEST CHANGES/BLOCK) + findings list with severity |
| Deployer -> Done | `docs/releases/loyalty-points-gate.md` | Binary PASS/FAIL for every Release Criterion in the manifest |

---

## Human Gates

Two gates along this pipeline require human approval before the next agent can start:

1. **After Architect, before Designer** — confirm the storage decision before design work begins. The ADR is the blast radius for the feature; downstream work is expensive if the decision is wrong.
2. **After Reviewer, before the release gate** — confirm the review verdict. Even if the Reviewer says APPROVE, a human initials `bd approve <bead>` before the release gate runs.

All other handoffs are machine-automated via `docs/formula/loyalty-points-graph.yaml`.

---

## Success Criteria

Pulled from `docs/PROJECT_MANIFEST.md` -- the Reviewer and release gate enforce these:

- Points awarded on order placement with correct rate (1 point per $1 of order total, integer division)
- Balance visible on order confirmation page within 1 second of order placement
- No points awarded for cancelled orders (rollback path tested)
- `make test` passes with at least 3 new tests (award, balance, cancel rollback)
- `make lint` and `make typecheck` clean
- `make pr-ready` passes clean
- No new external dependencies

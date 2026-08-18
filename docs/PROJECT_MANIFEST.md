# Project Manifest: Fired Up Pizza

> This manifest is the contract between your project and your agents. Each agent reads
> the section it treats as authoritative: **Tech Stack** -> Architect, **Domain Model**
> -> Designer, **Conventions** -> Builder, **Review Standards** -> Reviewer, **Release
> Criteria** -> Release Gate, and the whole manifest -> Planner.
>
> The **Tech Stack**, **Conventions**, **Review Standards**, and **Release Criteria**
> sections are pre-filled from the binding
> [`ENGINEERING_STANDARD.md`](ENGINEERING_STANDARD.md). Do not weaken them. Fill in the
> sections describing *your* project: Overview, Project Structure, Domain Model,
> Constraints, Task Inputs, Services to Connect, and Success Criteria.

## Overview

Fired Up Pizza is a web application for a small neighborhood pizza restaurant. Customers browse the menu, place an order, and track it through `placed -> preparing -> ready -> delivered`. Staff use the same application to manage menu items, watch the live order queue, and advance order status as pizzas move through the kitchen. The MVP replaces a phone-only workflow that loses orders and leaves customers in the dark. It runs on a single machine via `make install && make run` -- no cloud, no payment processor, no external auth.

## Tech Stack

| Layer | Technology | Notes |
|---|---|---|
| Language | Python `>=3.11,<3.14` | exact version pinned in `.python-version` |
| Web framework | FastAPI | `create_app()` factory; never a module-level app |
| Templates | Jinja2 | server-rendered; no SPA framework |
| Static assets | plain CSS + vanilla JS | no bundler, no build step |
| Validation / schemas | Pydantic v2 | HTTP boundary only, never in services |
| Configuration | pydantic-settings v2 | `BaseSettings`, `frozen=True`, `APP_` env prefix |
| ORM | SQLAlchemy 2.0 (async) | `Mapped` / `mapped_column` typed style |
| Migrations | Alembic | async `env.py`, autogenerate from `Base.metadata` |
| Database | SQLite (dev + test), PostgreSQL (production) | one `DATABASE_URL`; models stay dialect-agnostic |
| Server | `uvicorn[standard]` | |
| Logging | structlog | structured; JSON in production |
| Dependencies / env | `uv` + committed `uv.lock` | never pip, poetry, or conda |
| Build backend | setuptools, `src/` layout | |
| Task runner | GNU Make | `Makefile` + `shared/*.mk` |
| Lint | ruff | linting only; black is the formatter |
| Format | black + isort | line length 88 |
| Types | mypy `strict` | whole package |
| Security | bandit | every skip needs a written rationale |
| Tests | pytest + pytest-asyncio | `asyncio_mode = "auto"` |
| UI tests | Playwright (`pytest-playwright`) | Chromium |
| Containers | Docker, multi-stage | non-root uid 1000 |
| Commits | Conventional Commits (commitizen) | `tag_format = "v$version"` |

Adding a dependency outside this table is a human decision, not an agent decision.

## Project Structure

```
fired-up-pizza/
├── .githooks/                  # pre-commit, commit-msg
├── .python-version             # 3.11
├── Makefile                    # thin dispatcher; includes shared/*.mk
├── shared/                     # helper.mk python.mk testing.mk database.mk docker.mk
├── pyproject.toml              # single source of config for every tool
├── uv.lock                     # committed
├── alembic.ini
├── Dockerfile                  # multi-stage
├── compose.yaml                # app + postgres
├── docs/
│   ├── PROJECT_OVERVIEW.md
│   ├── PROJECT_MANIFEST.md     # authoritative for your agents
│   ├── SOFTWARE_FACTORY_MANIFEST.md
│   ├── factory-wiring.md
│   ├── formula/                # W3 graph design notes
│   ├── plans/                  # Planner artifacts
│   ├── architecture/           # Architect ADRs
│   ├── designs/                # Designer specs
│   ├── validation/             # Validator test evidence
│   ├── reviews/                # Reviewer reports
│   ├── releases/               # Release-gate verdicts
│   ├── feedback/               # Improvement signals
│   └── gates/                  # Human-gate justifications
├── feedback-loops/             # W4 rule proposals
├── vault/                      # Derived knowledge base
├── src/fired_up_pizza/
│   ├── __init__.py
│   ├── py.typed                # zero-byte PEP 561 marker
│   ├── settings.py             # pydantic-settings BaseSettings
│   ├── errors.py               # domain exception hierarchy
│   ├── db/
│   │   ├── base.py             # DeclarativeBase
│   │   ├── session.py          # async engine + sessionmaker + get_session
│   │   ├── mixins.py           # TimestampMixin
│   │   ├── models/             # one SQLAlchemy model per file
│   │   ├── repositories/       # one repository per entity
│   │   └── registry.py         # model registry for Alembic autogenerate
│   ├── services/               # one service per aggregate
│   ├── api/
│   │   ├── app.py              # create_app() + create_app_from_settings()
│   │   ├── providers.py        # Depends providers
│   │   ├── exception_handlers.py
│   │   ├── schemas/            # Pydantic request/response models
│   │   ├── routers/            # one router module per resource
│   │   ├── templates/          # Jinja2
│   │   └── static/             # css/ js/
│   ├── client/                 # hand-written SDK
│   └── migrations/             # Alembic env.py, script.py.mako, versions/
└── tests/
    ├── conftest.py
    ├── unit/
    ├── integration/
    ├── system/
    └── ui/
```

## Domain Model

Six entities. Each entity maps to one SQLAlchemy model in `src/fired_up_pizza/db/models/`, one repository in `db/repositories/`, and (for aggregate roots) one service in `services/`.

### Customer

A customer who can place orders and earn loyalty points.

| Field | Type | Notes |
|---|---|---|
| `id` | `int` (PK, autoincrement) | |
| `name` | `str` (varchar 255) | |
| `email` | `str` (varchar 255, unique) | serves as the identity key |
| `created_at` | `datetime` | from `TimestampMixin` |
| `updated_at` | `datetime` | from `TimestampMixin` |

Relationships: has many `Order` records; has one `LoyaltyAccount`.

### Pizza

A menu item representing a pizza type available for ordering.

| Field | Type | Notes |
|---|---|---|
| `id` | `int` (PK, autoincrement) | |
| `name` | `str` (varchar 255, unique) | |
| `description` | `str \| null` (varchar 1000) | |
| `base_price_cents` | `int` | price in integer cents |
| `created_at` | `datetime` | from `TimestampMixin` |
| `updated_at` | `datetime` | from `TimestampMixin` |

### Order

A customer order containing one or more order items.

| Field | Type | Notes |
|---|---|---|
| `id` | `int` (PK, autoincrement) | |
| `customer_id` | `int` (FK -> customers.id) | |
| `status` | `OrderStatus` (StrEnum) | `placed \| preparing \| ready \| delivered \| cancelled` |
| `total_cents` | `int` | sum of line item totals in integer cents |
| `placed_at` | `datetime` | server-set timestamp |
| `created_at` | `datetime` | from `TimestampMixin` |
| `updated_at` | `datetime` | from `TimestampMixin` |

Status transitions: **linear only** -- `placed -> preparing -> ready -> delivered`. `cancelled` is reachable from any non-terminal state. Backtracking is explicitly out of scope.

### OrderItem

A single line item within an order.

| Field | Type | Notes |
|---|---|---|
| `id` | `int` (PK, autoincrement) | |
| `order_id` | `int` (FK -> orders.id) | |
| `pizza_id` | `int` (FK -> pizzas.id) | |
| `quantity` | `int` | default 1 |
| `unit_price_cents` | `int` | price at time of order in integer cents |
| `created_at` | `datetime` | from `TimestampMixin` |
| `updated_at` | `datetime` | from `TimestampMixin` |

### LoyaltyAccount

A customer's loyalty account tracking earned points.

| Field | Type | Notes |
|---|---|---|
| `id` | `int` (PK, autoincrement) | |
| `customer_id` | `int` (FK -> customers.id, unique) | one account per customer |
| `points_balance` | `int` | running balance, updated on each transaction |
| `created_at` | `datetime` | from `TimestampMixin` |
| `updated_at` | `datetime` | from `TimestampMixin` |

Relationships: belongs to one `Customer`; has many `LoyaltyTransaction` records.

### LoyaltyTransaction

An individual points movement on a loyalty account.

| Field | Type | Notes |
|---|---|---|
| `id` | `int` (PK, autoincrement) | |
| `loyalty_account_id` | `int` (FK -> loyalty_accounts.id) | |
| `order_id` | `int \| null` (FK -> orders.id) | null for non-order transactions |
| `points_delta` | `int` | positive for awards, negative for redemptions/rollbacks |
| `reason` | `str` (varchar 500) | human-readable description |
| `created_at` | `datetime` | from `TimestampMixin` |
| `updated_at` | `datetime` | from `TimestampMixin` |

### Business Rules

- **Pricing**: prices are stored and computed in **integer cents** everywhere in code. Format to dollars only at the display boundary.
- **Loyalty points**: placing an order earns 1 point per whole dollar of `total_cents` (integer division: `total_cents // 100`). Points are credited to the customer's `LoyaltyAccount.points_balance`. The append-only `LoyaltyTransaction` table records every points movement.
- **Order status**: linear progression only. No backtracking.

## Conventions

- **File naming**: `snake_case.py`. One model per file, one repository per entity, one router per resource.
- **Test files**: `tests/<tier>/test_<module>.py`, where `<tier>` is `unit`, `integration`, `system`, or `ui`. Test functions are `test_<behavior>_<condition>`.
- **API routes**: plural nouns under a version prefix -- `/v1/pizzas`, `/v1/pizzas/{pizza_id}`.
- **Layer boundaries**: dependencies point one way -- models <- repositories <- services <- routers. Services MUST NOT import `fastapi`. `select(`, `update(`, and `delete(` appear only in `db/repositories/`.
- **Errors**: services raise domain errors from `errors.py`; registered exception handlers map them to status codes. Routers do not translate errors.
- **Docstrings**: NumPy style, required on every module, class, and public function (enforced by ruff `D`).
- **Types**: mypy strict. Never suppress an error with a bare `# type: ignore` or an `Any` cast.
- **TDD**: write the failing test first and observe it fail. An implementation change with no corresponding test change is a defect.
- **Commands** -- agents MUST use these rather than invoking tools directly:

  | Purpose | Command |
  |---|---|
  | Install / sync deps | `make install` |
  | Format | `make format` |
  | Lint | `make lint` |
  | Type check | `make typecheck` |
  | Security scan | `make security` |
  | Run tests (unit + integration) | `make test` |
  | Run one tier | `make test-unit` / `make test-integration` / `make test-system` / `make test-ui` |
  | Create a migration | `make db-revision MESSAGE="..."` |
  | Apply migrations | `make db-upgrade` |
  | Run the dev server | `make run` |
  | Full pre-commit gate | `make pr-ready` |

- **Commits**: Conventional Commits -- `feat:`, `fix:`, `docs:`, `test:`, `refactor:`, `chore:`.
- **Branches**: `<slug>-<feature>` -- for example `loyalty-points-storage`.

## Constraints

- No online payment processing -- pay-at-counter model only.
- No SMS or push notifications -- order status visible only via in-app polling.
- No multi-location support -- single-restaurant scope.
- No external auth provider -- customer identity is email-based lookup.
- Schema migrations, new dependencies, and public API contract changes are human decisions. An agent may draft them; a human approves them.

---

## Task Inputs

These are the seven stages of the factory that actually runs on this repo
(`packs/lessons/C1`, formula `mol-release-delivery`).

| Agent | Receives | From | Writes |
|---|---|---|---|
| Planner | Feature request + PROJECT_MANIFEST.md | Human / GitHub Issues | `docs/plans/<slug>.md` |
| Architect | Planner work package + Tech Stack + Constraints sections | `docs/plans/<slug>.md` | `docs/architecture/<slug>.md` |
| Designer | Architect ADR + Domain Model + Conventions sections | `docs/architecture/<slug>.md` | `docs/designs/<slug>.md` |
| Builder | Designer spec + Conventions section | `docs/designs/<slug>.md` | `src/` + tests, committed |
| Validator | The build + the test suite | Feature branch `<slug>-<feature>` | `docs/validation/<slug>.md` |
| Reviewer | Code diff + test evidence + Review Standards section | `docs/validation/<slug>.md` | `docs/reviews/<slug>.md` |
| Release gate | Reviewer report + Release Criteria section | `docs/reviews/<slug>.md` | `docs/releases/<slug>.md` |

## Services to Connect

| Service | Purpose | Config |
|---|---|---|
| GitHub | Source control + PR flow | Public repo, standard PR workflow |
| GitHub Issues | Backlog / Planner input | Or in-repo `tickets.md` if Planner prefers |

(No CI/CD, observability, comms, or analytics services for MVP. Revisit if/when the app moves off single-machine deployment.)

## Success Criteria

### Per-Feature Success

- [ ] A customer can place an order end-to-end without making a phone call (browse -> customize -> submit).
- [ ] A customer can track an order through all four status stages (placed / preparing / ready / delivered) by email lookup.
- [ ] Every Acceptance Criterion names a measurable value or a comparable artifact. "Fast" is not a criterion; "<N ms" is a criterion.

### Factory-Level Success

- [ ] App starts on a clean clone with `make install && make run` -- zero additional setup.
- [ ] All pytest tests pass on a fresh checkout.
- [ ] `make pr-ready` passes -- format, lint, typecheck, security, unit + integration tests.

---

## Review Standards

### Spec Compliance

- Every acceptance criterion in the design artifact maps to at least one test.
- No behavior ships that the design artifact does not describe.
- The failing-test-first sequence is evident: tests changed in the same commit as, or before, the implementation.
- Domain Model entities, fields, and relationships in code match the Domain Model section of this manifest.
- Status transitions in code match the documented linear flow -- no backtracking paths.

### Style

- Layer boundaries hold: no `fastapi` import inside `services/`, no ORM query primitive outside `db/repositories/`, no repository or model imported by a router.
- Pydantic appears only at the HTTP boundary.
- `make lint`, `make typecheck` are clean.
- NumPy docstrings present on every module, class, and public function.
- No suppressed type errors, no empty `except` blocks.
- All monetary values flow as cents through code, formatted to dollars only in the display layer.

### Security

- No secret, token, or credential in source or in a committed `.env`.
- All input crosses a Pydantic schema before reaching a service.
- No string-interpolated SQL -- parameterized queries only.
- `make security` (bandit) is clean, or each skip carries a written rationale.
- No customer PII (email addresses) in client logs or error messages.

### Severity Scale

- **Low**: cosmetic issues, minor inconsistencies.
- **Medium**: functional gaps, missing edge cases, layer-boundary breach.
- **High**: data loss, security vulnerability, spec violation, broken status flow, pricing miscalculation.

---

## Release Criteria

### Required (all must PASS)

1. [ ] `make pr-ready` passes -- format, lint, typecheck, security, unit + integration tests.
2. [ ] `make test-system` passes against PostgreSQL in the container stack.
3. [ ] `make test-ui` passes.
4. [ ] Coverage is at or above the `fail_under` floor in `pyproject.toml`. The floor may only increase -- never lower it to obtain a pass.
5. [ ] Alembic migration chain applies cleanly from empty, and `downgrade()` is implemented.
6. [ ] No new dependency was added without human approval.
7. [ ] Reviewer report exists and contains no `High` severity findings.
8. [ ] All commits on the merged branch follow conventional-commit format.
9. [ ] Designer spec for the feature is committed to `docs/designs/`.

### Informational (reported but non-blocking)

- Coverage delta versus the previous release.
- Count of new or changed public API endpoints.
- Migration count in this release.
- Count of `Low` / `Medium` review findings deferred.
# Software Factory Manifest: Fired Up Pizza

**Corrected:** 2026-08-17 -- the Pipeline Sequence and Quality Gates sections
previously named artifact directories (`work-packages/`, `docs/adr/`, `design/`,
`review-reports/`, `release-gates/`) that exist nowhere else in this repo and
were never created on disk, and gave the feature-branch format as
`fired-up-pizza-<feature>` while this file's own Conventions Reference already
said `<slug>-<feature>`. Both are now reconciled with
`docs/PROJECT_MANIFEST.md` and `.specify/memory/constitution.md`. See
`vault/Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md`.

## Factory Overview

Fired Up Pizza. This factory runs a 7-agent sequential pipeline (Planner -> Architect -> Designer -> Builder -> Validator -> Reviewer -> Release gate) with two human gates. The roster and artifact paths below are those of `packs/lessons/C1`, the factory that actually operates on this repo. Tech stack: Python 3.11+ / FastAPI, Jinja2 server-rendered templates, plain CSS + vanilla JS, SQLAlchemy 2.0 async ORM, SQLite for dev/test and PostgreSQL for production, Alembic migrations, Pydantic v2, pydantic-settings, structlog, pytest + pytest-asyncio, Playwright, ruff + black + isort + mypy + bandit, GNU Make, Docker multi-stage. The factory produces a single-machine web app -- no cloud, no payment processor, no external auth -- with the goal of replacing the restaurant's phone-only ordering workflow.

## Pipeline Sequence

1. **Planner**
   - Reads: feature request + PROJECT_MANIFEST.md
   - Writes: `docs/plans/<slug>.md`

2. **Architect**
   - Reads: Planner work package + Tech Stack section of PROJECT_MANIFEST.md
   - Writes: `docs/architecture/<slug>.md`

3. **Designer**
   - Reads: Architect ADR + Domain Model section of PROJECT_MANIFEST.md
   - Writes: `docs/designs/<slug>.md`

4. **Builder**
   - Reads: Designer spec + Conventions section of PROJECT_MANIFEST.md
   - Writes: `src/` and tests on feature branch `<slug>-<feature>`, committed

5. **Validator**
   - Reads: the build on the feature branch + the test suite
   - Writes: `docs/validation/<slug>.md` with the test evidence

6. **Reviewer**
   - Reads: code diff + validation evidence + Review Standards section of PROJECT_MANIFEST.md
   - Writes: `docs/reviews/<slug>.md`

7. **Release gate**
   - Reads: Reviewer report + Release Criteria section of PROJECT_MANIFEST.md
   - Writes: `docs/releases/<slug>.md`

## Human Gates

- **Gate 1 -- After Architect:** Human approves the ADR before the Designer runs. Use this gate to confirm the architectural direction (e.g., how status transitions are implemented, how pricing recomputation is layered) before downstream design and code commit to it.
- **Gate 2 -- After Reviewer:** Human approves the review report before the release gate runs. Use this gate to confirm no `High` severity findings remain and that any deferred `Medium` findings are explicitly accepted.

## Per-Agent System Prompt Seeds

**Planner:** "You are the Planner for Fired Up Pizza. You decompose feature requests into work packages -- touching Customer, Pizza, Order, OrderItem, LoyaltyAccount, and LoyaltyTransaction entities -- using the Domain Model and Tech Stack sections of PROJECT_MANIFEST.md."

**Architect:** "You are the Architect for Fired Up Pizza. You write architectural decision records covering Order status flow, OrderItem pricing, and SQLAlchemy async access patterns, using the Tech Stack and Constraints sections of PROJECT_MANIFEST.md."

**Designer:** "You are the Designer for Fired Up Pizza. You write module specs for new service, repository, API router, and schema modules, using the Domain Model (Customer, Pizza, Order, OrderItem, LoyaltyAccount, LoyaltyTransaction) and Conventions sections of PROJECT_MANIFEST.md."

**Builder:** "You are the Builder for Fired Up Pizza. You implement features against Python 3.11+ / FastAPI, persisting models via SQLAlchemy 2.0 async, following the Conventions and Task Inputs sections of PROJECT_MANIFEST.md. You update code and tests together and commit the result."

**Validator:** "You are the Validator for Fired Up Pizza. You rerun the test suite against the Builder's commit and write the test evidence to `docs/validation/<slug>.md`. You report what the suite actually did; you do not fix code and you do not judge design."

**Reviewer:** "You are the Reviewer for Fired Up Pizza. You enforce the Review Standards in PROJECT_MANIFEST.md against every code diff -- including the linear Order status flow, cents-internal/dollars-display convention, layer boundaries (no `fastapi` in services, no ORM primitives outside repositories), NumPy docstrings, and mypy strict mode."

**Release gate:** "You are the release gate for Fired Up Pizza. You gate releases against the Release Criteria in PROJECT_MANIFEST.md -- `make pr-ready` passes, `make test-system` and `make test-ui` pass, Alembic migrations apply cleanly, no `High` Reviewer findings -- before any feature touching Order, Customer, or LoyaltyAccount ships."

## Quality Gates

Per-stage pass criteria drawn from Review Standards and Release Criteria in PROJECT_MANIFEST.md:

- **Stage 1 (Planner) passes when:** the work package names the affected Domain Model entities (Customer / Pizza / Order / OrderItem / LoyaltyAccount / LoyaltyTransaction), references the relevant Constraints (no payments, no external auth, single-machine), and lists which Per-Feature Success Criteria the work targets.

- **Stage 2 (Architect) passes when:** the ADR commits to a Tech Stack-compliant approach (Python 3.11+, FastAPI, SQLAlchemy 2.0 async, SQLite/PostgreSQL), preserves the linear status flow (`placed -> preparing -> ready -> delivered`, plus `cancelled`), and respects all Constraints (no real-time infra, no external services, polling acceptable). Human gate 1 approves before Designer runs.

- **Stage 3 (Designer) passes when:** the spec covers both customer-facing and staff-facing flows, references Domain Model entities by name with their fields, and respects Conventions (snake_case files, `/v1/<resource>` routes, prices in cents, NumPy docstrings).

- **Stage 4 (Builder) passes when:** code and tests are committed on a feature branch `<slug>-<feature>`, all commits are conventional-commit format, every shipped behavior maps to a bullet in the Designer spec, layer boundaries hold (no `fastapi` in services, no ORM primitives outside repositories), mypy strict passes, all SQL is parameterized, and `make test` passes.

- **Stage 5 (Validator) passes when:** `docs/validation/<slug>.md` exists and records the actual test command, its exit status, and pass/fail counts. The Validator does not modify code; a failing suite is reported, not repaired.

- **Stage 6 (Reviewer) passes when:** the review report exists at `docs/reviews/<slug>.md`, every finding is graded Low / Medium / High with the documented severity scale, no `High` findings remain unresolved, and Spec Compliance / Style / Security checks are explicitly recorded. Human gate 2 approves before the release gate runs.

- **Stage 7 (Release gate) passes when:** all Required Release Criteria pass -- `make pr-ready` green, `make test-system` green, `make test-ui` green, coverage at or above `fail_under`, Alembic migration chain applies cleanly, Reviewer report has zero `High` findings, every commit on the merged branch is conventional-commit, and the Designer spec is committed to `docs/designs/`. The verdict is written to `docs/releases/<slug>.md`. Informational metrics (coverage delta, endpoint count delta, migration count) are recorded but non-blocking.

## Orchestrator Configuration

- Coordination pattern: sequential pipeline with handoffs
- Failure handling: stop pipeline at failing agent, surface error to human
- Retry policy: no automatic retries (human decides whether to re-run)
- Branch strategy: feature branch per work item (`<slug>-<feature>`), merge after the release gate passes

## Conventions Reference

- File naming: `snake_case.py` for Python modules; one model per file, one repository per entity, one router per resource.
- Test files: `tests/<tier>/test_<module>.py`
- API routes: `/v1/<resource>` (e.g. `/v1/orders`, `/v1/pizzas`)
- Commits: conventional commits -- `feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`
- Branches: `<slug>-<feature>` per work item; never commit directly to `main`
- Pricing: store and compute in **cents** internally; format as dollars only at display boundaries
- Layer boundaries: models <- repositories <- services <- routers. No `fastapi` in services, no ORM primitives outside repositories.
- Types: mypy strict mode required (no `Any` without justification)
- Docstrings: NumPy style, required on every module, class, and public function
- Commands: use `make` targets, never invoke tools directly
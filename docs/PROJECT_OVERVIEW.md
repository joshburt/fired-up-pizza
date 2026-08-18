# Project Overview: Fired Up Pizza

## 1. What is this software?

Fired Up Pizza is a web application for a small neighborhood pizza restaurant that wants to let customers order online and let staff manage the flow of orders without paying for a third-party platform. Customers browse the menu, place an order, and track its status from "placed" through "delivered". Staff use the same application to manage menu items, watch incoming orders, and advance order status as pizzas move through the kitchen.

The project replaces a phone-only ordering workflow that loses orders, garbles customizations, and can't tell customers when food is ready. The business value is very concrete: fewer lost orders, fewer angry phone calls, and a single canonical view of every order.

This is a greenfield build. No external auth provider, no payment processor, and no real-time infrastructure -- MVP is deliberately lean so the restaurant can run it themselves on a single machine.

## 2. Size, Type, Languages, Resource Constraints

- **Size**: small web app -- one API server, one database, a handful of Jinja2 templates. Expect a few dozen routes and a couple of service modules.
- **Type**: customer-facing web app + staff dashboard, both served from the same FastAPI application.
- **Languages / frameworks**:
  - Backend: Python 3.11+ with FastAPI
  - Templates: Jinja2 (server-rendered -- no SPA framework)
  - Styling: plain CSS + vanilla JS (no bundler, no build step)
  - Database: SQLAlchemy 2.0 (async) with SQLite for dev, PostgreSQL for production
  - Migrations: Alembic (async `env.py`, autogenerate from `Base.metadata`)
  - Validation: Pydantic v2 (HTTP boundary only)
  - Configuration: pydantic-settings v2 (`APP_` env prefix)
  - Testing: pytest + pytest-asyncio
  - UI tests: Playwright via pytest-playwright
  - Lint / format: ruff + black + isort
  - Types: mypy strict
  - Security: bandit
  - Task runner: GNU Make
- **Runtime / platform**: runs locally on a single machine via `make install && make run`. Containerized via Docker + compose.yaml for production-like testing.
- **Resource constraints**:
  - Must run with `make install && make run` -- zero additional setup
  - SQLite for development, PostgreSQL for production (one `DATABASE_URL` setting)
  - No payment processing -- "pay at counter" model
  - No real-time push -- polling or manual refresh for order status
  - No external auth provider -- customers are identified by email lookup

## 3. Potential SDLC Service Integrations

- **Source control**: GitHub -- public repo, standard PR flow
- **CI/CD / deployment**: none for MVP. Runs locally. A future milestone might deploy to a small VPS, but not yet in scope.
- **Issue tracking**: GitHub Issues or a simple `tickets.md` in-repo backlog -- whichever the factory's Planner is configured to sync from
- **Observability**: none for MVP (single-machine deployment makes centralized observability overkill). May revisit if the app starts running on a VPS.
- **Comms**: none
- **Data / analytics**: none -- SQLite/PostgreSQL is the only datastore

The factory itself will exercise the GitHub integration (pull requests, issue sync) and can reach for workshop MCP servers if observability later becomes relevant.

## 4. Open Questions / Concerns

Two of the four questions below were answered after this document was written and
are marked **SETTLED** (annotated 2026-08-17); they are kept rather than deleted
so the reasoning trail from intake to decision stays visible. No source records
the date on which either was decided. The other two are still open.

- **Order status transitions** -- **SETTLED -- kept here for provenance.** The question was whether the linear path needed backtracking (e.g. `ready -> preparing`). It does not: `docs/PROJECT_MANIFEST.md` Domain Model rules backtracking "explicitly out of scope" and specifies that staff cancel and re-create instead, and constitution Technology & Domain Constraints makes that binding. See `vault/Decisions/ADR-008-Linear-Order-Status-No-Backtracking.md`.
- **Customization pricing** -- **SETTLED -- kept here for provenance.** Prices are recomputed from `Pizza.base_price_cents` at display time and recorded as `unit_price_cents` on `OrderItem` at order placement, per `docs/PROJECT_MANIFEST.md` Domain Model and constitution Article III. See `vault/Decisions/ADR-009-Recompute-Prices-Rather-Than-Cache.md`.
- **Email as identity** -- still genuinely open. Adequate for MVP, but will almost certainly need something sturdier (magic link, OTP) if the restaurant grows. The factory's ADRs should make it easy to swap this out later.
- **Testing strategy for the kitchen-facing dashboard** -- still genuinely open. The customer-facing flows are easier to reason about than the staff-facing ones. Want the Designer and Reviewer agents to pay disproportionate attention to staff flows.
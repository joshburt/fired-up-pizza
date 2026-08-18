# AGENTS.md -- Fired Up Pizza

**Last updated**: 2026-08-17

This file is operational; `.specify/memory/constitution.md` (v1.1.1) is
normative. Where the two conflict, the constitution wins and this file MUST
be updated. `CLAUDE.md` is a symlink to this file -- edit `AGENTS.md`, never
recreate `CLAUDE.md` as a second copy.

## What this repo is

Reference project for a 6-agent software factory. It is a greenfield pizza
ordering app built with Python 3.11+ / FastAPI / SQLAlchemy 2.0 async. The
real content is `docs/PROJECT_MANIFEST.md` (single source of truth) plus two
files at the repo root: `tickets.md` (backlog) and `DECISIONS.md` (frozen log
of recurring agent mistakes and the rules added for them). Note the paths:
neither `tickets.md` nor `DECISIONS.md` lives under `docs/`.

An OpenCode agent here is a stand-in for one of the seven factory stages
(Planner -> Architect -> Designer -> Builder -> Validator -> Reviewer -> Release
gate). Each stage reads its inputs from the repo and writes its output as a
committed file:

- Planner -> `docs/plans/<slug>.md`
- Architect -> `docs/architecture/<slug>.md`
- Designer -> `docs/designs/<slug>.md`
- Builder -> `src/` implementation plus tests, committed
- Validator -> `docs/validation/<slug>.md`
- Reviewer -> `docs/reviews/<slug>.md`
- Release gate -> `docs/releases/<slug>.md`

These are the stages and paths of `packs/lessons/C1`, the factory that actually
operates on this repo. This file previously listed six stages with `NNNN-`,
`-spec`, `-review`, and `-gate` affixes that the factory does not use; see
`vault/Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md`.

Read `docs/PROJECT_MANIFEST.md` **before** any work -- it defines tech stack,
domain model, conventions, review standards, and release criteria. When docs
and code disagree, the docs are authoritative for now (this is an input
project meant to be operated on by the capstone factory, not a mature
codebase).

## Where Truth Lives

| Source | What it holds |
|---|---|
| `.specify/memory/constitution.md` | **Supreme.** 6 articles -- non-negotiable principles, tech/domain constraints, workflow, governance |
| `AGENTS.md` (this file) | Operational guidance for agent sessions; defers to the constitution |
| `docs/PROJECT_MANIFEST.md` | Tech stack, domain model, conventions, review standards, release criteria -- the manifest the constitution's Article I points at |
| `tickets.md` (repo root) | Backlog -- the unit of work a Planner picks up |
| `DECISIONS.md` | **Frozen.** Historical L1 decision log (2026-04-07 to 2026-04-10) only -- no new entries, see Memory Vault below |
| `vault/` | **Derived knowledge base.** Six note types -- decisions, sessions, concepts, patterns, discoveries, reference (Article VI). Cites the sources above; never overrides them |
| `docs/plans/`, `docs/architecture/`, `docs/designs/`, `docs/reviews/`, `docs/releases/` | Per-stage committed handoff artifacts (Article I) |

## Commands

```sh
make install         # uv sync --all-extras
make format          # black + isort
make lint            # ruff + black --check + isort --check
make typecheck       # mypy strict
make security        # bandit
make test            # pytest (unit + integration with coverage)
make test-unit       # pytest tests/unit/
make test-integration # pytest tests/integration/
make test-system     # pytest tests/system/ (requires Docker)
make test-ui         # pytest tests/ui/ (requires Docker + Playwright)
make run             # uvicorn, reload enabled
make pr-ready        # format -> lint -> typecheck -> security -> test
make db-upgrade      # alembic upgrade head
make db-revision     # alembic revision --autogenerate -m "message"
make setup-hooks     # git config core.hooksPath .githooks
```

Verification order matters: **`make format` -> `make lint` -> `make typecheck` -> `make security` -> `make test`**. This order is constitutional (Article IV) -- cheapest, fastest-feedback check first.

## Conventions that will bite you if missed

These are documented because agents have failed on each one in the past
(`DECISIONS.md`):

- **Prices are integer cents everywhere in code.** Never divide by 100 in a
  service or repository. Format to dollars only at the display boundary.
- **No `fastapi` import inside `services/`.** A service that needs to signal
  failure raises a domain error from `errors.py` -- not `HTTPException`.
- **No ORM query primitive outside `db/repositories/`.** Raw SQL, `select(`,
  `update(`, and `delete(` appear only in repository files.
- **No Pydantic outside `api/schemas/`.** Pydantic models are the HTTP
  boundary; services and repositories use SQLAlchemy models directly.
- **Ask, don't invent.** If a feature/ticket is ambiguous about which files to
  touch, stop and ask a clarifying question. Do not infer scope by adding new
  files or modules (this is a recurring failure mode).
- **mypy strict + no bare `# type: ignore`.** Every suppression must carry an
  error code -- `# type: ignore[arg-type]` -- and a justification.
- **NumPy-style docstrings on every module, class, and public function.**
  Enforced by ruff `D`. This exists because most of this code is written by
  agents: enforced docstrings make generated code self-describing.

## Domain rules (from the manifest -- treat as fixed)

- Order status is linear: `placed -> preparing -> ready -> delivered`;
  `cancelled` reachable from any non-terminal state. **No backtracking.**
- Customers identified by email address (not phone number).
- Prices are stored as `base_price_cents` on `Pizza` and `unit_price_cents` on
  `OrderItem`. Money flows as cents through code; dollar formatting only in
  the display layer.
- API routes: `/v1/<resource>`. Route handlers stay thin; logic goes in
  `services/` and `db/repositories/`.
- Layer dependency direction: `db/models/` <- `db/repositories/` <- `services/` <- `api/routers/`. One way only.
- MVP constraints: no payments, no SMS/push, no multi-location, no external
  auth, must run with `make install && make run` and nothing else.

## Intended structure (per manifest -- mostly built)

```
src/fired_up_pizza/
  db/
    models/         # SQLAlchemy models (one per entity)
    repositories/   # Repository classes (one per entity)
  services/         # Business logic (one per aggregate)
  api/
    routers/        # FastAPI route handlers
    schemas/        # Pydantic request/response models
    providers.py    # FastAPI Depends wiring
    app.py          # create_app() factory
  client/           # Hand-written SDK (see also)
  migrations/       # Alembic versions
tests/
  unit/
  integration/
  system/
  ui/
```

## Naming Conventions

| Thing | Convention | Example |
|---|---|---|
| Python modules | `snake_case.py` | `loyalty_service.py` |
| SQLAlchemy models | PascalCase, one per file | `loyalty.py` containing `LoyaltyAccount` |
| Test files | `tests/<tier>/test_<module>.py` | `tests/unit/test_loyalty_service.py` |
| Feature branches | `<slug>-<feature>` | `loyalty-points-storage` |
| Architecture docs | `docs/architecture/<slug>.md` | `docs/architecture/loyalty-points-storage.md` |
| Vault ADRs | `vault/Decisions/ADR-NNN-Descriptive-Title.md` | `ADR-001-Retire-Claude-Md-Duplicate.md` |
| Vault sessions | `vault/Sessions/YYYY-MM-DD-topic.md` | `2026-08-17-governance-enrichment.md` |
| Vault concepts | `vault/Concepts/CON-NNN-Descriptive-Title.md` | `CON-002-Order-Lifecycle-State-Machine.md` |
| Vault patterns | `vault/Patterns/PAT-NNN-Descriptive-Title.md` | `PAT-002-Parameterized-SQL-Only.md` |
| Vault discoveries | `vault/Discoveries/DISC-NNN-Descriptive-Title.md` | `DISC-001-Source-Tree-Is-Scaffold-Only.md` |
| Vault reference | `vault/Reference/REF-NNN-Descriptive-Title.md` | `REF-001-Tech-Stack.md` |

Cross-references (README links, manifest section pointers) MUST be updated in
the same change that moves or renames a file.

## Commits

- Feature branches only, never commit directly to `main`.
- Conventional commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`,
  `chore:`.
- **Commit only when explicitly asked.** Do not commit or push on your own
  initiative.
- Constitution amendments are committed separately, with the message format
  `docs: amend constitution to vX.Y.Z (description)`.

## Memory Vault

`vault/` is this project's derived knowledge base. It holds six note types,
per constitution Article VI and
`vault/Decisions/ADR-004-Expand-Vault-To-Six-Note-Types.md`. Start at
`vault/index.md`.

| Directory | Filename | `type:` | Holds |
|---|---|---|---|
| `Decisions/` | `ADR-NNN-Title.md` | `decision` | A choice made between alternatives, with reasons |
| `Sessions/` | `YYYY-MM-DD-topic.md` | `session` | Append-only work-round summary |
| `Concepts/` | `CON-NNN-Title.md` | `concept` | A thing this project has a name for |
| `Patterns/` | `PAT-NNN-Title.md` | `pattern` | An enforced practice + the failure it prevents |
| `Discoveries/` | `DISC-NNN-Title.md` | `discovery` | A gap, drift, or conflict found in the repo |
| `Reference/` | `REF-NNN-Title.md` | `reference` | A table mirrored from a source file |

Rules that matter:

- **The vault is derived, never authoritative.** `docs/PROJECT_MANIFEST.md`
  and the constitution outrank every note here. If a note and its source
  disagree, the source wins and the note is the bug. Never edit a `docs/`
  file to match a vault note.
- Required frontmatter on every note: `title`, `type`, `tags`, `created`,
  `updated`, and `sources` (the repo-relative paths every claim traces to; an
  empty `sources` list makes the note invalid). Tags come from
  `vault/_meta/tags.md` and must include the note's own type tag.
- Notes start at `status: draft`, `source: agent`. An agent may self-promote
  to `reviewed` after verifying its own claims; only a human sets
  `canonical`.
- **Nothing is invented.** Mark gaps `> [!question] UNDOCUMENTED`, disagreeing
  sources `> [!attention] CONFLICT` with both sides quoted, and outdated notes
  `> [!warning] STALE`. Never resolve a conflict silently.
- **`DECISIONS.md` is frozen** -- its 2026-04-07 through 2026-04-10 entries
  are historical record only. Do not add new entries there; write an ADR.

Write a note when a decision is made with stated reasons, when a work round
concludes, or when you find drift or a conflict worth not rediscovering. Don't
write one for routine mechanical work -- git history covers that. See
constitution Article VI for the full rule set.

## Quick Reference

```bash
# Install and run (the only setup this project needs)
make install && make run

# Before committing
make pr-ready

# Run tests
make test
make test-unit
make test-integration

# Database
make db-upgrade
make db-revision MESSAGE="description of migration"
```

## Known Open Items

- The `docs/` pipeline artifacts for the loyalty-points feature are **specimen
  output**, not a record of executed work. See the "What Is Real vs Illustrative"
  table in `README.md` and `vault/Discoveries/DISC-002`. The loyalty rule itself
  *is* implemented in `services/loyalty_service.py`; the review, gate, run report,
  and retrospective describing it are illustrative.
- `tests/system/` and `tests/ui/` skip unless a container stack is running. They
  are wired and correct, but a machine with no Docker will report them skipped
  rather than passed.

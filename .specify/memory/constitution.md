<!--
Sync Impact Report (v2.0.0 → v2.1.0)
=====================================
Version change: 2.0.0 → 2.1.0 (MINOR — materially expanded guidance)
Rationale: The project's tech stack was rebuilt from React/TypeScript/Vite/
  Tailwind/Express/better-sqlite3/Vitest to Python 3.11+ / FastAPI /
  SQLAlchemy 2.0 async / Alembic / Pydantic v2 / pytest. The constitution's
  Technology & Domain Constraints, Articles II, III, IV, V, and Development
  Workflow section all referenced the old stack and were updated to reflect
  the new one. See the project's AGENTS.md and docs/PROJECT_MANIFEST.md for
  the current stack table.
Modified principles:
  - II. Type & Style Discipline — TypeScript/React/Tailwind rules replaced with
    mypy strict, ruff, black, isort, layer-boundary, and NumPy-docstring rules.
  - III. Monetary & Data Integrity — better-sqlite3 parameterized-SQL rule
    replaced with SQLAlchemy 2.0 async ORM rule; phone-number rule replaced
    with email-address rule.
  - IV. Quality Gates Before Merge — npm/lint/test/build ladder replaced with
    make format/lint/typecheck/security/test ladder.
  - V. Minimal Surface Area — npm install && npm run dev replaced with
    make install && make run.
  - Technology & Domain Constraints — full stack table rewritten.
  - Development Workflow — kebab-case/React naming replaced with
    snake_case/layer-based naming; server paths updated.
Added sections: none
Removed sections: none
Templates / docs propagated:
  - ✅ docs/PROJECT_MANIFEST.md — full rewrite to ENGINEERING_STANDARD.md template
  - ✅ docs/PROJECT_OVERVIEW.md — languages/frameworks updated
  - ✅ docs/SOFTWARE_FACTORY_MANIFEST.md — tech stack, agent prompts, quality gates updated
  - ✅ AGENTS.md — commands, conventions, structure, known open items updated
  - ✅ README.md — quickstart, artifact layout, reference deliverables updated
  - ✅ All loyalty-points example artifacts — re-grounded for Python/FastAPI
  - ✅ docs/factory-wiring.md, docs/gates/, docs/feedback/, feedback-loops/ — updated
  - ✅ factory-run-report.md, workflow-card.md, tickets.md — updated
  - ✅ vault/ — no changes needed (historical records document the old stack)
  - ⚠ .opencode/commands/ — no changes needed (system command templates)
Follow-up TODOs: none.
-->

<!--
Sync Impact Report (v1.2.0 → v2.0.0)
=====================================
Version change: 1.2.0 → 2.0.0 (MAJOR — backward-incompatible principle
  redefinition)
Rationale: Article I enumerated a six-stage pipeline with specific artifact
  paths and declared it NON-NEGOTIABLE. Verification against the factory that
  actually operates on this repository (`packs/lessons/C1`, referenced by
  README.md) showed the enumeration was wrong on six of seven counts: the real
  pack has SEVEN agents (planner, architect, designer, builder, validator,
  reviewer, release-gate), and its `mol-release-delivery` formula writes
  `docs/architecture/<slug>.md`, `docs/designs/<slug>.md`,
  `docs/validation/<slug>.md`, `docs/reviews/<slug>.md`, and
  `docs/releases/<slug>.md` — without the `NNNN-`, `-spec`, `-review`, or
  `-gate` affixes this constitution required, and including a Validator stage
  this constitution did not contain at all. Only the Planner path matched.
  A Reviewer enforcing the prior Article I would have rejected compliant output.
  This is MAJOR rather than MINOR because artifacts valid under the old rule
  (e.g. `<slug>-spec.md`) are non-compliant under the new one.
  See `vault/Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md`
  and `vault/Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md`.
Modified principles:
  - I. Manifest-Driven Pipeline — six-stage prose enumeration replaced with a
    seven-stage table matching the C1 pack; Coder → Builder, Deployer →
    Release gate, Validator added; artifact affixes dropped.
Added sections: none
Removed sections: none
Templates / docs propagated:
  - ✅ docs/PROJECT_MANIFEST.md — Task Inputs table rewritten to seven stages
  - ✅ docs/SOFTWARE_FACTORY_MANIFEST.md — Pipeline Sequence, Quality Gates,
    Human Gates, Orchestrator Configuration, prompt seeds updated
  - ✅ AGENTS.md — stage list and Naming Conventions updated
  - ✅ docs/formula/loyalty-points-graph.yaml — validate stage added, paths fixed
  - ✅ vault/Decisions/ADR-017 — created; supersedes ADR-015's path choice
  - ✅ vault/Discoveries/DISC-010, DISC-014, DISC-016 — framing corrected
  - ⚠ Existing loyalty artifacts keep their `-spec`/`-review`/`-gate` filenames:
    they are hand-written specimens (DISC-002), and per the precedent set in
    ADR-015 backward-looking records are not rewritten to match a
    forward-looking convention.
Follow-up TODOs: none.
-->
<!--
Sync Impact Report (v1.1.1 → v1.2.0)
=====================================
Version change: 1.1.1 → 1.2.0 (MINOR — materially expanded guidance)
Rationale: The project owner directed that the vault subsume all existing repo
  content — documentation, code, concepts, and patterns — not only decisions
  made from this point forward. Article VI's two record types (Decisions,
  Sessions) could not hold that content without misfiling it: the order status
  state machine, the cents convention, and the review severity scale are
  concepts, enforced patterns, and reference tables, not choices between
  alternatives. A repo survey also surfaced gap/drift/conflict findings —
  three competing pipeline artifact-path schemes, a documented `npm run
  type-check` script that does not exist in package.json, absent build config
  files — which Article VI already required be marked as CONFLICT but gave no
  note type to be marked in. See
  `vault/Decisions/ADR-004-Expand-Vault-To-Six-Note-Types.md`, which
  supersedes ADR-002's minimal-vault shape.
Modified principles:
  - VI. Durable Project Memory — "Two record types" bullet replaced with six
    record types (Decisions, Sessions, Concepts, Patterns, Discoveries,
    Reference); `sources` added to required frontmatter; a new bullet added
    stating that vault notes are derived and that originals under `docs/`
    remain authoritative.
Added sections: none
Removed sections: none
Templates / docs propagated:
  - ✅ vault/_meta/tags.md — split into note-type and subject tag tables; new tags added
  - ✅ vault/Decisions/ADR-004 — created, records and bounds the expansion
  - ✅ vault/Decisions/ADR-002 — superseded notice extended to cover note-type shape
  - ✅ vault/index.md — rewritten as a full map of contents over six directories
  - ✅ AGENTS.md — Memory Vault and Naming Conventions sections updated
  - ⚠ docs/PROJECT_MANIFEST.md — no change needed (this amendment adds no
    principle that duplicates or overrides a manifest section; Article I's
    "single source of truth" status is explicitly preserved)
Follow-up TODOs: none.
-->
<!--
Sync Impact Report (v1.1.0 → v1.1.1)
=====================================
Version change: 1.1.0 → 1.1.1 (PATCH — scope correction, no new principle)
Rationale: Article VI's "Division of labor with DECISIONS.md" bullet, added
  hours earlier in v1.1.0, was overridden the same day: the project owner
  directed that all decisions — prompt corrections and broader
  governance/architecture calls alike — live only in `vault/Decisions/`.
  `DECISIONS.md` is now frozen (historical record of the 2026-04-07 through
  2026-04-10 L1 entries only; no new entries). See
  `vault/Decisions/ADR-003-Consolidate-Decisions-Into-Vault.md`, which
  supersedes ADR-002's original two-tier reasoning.
Modified principles:
  - VI. Durable Project Memory — "Division of labor with DECISIONS.md" bullet
    rewritten: DECISIONS.md is frozen/historical, not an ongoing second tier.
Added sections: none
Removed sections: none
Templates / docs propagated:
  - ✅ AGENTS.md — Memory Vault section rewritten to single-tier model
  - ✅ DECISIONS.md — freeze notice added
  - ✅ vault/index.md — updated to list ADR-003 and note the frozen log
  - ✅ vault/Decisions/ADR-002 — marked superseded by ADR-003 (not rewritten)
Follow-up TODOs: none.
-->
<!--
Sync Impact Report (v1.0.0 → v1.1.0)
=====================================
Version change: 1.0.0 → 1.1.0

Rationale: A governance-enrichment pass (2026-08-17) compared this constitution
against `AGENTS.md`, `DECISIONS.md`, and the sibling factory repos in the
software-factory-intensive ecosystem and found four gaps between what this
repository documents and what it actually enforces:

1. The Governance section named `CLAUDE.md` as the day-to-day operational
   file the constitution is the higher authority over. In practice `AGENTS.md`
   had become the real, maintained, more detailed operational file, while
   `CLAUDE.md` staled to a 28-line stub duplicating a subset of it — two
   sources of truth for one job.
2. Article II omitted two rules already enforced via `AGENTS.md` but never
   made constitutional: `noUncheckedIndexedAccess` handling, and no external
   state manager.
3. Article IV listed the required quality gates but not their run order;
   `AGENTS.md` states the order (`lint` → `test` → `build`) and the reason
   (`build` runs `tsc`, so it doubles as the typecheck gate) but the
   constitution — the higher authority — did not.
4. No file recorded governance or architecture reasoning broader than a
   single `CLAUDE.md`/`AGENTS.md` prompt correction. `DECISIONS.md` is
   explicitly scoped to that narrower job by its own header. The decision to
   fix gap (1) above had no home until this amendment created one.

Modified principles:
  - II. Type & Style Discipline — added `noUncheckedIndexedAccess` handling
    requirement and the no-external-state-manager rule (both already
    enforced via AGENTS.md; now constitutional).
  - IV. Quality Gates Before Merge — added the required verification order
    (lint → test → build) with rationale.

Added sections:
  - VI. Durable Project Memory — a minimal vault (`vault/Decisions/`,
    `vault/Sessions/`) for governance and architecture decisions broader
    than a single prompt correction, distinct from `DECISIONS.md`'s
    narrower CLAUDE.md/AGENTS.md-changelog scope.

Removed sections: none

Governance section: corrected to name `AGENTS.md` — not `CLAUDE.md` — as the
day-to-day operational file this constitution is the higher authority over.
`CLAUDE.md` is now a symlink to `AGENTS.md` rather than a second, divergent
copy.

Templates / docs propagated:
  - ✅ AGENTS.md — restructured and expanded (Where Truth Lives table,
    Naming Conventions, Commits, Memory Vault section, Quick Reference block)
  - ✅ CLAUDE.md — content replaced with a symlink to AGENTS.md
  - ✅ vault/ — created: index.md, _meta/tags.md, Decisions/ADR-001,
    Decisions/ADR-002, Sessions/2026-08-17 note
  - ✅ DECISIONS.md — scope note added clarifying the boundary with
    vault/Decisions/; historical entries unchanged
  - ⚠ .specify/templates/plan-template.md — no change needed (Constitution
    Check gate is already generic; references this file directly)
  - ⚠ docs/PROJECT_MANIFEST.md — no change needed (this amendment adds no
    principle that duplicates or overrides a manifest section)
  - ⚠ README.md — no change needed (no constitution references)

Follow-up TODOs: none.
-->

# Fired Up Pizza Constitution

## Core Principles

### I. Manifest-Driven Pipeline (NON-NEGOTIABLE)

`docs/PROJECT_MANIFEST.md` is the single source of truth for tech stack, domain
model, conventions, review standards, and release criteria. Every agent stage
MUST read the manifest sections relevant to its role before acting, per the
Task Inputs table. Features flow through **seven** stages, each writing a
committed artifact before the next begins:

| Stage | Agent | Writes |
|---|---|---|
| 1 | Planner | `docs/plans/<slug>.md` |
| 2 | Architect | `docs/architecture/<slug>.md` |
| 3 | Designer | `docs/designs/<slug>.md` |
| 4 | Builder | `src/` plus tests, committed on a feature branch |
| 5 | Validator | `docs/validation/<slug>.md` |
| 6 | Reviewer | `docs/reviews/<slug>.md` |
| 7 | Release gate | `docs/releases/<slug>.md` |

These stage names and paths are those of the factory that actually operates on
this repository, `packs/lessons/C1` — its seven agents and its
`mol-release-delivery` formula. Where this repository's own documents previously
described a six-stage pipeline (Coder and Deployer, with `NNNN-`, `-spec`,
`-review`, and `-gate` affixes), those descriptions were wrong and have been
corrected; see
`vault/Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md`.
No stage may skip its input artifact or invent scope beyond it. Agent behavior
changes MUST go through config files (`AGENTS.md`, agent prompts, the
manifest) — never through ad-hoc re-prompting of a running agent.

**Rationale**: File-based handoffs make each stage's decisions inspectable and
reproducible across factory runs. Ad-hoc re-prompting produces behavior that
disappears the next time the same prompt is sent; only committed config
changes persist.

### II. Type & Style Discipline

mypy strict mode is required project-wide; every suppression MUST carry an
error code (`# type: ignore[arg-type]`) and a justification. `Any` is
permitted only with an inline justification. Layer boundaries are enforced:
no `fastapi` import inside `services/`, no ORM query primitive outside
`db/repositories/`, no Pydantic model outside `api/schemas/`. NumPy-style
docstrings are required on every module, class, and public function (enforced
by ruff `D`). Code is formatted by black + isort (line length 88) and linted
by ruff.

**Rationale**: A single typing and formatting discipline keeps a small codebase
maintainable across many independent agent-driven changes, and catches
category errors (e.g., treating a price as a float, an out-of-bounds access)
at type-check time rather than at runtime in front of a customer.

### III. Monetary & Data Integrity (NON-NEGOTIABLE)

Prices are stored and manipulated as integer cents everywhere in code. They
are converted to a dollar display string only at the display boundary -- never
divide by 100 in a service or repository. Order pricing is recorded as
`unit_price_cents` on `OrderItem` at order placement. All database access
uses SQLAlchemy 2.0 async ORM queries; raw SQL and string-interpolated queries
are forbidden. Customer email addresses MUST NOT appear in client logs or
error messages.

**Rationale**: Money and customer PII are the two categories of bug this
project cannot tolerate — silent price corruption and SQL injection are both
irreversible-in-production classes of failure. These rules encode fixes for
mistakes that have already recurred in this project's history (see
`DECISIONS.md`).

### IV. Quality Gates Before Merge (NON-NEGOTIABLE)

All work happens on feature branches (`<slug>-<feature>`); never commit
directly to `main`. Commits follow Conventional Commits (`feat:`, `fix:`,
`docs:`, `refactor:`, `test:`, `chore:`). Verification runs in a fixed order --
`make format` -> `make lint` -> `make typecheck` -> `make security` -> `make test`
-- cheapest and fastest-feedback check first. Before a branch is eligible for
release: the ordered verification ladder passes on a clean checkout, the app
boots via `make install && make run` with zero extra setup steps, and a
Reviewer report exists in `docs/reviews/` containing no `High` severity
findings. A Designer spec for the feature must be committed to `docs/designs/`
before the release gate can pass.

**Rationale**: These are exactly the checks in `docs/PROJECT_MANIFEST.md`'s
Release Criteria — restating them here makes them constitutional, not just
documentation, so no pipeline stage can rationalize skipping one or running
them out of order to get a faster false-green.

### V. Minimal Surface Area

The MVP runs on a single machine with `make install && make run` and no
other setup. New work MUST NOT introduce: online payment processing, SMS/push
notifications, multi-location support, an external auth provider, an external
database server, real-time infrastructure (websockets/SSE), or container/cloud
deployment tooling -- unless the manifest's Constraints section is first
amended to lift that specific restriction. When a feature request or bead is
ambiguous about scope or which files to touch, the agent MUST stop and ask a
clarifying question rather than inferring scope by inventing new files or
components.

**Rationale**: Every constraint here was a deliberate trade-off recorded in
the manifest to keep the app runnable by one person with zero infrastructure.
"Ask, don't invent" is a lesson already paid for in this project (see
`DECISIONS.md`, 2026-04-08 entry) — inferred scope is a recurring failure mode
for agent-driven development.

### VI. Durable Project Memory

Maintainer reasoning behind a decision MUST outlive the agent session that
made it. `vault/` is that record, scaled to this project's size — not the
curriculum repo's ceremony.

- **Six record types.** Each lives in its own directory with its own filename
  pattern and `type:` value:
  - `vault/Decisions/ADR-NNN-Descriptive-Title.md` (`decision`) — a choice
    made between alternatives, with stated reasons.
  - `vault/Sessions/YYYY-MM-DD-topic.md` (`session`) — a work-round summary,
    append-only.
  - `vault/Concepts/CON-NNN-Descriptive-Title.md` (`concept`) — a thing this
    project has a name for and reasons about.
  - `vault/Patterns/PAT-NNN-Descriptive-Title.md` (`pattern`) — an enforced
    way of doing something, stated together with the failure it prevents.
  - `vault/Discoveries/DISC-NNN-Descriptive-Title.md` (`discovery`) — a gap,
    drift, or conflict actually found in this repo.
  - `vault/Reference/REF-NNN-Descriptive-Title.md` (`reference`) — a table or
    list mirrored from a source file, naming the file it mirrors.
- **Vault notes are derived; originals stay authoritative.**
  `docs/PROJECT_MANIFEST.md` remains the single source of truth per Article I
  and this constitution remains supreme. A vault note cites and links its
  sources and MUST NOT be treated as a replacement for them; where a note and
  its source disagree, the source wins and the note is a defect to be fixed.
  Subsuming content into the vault MUST NOT modify, freeze, or delete the
  original file.
- **`DECISIONS.md` is frozen.** Its 2026-04-07 through 2026-04-10 entries
  remain as an accurate historical record of the L1 calibration slings. No
  new entries are added there. Every decision from this point forward —
  prompt correction or architecture/governance call alike — is recorded as
  an ADR in `vault/Decisions/`; there is no second, narrower log to choose
  between.
- **Required frontmatter** on every vault note: `title`, `type`, `tags`,
  `created`, `updated` (ISO dates, `updated` bumped on every edit), and
  `sources` — a list of the repo-relative file paths every claim in the note
  traces back to. Tags MUST come from `vault/_meta/tags.md` and MUST include
  the note's own type tag; introducing a new tag requires updating that file
  first. A note with an empty `sources` list is invalid.
- **Status lifecycle.** Agent-authored notes start at `status: draft`,
  `source: agent`. An agent MAY self-promote to `reviewed` after verifying
  the note's own claims in that same session. An agent MUST NEVER set
  `canonical` — that is human-only.
- **Nothing is invented.** Every claim MUST trace to a source — a file, a
  command output, a commit, or a decision made in the recorded session.
  Genuine gaps are marked `> [!question] UNDOCUMENTED`. Disagreeing sources
  are marked `> [!attention] CONFLICT` describing both sides, not resolved
  silently. A stale note is worse than a missing one and MUST be marked
  `> [!warning] STALE` rather than left standing as if current.

**Rationale**: This project already lost governance reasoning once — the
drift between `CLAUDE.md` and `AGENTS.md` that this amendment fixes existed
because no document recorded *why* `AGENTS.md` became the operational file
while `CLAUDE.md` was left behind. A minimal vault, not the curriculum
repo's three-tier ceremony, is enough for a project this size to stop
re-losing that reasoning.

## Technology & Domain Constraints

Stack: Python 3.11+ / FastAPI, Jinja2 server-rendered templates, plain CSS +
vanilla JS (no bundler), SQLAlchemy 2.0 async ORM, SQLite for dev/test and
PostgreSQL for production, Alembic migrations, Pydantic v2, pydantic-settings,
structlog, pytest + pytest-asyncio, Playwright, ruff + black + isort + mypy +
bandit, GNU Make, Docker multi-stage. See `docs/PROJECT_MANIFEST.md` Tech Stack
for the authoritative table; this constitution does not duplicate version pins.

Domain model rules that code MUST match (see manifest Domain Model):

- Order status transitions are linear only: `placed -> preparing -> ready ->
  delivered`. `cancelled` is reachable from any non-terminal state.
  Backtracking (e.g. `ready -> preparing`) is out of scope -- staff cancel and
  re-create instead.
- Customers are identified by `customer_id` (FK to `customers.id`), keyed by
  email address.
- API routes follow `/v1/<resource>` (e.g. `/v1/orders`).

## Development Workflow

- File naming: `snake_case.py` for modules; one model per file, one repository
  per entity, one router per resource. Test files live in `tests/<tier>/test_<module>.py`.
- Review findings use the manifest's severity scale (Low / Medium / High);
  spec compliance, style, and security checks in
  `docs/PROJECT_MANIFEST.md` Review Standards are the Reviewer stage's
  checklist and MUST be applied verbatim, not reinterpreted per-feature.
  Every shipped behavior must map to a bullet in the Designer's spec -- no
  scope creep without an updated spec.
- API route handlers stay thin; business logic lives in `services/` and
  `db/repositories/`.
- Complexity that violates a principle above (e.g., an added external
  service, a cached price field) MUST be justified in the plan's Complexity
  Tracking table with the specific need and why the simpler alternative was
  rejected — silent violations are a review-blocking finding.

## Governance

This constitution supersedes ad-hoc conventions and any single agent's
in-session assumptions; where it and `docs/PROJECT_MANIFEST.md` overlap
(tech stack details, review/release checklists), the manifest remains the
detailed source and this document states the non-negotiable principle. Where
they conflict, this constitution's principles govern until the manifest is
amended to match.

Amendments are made by editing this file directly (not by re-prompting an
agent), following the same review discipline as code: on a feature branch,
via a `docs:` conventional commit, describing the specific principle changed
and why. Version bumps follow semantic versioning: MAJOR for backward
incompatible principle removal/redefinition, MINOR for a new principle or
materially expanded guidance, PATCH for wording/clarification fixes. Any
amendment that changes a principle referenced by `docs/PROJECT_MANIFEST.md`
MUST update the manifest in the same change.

The Reviewer stage MUST verify compliance with this constitution as part of
every `docs/reviews/<slug>-review.md` report, in addition to the manifest's
Review Standards. Use `AGENTS.md` for day-to-day agent-runtime guidance; this
constitution is the higher-level authority `AGENTS.md` must not contradict.
`CLAUDE.md` is a symlink to `AGENTS.md`, kept only so Claude Code's default
entry point resolves to the same content — it MUST NOT be replaced with a
second, hand-maintained copy.

**Version**: 2.1.0 | **Ratified**: 2026-08-17 | **Last Amended**: 2026-08-17

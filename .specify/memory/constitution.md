<!--
Sync Impact Report
==================
Version change: (none) → 1.0.0
Rationale: Initial ratification. No prior constitution existed (template was unfilled).
MAJOR bump per semver policy for first concrete governance baseline.

Modified principles: n/a (initial set)

Added sections:
- Core Principles I–V (Manifest-Driven Pipeline, Type & Style Discipline,
  Monetary & Data Integrity, Quality Gates Before Merge, Minimal Surface Area)
- Technology & Domain Constraints
- Development Workflow
- Governance

Removed sections: none

Templates requiring updates:
- .specify/templates/plan-template.md — ✅ no change needed (Constitution Check
  gate is already generic; references this file directly)
- .specify/templates/spec-template.md — ✅ no change needed (no principle-specific
  language to reconcile)
- .specify/templates/tasks-template.md — ✅ no change needed (task categorization
  is domain-agnostic; project-specific paths already come from PROJECT_MANIFEST.md)
- .specify/templates/checklist-template.md — ✅ no change needed (generic)
- CLAUDE.md — ✅ no change needed (already aligned; this constitution formalizes
  its existing rules rather than superseding them)
- README.md — ✅ no change needed (no constitution references)

Follow-up TODOs: none. RATIFICATION_DATE set to the date of this initial adoption
since no earlier ratification record exists in the repo.
-->

# Fired Up Pizza Constitution

## Core Principles

### I. Manifest-Driven Pipeline (NON-NEGOTIABLE)

`docs/PROJECT_MANIFEST.md` is the single source of truth for tech stack, domain
model, conventions, review standards, and release criteria. Every agent stage
MUST read the manifest sections relevant to its role before acting, per the
Task Inputs table. Features flow through six committed-file handoffs — Planner
(`docs/plans/<slug>.md`) → Architect (`docs/architecture/NNNN-<slug>.md`) →
Designer (`docs/designs/<slug>-spec.md`) → Coder (`src/`) → Reviewer
(`docs/reviews/<slug>-review.md`) → Deployer (`docs/releases/<slug>-gate.md`).
No stage may skip its input artifact or invent scope beyond it. Agent behavior
changes MUST go through config files (`CLAUDE.md`, agent prompts, the
manifest) — never through ad-hoc re-prompting of a running agent.

**Rationale**: File-based handoffs make each stage's decisions inspectable and
reproducible across factory runs. Ad-hoc re-prompting produces behavior that
disappears the next time the same prompt is sent; only committed config
changes persist.

### II. Type & Style Discipline

TypeScript strict mode is required project-wide; `any` is permitted only with
an inline justification comment. React components are functional and
hooks-based — no class components. Styling uses Tailwind utility classes
exclusively; no inline `style={}` attributes. If a needed utility does not
exist, extend `tailwind.config.ts` rather than inlining a style.

**Rationale**: A single styling and typing discipline keeps a small codebase
maintainable across many independent agent-driven changes, and catches
category errors (e.g., treating a price as a float) at compile time.

### III. Monetary & Data Integrity (NON-NEGOTIABLE)

Prices are stored and manipulated as integer cents everywhere in code. They
are converted to a dollar display string only at the render boundary, using
the project's `formatCents` helper — `parseFloat` MUST NOT be called on a
price field. Order pricing is recomputed from `MenuItem` + `Topping` at
display time; unit prices are never cached on `OrderItem`. All SQL access
uses `better-sqlite3`'s parameterized form (`db.prepare('... WHERE x = ?').all(x)`);
string-interpolated or string-concatenated queries are forbidden, including in
helpers. Dynamic column/table names must go through an explicit allow-list
lookup, never string concatenation. Phone numbers are normalized and validated
before being used as customer identity, and MUST NOT appear in client logs or
error messages.

**Rationale**: Money and customer PII are the two categories of bug this
project cannot tolerate — silent price corruption and SQL injection are both
irreversible-in-production classes of failure. These rules encode fixes for
mistakes that have already recurred in this project's history (see
`DECISIONS.md`).

### IV. Quality Gates Before Merge (NON-NEGOTIABLE)

All work happens on feature branches (`<slug>-<feature>`); never commit
directly to `main`. Commits follow Conventional Commits (`feat:`, `fix:`,
`docs:`, `refactor:`, `test:`, `chore:`). Before a branch is eligible for
release: `vitest` suite passes on a clean checkout, `tsc --noEmit` passes with
strict mode enabled, ESLint reports no errors, the app boots via
`npm install && npm run dev` with zero extra setup steps, and a Reviewer
report exists in `docs/reviews/` containing no `High` severity findings. A
Designer spec for the feature must be committed to `docs/designs/` before the
release gate can pass.

**Rationale**: These are exactly the checks in `docs/PROJECT_MANIFEST.md`'s
Release Criteria — restating them here makes them constitutional, not just
documentation, so no pipeline stage can rationalize skipping one.

### V. Minimal Surface Area

The MVP runs on a single machine with `npm install && npm run dev` and no
other setup. New work MUST NOT introduce: online payment processing, SMS/push
notifications, multi-location support, an external auth provider, an external
database server, real-time infrastructure (websockets/SSE), or container/cloud
deployment tooling — unless the manifest's Constraints section is first
amended to lift that specific restriction. When a feature request or bead is
ambiguous about scope or which files to touch, the agent MUST stop and ask a
clarifying question rather than inferring scope by inventing new files or
components.

**Rationale**: Every constraint here was a deliberate trade-off recorded in
the manifest to keep the app runnable by one person with zero infrastructure.
"Ask, don't invent" is a lesson already paid for in this project (see
`DECISIONS.md`, 2026-04-08 entry) — inferred scope is a recurring failure mode
for agent-driven development.

## Technology & Domain Constraints

Stack: React 18 + TypeScript (Vite), Tailwind CSS, React hooks + Context (no
external state manager), React Router v6, Node.js + Express REST API, SQLite
via `better-sqlite3`, Vitest + React Testing Library, ESLint + Prettier. See
`docs/PROJECT_MANIFEST.md` § Tech Stack for the authoritative table; this
constitution does not duplicate version pins.

Domain model rules that code MUST match (see manifest § Domain Model):

- Order status transitions are linear only: `placed → preparing → ready →
  delivered`. `cancelled` is reachable from any non-terminal state.
  Backtracking (e.g. `ready → preparing`) is out of scope — staff cancel and
  re-create instead.
- `Customer` and `Staff` are not separate entities for the MVP; a customer is
  identified solely by phone number, and staff access is role-only.
- API routes follow `/api/v1/<resource>` (e.g. `/api/v1/orders`).

## Development Workflow

- File naming: kebab-case for non-component files, PascalCase for React
  components; test files are co-located with `.test.ts` / `.test.tsx` suffix.
- Review findings use the manifest's severity scale (Low / Medium / High);
  spec compliance, style, and security checks in
  `docs/PROJECT_MANIFEST.md` § Review Standards are the Reviewer stage's
  checklist and MUST be applied verbatim, not reinterpreted per-feature.
  Every shipped behavior must map to a bullet in the Designer's spec — no
  scope creep without an updated spec.
- API route handlers stay thin; business logic lives in `src/server/lib/` or
  `src/server/db/`.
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
Review Standards. Use `CLAUDE.md` for day-to-day agent-runtime guidance; this
constitution is the higher-level authority `CLAUDE.md` must not contradict.

**Version**: 1.0.0 | **Ratified**: 2026-08-17 | **Last Amended**: 2026-08-17
</content>

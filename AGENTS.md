# AGENTS.md — Fired Up Pizza

**Last updated**: 2026-08-17

This file is operational; `.specify/memory/constitution.md` (v1.1.1) is
normative. Where the two conflict, the constitution wins and this file MUST
be updated. `CLAUDE.md` is a symlink to this file — edit `AGENTS.md`, never
recreate `CLAUDE.md` as a second copy.

## What this repo is

Reference project for a 6-agent software factory. It is a greenfield pizza
ordering app, but the source tree is currently a **scaffold** — `src/main.tsx`
is the only code file. The real content is `docs/PROJECT_MANIFEST.md` (single
source of truth) plus two files at the repo root: `tickets.md` (backlog) and
`DECISIONS.md` (frozen log of recurring agent mistakes and the rules added for
them). Note the paths: neither `tickets.md` nor `DECISIONS.md` lives under
`docs/`.

An OpenCode agent here is a stand-in for one of the seven factory stages
(Planner → Architect → Designer → Builder → Validator → Reviewer → Release
gate). Each stage reads its inputs from the repo and writes its output as a
committed file:

- Planner → `docs/plans/<slug>.md`
- Architect → `docs/architecture/<slug>.md`
- Designer → `docs/designs/<slug>.md`
- Builder → `src/` implementation plus tests, committed
- Validator → `docs/validation/<slug>.md`
- Reviewer → `docs/reviews/<slug>.md`
- Release gate → `docs/releases/<slug>.md`

These are the stages and paths of `packs/lessons/C1`, the factory that actually
operates on this repo. This file previously listed six stages with `NNNN-`,
`-spec`, `-review`, and `-gate` affixes that the factory does not use; see
`vault/Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md`.

Read `docs/PROJECT_MANIFEST.md` **before** any work — it defines tech stack,
domain model, conventions, review standards, and release criteria. When docs
and code disagree, the docs are authoritative for now (this is an input
project meant to be operated on by the capstone factory, not a mature
codebase).

## Where Truth Lives

| Source | What it holds |
|---|---|
| `.specify/memory/constitution.md` | **Supreme.** 6 articles — non-negotiable principles, tech/domain constraints, workflow, governance |
| `AGENTS.md` (this file) | Operational guidance for agent sessions; defers to the constitution |
| `docs/PROJECT_MANIFEST.md` | Tech stack, domain model, conventions, review standards, release criteria — the manifest the constitution's Article I points at |
| `tickets.md` (repo root) | Backlog — the unit of work a Planner picks up |
| `DECISIONS.md` | **Frozen.** Historical L1 decision log (2026-04-07 to 2026-04-10) only — no new entries, see Memory Vault below |
| `vault/` | **Derived knowledge base.** Six note types — decisions, sessions, concepts, patterns, discoveries, reference (Article VI). Cites the sources above; never overrides them |
| `docs/plans/`, `docs/architecture/`, `docs/designs/`, `docs/reviews/`, `docs/releases/` | Per-stage committed handoff artifacts (Article I) |

## Commands

```sh
npm run dev         # vite dev server (only way to run the app)
npm run test        # vitest run (single pass, no watch)
npm run test:watch  # vitest watch
npm run lint        # eslint src/ --ext .ts,.tsx
npm run format      # prettier --write src/
npm run build       # tsc && vite build
```

Verification order matters: **`npm run lint` → `npm test` → `npm run build`**.
The build runs `tsc` first, so it is also the typecheck gate. There is no
separate `type-check` script (some docs mention one; it does not exist — use
`npm run build`). This order is constitutional (Article IV) — cheapest,
fastest-feedback check first.

## Conventions that will bite you if missed

These are documented because agents have failed on each one in the past
(`DECISIONS.md`):

- **Prices are integer cents everywhere in code.** Never call `parseFloat` on
  a price field. Format to dollars only at the render boundary using
  `formatCents(n: number): string` (defined in `src/utils/format.ts` per
  `DECISIONS.md`; note that file does not exist yet — create it when needed).
- **No inline `style={}` attributes.** Tailwind utility classes only. If a
  utility is missing, extend `tailwind.config.ts`.
- **No string-interpolated SQL.** All queries use `better-sqlite3`'s
  parameterized form: `db.prepare('SELECT ... WHERE phone = ?').all(phone)`.
  Dynamic column/table names go through an allow-list, never string concat.
- **Ask, don't invent.** If a feature/ticket is ambiguous about which files to
  touch, stop and ask a clarifying question. Do not infer scope by adding new
  files or components (this is a recurring failure mode).
- **TypeScript strict + `noUncheckedIndexedAccess`.** Array/object index
  access yields `T | undefined` — handle the undefined, don't suppress with
  `any` (allowed only with an inline justification comment).
- **No class components, no external state manager.** Functional hooks-based
  components; state via React hooks + Context.

## Domain rules (from the manifest — treat as fixed)

- Order status is linear: `placed → preparing → ready → delivered`;
  `cancelled` reachable from any non-terminal state. **No backtracking.**
- Customers identified by phone number only (no Customer/Staff entities in MVP).
- Prices recomputed from `MenuItem` + `Topping` at display time — never cache
  a `unit_price` on `OrderItem`.
- Money flows as cents through code; dollar formatting only in the display
  layer.
- API routes: `/api/v1/<resource>`. Route handlers stay thin; logic goes in
  `src/server/lib/` or `src/server/db/`.
- MVP constraints: no payments, no SMS/push, no multi-location, no external
  auth, SQLite-only, no websockets/SSE, no containers/cloud. Must run with
  `npm install && npm run dev` and nothing else.

## Intended structure (per manifest — not yet built)

```
src/
  client/     # React app (components/, pages/, hooks/, lib/)
  server/     # Express REST API (routes/, db/, lib/)
  shared/     # Types/schema shared client+server
tests/        # Vitest specs mirroring src/
```

The actual tree today is just `src/main.tsx`. Follow the intended layout
above when adding code, not the current emptiness.

## Naming Conventions

| Thing | Convention | Example |
|---|---|---|
| Non-component files | kebab-case | `menu-card.ts` |
| React components | PascalCase | `MenuCard.tsx` |
| Test files | co-located, `.test.ts`/`.test.tsx` suffix | `menu-card.test.ts` |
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
- **`DECISIONS.md` is frozen** — its 2026-04-07 through 2026-04-10 entries
  are historical record only. Do not add new entries there; write an ADR.

Write a note when a decision is made with stated reasons, when a work round
concludes, or when you find drift or a conflict worth not rediscovering. Don't
write one for routine mechanical work — git history covers that. See
constitution Article VI for the full rule set.

## Quick Reference

```bash
# Install and run (the only setup this project needs)
npm install && npm run dev

# Before committing
npm run lint && npm test && npm run build

# Format
npm run format
```

## Known Open Items

- `src/utils/format.ts` (home of `formatCents`) does not exist yet — create
  it the first time a price needs to render as a dollar string.
- `src/client/`, `src/server/`, `src/shared/`, `tests/` are the intended
  layout (see above) but are not yet built; `src/main.tsx` is still the only
  code file.

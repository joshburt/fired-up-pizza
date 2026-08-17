---
title: ADR-007 Tech Stack Selection
type: decision
tags:
  - decision
  - tooling
  - frontend
  - backend
  - testing
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - package.json
  - .specify/memory/constitution.md
---

> [!info] Backfilled record
> This ADR is a backfill written on 2026-08-17 documenting a tech stack
> that was selected from the outset and recorded in
> `docs/PROJECT_MANIFEST.md` § Tech Stack. The same stack is listed in
> `docs/PROJECT_OVERVIEW.md` §2, `docs/SOFTWARE_FACTORY_MANIFEST.md` §
> Factory Overview, and the constitution's Technology & Domain Constraints
> section. Version pins are drawn from `package.json`.

# ADR-007: Tech Stack Selection

## Context

Fired Up Pizza is a greenfield web application for a single restaurant. The
stack needed to be familiar to a broad range of agent archetypes, runnable
with zero infrastructure, and compatible with the seven-stage pipeline's
artifact handoff model. The stack was chosen at project inception and has
remained stable through all workshop and capstone runs.

## Decision

The stack is documented in `docs/PROJECT_MANIFEST.md` § Tech Stack:

| Layer    | Technology                          | Notes                                             |
|----------|-------------------------------------|---------------------------------------------------|
| Frontend | React 18 + TypeScript               | Vite build tooling                                |
| Styling  | Tailwind CSS                        | Utility-first, no component library, no inline styles |
| State    | React hooks + Context               | No external state manager                         |
| Routing  | React Router v6                     | Customer-facing + staff dashboard share routes    |
| Backend  | Node.js + Express                   | REST API                                          |
| Database | SQLite via `better-sqlite3`         | Single file, zero external DB server              |
| Testing  | Vitest + React Testing Library      | Unit + component tests                            |
| Linting  | ESLint + Prettier                   | TypeScript strict mode required                   |

`package.json` pins the following versions (exact ranges):

- **React 18**: `react ^18.3.1`, `react-dom ^18.3.1`
- **React Router v6**: `react-router-dom ^6.28.0`
- **Vite**: `vite ^6.0.1`, `@vitejs/plugin-react ^4.3.4`
- **Tailwind CSS**: `tailwindcss ^3.4.16`, `postcss ^8.4.49`,
  `autoprefixer ^10.4.20`
- **TypeScript**: `typescript ^5.7.2` (strict mode with
  `noUncheckedIndexedAccess`)
- **Express**: `express ^4.21.0`
- **better-sqlite3**: `better-sqlite3 ^11.6.0`
- **Vitest**: `vitest ^2.1.8`
- **React Testing Library**: `@testing-library/react ^16.1.0`,
  `@testing-library/jest-dom ^6.6.3`
- **ESLint**: `eslint ^9.15.0`
- **Prettier**: `prettier ^3.4.2`

> [!question] UNDOCUMENTED
> No source records why these specific technologies were chosen over their
> alternatives. The manifest states the choices but not the reasoning. The
> alternatives listed below are the author's analysis based on the
> project's stated constraints, not recovered history.

## Consequences

- **Easier**: a well-known stack that every agent archetype in the seven-stage
  pipeline has been trained on. React 18 + Vite provides fast HMR for
  iterative development. SQLite via `better-sqlite3` requires zero database
  administration. The `npm install && npm run dev` workflow matches the
  zero-setup constraint.
- **Harder**: the stack is not optimised for any specific workload. React
  Router v6's nested route model adds boilerplate for simple pages. SQLite
  will not scale past a single concurrent writer. No external state manager
  means cross-component state must be threaded through Context, which can
  become unwieldy as the component tree grows.

## Alternatives Considered

> [!info] Author analysis, not recovered history
> The alternatives below are the author's own reconstruction of plausible
> alternatives that are consistent with the project's constraints. No
> source records that these were considered or rejected.

### Alternative 1: Next.js or Create React App instead of Vite

Plausibly rejected because Next.js implies a server-rendering model that
adds complexity beyond what a single-machine Express API needs, and CRA was
already in maintenance mode when this project started. Vite provides the
simplest path to a static Vite-served SPA with a separate Express backend.

### Alternative 2: Redux or Zustand instead of React Context

Plausibly rejected as an unnecessary dependency for an app with a small
component tree. The constitution now explicitly prohibits external state
managers (Article II). The "no external state manager" rule was added
because the project's agents had been observed adding state management
libraries on their own initiative.

### Alternative 3: Postgres instead of SQLite

Rejected by the zero-setup and no-external-database-server constraints
(ADR-006). Postgres requires a running server process, user management, and
port configuration — all of which violate the "npm install && npm run dev"
requirement.

### Alternative 4: Jest instead of Vitest

Plausibly rejected because Vitest offers a Jest-compatible API with native
TypeScript support, faster execution, and better Vite integration — all
advantages for a Vite-bundled project. Jest would require additional
configuration (`ts-jest`, `jest.config.js`) that Vitest handles
automatically from the Vite config.

## Revisit Trigger

Revisit if any layer becomes a bottleneck: SQLite write contention under
concurrent orders, React Context re-render performance under a growing
component tree, or Vite's dev-server model conflicting with a future
deployment target.

## Sources

- `docs/PROJECT_MANIFEST.md` § Tech Stack — the authoritative stack table
- `package.json` — version pins for every dependency
- `.specify/memory/constitution.md` § Technology & Domain Constraints —
  constitutionalised stack summary
- `docs/PROJECT_OVERVIEW.md` §2 — languages and frameworks list
- `docs/SOFTWARE_FACTORY_MANIFEST.md` § Factory Overview — stack summary
  with pipeline context
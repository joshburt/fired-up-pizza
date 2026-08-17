---
title: PAT-003 Thin Route Handlers
type: pattern
tags:
  - pattern
  - backend
  - architecture
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - docs/designs/loyalty-points-spec.md
  - docs/reviews/loyalty-points-review.md
---

# PAT-003: Thin Route Handlers

## The pattern

Express route handlers stay thin. The manifest's Review Standards Style
section states: "API route handlers are thin; business logic lives in
`src/server/lib/` or `src/server/db/`." The constitution's Development
Workflow section repeats the same boundary.

## The failure it prevents

No recorded incident in this project's history. The rule prevents a
maintainability failure: route handlers that mix HTTP concerns (request
parsing, response formatting) with domain logic become untestable without
`supertest` or similar, and the same logic gets duplicated when a second
route needs it. The constitution's rationale is that thin handlers make
"a small codebase maintainable across many independent agent-driven changes."

## How to comply

- Parse and validate the request in the handler (or delegate to a schema).
- Call a single function from `src/server/db/` or `src/server/lib/`.
- Format the response in the handler. Do not put business logic between
  parse and format.

> [!attention] CONFLICT
> The manifest and constitution prescribe `src/server/routes/`,
> `src/server/db/`, `src/server/lib/` for server-side logic. But the
> existing pipeline artifacts (design spec, review report) use flat paths:
> `src/api/loyalty.ts`, `src/db/pointsLedger.ts`. The review report also
> references `src/api/orders.ts` -- not `src/server/routes/orders.ts`. Two
> path conventions exist in the same repo. See
> `../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md`.

## Enforcement

Reviewer style checklist: "API route handlers are thin; business logic lives
in `src/server/lib/` or `src/server/db/`" (`docs/PROJECT_MANIFEST.md`).
Nothing automated -- no code review tooling exists in the repo.

## Sources

- `docs/PROJECT_MANIFEST.md` — Review Standards, Project Structure
- `.specify/memory/constitution.md` — Development Workflow section
- `docs/designs/loyalty-points-spec.md` — API Integration (flat paths)
- `docs/reviews/loyalty-points-review.md` — Summary (flat paths)
- Related: `../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md`
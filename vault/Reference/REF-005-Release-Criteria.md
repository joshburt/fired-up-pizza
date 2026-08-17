---
title: REF-005 Release Criteria
type: reference
tags:
  - reference
  - quality-gate
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - docs/releases/loyalty-points-gate.md
---

# REF-005: Release Criteria

> [!info] Mirrored content
> This note mirrors `docs/PROJECT_MANIFEST.md` (Release Criteria
> section), `.specify/memory/constitution.md` Article IV, and the
> concrete gate at `docs/releases/loyalty-points-gate.md`. Those files
> are authoritative; if any disagrees with this note, the source wins and
> this note is the defect.

## Required (all must PASS)

From `docs/PROJECT_MANIFEST.md` Release Criteria:

1. [ ] All Vitest tests pass on a clean checkout
2. [ ] `tsc --noEmit` passes with strict mode enabled
3. [ ] ESLint passes with no errors
4. [ ] App boots successfully via `npm install && npm run dev`
5. [ ] Reviewer report exists and contains no `High` severity findings
6. [ ] All commits on the merged branch follow conventional-commit format
7. [ ] Designer spec for the feature is committed to `docs/designs/`

## Informational (reported but non-blocking)

- Test coverage delta vs. previous release
- Bundle size delta (Vite build output)
- Count of `Low` / `Medium` review findings deferred

## Constitutional Verification Order

Per constitution Article IV, verification runs in a fixed order:
`npm run lint` -> `npm test` -> `npm run build`. The `build` script runs
`tsc` first and doubles as the strict-mode typecheck gate; there is no
separate `type-check` script.

## Concrete Gate Example

The loyalty points release gate (`docs/releases/loyalty-points-gate.md`)
checked 6 required criteria (mapping to the manifest list but not
numbered identically) and all passed. See REF-010 for the full artifact
chain.

## Sources

- `docs/PROJECT_MANIFEST.md` — Release Criteria section
- `.specify/memory/constitution.md` — Article IV (Quality Gates Before
  Merge)
- `docs/releases/loyalty-points-gate.md` — concrete gate example
---
title: PAT-005 Lint-Test-Build Verification Ladder
type: pattern
tags:
  - pattern
  - quality-gate
  - tooling
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - AGENTS.md
  - .specify/memory/constitution.md
  - package.json
---

# PAT-005: Lint-Test-Build Verification Ladder

## The pattern

Verification runs in a fixed order: `npm run lint` -> `npm test` ->
`npm run build`. AGENTS.md states: "Verification order matters: **`npm run
lint` -> `npm test` -> `npm run build`**. The build runs `tsc` first, so it
is also the typecheck gate." The constitution (Article IV) makes it
constitutional: "Verification runs in a fixed order -- `npm run lint` ->
`npm test` -> `npm run build` -- cheapest and fastest-feedback check first."

## The failure it prevents

No recorded incident. The rule prevents a false-green scenario: running
`build` before `lint` or `test` means a type error or test failure is
discovered later than it could have been. The constitution's rationale is
that the fixed order prevents "any pipeline stage ... rationalizing skipping
one or running them out of order to get a faster false-green."

## How to comply

- Run `npm run lint` first (fastest, catches style and basic errors).
- Run `npm test` second (catches logic errors).
- Run `npm run build` last (runs `tsc` for type checking, then `vite build`).
- Do not skip any step. Do not reorder them.

## Enforcement

Nothing automated. The `package.json` scripts exist (`lint`, `test`, `build`)
but there is no CI config, no pre-commit hook, and no eslint config file to
enforce the order. The Reviewer and Release gate stages check the ladder
manually. The constitution states there is no separate `type-check` script
(confirmed: `package.json` has no such script).

## Sources

- `AGENTS.md` — Commands section, Quick Reference
- `.specify/memory/constitution.md` — Article IV
- `package.json` — scripts section
- Related: `../Discoveries/DISC-004-Type-Check-Script-Does-Not-Exist.md`
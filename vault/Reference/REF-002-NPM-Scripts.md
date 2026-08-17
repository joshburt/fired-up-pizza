---
title: REF-002 NPM Scripts
type: reference
tags:
  - reference
  - tooling
  - quality-gate
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - package.json
  - AGENTS.md
  - .specify/memory/constitution.md
---

# REF-002: NPM Scripts

> [!info] Mirrored content
> This note mirrors `package.json` (scripts section), `AGENTS.md`
> (Commands section), and `.specify/memory/constitution.md` Article IV.
> Those files are authoritative; if any disagrees with this note, the
> source wins and this note is the defect.

## All 7 Scripts

From `package.json` `"scripts"` block, verbatim:

| Script name | Command | Purpose |
|---|---|---|
| `dev` | `vite` | Vite dev server (only way to run the app) |
| `build` | `tsc && vite build` | Type-check then production build |
| `preview` | `vite preview` | Preview production build locally |
| `test` | `vitest run` | Single-pass test run (no watch) |
| `test:watch` | `vitest` | Watch-mode test runner |
| `lint` | `eslint src/ --ext .ts,.tsx` | ESLint on source files |
| `format` | `prettier --write src/` | Prettier auto-format on source files |

## Required Run Order

Per AGENTS.md and constitution Article IV, verification runs in a fixed
order:

1. `npm run lint` — cheapest, fastest-feedback check first
2. `npm test` — vitest single pass
3. `npm run build` — `tsc` first (strict-mode typecheck), then `vite build`

## Build Doubles as Typecheck

The `build` script runs `tsc` before `vite build`, so it also serves as
the strict-mode typecheck gate. There is no separate `type-check` script
in `package.json`.

> [!question] UNDOCUMENTED
> A `type-check` script is referenced in `docs/factory-wiring.md` line 99
> (`npm run lint and npm run type-check clean`) but does not exist in
> `package.json`. See
> `../Discoveries/DISC-004-Type-Check-Script-Does-Not-Exist.md`.

## Sources

- `package.json` — scripts section
- `AGENTS.md` — Commands section, verification order, type-check note
- `.specify/memory/constitution.md` — Article IV (Quality Gates Before
  Merge)
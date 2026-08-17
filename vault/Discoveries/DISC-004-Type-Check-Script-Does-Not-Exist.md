---
title: DISC-004 Type-Check Script Does Not Exist
type: discovery
tags:
  - discovery
  - tooling
  - drift
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/factory-wiring.md
  - package.json
  - AGENTS.md
  - .specify/memory/constitution.md
---

# DISC-004: Type-Check Script Does Not Exist

> [!success] RESOLVED 2026-08-17
> Both documents that required `npm run type-check` now require `npm run build`
> instead, and say why. The script still does not exist and was not added. See
> **Resolution** below.

## What was found

`docs/factory-wiring.md` lists `npm run type-check` as a required success
criterion, but `package.json` has no `type-check` script. The discrepancy
is half-documented: `AGENTS.md` warns that the script does not exist and
advises using `npm run build` instead, and the constitution states that
`build` doubles as the typecheck gate. However, the offending document
(`docs/factory-wiring.md`) was never corrected.

## Evidence

`docs/factory-wiring.md` Success Criteria (line 99):

> `npm run lint` and `npm run type-check` clean

The `package.json` scripts block (lines 6-13):

```json
"scripts": {
  "dev": "vite",
  "build": "tsc && vite build",
  "preview": "vite preview",
  "test": "vitest run",
  "test:watch": "vitest",
  "lint": "eslint src/ --ext .ts,.tsx",
  "format": "prettier --write src/"
}
```

No `type-check` script exists. Note that `build` includes `tsc && vite build`,
so `npm run build` does run the type checker as a side effect.

`AGENTS.md` (Verification order, under "Commands"):

> Verification order matters: **`npm run lint` → `npm test` → `npm run build`**.
> The build runs `tsc` first, so it is also the typecheck gate. There is no
> separate `type-check` script (some docs mention one; it does not exist — use
> `npm run build`).

Constitution Article IV (lines 191-192):

> `build` runs `tsc` first, so it also doubles as the strict-mode typecheck
> gate and there is no separate `type-check` script.

## Why it matters

A new agent or contributor reading `docs/factory-wiring.md` will try to run
`npm run type-check` and get an error (`Missing script: "type-check"`).
While `AGENTS.md` and the constitution already document the correct
workaround, the fact that the warning exists in `AGENTS.md` but the
offending reference was never corrected is a documentation-drift pattern:
one source was patched, the other was left stale.

## Resolution — APPLIED 2026-08-17

Two live documents required a script that does not exist. Both were corrected to
use the real gate rather than adding the missing script:

- `docs/factory-wiring.md` Success Criteria: "`npm run lint` and `npm run
  type-check` clean" became "`npm run lint` clean and `npm run build` clean
  (`build` runs `tsc` first, so it is the typecheck gate; there is no
  `type-check` script)".
- `workflow-card.md` step 4: "`npm run lint && npm run type-check && npm test`"
  became "`npm run lint && npm test && npm run build`", which also puts the three
  gates in the constitutional order from Article IV rather than an ad-hoc one.

**No script was added to `package.json`.** Adding a `type-check` script would
have duplicated what `build` already does — `build` is `tsc && vite build`, so
`tsc` runs first and fails the build on a type error. `AGENTS.md` and
constitution Article IV both already documented that arrangement deliberately;
the two offending docs simply had not been updated to match.

Original recommendation, for the record:

> Replace `npm run type-check` with `npm run build` in `docs/factory-wiring.md`
> line 99, or remove the line entirely since `build` is already the canonical
> typecheck command and the manifest's Release Criteria already reference
> `tsc --noEmit`.

## Sources

- `docs/factory-wiring.md` line 99 — "npm run lint and npm run type-check clean"
- `package.json` lines 6-13 — scripts block, no `type-check` entry
- `AGENTS.md` — Verification order section, documents the gap and the workaround
- `.specify/memory/constitution.md` Article IV lines 191-192 — states no
  separate `type-check` script exists
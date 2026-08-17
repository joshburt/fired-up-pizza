---
title: PAT-008 Strict TypeScript No Suppression
type: pattern
tags:
  - pattern
  - tooling
  - quality-gate
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - tsconfig.json
  - .specify/memory/constitution.md
  - AGENTS.md
  - docs/PROJECT_MANIFEST.md
---

# PAT-008: Strict TypeScript No Suppression

## The pattern

TypeScript strict mode is required project-wide, including
`noUncheckedIndexedAccess`. Array and object index access yields `T |
undefined` and must be handled explicitly -- narrowed, defaulted, or asserted
with a justified non-null assertion. It must never be suppressed. The `any`
type is permitted only with an inline justification comment. The constitution
(Article II) states: "TypeScript strict mode is required project-wide,
including `noUncheckedIndexedAccess`; array/object index access yields
`T | undefined` and MUST be handled explicitly -- narrowed, defaulted, or
asserted with a justified non-null assertion -- never suppressed. `any` is
permitted only with an inline justification comment."

## The failure it prevents

No recorded incident in this project. The rule prevents category errors the
constitution describes: "treating a price as a float, or an out-of-bounds
array access" at runtime. The `noUncheckedIndexedAccess` flag specifically
prevents the common pattern of `items[i]` silently returning `undefined`
without the type system forcing the caller to handle it.

## How to comply

- `tsconfig.json` sets `"strict": true` and `"noUncheckedIndexedAccess": true`
  (verified: both are present).
- When accessing `arr[i]`, narrow the result: `const item = arr[i]; if (!item)
  { ... }` or provide a default: `const item = arr[i] ?? fallback`.
- When using `any`, add a comment on the same line: `const x: any = y; //
  justified: third-party lib has no types`.
- Do not use `// @ts-ignore` or `// @ts-expect-error` to suppress index-access
  warnings.

## Enforcement

`tsc` (run via `npm run build`) enforces strict mode and
`noUncheckedIndexedAccess` at compile time. The `tsconfig.json` is verified
to have both flags. The Reviewer checks for unjustified `any` types.

## Sources

- `tsconfig.json` — `"strict": true`, `"noUncheckedIndexedAccess": true`
- `.specify/memory/constitution.md` — Article II
- `AGENTS.md` — Conventions section
- `docs/PROJECT_MANIFEST.md` — Conventions, Review Standards
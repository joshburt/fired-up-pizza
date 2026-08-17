---
title: PAT-001 Format Cents to Dollars Only at the Render Boundary
type: pattern
tags:
  - pattern
  - money
  - frontend
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - AGENTS.md
  - DECISIONS.md
  - .specify/memory/constitution.md
  - docs/PROJECT_MANIFEST.md
---

# PAT-001: Format Cents to Dollars Only at the Render Boundary

## The pattern

Prices are integer cents everywhere in code. AGENTS.md states it as an
imperative: "Never call `parseFloat` on a price field. Format to dollars only
at the render boundary using `formatCents(n: number): string` (defined in
`src/utils/format.ts`...)." The constitution (Article III) makes it
non-negotiable: prices "are converted to a dollar display string only at the
render boundary, using the project's `formatCents` helper."

## The failure it prevents

The rule was added because an agent actually did this. DECISIONS.md records
the 2026-04-07 L1 sling: "Sling 1: Agent implemented the total but called
`parseFloat` on the price field. Project convention is cents-as-integer
internally, formatted as dollars at render time. Agent didn't know the
convention." Floating-point arithmetic on dollar values silently corrupts
money; the constitution groups this under the category of bugs this project
"cannot tolerate -- silent price corruption."

## How to comply

- Store, compute, and pass prices as integer cents (`950`, not `9.50`) from
  the database through the API to the client.
- Call `formatCents(n)` only in the display layer, right before a price is
  rendered as a dollar string.
- Never call `parseFloat` on a price field anywhere.

## Enforcement

Nothing automated today. There is no eslint config to flag `parseFloat`, and
the helper itself is missing:

> [!question] UNDOCUMENTED
> `src/utils/format.ts` (home of `formatCents`) does not exist yet. AGENTS.md
> says "note that file does not exist yet -- create it when needed." Until it
> is created the pattern's prescribed helper is aspirational. See
> `../Discoveries/DISC-003-Missing-Build-Config-Files.md`.

The only gate is the Reviewer's style checklist: "All monetary values flow as
cents through code, formatted to dollars only in display layer"
(`docs/PROJECT_MANIFEST.md` Review Standards Style).

## Sources

- `AGENTS.md` — Conventions section
- `DECISIONS.md` — 2026-04-07 entry
- `.specify/memory/constitution.md` — Article III
- `docs/PROJECT_MANIFEST.md` — Conventions, Review Standards
- Related: `../Decisions/ADR-004-Expand-Vault-To-Six-Note-Types.md`,
  `../Discoveries/DISC-003-Missing-Build-Config-Files.md`
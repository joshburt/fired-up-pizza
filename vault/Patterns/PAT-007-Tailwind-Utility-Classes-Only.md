---
title: PAT-007 Tailwind Utility Classes Only
type: pattern
tags:
  - pattern
  - frontend
  - tooling
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - DECISIONS.md
  - .specify/memory/constitution.md
  - docs/PROJECT_MANIFEST.md
  - src/main.tsx
---

# PAT-007: Tailwind Utility Classes Only

## The pattern

All styling uses Tailwind utility classes. No inline `style={}` attributes.
If a needed utility does not exist, extend `tailwind.config.ts` rather than
inlining a style. The constitution (Article II) states: "Styling uses
Tailwind utility classes exclusively; no inline `style={}` attributes. If a
needed utility does not exist, extend `tailwind.config.ts` rather than
inlining a style." The manifest's Conventions section repeats: "Tailwind
utility classes only -- no inline `style={}` attributes."

## The failure it prevents

DECISIONS.md 2026-04-07 records the exact failure: "Sling 2: Fixed the cents
issue but used inline styles on the total span. Project convention is
Tailwind utility classes." The rule added was: "No inline styles. All styling
goes through Tailwind utility classes. If a utility doesn't exist, extend
`tailwind.config.ts` -- do not inline."

## How to comply

- Use `className="..."` with Tailwind classes only. No `style={{...}}`.
- If a color, spacing, or typography value is not available as a Tailwind
  utility, add it to `tailwind.config.ts` under `theme.extend`.
- Verify every JSX element in a diff has no `style` prop.

## Enforcement

Nothing automated today.

> [!question] UNDOCUMENTED
> `tailwind.config.ts` does not exist in the repo. `src/main.tsx` uses
> Tailwind classes (`min-h-screen`, `bg-orange-50`, `text-3xl`, etc.) but
> there is no Tailwind config file, no PostCSS config, and no Vite config.
> The project has `tailwindcss`, `postcss`, and `autoprefixer` in
> `devDependencies` but none of the config files needed to make them work.
> See `../Discoveries/DISC-003-Missing-Build-Config-Files.md`.

The only enforcement is the Reviewer's style checklist: "No inline `style={}`
-- Tailwind utility classes only" (`docs/PROJECT_MANIFEST.md`).

## Sources

- `DECISIONS.md` — 2026-04-07 entry
- `.specify/memory/constitution.md` — Article II
- `docs/PROJECT_MANIFEST.md` — Conventions, Review Standards
- `src/main.tsx` — uses Tailwind classes, no config files exist
- Related: `../Discoveries/DISC-003-Missing-Build-Config-Files.md`
---
title: CON-014 Minimal Surface Area MVP
type: concept
tags:
  - concept
  - scaffold
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - docs/PROJECT_OVERVIEW.md
  - package.json
---

# CON-014: Minimal Surface Area MVP

## What it is

The MVP must run on a single machine with `npm install && npm run dev` and no
other setup. This zero-setup promise is the project's most consequential
constraint. It governs every technology choice, every exclusion, and every
scope decision.

`docs/PROJECT_MANIFEST.md` (Constraints) lists eight things the MVP must NOT
have:

1. "No online payment processing — pay-at-counter model only"
2. "No SMS or push notifications — order status visible only via in-app
   polling"
3. "No multi-location support — single-restaurant scope"
4. "No external auth provider — customer identity is phone number lookup only"
5. "No external database server — SQLite single-file only"
6. "No real-time infrastructure (websockets, SSE) — polling or manual refresh
   is acceptable"
7. "No container, no cloud deployment target for MVP"
8. "Must run with `npm install && npm run dev` — zero additional setup steps"

The constitution (Article V) restates the same list and adds a rule for
ambiguous scope: "New work MUST NOT introduce: online payment processing,
SMS/push notifications, multi-location support, an external auth provider, an
external database server, real-time infrastructure (websockets/SSE), or
container/cloud deployment tooling — unless the manifest's Constraints section
is first amended to lift that specific restriction." And: "When a feature
request or bead is ambiguous about scope or which files to touch, the agent
MUST stop and ask a clarifying question rather than inferring scope by
inventing new files or components."

`docs/PROJECT_OVERVIEW.md` §2 states the same constraints in a list titled
"Resource constraints": "Must run with `npm install && npm run dev` — zero
additional setup; No external database server (SQLite only); No payment
processing — 'pay at counter' model; No real-time push — polling or manual
refresh for order status; No external auth provider — customers are identified
by phone number lookup only."

## Why it matters

The manifest's Constraints section is a release criterion. `docs/PROJECT_MANIFEST.md`
Release Criteria, Required #4: "App boots successfully via `npm install && npm
run dev`." The constitution (Article V rationale) names the trade-off: "Every
constraint here was a deliberate trade-off recorded in the manifest to keep the
app runnable by one person with zero infrastructure." The `docs/SOFTWARE_FACTORY_MANIFEST.md`
Release gate prompt includes the constraint in the release check: "`npm install &&
npm run dev` boots." The "ask, don't invent" rule (Article V) is the safety
valve: when scope is ambiguous, the agent must stop and ask, not guess.

> [!question] UNDOCUMENTED
> The zero-setup promise is currently unverifiable. `package.json` lists
> `vite`, `tailwindcss`, `postcss`, `autoprefixer`, and `eslint` as
> devDependencies, but the following config files are absent from the repo
> root:
> - `vite.config.ts` (required for Vite to build/dev)
> - `tailwind.config.*` (required for Tailwind CSS classes)
> - `postcss.config.*` (required for PostCSS/Tailwind processing)
> - `eslint.config.*` (required for `npm run lint`)
>
> There is also no `node_modules/` directory (expected, it's gitignored, but
> `npm install` would need to produce it). Without these config files, `npm run
> dev` and `npm run build` would fail, and `npm run lint` would fail. The
> bootstrapping process may create them via `npm create vite` or similar, but
> the repo itself does not contain them. See
> [DISC-003](../Discoveries/DISC-003-Missing-Build-Config-Files.md).

## Rules that follow from it

- "No online payment processing — pay-at-counter model only"
  (docs/PROJECT_MANIFEST.md, Constraints)
- "No SMS or push notifications — order status visible only via in-app polling"
  (docs/PROJECT_MANIFEST.md, Constraints)
- "No external database server — SQLite single-file only"
  (docs/PROJECT_MANIFEST.md, Constraints)
- "No real-time infrastructure (websockets, SSE) — polling or manual refresh is
  acceptable" (docs/PROJECT_MANIFEST.md, Constraints)
- "Must run with `npm install && npm run dev` — zero additional setup steps"
  (docs/PROJECT_MANIFEST.md, Constraints)
- "The MVP runs on a single machine with `npm install && npm run dev` and no
  other setup." (.specify/memory/constitution.md, Article V)
- "When a feature request or bead is ambiguous about scope or which files to
  touch, the agent MUST stop and ask a clarifying question rather than inferring
  scope by inventing new files or components."
  (.specify/memory/constitution.md, Article V, and DECISIONS.md 2026-04-08)

## Sources

- `docs/PROJECT_MANIFEST.md`: Constraints lists the eight exclusions; Release
  Criteria requires the app to boot with zero setup.
- `.specify/memory/constitution.md`: Article V restates the constraints and
  adds the "ask, don't invent" rule; the rationale names the trade-off.
- `docs/PROJECT_OVERVIEW.md`: §2 restates the resource constraints; §1 names
  the MVP as a greenfield build with no external services.
- `package.json`: lists the devDependencies that require config files not
  present in the repo.

Related notes: [CON-001](CON-001-Fired-Up-Pizza-Product-Concept.md),
[CON-004](CON-004-Phone-Number-As-Customer-Identity.md),
[CON-005](CON-005-Money-As-Integer-Cents.md).
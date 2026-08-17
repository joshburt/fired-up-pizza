---
title: PAT-015 Feature Branches And Conventional Commits
type: pattern
tags:
  - pattern
  - naming
  - pipeline
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - AGENTS.md
  - .specify/memory/constitution.md
  - docs/PROJECT_MANIFEST.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/formula/loyalty-points-graph.yaml
  - docs/reviews/loyalty-points-review.md
---

# PAT-015: Feature Branches And Conventional Commits

## The pattern

All work happens on feature branches; never commit directly to `main`.
Commits follow Conventional Commits: `feat:`, `fix:`, `docs:`, `refactor:`,
`test:`, `chore:`. AGENTS.md states: "Feature branches only, never commit
directly to `main`. Conventional commits: `feat:`, `fix:`, `docs:`,
`refactor:`, `test:`, `chore:`." The constitution (Article IV) makes it
constitutional: "All work happens on feature branches (`<slug>-<feature>`);
never commit directly to `main`. Commits follow Conventional Commits
(`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `chore:`)."

## The failure it prevents

No recorded incident in this project. The rule prevents the two classic
failures: direct commits to `main` bypassing review, and unreviewable commit
history. The manifest's Release Criteria require "All commits on the merged
branch follow conventional-commit format" and the Review Standards require
"Every shipped behavior maps to a bullet in the Designer's spec -- no scope
creep." A feature branch isolates that mapping until the Reviewer approves.

## How to comply

- Create a branch for each work item, named `<slug>-<feature>`.
- Commit with a conventional type prefix: `feat:`, `fix:`, `docs:`,
  `refactor:`, `test:`, `chore:`.
- Merge to `main` only after the release gate passes (and a human approves).

> [!attention] CONFLICT
> Three competing branch-name formats exist in this repo:
>
> - `<slug>-<feature>` — AGENTS.md, constitution Article IV, and
>   `docs/PROJECT_MANIFEST.md` (line 70)
> - `fired-up-pizza-<feature>` — `docs/SOFTWARE_FACTORY_MANIFEST.md`
>   (lines 23, 62, 73)
> - `feat/<slug>` — `docs/formula/loyalty-points-graph.yaml`
>   (`branch_prefix: feat/`) and used by the loyalty review report
>   ("Feature branch: `feat/loyalty-points`")
>
> See `../Discoveries/DISC-006-Three-Competing-Branch-Naming-Schemes.md`.

## Enforcement

The manifest's Release Criteria: "All commits on the merged branch follow
conventional-commit format." The release gate checks "All commits on the
merged branch follow conventional-commit format". Nothing automated (no
commitlint config).

## Sources

- `AGENTS.md` — Commits section
- `.specify/memory/constitution.md` — Article IV
- `docs/PROJECT_MANIFEST.md` — Conventions, Release Criteria
- `docs/SOFTWARE_FACTORY_MANIFEST.md` — Pipeline Sequence, Orchestrator
- `docs/formula/loyalty-points-graph.yaml` — `branch_prefix: feat/`
- `docs/reviews/loyalty-points-review.md` — "Feature branch: feat/loyalty-points"
- Related: `../Discoveries/DISC-006-Three-Competing-Branch-Naming-Schemes.md`
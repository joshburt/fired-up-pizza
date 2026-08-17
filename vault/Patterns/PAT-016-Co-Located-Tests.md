---
title: PAT-016 Co-Located Tests
type: pattern
tags:
  - pattern
  - testing
  - naming
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - AGENTS.md
  - .specify/memory/constitution.md
  - docs/designs/loyalty-points-spec.md
---

# PAT-016: Co-Located Tests

## The pattern

Test files are co-located with the source file they test, with a
`.test.ts` / `.test.tsx` suffix. Non-component files use kebab-case;
React components use PascalCase. The manifest's Conventions section states:
"File naming: kebab-case for non-component files (`order-service.ts`);
PascalCase for React components (`OrderCard.tsx`)" and "Test files:
co-located, suffix `.test.ts` / `.test.tsx`." The constitution's Development
Workflow section repeats: "test files are co-located with `.test.ts` /
`.test.tsx` suffix."

## The failure it prevents

No recorded incident. The rule prevents test files from being scattered in a
separate directory tree, which makes it easy to forget to write a test for a
new module and hard to see test coverage at a glance. The loyalty-points
artifacts demonstrate the pattern: `src/db/pointsLedger.test.ts`,
`src/components/LoyaltyBalance.test.tsx`, and `src/api/loyalty.test.ts`.

## How to comply

- Place `<module>.test.ts` (or `.test.tsx`) in the same directory as the
  source file. Name the test after the source file with the `.test` suffix
  inserted before the extension.
- Name React component files in PascalCase (`LoyaltyBalance.tsx`), and all
  other files in kebab-case (`points-ledger.ts`).
- Co-locate the test next to the component: `LoyaltyBalance.tsx` and
  `LoyaltyBalance.test.tsx` in the same folder.

> [!attention] CONFLICT
> The manifest's Project Structure section shows a separate top-level
> `tests/` directory: "tests/  # Vitest specs (mirror src/ layout)". This
> conflicts with the co-location rule in the same file's Conventions section
> ("Test files: co-located"). Two contradictory test-placement schemes are
> documented in one file. The co-located scheme wins in the artifacts
> (loyalty-points tests are co-located), but the `tests/` directory in the
> Project Structure and AGENTS.md Intended Structure remains.

## Enforcement

The Reviewer's test-coverage checklist (the review report shows "Test
coverage | PASS | 5/5 required tests present"). Nothing automated.

## Sources

- `docs/PROJECT_MANIFEST.md` — Conventions, Project Structure
- `AGENTS.md` — Naming Conventions, Intended Structure
- `.specify/memory/constitution.md` — Development Workflow section
- `docs/designs/loyalty-points-spec.md` — co-located test plan
- Related: `../Discoveries/DISC-006-Three-Competing-Branch-Naming-Schemes.md`
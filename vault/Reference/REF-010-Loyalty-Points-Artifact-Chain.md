---
title: REF-010 Loyalty Points Artifact Chain
type: reference
tags:
  - reference
  - loyalty-points
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/plans/loyalty-points-system.md
  - docs/architecture/loyalty-points-storage.md
  - docs/designs/loyalty-points-spec.md
  - docs/reviews/loyalty-points-review.md
  - docs/releases/loyalty-points-gate.md
  - docs/formula/loyalty-points-graph.yaml
---

# REF-010: Loyalty Points Artifact Chain

> [!info] Mirrored content
> This note mirrors six files under `docs/plans/`,
> `docs/architecture/`, `docs/designs/`, `docs/reviews/`,
> `docs/releases/`, and `docs/formula/`. Those files are authoritative;
> if any disagrees with this note, the source wins and this note is the
> defect.

## The Six Loyalty Artifacts on Disk

| Stage | Exact path | One-line summary |
|---|---|---|
| Plan | `docs/plans/loyalty-points-system.md` | Work package; bead `fup-loyalty-2026-04-10`; 2 stories, 10 ACs; redemption out of scope |
| Architecture | `docs/architecture/loyalty-points-storage.md` | ADR-0001; chose Option A append-only `points_ledger` table |
| Design | `docs/designs/loyalty-points-spec.md` | Spec for `src/db/pointsLedger.ts` + `src/components/LoyaltyBalance.tsx` + `src/api/loyalty.ts` |
| Review | `docs/reviews/loyalty-points-review.md` | Verdict APPROVE; 3 Low findings; 15 tests passing |
| Release gate | `docs/releases/loyalty-points-gate.md` | Gate PASS 6/6 required checks; approved 2026-04-12 14:32 |
| Formula | `docs/formula/loyalty-points-graph.yaml` | Orchestrator graph sequencing the 7-agent pipeline with 2 human gates |

## Key Facts

- Verdict: **APPROVE** (no open High or Medium findings)
- Findings: **3 Low** severity (JSDoc comment terseness, missing
  `aria-live`, `points_earned` present when 0)
- Gate: **PASS 6/6** required checks
- Tests: **15 passed, 15 total** across 3 suites
  - `src/db/pointsLedger.test.ts` (7 tests)
  - `src/components/LoyaltyBalance.test.tsx` (4 tests)
  - `src/api/loyalty.test.ts` (4 tests)
- Human gate: `approve_deploy` approved by founder at **2026-04-12
  14:32**; `bd approve fup-loyalty-2026-04-10` recorded in bead history

## The Code Files Referenced Do Not Exist

The review report, design spec, and release gate describe implementation
files that are not on disk:

- `src/db/pointsLedger.ts`
- `src/components/LoyaltyBalance.tsx`
- `src/api/loyalty.ts`
- `src/db/pointsLedger.test.ts`
- `src/components/LoyaltyBalance.test.tsx`
- `src/api/loyalty.test.ts`

The actual source tree contains only `src/main.tsx`.

> [!question] UNDOCUMENTED
> The loyalty artifacts on disk describe a codebase that does not exist.
> See `../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md`
> for the full analysis.

## Sources

- `docs/plans/loyalty-points-system.md`
- `docs/architecture/loyalty-points-storage.md`
- `docs/designs/loyalty-points-spec.md`
- `docs/reviews/loyalty-points-review.md`
- `docs/releases/loyalty-points-gate.md`
- `docs/formula/loyalty-points-graph.yaml`
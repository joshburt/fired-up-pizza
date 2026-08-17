---
title: DISC-002 Loyalty-Pipeline Artifacts Are Illustrative, Not Executed
type: discovery
tags:
  - discovery
  - scaffold
  - drift
  - loyalty-points
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/reviews/loyalty-points-review.md
  - docs/releases/loyalty-points-gate.md
  - docs/feedback/2026-04-18.raw.md
  - src/main.tsx
  - "command output: git log --oneline --all"
  - "command output: git branch -a"
---

# DISC-002: Loyalty-Pipeline Artifacts Are Illustrative, Not Executed

> [!success] RESOLVED 2026-08-17
> Fixed, not merely recorded. `README.md` now opens with a
> "What Is Real vs Illustrative" section, and seven artifacts carry banners
> distinguishing specimen output from specifications. See **Resolution** below.
> The record beneath it describes the state before the fix, and remains the
> evidence for why the banners say what they say.

## What was found

The reviewer report and release-gate document for the loyalty-points feature
describe implemented source files, a feature branch, commits, and test runs
that do not exist in the actual repository. These are workshop reference
artifacts — illustrative examples of what a factory pipeline produces — not
a record of work executed on this tree.

## Evidence

The review report (`docs/reviews/loyalty-points-review.md`) states:

> The coder agent implemented `src/db/pointsLedger.ts`,
> `src/components/LoyaltyBalance.tsx`, `src/api/loyalty.ts`, and the
> necessary wiring in `src/api/orders.ts` and
> `src/pages/OrderConfirmation.tsx`.

The release gate (`docs/releases/loyalty-points-gate.md`) states:

> Feature branch: `feat/loyalty-points` — 7 commits ahead of main
> New files: `src/db/pointsLedger.ts`, `src/components/LoyaltyBalance.tsx`,
> `src/api/loyalty.ts`, three test files
> Modified files: `src/api/orders.ts`, `src/pages/OrderConfirmation.tsx`,
> `src/db/schema.sql`, `docs/PROJECT_MANIFEST.md`

The gate also quotes merge-tree output with a commit hash that does not
exist:

```
$ git merge-base feat/loyalty-points origin/main
ff4a8b2d1c03e7f9a2b8c1d4e6f3a5b2c9d8e7f1
```

Verification results:

```
$ ls src/db/pointsLedger.ts src/components/LoyaltyBalance.tsx \
  src/api/loyalty.ts src/api/orders.ts \
  src/pages/OrderConfirmation.tsx src/db/schema.sql
ls: each: No such file or directory

$ git log --oneline --all
c5ec91a bootstraping
f7bfdba init

$ git branch -a
* main

$ git cat-file -t ff4a8b2d1c03e7f9a2b8c1d4e6f3a5b2c9d8e7f1
fatal: git cat-file: could not get object info
```

Only two commits exist in the entire repository. No `feat/loyalty-points`
branch exists. None of the claimed files exist on disk.

The feedback harvest (`docs/feedback/2026-04-18.raw.md`, signal A6, lines
126-137) already identified this:

> The features from `factory-run-report.md` (order-history page, loyalty
> balance) and the loyalty review report reference source files like
> `src/pages/OrderConfirmation.tsx` that do not exist in this tree.
> ...the workshop/reference project ships with artifacts that describe
> features *as if* built, but the code tree under `src/` contains only
> the placeholder `main.tsx`.

## Why it matters

A new contributor following the pipeline documentation will be confused when
the files described in review and release artifacts do not exist. The
discrepancy between the claimed 7-commit feature branch and the actual
2-commit history of `main` makes the artifacts untrustworthy as a record of
executed work.

## Resolution — APPLIED 2026-08-17

Carried out on the project owner's instruction, and scoped wider than the
original recommendation because the survey had understated the problem.

**1. A `## What Is Real vs Illustrative` section was added to `README.md`**,
placed directly after the opening paragraphs so it is the first thing a reader
meets. It states plainly that the application has not been built, gives the
evidence (only `src/main.tsx`; no `node_modules/`; no build configs; two commits
and no feature branches), and carries two tables separating specimen output from
specifications. It also names the governance files that *are* real and
maintained, so the warning does not cast doubt on the whole repo.

The README's own opening line was edited: it had described the repo as having
"completed example artifacts," which was part of the problem. "Completed" is
gone.

**2. Banners were added at the top of seven artifacts**, in two strengths:

| Banner | Files |
|---|---|
| **Specimen artifact** — describes work that was never executed | `docs/reviews/loyalty-points-review.md`, `docs/releases/loyalty-points-gate.md`, `factory-run-report.md`, `retrospective-card.md` |
| **Specification, not implementation** | `docs/plans/loyalty-points-system.md`, `docs/architecture/loyalty-points-storage.md`, `docs/designs/loyalty-points-spec.md` |

The split matters. The plan, ADR, and design spec are legitimate as design
intent and are not lying about anything; they simply have no implementation. The
review, gate, run report, and retrospective actively assert completed work. Only
the second group gets the strong wording.

### The survey had understated this

The original recommendation named two files. Two further facts found while
applying the fix widened it:

- **`factory-run-report.md` and `retrospective-card.md` describe an Order History
  capstone run** that supposedly reached the Deployer and emitted a release
  gate. **No order-history artifact exists anywhere in the repo** — no plan, no
  ADR, no design spec, no review, no gate. Only loyalty-points artifacts exist.
  These two files are more thoroughly detached from reality than the loyalty
  chain that prompted this note, and the original recommendation did not mention
  them.
- **`docs/architecture/loyalty-points-storage.md` contains an executed-work
  claim inside a specification**: "verified with a local synthetic benchmark:
  5ms p95 on 50k rows." No such benchmark was run. Its banner and the README
  table both call this out specifically, because a reader would otherwise treat
  a cited measurement as evidence.

Original recommendation, for the record:

> Add a prominent notice at the top of `docs/reviews/loyalty-points-review.md`
> and `docs/releases/loyalty-points-gate.md` stating that these are workshop
> reference examples and do not reflect files in the repository. Alternatively,
> if the intent is to keep the project as a scaffold, remove the concrete file
> references from the review and gate artifacts.

## Sources

- `docs/reviews/loyalty-points-review.md` lines 20-21 — claimed implemented files
- `docs/releases/loyalty-points-gate.md` lines 3, 77-82, 90-92 — claimed branch,
  merge-base hash, and files
- `docs/feedback/2026-04-18.raw.md` lines 126-137 — signal A6 identifying the gap
- `src/main.tsx` — only actual source file, verified by `ls -R src/`
- `git log --oneline --all` — verified: only 2 commits
- `git branch -a` — verified: only `main` branch
- `git cat-file -t ff4a8b2d...` — verified: hash does not exist
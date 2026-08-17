---
title: DISC-009 Try-Catch History Not Corroborated by Review Report
type: discovery
tags:
  - discovery
  - conflict
  - feedback-loop
  - loyalty-points
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - feedback-loops/coder-missing-try-catch.md
  - docs/reviews/loyalty-points-review.md
---

# DISC-009: Try-Catch History Not Corroborated by Review Report

> [!warning] ACCEPTED AS UNRESOLVABLE 2026-08-17
> Two records disagree and no third source can break the tie. Documented as a
> standing discrepancy rather than resolved. See **Resolution** below.

## What was found

The feedback-loop history table for "Coder missing try/catch on async
handlers" claims a High-severity finding on the Loyalty Points feature at
sling 2, resolved by a coder prompt edit and re-sling in approximately
8 minutes. The loyalty-points review report, which documents the feature's
review history, lists only two resolved findings from prior slings — neither
of which is a try/catch issue. The two sources disagree.

## Evidence

### Feedback-loop history

`feedback-loops/coder-missing-try-catch.md` History table (line 50):

```
| 2026-04-12 | Loyalty Points | Reviewer (sling 2) | Coder prompt edit + re-sling | ~8 min |
```

### Review report resolved findings

`docs/reviews/loyalty-points-review.md` "Resolved Findings from Prior Slings"
(lines 64-76) lists exactly two items:

1. **Was Medium-1** — `rollback` was not idempotent in sling 1. Resolution:
   coder prompt updated with idempotency requirement. Verified.

2. **Was High-1** — Phone validation missing at API layer in sling 2.
   Resolution: coder prompt updated with Zod schema requirement. Verified.

Neither is a try/catch or unhandled-rejection finding. The High-1 finding
is about phone validation, not async error handling.

### Feedback-loop signal pattern

The feedback loop's Signal definition (line 12):

> Pattern: Any High-severity finding whose title contains the substring
> `uncaught async` OR `unhandled promise rejection`.

The review report's High-1 finding title is "Phone validation missing at
API layer" — which does not match either pattern.

### Two possible explanations

1. **The history row is inaccurate.** The try/catch finding may never have
   occurred on the Loyalty Points feature. The history row might be a
   fabrication or a confusion with a different feature.

2. **The review report is incomplete.** The review report may have omitted
   the try/catch finding from its "Resolved Findings" section, perhaps
   because it was resolved so quickly (~8 minutes) that it did not warrant
   a separate entry, or because the review report was written after the
   feedback loop was created and the finding was already resolved.

This note does not choose between these explanations.

## Why it matters

The feedback-loop mechanism relies on accurate history to determine whether
a rule is holding. If the history table contains a row for a finding that did
not occur, the loop's "Last triggered" date and "Time cost" figures are
misleading. The rule's effectiveness cannot be properly evaluated.

## Resolution — ACCEPTED AS UNRESOLVABLE 2026-08-17

No change made to either document, and this is deliberate.

`feedback-loops/coder-missing-try-catch.md`'s history table claims a
High-severity try/catch finding on Loyalty Points at sling 2 on 2026-04-12.
`docs/reviews/loyalty-points-review.md` lists only two resolved findings —
rollback idempotency (Medium-1, sling 1) and missing phone validation (High-1,
sling 2) — neither of which is a try/catch issue.

Exactly one of these is wrong, and the repo cannot say which:

- If the loop's history is wrong, a row records a finding that never happened.
- If the review is incomplete, it omits a resolved High-severity finding.

There is no third record. Both slings are described only in these two files;
there is no git history for either (the repo has two commits and the entire
loyalty run is illustrative per
[DISC-002](DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)). Editing
either file to match the other would manufacture agreement rather than establish
a fact, and would destroy the evidence that they ever disagreed.

Article VI is explicit that disagreeing sources are marked, not silently
resolved. That is what this note does. It stays open in the sense that the
underlying discrepancy is real, and closed in the sense that no further action is
available.

Original recommendation, for the record:

> Verify the claim by checking `git log` on the builder prompt template
> (`packs/lessons/C1/agents/builder/prompt.template.md`) for a commit
> referencing the try/catch rule on 2026-04-12. If the commit exists, update
> the review report to mention the finding. If not, correct the feedback-loop
> history table.

## Sources

- `feedback-loops/coder-missing-try-catch.md` line 50 — history row claiming
  Loyalty Points try/catch finding at sling 2
- `docs/reviews/loyalty-points-review.md` lines 64-76 — resolved findings
  list, neither is try/catch related
- `feedback-loops/coder-missing-try-catch.md` line 12 — signal pattern
  definition (uncaught async / unhandled promise rejection)
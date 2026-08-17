---
title: DISC-008 Latency Budget Stated Three Ways
type: discovery
tags:
  - discovery
  - conflict
  - loyalty-points
  - architecture
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/plans/loyalty-points-system.md
  - docs/architecture/loyalty-points-storage.md
  - docs/designs/loyalty-points-spec.md
  - docs/reviews/loyalty-points-review.md
---

# DISC-008: Latency Budget Stated Three Ways

> [!success] RESOLVED 2026-08-17
> Resolved by explanation, not by changing a number. The three figures govern
> three different layers; all three artifacts now say so. See **Resolution**
> below and
> [ADR-016](../Decisions/ADR-016-Layered-Latency-Budgets-For-Balance-Lookup.md).

## What was found

The same balance-lookup latency requirement is stated as three different
numbers across the pipeline artifacts. Two reported measurements also
disagree about the test fixture size. Additionally, the ADR's stated
constraint is stricter than the plan it derives from, which is the
reverse of the expected top-down refinement.

## Evidence

### Three stated budgets

1. **Plan** (`docs/plans/loyalty-points-system.md` Story 2 AC 2, line 40):

   > The balance appears within 1 second of the confirmation page render
   > (p95 on an SQLite store with 10k ledger rows).

2. **ADR** (`docs/architecture/loyalty-points-storage.md` line 25):

   > Balance lookup must be fast enough to not block the confirmation page
   > (<200ms p95 on 10k-order fixture).

3. **Design spec** (`docs/designs/loyalty-points-spec.md` edge case, line 129):

   > Fetch takes >3s | Shows no skeleton. The absence of the component is
   > preferable to a confusion-inducing skeleton

### Two reported measurements

1. **ADR** (line 88):

   > verified with a local synthetic benchmark: 5ms p95 on 50k rows

2. **Review** (`docs/reviews/loyalty-points-review.md` line 28):

   > Balance lookup on a 10k-row ledger: 4ms p95. Well under 200ms budget.

### Stated vs. derived constraint oddity

The ADR's constraint (<200ms) is 5x stricter than the plan it derives from
(<1s). The expected relationship is for the plan to set a top-level budget
and the ADR to decompose it into a tighter sub-budget, but the ADR was
written after the plan and should reference the plan's number. The 200ms
figure appears in the ADR without explaining where it came from or why it
is tighter than the plan's 1-second budget.

### Scale mismatch in test fixtures

The plan mentions "10k ledger rows" (Story 2 AC 2). The ADR mentions
"10k-order fixture" in its constraint (line 25) but tests on "50k rows"
(line 88). The review uses "10k-row ledger" (line 28). These are not the
same thing — a ledger may have multiple rows per order (award + possible
rollback), so a 10k-order fixture would produce more ledger rows than 10k.

## Why it matters

An implementer optimizing for the plan's 1-second budget might produce code
that the ADR would reject as too slow. A designer picking the 3-second
no-skeleton threshold might not realize it is 3x the plan's budget and 15x
the ADR's budget. The two measurements (5ms on 50k rows vs. 4ms on 10k rows)
are consistent with each other (both are very fast) but the fixture-size
discrepancy means they aren't directly comparable.

## Resolution — APPLIED 2026-08-17

**This note's framing was partly wrong, and the fix reflects that.** The three
figures are not three answers to one question; they are answers to three
different questions:

| Figure | Governs |
|---|---|
| `<200ms` p95 (ADR) | the ledger query alone |
| 1s p95 (plan) | what the customer experiences: query + network + render |
| `>3s` (design spec) | the abandon threshold, past which the component renders nothing |

Read that way, nothing was in conflict. The real defect was narrower: no document
stated how the figures related, and the ADR's budget is *stricter* than the plan
it derives from, which inverts the normal handoff direction and reads as an error
until explained.

So no value was changed. One clarifying sentence was added to each of the three
artifacts:

- the plan's AC 2 now names itself the product-facing ceiling and points at the
  other two figures;
- the ADR's Constraints now states its 200ms is "deliberately tighter than the
  work package's 1-second user-visible AC," and why — headroom for render and
  network;
- the design spec now labels its 3s "an abandon threshold, not a performance
  target."

The recommendation below proposed collapsing to a single number. That was
rejected: it would conflate a product requirement with an engineering budget, and
would make the AC fail for a slow render the customer would not have noticed.
Reasoning and the rejected alternatives are in
[ADR-016](../Decisions/ADR-016-Layered-Latency-Budgets-For-Balance-Lookup.md).

## Original recommendation, for the record

## Sources

- `docs/plans/loyalty-points-system.md` line 40 — "within 1 second" budget
- `docs/architecture/loyalty-points-storage.md` line 25 — "<200ms p95" constraint
- `docs/architecture/loyalty-points-storage.md` line 88 — "5ms p95 on 50k rows"
- `docs/designs/loyalty-points-spec.md` line 129 — ">3s" no-skeleton threshold
- `docs/reviews/loyalty-points-review.md` line 28 — "4ms p95 on 10k-row ledger"
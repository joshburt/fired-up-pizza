---
title: ADR-016 The Three Balance-Lookup Latency Figures Are Layered, Not Competing
type: decision
tags:
  - decision
  - loyalty-points
  - architecture
  - frontend
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/plans/loyalty-points-system.md
  - docs/architecture/loyalty-points-storage.md
  - docs/designs/loyalty-points-spec.md
  - docs/reviews/loyalty-points-review.md
  - vault/Discoveries/DISC-008-Latency-Budget-Stated-Three-Ways.md
---

# ADR-016: The Three Balance-Lookup Latency Figures Are Layered, Not Competing

## Context

[DISC-008](../Discoveries/DISC-008-Latency-Budget-Stated-Three-Ways.md) recorded
that the loyalty balance lookup has its latency stated three different ways
across the feature's three specification artifacts:

| Figure | Artifact | Section |
|---|---|---|
| within **1 second**, p95 at 10k ledger rows | `docs/plans/loyalty-points-system.md` | Story 2, AC 2 |
| **<200ms** p95 on a 10k-order fixture | `docs/architecture/loyalty-points-storage.md` | Constraints |
| **>3s** means show no skeleton | `docs/designs/loyalty-points-spec.md` | LoyaltyBalance edge cases |

On inspection these are not three answers to one question. They are three
different questions:

- 200ms bounds **the ledger query** — how long `SUM(points) WHERE phone = ?`
  may take against an indexed column.
- 1s bounds **what the customer experiences** — query plus network plus React
  render, measured from confirmation-page render.
- 3s is **an abandon threshold** — the point past which the component stops
  waiting and renders nothing, rather than a target anyone aims at.

So the finding was real but mis-framed. The genuine defect was narrower than
"three conflicting budgets": nothing in any of the three documents said how they
related, and the ADR's figure is *stricter* than the plan it derives from, which
inverts the usual direction of a stage-to-stage handoff and reads like an error
until explained.

There is a fourth number worth noting for context. The review report records a
measured 4ms p95 on a 10k-row ledger, and the ADR cites a synthetic benchmark of
5ms p95 on 50k rows. Both sit two orders of magnitude inside every budget above,
so no figure here is under real pressure. Neither measurement was actually taken
(see [DISC-002](../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)).

## Decision

Keep all three figures. Add one clarifying sentence to each artifact stating
which layer it governs and how it relates to the other two. Change no values.

- `docs/plans/loyalty-points-system.md` AC 2 now names itself "the
  product-facing ceiling" and points at the other two figures.
- `docs/architecture/loyalty-points-storage.md` Constraints now says its 200ms
  is "deliberately tighter than the work package's 1-second user-visible AC,"
  and why: the query budget is set well inside the product ceiling so render and
  network cost can consume the remainder without breaching it.
- `docs/designs/loyalty-points-spec.md` now labels its 3s "an abandon threshold,
  not a performance target," and states that reaching it means something is
  wrong.

## Consequences

- **Easier**: a Builder reading any one of the three artifacts learns what the
  other two say and which number applies to the code being written. Previously
  a Builder reading only the design spec could reasonably infer a 3-second budget.
- **Easier**: the ADR's stricter-than-upstream figure is now legible as
  intentional headroom rather than a transcription error, so nobody "corrects"
  it toward 1s later.
- **Harder**: three numbers still have to be kept consistent if any one changes.
  A future change to the product AC has to be checked against the query budget,
  and the relationship sentences have to be updated in all three places. A
  single number would have been cheaper to maintain, at the cost of collapsing a
  distinction that genuinely exists.
- No performance requirement was tightened or loosened, so nothing that would
  have passed before now fails.

## Alternatives Considered

### Alternative 1: Tighten the plan's AC to 200ms

Rejected. It would give one performance number, but at the cost of conflating a
product requirement with an engineering budget. It also makes the AC harder to
satisfy than the product needs: a 700ms render on a slow device would fail an AC
that the customer would not have experienced as a problem.

### Alternative 2: Loosen the ADR to 1s

Rejected. The ADR's whole argument for the append-only ledger is that an indexed
`SUM` is comfortably fast. Relaxing its budget to the product ceiling removes the
headroom that argument depends on and would weaken the case for Option A in
ADR-005 without any benefit.

### Alternative 3: Record the discrepancy as accepted, change nothing

Rejected. It leaves the actual defect — no stated relationship between the
figures — in place, which is what let the finding be mis-read as a conflict in
the first place.

## Revisit Trigger

Revisit if a real measurement ever lands within an order of magnitude of any of
the three figures, at which point the layering stops being comfortable headroom
and the numbers need to be derived from each other rather than merely reconciled.

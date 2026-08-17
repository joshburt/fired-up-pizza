---
title: DISC-018 Untracked Low-Severity Review Findings
type: discovery
tags:
  - discovery
  - backlog
  - quality-gate
  - drift
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/reviews/loyalty-points-review.md
  - docs/feedback/2026-04-18.md
  - docs/feedback/2026-04-18.raw.md
  - tickets.md
  - factory-run-report.md
---

# DISC-018: Untracked Low-Severity Review Findings

> [!success] RESOLVED 2026-08-17
> Filed as **FUP-7** in `tickets.md` (accessibility and style sweep covering
> all five findings). See **Resolution** below.

## What was found

Five Low-severity review findings across two reviewed features have no backlog
entry anywhere. Three are documented in `docs/reviews/loyalty-points-review.md`
(JSDoc terseness, missing `aria-live`, zero-value `points_earned` field); two
are in the order-history review per the feedback harvest and the factory run
report (JSDoc terseness, missing `aria-busy` during fetch). Each review
recommended a future cleanup — "a future Style task" or "a future accessibility
sweep" — and no such task or sweep was ever created. The feedback harvest
(2026-04-18) proposed a draft bead for this gap; no ticket or bead for any of
the five findings exists in the repo.

## Evidence

The three loyalty findings in `docs/reviews/loyalty-points-review.md`:

Low-1 (lines 35-42):

> ### Low-1 · JSDoc comment on `award` is terser than project convention
>
> **Location:** `src/db/pointsLedger.ts:32`
> **Severity:** Low
>
> The exported functions in `src/db/orders.ts` each carry a three-line JSDoc
> naming parameters and return value. `award`, `rollback`, and `balance` in
> the new module have single-line comments. Not a bug; worth aligning for
> grep-ability.
>
> **Recommendation:** None required for this release. Consider adding to a
> future Style task.

Low-2 (lines 44-51):

> ### Low-2 · Missing `aria-live` on `LoyaltyBalance`
>
> **Location:** `src/components/LoyaltyBalance.tsx:18`
> **Severity:** Low
>
> The spec didn't mandate `aria-live`, and the balance is rendered once and
> not updated, so technically it's not needed. But screen readers may skip it
> on late arrival. Non-blocking.
>
> **Recommendation:** Add `aria-live="polite"` in a future accessibility sweep.

Low-3 (lines 53-60):

> ### Low-3 · `points_earned` field present even when 0
>
> **Location:** `src/api/orders.ts:107`
> **Severity:** Low
>
> Response body always includes `points_earned: <number>`, including when the
> value is 0. Not wrong, but a little noisy; some API style guides prefer
> omitting zero-valued fields. Our project manifest does not specify.

The order-history review's two Low findings are referenced in
`factory-run-report.md` line 50:

> Reviewer emitted `docs/reviews/order-history-review.md` — APPROVE with 2 Low
> findings (JSDoc terseness, missing `aria-busy` during fetch).

Note: the order-history review file itself does not exist in `docs/reviews/`
(only `loyalty-points-review.md` is present), so the two order-history lows
are documented only secondhand via the run report and the harvest.

The harvest's own warning about accumulation, `docs/feedback/2026-04-18.raw.md`
(A2, lines 91-95):

> - Five total Low-severity findings across the last two reviewed features,
>   none tracked as beads. Each has an explicit "Recommendation: a future
>   accessibility sweep" or "future Style task" that was never created.
> - If these keep accumulating, they become the drift the retrospective warns
>   about.

The harvest classification table, `docs/feedback/2026-04-18.md` row 2
(line 16):

> | 2 | ux | p2 | Five Low-severity review findings (3 loyalty, 2 order-history: JSDoc terseness, missing `aria-live`/`aria-busy`, zero-value fields) have no backlog tracking — each review recommended "a future accessibility sweep" or "Style task" and none exists. | Create a single "accessibility + style sweep" work package covering the five findings, with concrete file:line evidence. | planner |

And its proposed bead Draft 2 (lines 52-70):

> ### Draft 2 — Accessibility + style sweep: 5 Low findings across loyalty + order-history
>
> - **Title:** Accessibility + style sweep: resolve 5 Low findings from loyalty and order-history review reports
> ...
> - **Suggested action:** Planner produces
>   `docs/plans/a11y-and-style-sweep.md` with a checklist. ACs must be
>   measurable — e.g. "`LoyaltyBalance` has `aria-live='polite'`" and
>   "`OrderHistoryPage` sets `aria-busy` during fetch".

The backlog, `tickets.md`, contains six tickets (FUP-1 through FUP-6: menu
display, pizza customization, shopping cart, order placement, order status
tracking, order history). None is an accessibility or style sweep, and no
other file in the repo records such a ticket or bead.

## Why it matters

Each of the five findings is explicitly Low severity and non-blocking, so the
reviews correctly approved their features. But every one of them was left with
a "future" recommendation that was never materialized. Five findings with no
tracking means the deferred work is invisible to the Planner (whose only input
unit is the backlog) and can only resurface if a human re-reads old review
reports. The harvest's warning is precise: untracked deferred findings
accumulate into exactly the drift the retrospective warns about — the backlog
never reflects the real remaining work, so a future release ships with the
same five findings still open.

The proposed draft bead was never filed: the only in-repo backlog artifact
(`tickets.md`) has no accessibility/style entry, and no bead file exists in
the repo for it. (Bead state itself is external to this repo; the in-repo
evidence is absence from `tickets.md` and absence of any bead draft beyond the
harvest proposal.)

## Resolution — APPLIED 2026-08-17

Filed as **FUP-7** in `tickets.md`: "Accessibility and style sweep — five Low
review findings." One ticket rather than five, matching the harvest's own Draft 2
recommendation to handle them as a single sweep.

Its acceptance criteria cover all five findings and preserve one nuance: Low-3
(`points_earned` present even when 0) is **not** a change request. The reviewer
already ruled "leave as-is; explicit zero is easier to consume than a missing
field," so the ticket asks for that choice to be recorded as a documented
decision rather than silently reverted by whoever picks the ticket up.

Two of the five findings come from the order-history review, which does not exist
as a file; their descriptions are taken from the `factory-run-report.md`
order-history row (JSDoc terseness, missing `aria-busy` during fetch), the only
surviving record of them.

## Original recommendation, for the record


This note changes nothing. If ever acted on, a single "accessibility + style
sweep" work package covering the five findings would be filed with concrete
file:line evidence (as the harvest's Draft 2 proposes). Filing beads or editing
any review is out of scope for this record-only pass.

## Sources

- `docs/reviews/loyalty-points-review.md` — Low-1, Low-2, Low-3 (lines 35-60)
- `docs/feedback/2026-04-18.raw.md` — A2 (lines 86-95)
- `docs/feedback/2026-04-18.md` — row 2 (line 16), Draft 2 (lines 52-70)
- `factory-run-report.md` — line 50 (order-history 2 Lows)
- `tickets.md` — full backlog, no accessibility/style entry
- `docs/reviews/` — listing showing only `loyalty-points-review.md`
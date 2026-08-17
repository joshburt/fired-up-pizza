---
title: DISC-019 Loyalty Out-of-Scope Items Untracked
type: discovery
tags:
  - discovery
  - backlog
  - loyalty-points
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/plans/loyalty-points-system.md
  - tickets.md
  - docs/feedback/2026-04-18.md
  - docs/feedback/2026-04-18.raw.md
---

# DISC-019: Loyalty Out-of-Scope Items Untracked

> [!success] RESOLVED 2026-08-17
> Filed as **FUP-8** (redemption), **FUP-9** (backfill), **FUP-10** (admin
> dashboard), and **FUP-11** (anti-abuse) in `tickets.md`. See **Resolution**
> below.

## What was found

`docs/plans/loyalty-points-system.md` lists four items in its Scope OUT
section with no tracking ticket or bead for any of them. The plan explicitly
defers each to a "future work package" or "separate one-off script" or
"staff-facing dashboard story" or "future concern in the ADR", but none of
those deferred items appears in `tickets.md` or any other backlog artifact.
The feedback harvest (2026-04-18) flagged this and proposed dormant beads; none
were ever filed.

## Evidence

`docs/plans/loyalty-points-system.md` Scope OUT (lines 66-70):

> **OUT**
>
> - Redemption flow (customer spending points) — future work package
> - Historical backfill for orders placed before this feature ships — separate
>   one-off script, not a feature
> - Admin UI for viewing all customers' balances — a staff-facing dashboard
>   story, out of scope
> - Anti-abuse (points awarded for a cancelled-and-reordered flow) —
>   acknowledged as a future concern in the ADR

The in-repo backlog, `tickets.md`, contains six tickets (FUP-1 through FUP-6:
menu display, pizza customization, shopping cart, order placement, order status
tracking, order history). None of the four out-of-scope items has a matching
ticket, and no other file in the repo records a bead or ticket for them.

The feedback harvest classification table, `docs/feedback/2026-04-18.md` row 3
(line 17):

> | 3 | docs | p2 | Loyalty work-package lists 4 out-of-scope items (redemption flow, historical backfill, admin UI, anti-abuse) as "future work package" but no tracking beads exist. | File one bead per out-of-scope item with a one-sentence scope note, label as `needs-plan`, so they surface in `bd ready` when priority changes. | planner |

The harvest's proposed Draft 3 bead (lines 72-88):

> ### Draft 3 — Track loyalty out-of-scope items as dormant beads
>
> - **Title:** File one tracking bead per loyalty out-of-scope item (redemption,
>   backfill, admin UI, anti-abuse)
> ...
> - **Evidence:** `docs/plans/loyalty-points-system.md` "Scope → OUT" (4 items).
>   No corresponding beads in current `bd list`.
> - **Observed:** Explicit scope-out decisions were made but no durable
>   tracking exists. A future customer request or staff ask will re-surface
>   them with lost context.
> - **Expected:** 4 dormant beads with titles like "Loyalty: redemption flow
>   (deferred)", each priority `p2`, labelled `needs-plan` + `deferred`.

The raw harvest (`docs/feedback/2026-04-18.raw.md` A3, lines 97-106) also
flags the same gap:

> ### A3 · Out-of-scope items from loyalty work package never tracked
>
> Source: `docs/plans/loyalty-points-system.md` "Scope → OUT".
> - Redemption flow (future work package) — no bead filed.
> - Historical backfill for orders placed pre-feature — no bead filed.
> - Admin UI for staff balance view — no bead filed.
> - Anti-abuse (cancel-and-reorder) — acknowledged in ADR, no bead filed.
> - Without a tracking bead, these will re-surface only when a customer or
>   staff request triggers them — which defeats the point of scoping them out
>   explicitly.

No evidence of the proposed dormant beads being filed exists in the repo.
(Bead state is managed by an external `bd` tool; in-repo verification is
limited to the absence of entries in `tickets.md`.)

## Why it matters

The Scope OUT section of the loyalty plan is the project's explicit record of
what was deferred and why. Without tracking, those deferred items are invisible
to the Planner's next work cycle. When a customer asks "can I spend my points?"
or a staff member asks "how do I see balances?", the context recorded in the
work package — the scope decisions, the ADR references, the design rationale —
is lost because no durable tracking bead points back to it. The harvest's
proposal of dormant beads (labelled `deferred`, surfaced only when promoted)
is exactly the pattern that prevents this loss, and it was never executed.

## Resolution — APPLIED 2026-08-17

All four Scope-OUT items are now tracked in `tickets.md`, one ticket each:

| Item | Ticket | Priority |
|---|---|---|
| Redemption flow | **FUP-8** | P2 |
| Historical backfill | **FUP-9** | P2 |
| Admin balance dashboard | **FUP-10** | P2 |
| Anti-abuse (cancel-and-reorder) | **FUP-11** | **P1** |

Anti-abuse was filed a priority above the other three because it is a
money-integrity vector rather than a missing feature, and constitution
Article III treats silent monetary corruption as a category this project cannot
tolerate.

FUP-8's acceptance criteria record that the balance query needs no change to
support redemption, because ADR-014 established it as an unfiltered `SUM` across
all `type` values. That was the reason the append-only ledger reserved a `redeem`
type in the first place, and it is worth stating so nobody reintroduces a
filtered query while implementing it.

## Original recommendation, for the record


This note changes nothing. If ever acted on, four dormant beads would be filed
(one per out-of-scope item) referencing the exact bullet in the loyalty work
package, as the harvest's Draft 3 proposes. Filing beads or editing the plan
is out of scope for this record-only pass.

## Sources

- `docs/plans/loyalty-points-system.md` — lines 66-70 (Scope OUT)
- `tickets.md` — full backlog, no loyalty-deferred items
- `docs/feedback/2026-04-18.md` — row 3 (line 17), Draft 3 (lines 72-88)
- `docs/feedback/2026-04-18.raw.md` — A3 (lines 97-106)
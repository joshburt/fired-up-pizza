---
title: DISC-015 PROJECT_OVERVIEW Open Questions Are Superseded
type: discovery
tags:
  - discovery
  - drift
  - domain
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_OVERVIEW.md
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
---

# DISC-015: PROJECT_OVERVIEW Open Questions Are Superseded

> [!success] RESOLVED 2026-08-17
> The two settled questions are now annotated **SETTLED** in place, with pointers
> to the manifest, the constitution, and the backfilled ADRs. The two genuinely
> open ones are labelled as such. See **Resolution** below.

> [!warning] STALE
> This note records that `docs/PROJECT_OVERVIEW.md` section 4 presents two
> design questions as open that `docs/PROJECT_MANIFEST.md` and the constitution
> have since settled. The note itself does not edit `PROJECT_OVERVIEW.md` or
> resolve the staleness; it documents the divergence.

## What was found

`docs/PROJECT_OVERVIEW.md` section 4 lists four "Open Questions / Concerns".
Two have been settled by the manifest and constitution since the overview was
written; the other two remain genuinely open.

**Settled — no longer open for debate:**

1. **Order status backtracking** — PROJECT_OVERVIEW asks "Is that linear path
   rigid enough, or do we need backtracking (e.g., ready -> preparing because
   something was wrong)?" Both the manifest and the constitution answer this
   with a clear "no backtracking."
2. **Customization pricing** — PROJECT_OVERVIEW asks "the domain model needs
   to land on whether prices are cached on the order item or recomputed from
   the menu at display time." The manifest rules this out: recompute, never
   cache.

**Genuinely open:**

3. **Phone number as identity** — PROJECT_OVERVIEW notes "adequate for MVP,
   but will almost certainly need something sturdier (magic link, OTP) if the
   restaurant grows. The factory's ADRs should make it easy to swap this out
   later." No subsequent document has settled this; it is a design constraint
   the MVP acknowledges and defers.
4. **Testing strategy for the kitchen-facing dashboard** — PROJECT_OVERVIEW
   asks for "disproportionate attention" from Designer and Reviewer. This is
   a team priority call, not a design question, and remains a live concern.

## Evidence

`docs/PROJECT_OVERVIEW.md` section 4 (lines 44-48):

> - **Order status transitions**: the current model is `placed → preparing →
>   ready → delivered | cancelled`. Is that linear path rigid enough, or do we
>   need backtracking (e.g., ready → preparing because something was wrong)?
> - **Customization pricing**: toppings have prices, sizes are multipliers —
>   the domain model needs to land on whether prices are cached on the order
>   item or recomputed from the menu at display time.
> - **Phone number as identity**: adequate for MVP, but will almost certainly
>   need something sturdier (magic link, OTP) if the restaurant grows. The
>   factory's ADRs should make it easy to swap this out later.
> - **Testing strategy for the kitchen-facing dashboard**: the customer-facing
>   flows are easier to reason about than the staff-facing ones. Want the
>   Designer and Reviewer agents to pay disproportionate attention to staff
>   flows.

`docs/PROJECT_MANIFEST.md` line 60 — pricing rule:

> Pricing rule: prices are **recomputed from the menu at display time** rather
> than cached on `OrderItem`. The schema stores only references; display logic
> joins through MenuItem + Topping.

`docs/PROJECT_MANIFEST.md` line 62 — status transitions:

> Status transitions: **linear only** — `placed → preparing → ready →
> delivered`. `cancelled` is reachable from any non-terminal state.
> Backtracking (e.g. `ready → preparing`) is explicitly out of scope; if staff
> need to undo a transition, they cancel and re-create.

`.specify/memory/constitution.md` Technology & Domain Constraints:

> Order status transitions are linear only: `placed → preparing → ready →
> delivered`. `cancelled` is reachable from any non-terminal state.
> Backtracking (e.g. `ready → preparing`) is out of scope — staff cancel and
> re-create instead.

`.specify/memory/constitution.md` Article III:

> Order pricing is recomputed from `MenuItem` + `Topping` at display time;
> unit prices are never cached on `OrderItem`.

## Why it matters

`PROJECT_OVERVIEW.md` is the first document in the `docs/` tree and is intended
as a high-level introduction. If a new agent, contributor, or factory operator
reads it to understand the project's open questions, they will encounter two
that are presented as unsettled design decisions but are in fact settled by the
two documents that outrank the overview — the manifest (Article I's single
source of truth) and the constitution (supreme). The overview is stale, not
factually wrong, but stale documentation is worse than missing documentation
per Article VI: it misleads without announcing itself as stale. This is the
clearest candidate in the repo for a `STALE` marker.

## Resolution — APPLIED 2026-08-17

`docs/PROJECT_OVERVIEW.md` § 4 was annotated, not pruned. The two answered
questions are marked **SETTLED — kept here for provenance** and each now names
where the answer lives:

| Question | Marked | Answer lives in |
|---|---|---|
| Order status backtracking | SETTLED | `docs/PROJECT_MANIFEST.md` § Domain Model; constitution § Technology & Domain Constraints; [ADR-008](../Decisions/ADR-008-Linear-Order-Status-No-Backtracking.md) |
| Prices cached vs recomputed | SETTLED | `docs/PROJECT_MANIFEST.md` § Domain Model; constitution Article III; [ADR-009](../Decisions/ADR-009-Recompute-Prices-Rather-Than-Cache.md) |
| Phone number as identity | still genuinely open | — |
| Kitchen-dashboard testing strategy | still genuinely open | — |

A section preamble states that two of four were answered after the document was
written, and that they are kept rather than deleted so the trail from intake
question to decision stays visible. Deleting them would have removed the evidence
that the decisions in ADR-008 and ADR-009 were answers to real questions somebody
actually raised, which is most of their value as backfilled ADRs.

The preamble also records honestly that **no source gives the date** either
question was decided. An earlier draft of this annotation carried an invented
`2026-04-xx`, which was removed.

This note carried the vault's only `> [!warning] STALE` marker. The staleness it
described is now annotated at the source, so the marker documents a condition
that has been addressed rather than one still live.

Original recommendation, for the record:

> This note changes nothing. If ever corrected, `docs/PROJECT_OVERVIEW.md` would
> replace the two settled questions with a brief note that they are resolved per
> the manifest — e.g., "Status transitions are linear; backtracking is explicitly
> out of scope (see PROJECT_MANIFEST.md § Domain Model). Pricing is recomputed
> from MenuItem + Topping at display time; unit prices are never cached on
> OrderItem." Editing PROJECT_OVERVIEW.md is out of scope for this record-only
> pass.

## Sources

- `docs/PROJECT_OVERVIEW.md` — lines 44-48
- `docs/PROJECT_MANIFEST.md` — lines 60, 62
- `.specify/memory/constitution.md` — Article III, Technology & Domain
  Constraints section
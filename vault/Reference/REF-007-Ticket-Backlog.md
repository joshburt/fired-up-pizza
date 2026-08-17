---
title: REF-007 Ticket Backlog
type: reference
tags:
  - reference
  - backlog
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - tickets.md
  - docs/plans/loyalty-points-system.md
---

# REF-007: Ticket Backlog

> [!info] Mirrored content
> This note mirrors `tickets.md` (repo root) and
> `docs/plans/loyalty-points-system.md`. Those files are authoritative;
> if either disagrees with this note, the source wins and this note is
> the defect.

## Ticket Table

From `tickets.md` (repo root), FUP-1 through FUP-6:

| ID | Title | Priority | Status | One-line scope |
|---|---|---|---|---|
| FUP-1 | Menu display page | P0 | Open | Display menu grouped by category, grayed out unavailable items, dollar prices |
| FUP-2 | Pizza customization | P0 | Open | Size/crust/topping selection with live price update |
| FUP-3 | Shopping cart | P0 | Open | Add/remove items, adjust quantities, running total, persist per session |
| FUP-4 | Order placement | P1 | Open | Name + phone validation, save to DB with status "placed", confirmation page |
| FUP-5 | Order status tracking | P1 | Open | Customer lookup by phone, visual progress indicator, staff status updates |
| FUP-6 | Order history page | P2 | Open | Past orders by phone, reverse chronological, items/total/status |

### Follow-On Backlog, FUP-7 through FUP-14

Appended to `tickets.md` on 2026-08-17 to track work that had been decided or
recommended but never filed anywhere. Unlike FUP-1 to FUP-6 these are not
dependency-ordered against each other. Recovered from
`../Discoveries/DISC-018-Untracked-Low-Severity-Findings.md`,
`../Discoveries/DISC-019-Loyalty-Out-Of-Scope-Items-Untracked.md`, and
`../Discoveries/DISC-020-Stale-Harvest-Cycle-2026-04-17.md`.

| ID | Title | Priority | Status | One-line scope |
|---|---|---|---|---|
| FUP-7 | Accessibility and style sweep | P2 | Open | Resolve five Low findings: JSDoc terseness, `aria-live`, `aria-busy`, zero-value field decision |
| FUP-8 | Loyalty points redemption flow | P2 | Open | Spend points via `redeem` ledger rows; balance query unchanged per ADR-014 |
| FUP-9 | Historical points backfill | P2 | Open | Idempotent one-off script for pre-loyalty orders, with dry-run |
| FUP-10 | Admin balance dashboard | P2 | Open | Staff view of balances, recomputed from ledger, no phone numbers in logs |
| FUP-11 | Anti-abuse, cancel-and-reorder | **P1** | Open | Cancel-and-reorder cycles must not net positive points |
| FUP-12 | Prompt-edit promotion threshold | P2 | Open | Define when a repeated correction becomes a feedback-loop rule |
| FUP-13 | Audit prompts for aspirational lines | P2 | Open | Rewrite preference-phrased prompt lines as imperatives |
| FUP-14 | `revalidateOnMount` on balance UIs | P2 | Open | Generalize the stale-balance fix beyond the confirmation page |

FUP-11 carries a higher priority than its three DISC-019 siblings because points
farming is a money-integrity vector, which constitution Article III treats as an
intolerable class of failure rather than a missing feature.

### FUP-15

Filed later than FUP-7 through FUP-14, during the resolution of
`../Discoveries/DISC-003-Missing-Build-Config-Files.md`, and initially missed
when this note was last synced — a small recurrence of the exact
`Reference/`-drift risk ADR-004 warned this note type carries.

| ID | Title | Priority | Status | One-line scope |
|---|---|---|---|---|
| FUP-15 | Create the build configuration so the app actually runs | **P0** | Open | No Tailwind/PostCSS/Vite/ESLint config, no `node_modules`; blocks every other ticket |

FUP-15 carries **P0**, above every other ticket including FUP-1, because nothing
in FUP-1 through FUP-14 can be built or verified until it lands, and it falsifies
constitution Article V's promise that the app runs with
`npm install && npm run dev` and no other setup.

## File Location — discrepancy resolved

`AGENTS.md` used to state `docs/tickets.md` as the backlog location. The file is
at **repo root** `tickets.md`; there is no `docs/tickets.md`. `AGENTS.md` was
corrected on 2026-08-17, so the two now agree. See
`../Discoveries/DISC-013-Agents-Md-Misplaces-Tickets-And-Decisions.md`.

## Loyalty Points Work Package

No ticket covers the loyalty **earn-and-display** feature itself, in either
FUP-1 to FUP-6 or the follow-on range. FUP-8 to FUP-11 track work *deferred by*
that feature, so the backlog now records loyalty's follow-ons without recording
loyalty. A loyalty points work package exists at
`docs/plans/loyalty-points-system.md` (bead `fup-loyalty-2026-04-10`).
The work package's own References section notes: "there is no existing
loyalty ticket; this work package was created from a bead initiated by
the founder."

## Sources

- `tickets.md` — full ticket backlog (FUP-1 through FUP-15)
- `docs/plans/loyalty-points-system.md` — References section noting
  absence of a loyalty ticket
---
title: ADR-008 Linear Order Status — No Backtracking
type: decision
tags:
  - decision
  - domain
  - architecture
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - docs/PROJECT_OVERVIEW.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - .specify/memory/constitution.md
---

> [!info] Backfilled record
> This ADR is a backfill written on 2026-08-17 documenting a domain-model
> decision that was made during initial project scoping and is recorded in
> `docs/PROJECT_MANIFEST.md` § Domain Model. It is also constitutionalised
> in the constitution § Technology & Domain Constraints and enforced as a
> quality gate in `docs/SOFTWARE_FACTORY_MANIFEST.md`.

# ADR-008: Linear Order Status — No Backtracking

## Context

An order in a pizza kitchen moves through a predictable sequence: it is
placed, then prepared, then ready for pickup, then delivered. The question
was whether the state machine should allow backtracking (e.g., marking a
pizza "ready → preparing" because something was wrong) or enforce a strict
forward-only flow.

The manifest and constitution both state the rule and the workaround. The
PROJECT_OVERVIEW records this as a genuinely open question at the time of
writing, creating a conflict.

## Decision

The status flow is linear and forward-only, quoted verbatim from
`docs/PROJECT_MANIFEST.md` § Domain Model:

> Status transitions: **linear only** — `placed → preparing → ready →
> delivered`. `cancelled` is reachable from any non-terminal state.
> Backtracking (e.g. `ready → preparing`) is explicitly out of scope; if
> staff need to undo a transition, they cancel and re-create.

The constitution § Technology & Domain Constraints states the same rule:

> Order status transitions are linear only: `placed → preparing → ready →
> delivered`. `cancelled` is reachable from any non-terminal state.
> Backtracking (e.g. `ready → preparing`) is out of scope — staff cancel
> and re-create instead.

## Consequences

- **Easier**: a simple state machine with no backward edges. The `status`
  column can be a `TEXT CHECK` constraint or a single enum; no transition
  table, no history table, no undo logic. The cancel-and-recreate
  workaround gives staff a way to handle mistakes without adding complexity
  to the state machine.
- **Harder**: staff who accidentally advance an order to the wrong status
  must cancel it and create a new order. This loses the original order's
  history (timestamps, customizations) in the UI — the cancelled order
  remains in the database but is no longer actionable. This is an explicit
  scope trade-off, not an oversight.

> [!attention] CONFLICT
> `docs/PROJECT_OVERVIEW.md` §4 lists this as an open question:
> > **Order status transitions**: the current model is `placed → preparing
> > → ready → delivered | cancelled`. Is that linear path rigid enough, or
> > do we need backtracking (e.g., ready → preparing because something was
> > wrong)?
>
> The manifest and constitution treat the rule as settled. The overview
> appears to have been written before the decision was finalised and was
> never updated to reflect the resolution. See
> `../Discoveries/DISC-015-Project-Overview-Open-Questions-Superseded.md`
> (referenced discovery; file not yet present in this tree as of
> 2026-08-17).

> [!question] UNDOCUMENTED
> No source records why the team chose a linear forward-only model over a
> richer state machine with undo transitions. The decision is stated as a
> rule with a workaround, but the reasoning that led to "out of scope" for
> backtracking is not recorded. The `docs/SOFTWARE_FACTORY_MANIFEST.md`
> quality gates enforce the rule without explaining it.

## Alternatives Considered

### Alternative 1: Bidirectional state machine with undo

Rejected as out of scope. A bidirectional model would require a transition
table, a history log, and permission rules for who can undo which
transition — all additional surface area for an MVP that the
cancel-and-recreate workaround handles at negligible cost.

### Alternative 2: Permit only `ready → preparing` backtracking (the most common kitchen error)

Rejected. A partial-backtracking model introduces a special case that
complicates the state machine without clear benefit over the universal
cancel-and-recreate workaround. The manifest explicitly rejects partial
backtracking.

## Revisit Trigger

Revisit if cancel-and-recreate is a frequent complaint in staff feedback.
The first sign of strain would be staff asking for an "undo advance" button,
which would warrant reopening this decision.

## Sources

- `docs/PROJECT_MANIFEST.md` § Domain Model — the canonical rule and
  workaround
- `.specify/memory/constitution.md` § Technology & Domain Constraints —
  constitutionalised version of the same rule
- `docs/PROJECT_OVERVIEW.md` §4 — the open question that conflicts with the
  settled rule; linked discovery notes the drift
- `docs/SOFTWARE_FACTORY_MANIFEST.md` § Quality Gates — Stage 2 and Stage 5
  enforce the linear flow
- `../Discoveries/DISC-015-Project-Overview-Open-Questions-Superseded.md`
  (referenced discovery)
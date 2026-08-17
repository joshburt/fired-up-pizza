---
title: CON-002 Order Lifecycle State Machine
type: concept
tags:
  - concept
  - domain
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/PROJECT_OVERVIEW.md
---

# CON-002: Order Lifecycle State Machine

## What it is

An order moves through exactly four linear statuses: `placed → preparing →
ready → delivered`. A fifth status, `cancelled`, is reachable from any
non-terminal state. `docs/PROJECT_MANIFEST.md` (Domain Model) states it
directly: "Status transitions: **linear only** — `placed → preparing → ready →
delivered`. `cancelled` is reachable from any non-terminal state." The same
rule appears in the constitution's Technology & Domain Constraints, worded as
"Order status transitions are linear only" with the same arrow sequence.

The two sources say the same thing about backtracking. Manifest: "Backtracking
(e.g. `ready → preparing`) is explicitly out of scope; if staff need to undo a
transition, they cancel and re-create." Constitution: "Backtracking (e.g.
`ready → preparing`) is out of scope — staff cancel and re-create instead."
The staff remedy is the cancel-and-recreate flow, not a status undo.

The pipeline treats this rule as a quality gate. `docs/SOFTWARE_FACTORY_MANIFEST.md`
Stage 2 (Architect) passes only when the ADR "preserves the linear status flow
(`placed → preparing → ready → delivered`, plus `cancelled`)."

## Why it matters

The manifest's Review Standards list "Status transitions in code match the
documented linear flow — no backtracking paths" under Spec Compliance, and its
Severity Scale grades a "broken status flow" as a **High** severity finding.
The constitution (Article II rationale) calls out category errors "at compile
time rather than at runtime in front of a customer." A transition that moves
backwards is a spec violation, not a stylistic choice, because it undermines
the single canonical view of every order that the product exists to provide
(see CON-001).

## Rules that follow from it

- "Status transitions: **linear only** — `placed → preparing → ready →
  delivered`. `cancelled` is reachable from any non-terminal state."
  (docs/PROJECT_MANIFEST.md, Domain Model)
- "Backtracking (e.g. `ready → preparing`) is explicitly out of scope; if staff
  need to undo a transition, they cancel and re-create."
  (docs/PROJECT_MANIFEST.md, Domain Model)
- "Order status transitions are linear only: `placed → preparing → ready →
  delivered`. `cancelled` is reachable from any non-terminal state."
  (.specify/memory/constitution.md, Technology & Domain Constraints)
- "Status transitions in code match the documented linear flow — no
  backtracking paths." (docs/PROJECT_MANIFEST.md, Review Standards)
- "broken status flow" is a **High** severity finding.
  (docs/PROJECT_MANIFEST.md, Review Standards, Severity Scale)
- Stage 2 (Architect) passes when the ADR "preserves the linear status flow
  (`placed → preparing → ready → delivered`, plus `cancelled`)."
  (docs/SOFTWARE_FACTORY_MANIFEST.md, Quality Gates)

## Sources

- `docs/PROJECT_MANIFEST.md`: Domain Model states the linear flow, the
  cancellation rule, and the cancel-and-recreate remedy; Review Standards
  make it a check and a High-severity category.
- `.specify/memory/constitution.md`: Technology & Domain Constraints restates
  the same transition rule and the no-backtracking remedy.
- `docs/SOFTWARE_FACTORY_MANIFEST.md`: Stage 2 quality gate requires the ADR
  to preserve the linear flow.
- `docs/PROJECT_OVERVIEW.md`: §4 lists linearity vs. backtracking as an open
  question.

> [!attention] CONFLICT
> `docs/PROJECT_OVERVIEW.md` §4 still lists the transitions as an open
> question: "Is that linear path rigid enough, or do we need backtracking
> (e.g., ready → preparing because something was wrong)?" Both the manifest
> and the constitution settle it as linear-only with no backtracking. The
> overview has not been updated. See
> [DISC-015](../Discoveries/DISC-015-Project-Overview-Open-Questions-Superseded.md).

Related notes: [CON-001](CON-001-Fired-Up-Pizza-Product-Concept.md),
[CON-003](CON-003-Domain-Model-Entities.md).

---
title: CON-012 Bead As Unit Of Work
type: concept
tags:
  - concept
  - backlog
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/plans/loyalty-points-system.md
  - docs/releases/loyalty-points-gate.md
  - docs/gates/approve_deploy.md
  - docs/feedback/2026-04-18.md
  - DECISIONS.md
---

# CON-012: Bead As Unit Of Work

## What it is

A bead is the tracked unit of work an agent picks up. The clearest example in
this repo is the loyalty-points bead: `docs/plans/loyalty-points-system.md`
opens with "**Bead:** `fup-loyalty-2026-04-10`" and `docs/releases/loyalty-points-gate.md`
records the bead's approval: "`bd approve fup-loyalty-2026-04-10` recorded in
bead history." The capstone run used a bead with the same shape,
`fup-order-history-2026-04-16` (`docs/factory-wiring.md` and
`factory-run-report.md` reference beads and slings throughout).

What the repo documents about beads, honestly:

- A bead has an ID. Examples: `fup-loyalty-2026-04-10`, `fup-order-history-2026-04-16`,
  and the DECISIONS.md sling IDs `mc-a1b2c3`, `mc-d4e5f6`, `mc-g7h8i9`.
- Beads are created and manipulated with `bd` commands. `docs/gates/approve_deploy.md`
  defines the approval pair: "Bead command to approve: `bd approve <bead-id>`"
  and "Bead command to reject: `bd reject <bead-id> --comment "..."`."
  `docs/factory-wiring.md` shows a `bd create` in the pipeline diagram
  (`FR[Feature Request<br/>bd create] --> P[Planner]`). `docs/feedback/2026-04-18.md`
  references `bd list`, `bd ready`, and beads with labels such as
  `customer-reported` and `needs-plan`.
- Beads carry a description, labels, and comments. The feedback harvest says
  the Planner decomposes a bead "like any other feature request"
  (`feedback-loops/external-customer-points-discrepancy.md`).
- A bead's ID travels with the work across every stage. `factory-run-report.md`
  (Retrospective, Keep): "Every stage referenced the same
  `fup-order-history-2026-04-16` bead, and `bd show` at any time told us where
  the work was."

What the repo does NOT define: no file in this repo specifies the bead data
model, the full `bd` CLI surface, or the bead lifecycle (statuses, transitions,
retention). The bead concept is used throughout the docs as if shared with an
external factory toolchain, but the tool itself is not documented in-tree. The
in-repo backlog is `tickets.md` (FUP-1 through FUP-6), which says: "Import them
as beads with `bd create` or use them as feature requests for the Planner
agent."

## Why it matters

The bead is the through-line of the pipeline. `docs/PROJECT_MANIFEST.md` (Task
Inputs) starts the pipeline from "Human / GitHub Issues"; a bead carries the
feature request into the Planner, and `docs/plans/loyalty-points-system.md`
proves the chain by naming the bead that produced it. `DECISIONS.md`'s header
explains the historical role: "Every entry names the bead that triggered the
change, the rule added, and what happened on the next sling." `docs/feedback/2026-04-18.md`
uses beads as the primary signal source: "No error tracker, metrics, logs, or
CI signals are accessible. All signals are artifact-derived (beads,
retrospectives, feedback loops, reviews, gates)."

## Rules that follow from it

- "**Bead:** `fup-loyalty-2026-04-10`" is the tracked unit for the loyalty
  feature. (docs/plans/loyalty-points-system.md)
- "Bead command to approve: `bd approve <bead-id>` / Bead command to reject:
  `bd reject <bead-id> --comment "..."`." (docs/gates/approve_deploy.md)
- "`bd approve fup-loyalty-2026-04-10` recorded in bead history."
  (docs/releases/loyalty-points-gate.md)
- "Import them as beads with `bd create` or use them as feature requests for
  the Planner agent." (tickets.md)
- "The Planner processes the bead like any other feature request."
  (feedback-loops/external-customer-points-discrepancy.md)

> [!question] UNDOCUMENTED
> The bead data model and the full `bd` command set are not defined in this
> repo. `bd create`, `bd approve`, `bd reject`, `bd list`, `bd ready`, `bd
> show`, bead labels, and bead history all appear in artifact docs, but no
> file specifies what a bead is beyond these usages. The external support
> integration (`packs/workshop` Gmail integration referenced in
> `feedback-loops/external-customer-points-discrepancy.md`) is likewise
> outside this tree.

## Sources

- `docs/plans/loyalty-points-system.md`: names the loyalty bead and the
  Planner run that produced the work package.
- `docs/releases/loyalty-points-gate.md`: records the bead approval command
  and the bead history entry.
- `docs/gates/approve_deploy.md`: defines `bd approve` and `bd reject`.
- `docs/feedback/2026-04-18.md`: uses `bd` commands and bead labels as the
  backlog mechanism and the harvest signal source.
- `DECISIONS.md`: header and entries show the bead-to-sling relationship and
  the bead IDs used in L1 calibration.

Related notes: [CON-007](CON-007-File-Based-Stage-Handoffs.md),
[CON-013](CON-013-Sling-And-Prompt-Edit-Cycle.md).
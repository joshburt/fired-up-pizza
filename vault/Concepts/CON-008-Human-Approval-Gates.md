---
title: CON-008 Human Approval Gates
type: concept
tags:
  - concept
  - pipeline
  - human-gate
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/factory-wiring.md
  - docs/gates/approve_deploy.md
  - docs/formula/loyalty-points-graph.yaml
---

# CON-008: Human Approval Gates

## What it is

Two of the seven pipeline stages require a human to approve the artifact before
the next stage runs. `docs/SOFTWARE_FACTORY_MANIFEST.md` (Human Gates) names
both:

- **Gate 1: After Architect, before Designer.** The human confirms the
  architectural direction before design and code commit to it. The SFM says:
  "Use this gate to confirm the architectural direction (e.g., how status
  transitions are implemented, how pricing recomputation is layered) before
  downstream design and code commit to it."
- **Gate 2: After Reviewer, before the release gate.** The human confirms no
  High severity findings remain and any deferred Medium findings are explicitly
  accepted. The SFM says: "Use this gate to confirm no `High` severity
  findings remain and that any deferred `Medium` findings are explicitly
  accepted."

`docs/factory-wiring.md` (Human Gates) uses the same two-gate model and adds
the bead command: "a human initials `bd approve <bead>` before the Deployer
runs." `docs/gates/approve_deploy.md` provides the specific commands: "Bead
command to approve: `bd approve <bead-id>`" and "Bead command to reject:
`bd reject <bead-id> --comment "..."`."

The formula graph (`docs/formula/loyalty-points-graph.yaml`) encodes both
gates in machine-readable form. The architect gate has `type: human` with
`justification: docs/gates/approve_architect.md`. The review gate has `type:
human` with `justification: docs/gates/approve_deploy.md` and a prompt that
lists three checks: no open Medium/High findings, tests green, branch
mergeable with main.

`docs/gates/approve_deploy.md` lists what the second-gate approver must verify
in a five-row table (verdict is APPROVE, no open High findings, tests pass,
branch is mergeable, related tickets closed), and describes the worst-case
scenario if the gate is skipped: "The Deployer emits a PASS gate, a human
treats the gate as the green light to merge, and the feature ships with an
unresolved Medium finding that later produces a production incident."

## Why it matters

The gates are the project's answer to the question "what can a human review
that an agent cannot?" The SFM says "All other handoffs are machine-automated
via `docs/formula/loyalty-points-graph.yaml`." Only the two architect and
release-gate handoffs need a human. `docs/gates/approve_deploy.md` explains why
the second gate exists: "The Reviewer is authorized to produce an `APPROVE`
verdict. The Deployer is authorized to push a release gate to PASS. But a
human confirms the handoff between them because the Deployer's actions —
merging to main, evaluating binary release criteria, marking a feature
deployment-ready — are harder to reverse than the Reviewer's."

Note on naming: `docs/gates/approve_deploy.md` and `docs/factory-wiring.md`
predate the vocabulary rename in ADR-017 and still call the final stage "the
Deployer"; it is the release gate.

## Rules that follow from it

- "**Gate 1 — After Architect:** Human approves the ADR before the Designer
  runs." (docs/SOFTWARE_FACTORY_MANIFEST.md, Human Gates)
- "**Gate 2 — After Reviewer:** Human approves the review report before the
  release gate runs." (docs/SOFTWARE_FACTORY_MANIFEST.md, Human Gates)
- "Two gates along this pipeline require human approval before the next agent
  can start: 1. After Architect, before Designer ... 2. After Reviewer, before
  Deployer." (docs/factory-wiring.md, Human Gates)
- "Bead command to approve: `bd approve <bead-id>` / Bead command to reject:
  `bd reject <bead-id> --comment "..."`." (docs/gates/approve_deploy.md)
- The formula graph encodes both gates as `type: human` with specific
  `justification` files. (docs/formula/loyalty-points-graph.yaml)

> [!question] UNDOCUMENTED
> `docs/formula/loyalty-points-graph.yaml` (line 34) references
> `justification: docs/gates/approve_architect.md` for the architect gate, but
> that file does not exist in the repo. Only `docs/gates/approve_deploy.md`
> exists. The architect gate's approval criteria and rationale are documented
> only in the formula graph's inline prompt, not in a standalone file named
> by the graph.

## Sources

- `docs/SOFTWARE_FACTORY_MANIFEST.md`: Human Gates section defines the two
  gates and their purpose.
- `docs/factory-wiring.md`: Human Gates section names the two gates and
  introduces the `bd approve` command.
- `docs/gates/approve_deploy.md`: the full gate definition for the second
  gate: stage, commands, verification table, worst-case scenario, and removal
  criteria.
- `docs/formula/loyalty-points-graph.yaml`: machine encoding of both gates
  with prompts and justification file references.

Related notes: [CON-006](CON-006-Seven-Stage-Agent-Pipeline.md),
[CON-007](CON-007-File-Based-Stage-Handoffs.md),
[CON-012](CON-012-Bead-As-Unit-Of-Work.md).
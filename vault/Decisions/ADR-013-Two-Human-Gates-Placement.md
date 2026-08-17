---
title: ADR-013 Two Human Gates — Placement and Rationale
type: decision
tags:
  - decision
  - pipeline
  - human-gate
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/gates/approve_deploy.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/factory-wiring.md
  - docs/formula/loyalty-points-graph.yaml
---

> [!info] Backfilled record
> This ADR is a backfill written on 2026-08-17 documenting the placement of
> the pipeline's two human gates. The decision and the second gate's
> reasoning live in `docs/gates/approve_deploy.md`, with the gate list
> restated in `docs/SOFTWARE_FACTORY_MANIFEST.md` § Human Gates and
> `docs/factory-wiring.md` § Human Gates.

# ADR-013: Two Human Gates — Placement and Rationale

## Context

The seven-stage pipeline (Planner → Architect → Designer → Builder → Validator
→ Reviewer → Release gate) could in principle run end-to-end with no human
involvement —
each stage writes a committed artifact and the next stage reads it. The
project chose instead to insert exactly two human checkpoints:
one after the Architect, one after the Reviewer. The placement is not
arbitrary; it corresponds to the two points where a wrong decision is
expensive or irreversible.

## Decision

The pipeline has exactly two human gates:

1. **Gate 1 — after Architect, before Designer** — human approves the
   architecture ADR before design and implementation commit to it.
2. **Gate 2 — after Reviewer, before the release gate** — human approves the
   review report before the release gate is pushed.

The placement is documented in `docs/factory-wiring.md` § Human Gates:

> 1. **After Architect, before Designer** — confirm the storage decision
>    before design work begins. The ADR is the blast radius for the feature;
>    downstream work is expensive if the decision is wrong.
> 2. **After Reviewer, before Deployer** — confirm the review verdict. Even
>    if the Reviewer says APPROVE, a human initials `bd approve <bead>`
>    before the Deployer runs.

The two gates are wired into the formula graph
(`docs/formula/loyalty-points-graph.yaml`): the architect stage has a
`gate: type: human` with justification `docs/gates/approve_architect.md`,
and the review stage has `gate: type: human` with justification
`docs/gates/approve_deploy.md`.

## Consequences

- **Easier**: a human sanity-check at the two highest-leverage points
  catches class-of-mistakes the automated agents cannot. The
  `approve_deploy.md` document is unusually specific about what it catches.
- **Harder**: two gates slow the pipeline by the human's latency. The
  `approve_deploy.md` document accepts this cost: "Until then, the ~2
  minutes a human spends here is cheaper than the alternative."
- **Harder (honest)**: Gate 1 has no equivalent justification file.
  `docs/gates/approve_deploy.md` documents Gate 2's reasoning in depth, but
  the first gate's justification file (`docs/gates/approve_architect.md`)
  is referenced by the formula graph and does not exist. See
  `../Discoveries/DISC-017-Dangling-Approve-Architect-Gate-Reference.md`
  (referenced discovery; file not yet present in this tree as of
  2026-08-17).

## Alternatives Considered

### Alternative 1: Gate only after Reviewer, no Architect gate

Rejected. This would let a bad architecture decision survive into the
design and implementation before being caught. The `factory-wiring.md`
reasoning is: "The ADR is the blast radius for the feature; downstream work
is expensive if the decision is wrong." The Architect gate is placed exactly
where the cheapest correction window is.

### Alternative 2: Human gate after every stage

Rejected. The formula graph's design philosophy is machine-automated
handoffs between all other stages — "All other handoffs are
machine-automated via `docs/formula/loyalty-points-graph.yaml`"
(`factory-wiring.md`). Adding gates everywhere would make the pipeline
unusable without constant human attention.

### Alternative 3: Zero human gates (fully automated)

Rejected. `docs/gates/approve_deploy.md` documents why the Reviewer→release-gate
handoff specifically needs a human:

> a human confirms the handoff between them because the Deployer's actions —
> merging to main, evaluating binary release criteria, marking a feature
> deployment-ready — are harder to reverse than the Reviewer's.

## Revisit Trigger

The removal criteria for Gate 2 are documented in `docs/gates/approve_deploy.md`
and are quoted verbatim below. When all three become true, the gate can be
lifted to fully automated:

> 1. The Reviewer prompt has been updated to explicitly enforce every check
>    in the table above (and has caught all three classes of finding at
>    least once in prior runs).
> 2. The release criteria in `docs/PROJECT_MANIFEST.md` are stable across
>    at least 5 consecutive feature runs (no manifest diff between capstone
>    runs).
> 3. The team has appetite for the worst-case scenario above — i.e., a
>    hotfix cycle per month is acceptable.

Until then, the ~2 minutes a human spends here is cheaper than the
alternative.

## Sources

- `docs/gates/approve_deploy.md` — the second gate's full reasoning:
  reversibility asymmetry, the Reviewer blind-spot classes, the worst-case
  scenario, and the removal criteria
- `docs/SOFTWARE_FACTORY_MANIFEST.md` § Human Gates — the two-gate list and
  what each gate confirms
- `docs/factory-wiring.md` § Human Gates — placement rationale for both
  gates
- `docs/formula/loyalty-points-graph.yaml` — the gate wiring and the
  `docs/gates/approve_architect.md` justification reference
- `../Discoveries/DISC-017-Dangling-Approve-Architect-Gate-Reference.md`
  (referenced discovery)
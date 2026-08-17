---
title: DISC-017 Dangling approve_architect Gate Reference
type: discovery
tags:
  - discovery
  - human-gate
  - pipeline
  - drift
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/formula/loyalty-points-graph.yaml
  - docs/gates/approve_deploy.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
---

# DISC-017: Dangling approve_architect Gate Reference

> [!success] RESOLVED 2026-08-17
> `docs/gates/approve_architect.md` now exists. The reference is no longer
> dangling and both constitutional human gates have a written justification.
> See **Resolution** below.

## What was found

`docs/formula/loyalty-points-graph.yaml` names `docs/gates/approve_architect.md`
as the justification file for the architect human gate. That file does not
exist. `ls docs/gates/` shows only `approve_deploy.md`. So one of the two
constitutional human gates — the architect gate — has no written justification
file, while the deploy gate has a detailed one (`approve_deploy.md`, 49 lines).

## Evidence

`docs/formula/loyalty-points-graph.yaml` — architect gate (lines 32-35):

>     gate:
>       type: human
>       justification: docs/gates/approve_architect.md
>       prompt: |

The deploy gate in the same file (lines 79-81):

>     gate:
>       type: human
>       justification: docs/gates/approve_deploy.md

`docs/gates/` on disk contains only the deploy gate file:

```
$ ls docs/gates/
approve_deploy.md
```

Therefore `docs/gates/approve_architect.md` does not exist. The reference is
dangling.

For contrast, `docs/gates/approve_deploy.md` (49 lines) is a detailed
justification: it documents why the gate exists, what the approver must
verify (a check table), the worst case if skipped, and when the gate can be
removed.

`docs/SOFTWARE_FACTORY_MANIFEST.md` Human Gates section (lines 33-36)
describes both gates:

> ## Human Gates
>
> - **Gate 1 — After Architect:** Human approves the ADR before the Designer
>   runs. Use this gate to confirm the architectural direction (e.g., how
>   status transitions are implemented, how pricing recomputation is layered)
>   before downstream design and code commit to it.
> - **Gate 2 — After Reviewer:** Human approves the review report before the
>   Deployer runs. Use this gate to confirm no `High` severity findings remain
>   and that any deferred `Medium` findings are explicitly accepted.

So Gate 1 is documented as a concept and wired into the formula graph, but has
no written justification file, while Gate 2 has both.

## Why it matters

The formula graph is the machine-readable description of the pipeline, and its
`justification` field points a human gate operator at the file that explains
the gate. For the architect gate that pointer goes nowhere. A human asked to
approve an architect's ADR per the gate in the graph will open
`docs/gates/approve_architect.md` and find nothing. The asymmetry is worth
noting: the deploy gate carries a rich justification including a "worst case
if the gate is skipped" section and a removal condition; the architect gate —
which controls the earliest, most costly-to-undo stage — has none.

## Resolution — APPLIED 2026-08-17

Written the file rather than removed the reference. `docs/formula/loyalty-points-graph.yaml`
pointed at `docs/gates/approve_architect.md` for a gate that genuinely exists and
is defined in two other places; the missing artefact was the justification, not
the gate.

`docs/gates/approve_architect.md` mirrors the structure of the existing
`approve_deploy.md` — stage, bead commands, why the gate exists, an approver
checklist, worst case if skipped, and removal criteria — so the pair reads
consistently.

Nothing in it was invented. Every claim is drawn from material the repo already
held:

| Section | Sourced from |
|---|---|
| Purpose, "blast radius" framing | `docs/factory-wiring.md` § Human Gates; `docs/SOFTWARE_FACTORY_MANIFEST.md` Gate 1 |
| What the approver verifies | the yaml gate `prompt` block, plus `docs/PROJECT_MANIFEST.md` § Constraints |
| The ≥3-alternatives rule | `factory-run-report.md` Architect row; `docs/feedback/2026-04-18.raw.md` A1 |
| Worst case if skipped | `factory-run-report.md` timeline 00:14 and `retrospective-card.md` § Change — a real single-option ADR rejected at this gate on the Order History run |
| Removal criteria | modelled on `approve_deploy.md`'s three-condition structure |

The worst-case section is the strongest part precisely because it is not
hypothetical: the Architect did return a single-option ADR, this gate caught it,
and the fix was a prompt edit adding "list at least three alternatives when a
scaling question exists; one-option ADRs are rejected."

Original recommendation, for the record:

> This note changes nothing. If ever fixed, either a `docs/gates/approve_architect.md`
> justification would be written (mirroring the structure of `approve_deploy.md`),
> or the formula graph's `justification` pointer would be corrected. Writing new
> files or editing the graph is out of scope for this record-only pass.

## Sources

- `docs/formula/loyalty-points-graph.yaml` — lines 32-35, 79-81
- `docs/gates/` — `ls` output showing only `approve_deploy.md`
- `docs/gates/approve_deploy.md` — 49-line justification for the deploy gate
- `docs/SOFTWARE_FACTORY_MANIFEST.md` — lines 33-36 (Human Gates)
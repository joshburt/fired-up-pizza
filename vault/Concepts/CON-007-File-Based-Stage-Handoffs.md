---
title: CON-007 File-Based Stage Handoffs
type: concept
tags:
  - concept
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - .specify/memory/constitution.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/factory-wiring.md
  - docs/formula/loyalty-points-graph.yaml
---

# CON-007: File-Based Stage Handoffs

## What it is

The seven pipeline stages communicate by writing files, never by chatting.
Each stage writes its artifact to a committed file, the next stage reads that
file, and the handoff is complete when the artifact exists and is committed.
The constitution (Article I) states the obligation: "No stage may skip its
input artifact or invent scope beyond it." The formula graph states the
sequencing rule in its header comments: "Every stage writes its artifact to a
committed file before the next stage starts," and "Any reviewer verdict other
than APPROVE routes back to the builder via the on_reject rule — the loop is
config, not chat."

`docs/factory-wiring.md` (Handoff Contracts) gives the concrete per-stage
contract for the loyalty-points feature, each row naming the artifact path and
what the file MUST contain. Shown below mapped onto the seven-stage roster;
the loyalty files on disk keep their hand-written specimen names (`-spec`,
`-review`, `-gate`) per ADR-017:

| From → To | Artifact path | File MUST contain |
|-----------|---------------|-------------------|
| bead → Planner | bead description | feature ask + one architectural question |
| Planner → Architect | `docs/plans/loyalty-points-system.md` | Stories with numbered ACs, Scope (IN/OUT), Tests, Open Questions |
| Architect → Designer | `docs/architecture/loyalty-points-storage.md` | Context, Options with trade-offs, Decision, Consequences |
| Designer → Builder | `docs/designs/loyalty-points-spec.md` | Location, Props, State, Layout, Interactions, Edge Cases, Data Flow |
| Builder → Validator | feature branch `<slug>-<feature>` | committed `src/` + tests |
| Validator → Reviewer | `docs/validation/<slug>.md` | test command, exit status, pass/fail counts |
| Reviewer → Release gate | `docs/reviews/loyalty-points-review.md` | Verdict (APPROVE/REQUEST CHANGES/BLOCK) + findings list with severity |
| Release gate → Done | `docs/releases/loyalty-points-gate.md` | Binary PASS/FAIL for every Release Criterion in the manifest |

## Why it matters

The constitution (Article I rationale) ties file-based handoffs to
reproducibility: "File-based handoffs make each stage's decisions inspectable
and reproducible across factory runs." A feature's history is a sequence of
files in `docs/plans/`, `docs/architecture/`, `docs/designs/`,
`docs/validation/`, `docs/reviews/`, and `docs/releases/`, each reviewable as
a normal diff. The formula graph makes the same point by design: the whole
pipeline runs "without a human typing into any agent chat."

## Rules that follow from it

- "No stage may skip its input artifact or invent scope beyond it."
  (.specify/memory/constitution.md, Article I)
- "Every stage writes its artifact to a committed file before the next stage
  starts." (docs/formula/loyalty-points-graph.yaml, header comment)
- "Any reviewer verdict other than APPROVE routes back to the builder via the
  on_reject rule — the loop is config, not chat."
  (docs/formula/loyalty-points-graph.yaml, header comment)
- "Coordination pattern: sequential pipeline with handoffs."
  (docs/SOFTWARE_FACTORY_MANIFEST.md, Orchestrator Configuration)
- Each Handoff Contracts row binds a stage's output file to its required
  content. (docs/factory-wiring.md, Handoff Contracts)

> [!success] RESOLVED — no longer a live conflict
> The artifact-path conflict this note previously flagged is resolved.
> `docs/SOFTWARE_FACTORY_MANIFEST.md` once named five directories that exist
> nowhere else (`work-packages/`, `docs/adr/`, `design/`, `review-reports/`,
> `release-gates/`); that scheme was deleted by
> [ADR-015](../Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md).
> A second conflict — the `NNNN-` prefix and the `-spec`/`-review`/`-gate`
> suffixes the in-repo convention required but the C1 pack does not use — was
> resolved by
> [ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md),
> which adopted the pack's unaffixed `docs/<kind>/<slug>.md` paths. The single
> canonical scheme is now stated identically in the constitution, both
> manifests, and the formula graph. See also
> [DISC-005](../Discoveries/DISC-005-Competing-Artifact-Path-Schemes.md).

## Sources

- `.specify/memory/constitution.md`: Article I fixes the artifact paths and
  the no-skip, no-invent-scope rule.
- `docs/SOFTWARE_FACTORY_MANIFEST.md`: Pipeline Sequence lists each stage's
  write path and Orchestrator Configuration names the sequential-with-handoffs
  pattern.
- `docs/factory-wiring.md`: Handoff Contracts table names artifact paths and
  required contents for the loyalty-points feature.
- `docs/formula/loyalty-points-graph.yaml`: machine-readable handoff
  definition with per-stage input/output paths and the on_reject loop.

Related notes: [CON-006](CON-006-Seven-Stage-Agent-Pipeline.md),
[CON-012](CON-012-Bead-As-Unit-Of-Work.md),
[CON-013](CON-013-Sling-And-Prompt-Edit-Cycle.md).
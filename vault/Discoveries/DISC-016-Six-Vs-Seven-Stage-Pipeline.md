---
title: DISC-016 Six-Stage vs Seven-Stage Pipeline
type: discovery
tags:
  - discovery
  - pipeline
  - conflict
  - drift
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - README.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/PROJECT_MANIFEST.md
  - docs/formula/loyalty-points-graph.yaml
  - .specify/memory/constitution.md
  - AGENTS.md
---

# DISC-016: Six-Stage vs Seven-Stage Pipeline

> [!warning] CONCLUSION REVERSED 2026-08-17
> This note treated README as the lone dissenter against five in-repo sources
> and concluded the six-stage model was correct. Verification against the real
> C1 factory pack (`../../packs/lessons/C1`) showed README was RIGHT and the
> other five sources were wrong. The repo has been amended to the seven-stage
> roster matching the pack. See
> [DISC-021](DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md) and
> [ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md).

## What was found

The pipeline is described as six stages (Planner → Architect → Designer →
Coder → Reviewer → Deployer) in five authoritative documents. `README.md`
describes a seven-stage pipeline (Planner → Architect → Designer → Builder →
Validator → Reviewer → Release Gate) with different role names. The two
pipeline descriptions disagree on both the count and the names of the stages.

The phantom `docs/validation/` directory in README's Artifact Layout (see
DISC-014) is the directory where the extra "Validator" stage would write its
artifacts — README's layout and its pipeline description are internally
consistent with each other, but both disagree with every other document.

## Evidence

**Six-stage pipeline** (Planner → Architect → Designer → Coder → Reviewer →
Deployer):

`docs/SOFTWARE_FACTORY_MANIFEST.md` line 5:

> This factory runs a 6-agent sequential pipeline (Planner → Architect →
> Designer → Coder → Reviewer → Deployer) with two human gates.

`docs/PROJECT_MANIFEST.md` Task Inputs table (lines 92-99):

> | Agent     | Receives                                                | From                                |
> |-----------|---------------------------------------------------------|-------------------------------------|
> | Planner   | Feature request + PROJECT_MANIFEST.md                   | Human / GitHub Issues               |
> | Architect | Planner work package + Tech Stack + Constraints sections | `docs/plans/<slug>.md`             |
> | Designer  | Architect ADR + Domain Model + Conventions sections     | `docs/architecture/NNNN-<slug>.md`  |
> | Coder     | Designer spec + Conventions section                     | `docs/designs/<slug>-spec.md`       |
> | Reviewer  | Code diff + Review Standards section                    | Feature branch `<slug>-<feature>`   |
> | Deployer  | Reviewer report + Release Criteria section              | `docs/releases/<slug>-gate.md`      |

`docs/formula/loyalty-points-graph.yaml` line 1:

> # Orchestrator · Fired Up Pizza
> # This file sequences the 6-agent pipeline

The pipeline block defines stages: plan, architect, design, code, review,
deploy — six stages.

`.specify/memory/constitution.md` Article I (lines 134-137):

> Features flow through six committed-file handoffs — Planner
> (`docs/plans/<slug>.md`) → Architect (`docs/architecture/NNNN-<slug>.md`) →
> Designer (`docs/designs/<slug>-spec.md`) → Coder (`src/`) → Reviewer
> (`docs/reviews/<slug>-review.md`) → Deployer (`docs/releases/<slug>-gate.md`).

`AGENTS.md` line 18-19:

> An OpenCode agent here is a stand-in for one of the six factory stages
> (Planner → Architect → Designer → Coder → Reviewer → Deployer).

**Seven-stage pipeline** (Planner → Architect → Designer → Builder → Validator
→ Reviewer → Release Gate):

`README.md` Formula Pipeline section (lines 91-93):

> The C1 lesson pack routes the capstone run through:
>
> ```text
> Planner -> Architect -> Designer -> Builder -> Validator -> Reviewer -> Release Gate
> ```

Note the role-name differences: "Coder" becomes "Builder", "Deployer" becomes
"Release Gate", and a "Validator" stage is inserted between Builder and
Reviewer that has no counterpart in the six-stage model.

## Why it matters

A factory operator reading README to understand the pipeline will see seven
stages with different names than every other document uses. If they then read
the formula graph, the manifest, or the constitution, they will find six stages
with different names. The discrepancy is not cosmetic: the "Validator" stage
has no artifact directory in the six-stage model (the phantom `docs/validation/`
in README's layout is the only trace of it), and the "Builder" vs. "Coder"
name difference means a reader may not realize they refer to the same role.
This is the most consequential drift in the repo because it affects the
fundamental understanding of how the factory works.

The six-stage model is the correct one — it is stated in the constitution
(Article I), the manifest (Task Inputs), the factory manifest, the formula
graph, and AGENTS.md. README's seven-stage model is the outlier.

**This conclusion is now reversed — see the callout under the H1.**

## Resolution — CONCLUSION REVERSED 2026-08-17

Verification against the pack the README cites reversed the conclusion.
`../../packs/lessons/C1/agents/` holds seven agents — `planner`, `architect`,
`designer`, `builder`, `validator`, `reviewer`, `release-gate` — and its
`formulas/mol-release-delivery.toml` declares seven steps. README described
the real factory; the six-stage roster in the other five sources described a
pipeline that does not match it.

The repo was amended to match the pack, recorded as
[ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md):
constitution Article I rewritten to the seven-stage roster (v2.0.0), both
manifests and the formula graph updated, and `docs/validation/` now a
documented output directory rather than a phantom. Coder → Builder, Deployer
→ Release gate, and a Validator stage was added between Builder and Reviewer.

The original recommendation — updating README to the six-stage model and
removing the `docs/validation/` entry — was the product of the same mistake
this note records and was **not** carried out. It is preserved below for the
record.

### Original recommendation, for the record

> If ever corrected, README's Formula Pipeline section would be updated to
> match the six-stage model used everywhere else, and the phantom
> `docs/validation/` entry in the Artifact Layout would be removed (see
> DISC-014).

## Sources

- `README.md` — lines 91-93 (Formula Pipeline)
- `docs/SOFTWARE_FACTORY_MANIFEST.md` — line 5
- `docs/PROJECT_MANIFEST.md` — lines 92-99 (Task Inputs)
- `docs/formula/loyalty-points-graph.yaml` — line 1, pipeline block
- `.specify/memory/constitution.md` — Article I, lines 134-137
- `AGENTS.md` — lines 18-19
- Cross-reference: `vault/Discoveries/DISC-014-Readme-Artifact-Layout-Drift.md`
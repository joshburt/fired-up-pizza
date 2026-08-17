---
title: CON-006 Seven-Stage Agent Pipeline
type: concept
tags:
  - concept
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - docs/formula/loyalty-points-graph.yaml
  - README.md
---

# CON-006: Seven-Stage Agent Pipeline

## What it is

This factory runs a sequential pipeline of seven agent stages:
**Planner → Architect → Designer → Builder → Validator → Reviewer → Release
gate**. This is the roster of `packs/lessons/C1`, the factory that actually
operates on this repo. `.specify/memory/constitution.md` Article I (v2.0.0)
fixes the seven-stage table, and `docs/SOFTWARE_FACTORY_MANIFEST.md` (Factory
Overview) states it directly: "This factory runs a 7-agent sequential pipeline
(Planner → Architect → Designer → Builder → Validator → Reviewer → Release
gate) with two human gates."

Each stage has defined inputs and outputs. `docs/PROJECT_MANIFEST.md` (Task
Inputs) is the canonical table:

| Agent       | Receives                                        | From                           | Writes                         |
|-------------|-------------------------------------------------|--------------------------------|--------------------------------|
| Planner     | Feature request + PROJECT_MANIFEST.md           | Human / GitHub Issues          | `docs/plans/<slug>.md`         |
| Architect   | Planner work package + Tech Stack + Constraints | `docs/plans/<slug>.md`         | `docs/architecture/<slug>.md`  |
| Designer    | Architect ADR + Domain Model + Conventions      | `docs/architecture/<slug>.md`  | `docs/designs/<slug>.md`       |
| Builder     | Designer spec + Conventions section             | `docs/designs/<slug>.md`       | `src/` + tests, committed      |
| Validator   | The build + the test suite                      | Feature branch `<slug>-<feature>` | `docs/validation/<slug>.md`  |
| Reviewer    | Code diff + test evidence + Review Standards    | `docs/validation/<slug>.md`    | `docs/reviews/<slug>.md`       |
| Release gate| Reviewer report + Release Criteria section      | `docs/reviews/<slug>.md`       | `docs/releases/<slug>.md`      |

The constitution (Article I) names the same seven stages and their artifact
paths, and `docs/formula/loyalty-points-graph.yaml` encodes the same seven as
`plan → architecture → design → build → validate → review → release` stages
with named input and output paths.

Until 2026-08-17 this note described a six-stage pipeline (Planner →
Architect → Designer → Coder → Reviewer → Deployer) drawn from in-repo
documents. Those documents were wrong; the C1 pack's seven-stage roster is
the real one. The correction is recorded in
[DISC-021](../Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md)
and
[ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md).

## Why it matters

The seven stages are the unit of organization for every factory run. A feature
moves through the stages in order, each stage reading the previous stage's
committed artifact and writing its own (see CON-007). The pipeline is the
reason the repo's `docs/` is laid out as `plans/`, `architecture/`, `designs/`,
`validation/`, `reviews/`, and `releases/`, and the reason each stage has a
dedicated agent prompt (`docs/SOFTWARE_FACTORY_MANIFEST.md`, Per-Agent System
Prompt Seeds). Two of the seven stages carry human approval gates (see
CON-008).

## Rules that follow from it

- "This factory runs a 7-agent sequential pipeline (Planner → Architect →
  Designer → Builder → Validator → Reviewer → Release gate) with two human
  gates." (docs/SOFTWARE_FACTORY_MANIFEST.md, Factory Overview)
- The constitution (Article I) fixes the seven-stage roster and its artifact
  paths as non-negotiable. (.specify/memory/constitution.md, Article I)
- The Task Inputs table names each stage's inputs and the file it receives
  them from, plus the artifact each writes. (docs/PROJECT_MANIFEST.md, Task
  Inputs)
- The formula graph "sequences the 7-agent pipeline and names the handoffs
  that move a bead from 'feature request' to 'release gate PASS' without a
  human typing into any agent chat." (docs/formula/loyalty-points-graph.yaml,
  header comment)

## Sources

- `docs/SOFTWARE_FACTORY_MANIFEST.md`: Factory Overview names the seven
  stages; Pipeline Sequence details each stage's reads and writes.
- `docs/PROJECT_MANIFEST.md`: Task Inputs table maps every stage to its input
  source file and its output artifact.
- `.specify/memory/constitution.md`: Article I fixes the seven-stage sequence
  and artifact paths as non-negotiable.
- `docs/formula/loyalty-points-graph.yaml`: the machine-readable encoding of
  the seven-stage pipeline with per-stage inputs and outputs.
- `README.md`: describes the C1 lesson pack's roster, which is the same one.

Related notes: [CON-007](CON-007-File-Based-Stage-Handoffs.md),
[CON-008](CON-008-Human-Approval-Gates.md),
[CON-012](CON-012-Bead-As-Unit-Of-Work.md).
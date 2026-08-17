---
title: REF-009 Pipeline Artifact Paths
type: reference
tags:
  - reference
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/factory-wiring.md
  - docs/formula/loyalty-points-graph.yaml
  - .specify/memory/constitution.md
  - vault/Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md
  - vault/Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md
---

# REF-009: Pipeline Artifact Paths

> [!info] Mirrored content
> This note mirrors the artifact paths stated in `docs/PROJECT_MANIFEST.md`
> (Task Inputs), `docs/SOFTWARE_FACTORY_MANIFEST.md` (Pipeline Sequence),
> `docs/factory-wiring.md`, `docs/formula/loyalty-points-graph.yaml`, and
> `.specify/memory/constitution.md` (Article I). Those files are
> authoritative; if any disagrees with this note, the source wins and
> this note is the defect.

## The Canonical Scheme (post-2026-08-17)

As of [ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md)
there is **one** artifact-path scheme, taken from the C1 pack and stated
identically in the constitution, both manifests, and the formula graph.
No `NNNN-` prefix, no `-spec`/`-review`/`-gate` suffixes.

| Stage | Artifact |
|---|---|
| Planner | `docs/plans/<slug>.md` |
| Architect | `docs/architecture/<slug>.md` |
| Designer | `docs/designs/<slug>.md` |
| Builder | `src/` plus tests, committed on a feature branch |
| Validator | `docs/validation/<slug>.md` |
| Reviewer | `docs/reviews/<slug>.md` |
| Release gate | `docs/releases/<slug>.md` |

The concrete loyalty-points files on disk are specimen artifacts and keep
their hand-written names (`loyalty-points-spec.md`, `loyalty-points-review.md`,
`loyalty-points-gate.md`) per ADR-017's dividing line: forward-looking
conventions get corrected, backward-looking records do not
([DISC-002](../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)).
`docs/architecture/loyalty-points-storage.md` already matched the canonical
form.

## Historical schemes (pre-2026-08-17)

Before ADR-017 the repo's sources specified several competing schemes. They
are recorded here for history; all are superseded.

### Scheme A — the in-repo affixed convention (constitution Article I pre-v2.0.0, `docs/PROJECT_MANIFEST.md` pre-amendment)

Planner → `docs/plans/<slug>.md`; Architect →
`docs/architecture/NNNN-<slug>.md`; Designer → `docs/designs/<slug>-spec.md`;
Builder ("Coder") → `src/`; Reviewer → `docs/reviews/<slug>-review.md`;
Deployer → `docs/releases/<slug>-gate.md`.

### Scheme B — the factory-manifest phantom directories (pre-ADR-015)

`docs/SOFTWARE_FACTORY_MANIFEST.md` (Pipeline Sequence) before ADR-015 named
five directories that existed nowhere else: Planner →
`work-packages/fired-up-pizza.md`; Architect → `docs/adr/NNNN-fired-up-pizza.md`;
Designer → `design/fired-up-pizza-spec.md`; Reviewer →
`review-reports/fired-up-pizza-review.md`; Deployer →
`release-gates/fired-up-pizza-gate.md`. ADR-015 deleted these as phantom.

### The pre-ADR-017 conflict

Before ADR-017 the constitution, `docs/PROJECT_MANIFEST.md`, and the formula
graph used scheme A, while `docs/SOFTWARE_FACTORY_MANIFEST.md` used scheme B
until ADR-015 reconciled it to scheme A. ADR-017 then de-affixed scheme A to
match the pack, giving the canonical table above. The whole divergence is
resolved; see
[DISC-005](../Discoveries/DISC-005-Competing-Artifact-Path-Schemes.md) and
[DISC-021](../Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md).

## Sources

- `docs/PROJECT_MANIFEST.md` — Task Inputs table (seven rows, Writes column)
- `docs/SOFTWARE_FACTORY_MANIFEST.md` — Pipeline Sequence
- `docs/factory-wiring.md` — Per-Agent Table, Handoff Contracts
- `docs/formula/loyalty-points-graph.yaml` — pipeline stage outputs
- `.specify/memory/constitution.md` — Article I (v2.0.0)
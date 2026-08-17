---
title: DISC-021 Repo Pipeline Docs Disagree With the Real C1 Factory Pack
type: discovery
tags:
  - discovery
  - conflict
  - pipeline
  - governance
  - naming
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - README.md
  - docs/PROJECT_MANIFEST.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/formula/loyalty-points-graph.yaml
  - .specify/memory/constitution.md
  - AGENTS.md
  - vault/Discoveries/DISC-016-Six-Vs-Seven-Stage-Pipeline.md
  - vault/Discoveries/DISC-014-Readme-Artifact-Layout-Drift.md
  - vault/Discoveries/DISC-010-ADR-Filename-Breaks-NNNN-Convention.md
  - vault/Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md
---

# DISC-021: Repo Pipeline Docs Disagree With the Real C1 Factory Pack

> [!success] RESOLVED 2026-08-17
> Option 1 (amend repo to match tool) was chosen. Constitution Article I
> rewritten to the seven-stage roster (v2.0.0), both manifests updated, the
> formula graph re-staged, and `AGENTS.md` corrected. See
> [ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md).

> [!attention] CONFLICT
> Every pipeline description inside this repo — including the **constitution**,
> which is supreme — describes a six-stage factory. The factory that actually
> operates on this repo has **seven** stages and writes different filenames.
> `README.md` was right and the rest of the repo is the outlier. This inverts
> [DISC-016](DISC-016-Six-Vs-Seven-Stage-Pipeline.md) and undercuts part of
> [ADR-015](../Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md).

## What was found

`README.md` states the capstone factory lives at `../../packs/lessons/C1` and
routes runs through seven stages. That pack **exists**, and it confirms README
rather than the repo's own manifests.

DISC-016 treated README as the lone dissenter against four in-repo sources and
implied README was wrong. Checking the pack reverses the conclusion: README
describes the real tool, and the in-repo descriptions — `docs/PROJECT_MANIFEST.md`
Task Inputs, `docs/SOFTWARE_FACTORY_MANIFEST.md`, `docs/formula/loyalty-points-graph.yaml`,
`AGENTS.md`, and constitution Article I — describe a pipeline that does not match
it.

## Evidence

Agent roster in the pack, from `ls ../../packs/lessons/C1/agents/`:

```
architect  builder  designer  planner  release-gate  reviewer  validator
```

Seven agents. There is no `coder` and no `deployer`; there is a `builder`, a
`validator`, and a `release-gate`.

Step IDs in `../../packs/lessons/C1/formulas/mol-release-delivery.toml`:

```
plan → architecture → design → build → validate → review → release
```

The `validate` step's own description:

> Validator reruns tests and writes `docs/validation/<slug>.md` with the test
> evidence.

### Stage rosters compared

| Real C1 pack | Repo docs (manifest, constitution, AGENTS.md) |
|---|---|
| Planner | Planner |
| Architect | Architect |
| Designer | Designer |
| **Builder** | **Coder** |
| **Validator** | *(no equivalent stage)* |
| Reviewer | Reviewer |
| **Release gate** | **Deployer** |

### Artifact paths compared

The pack's `artifact_path` metadata against constitution Article I and
`docs/PROJECT_MANIFEST.md` Task Inputs:

| Stage | Real C1 pack writes | Repo docs say |
|---|---|---|
| Plan | `docs/plans/<slug>.md` | `docs/plans/<slug>.md` — agrees |
| Architecture | `docs/architecture/<slug>.md` | `docs/architecture/NNNN-<slug>.md` — **no `NNNN-` in the pack** |
| Design | `docs/designs/<slug>.md` | `docs/designs/<slug>-spec.md` — **no `-spec` in the pack** |
| Build | implementation commit, no artifact path | `src/` on a feature branch |
| Validate | `docs/validation/<slug>.md` | **stage does not exist in repo docs** |
| Review | `docs/reviews/<slug>.md` | `docs/reviews/<slug>-review.md` — **no `-review` in the pack** |
| Release | `docs/releases/<slug>.md` | `docs/releases/<slug>-gate.md` — **no `-gate` in the pack** |

Only the Planner's path matches on both sides.

## Why it matters

**The constitution is wrong, not just a doc.** Article I is marked
NON-NEGOTIABLE and enumerates "six committed-file handoffs — Planner
(`docs/plans/<slug>.md`) → Architect (`docs/architecture/NNNN-<slug>.md`) →
Designer (`docs/designs/<slug>-spec.md`) → Coder (`src/`) → Reviewer
(`docs/reviews/<slug>-review.md`) → Deployer (`docs/releases/<slug>-gate.md`)".
Five of those six are wrong against the tool, and a seventh stage is missing
entirely. A Reviewer instructed to "verify compliance with this constitution"
would enforce a pipeline shape the factory cannot produce.

**Three other findings need revising:**

- [DISC-016](DISC-016-Six-Vs-Seven-Stage-Pipeline.md) — its conclusion is
  backwards. README is correct.
- [DISC-014](DISC-014-Readme-Artifact-Layout-Drift.md) — it flagged
  `docs/validation/` as a directory README lists but which does not exist. The
  directory is legitimately expected: it is the Validator's output path. It is
  absent only because no run has ever executed
  ([DISC-002](DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)), not
  because README invented it.
- [DISC-010](DISC-010-ADR-Filename-Breaks-NNNN-Convention.md) — it flagged
  `docs/architecture/loyalty-points-storage.md` for lacking an `NNNN-` prefix.
  The real factory writes `docs/architecture/<slug>.md` with no prefix, so the
  file on disk matches the **tool** while violating the **documented**
  convention. Which one is the defect is now a live question, not a settled one.

**ADR-015 is partially undercut.** Earlier in this session
`docs/SOFTWARE_FACTORY_MANIFEST.md` was reconciled *to the in-repo convention*,
rewriting its paths to `docs/designs/<slug>-spec.md`,
`docs/reviews/<slug>-review.md`, and `docs/releases/<slug>-gate.md`. That made
the repo internally consistent, which was the stated goal and is still an
improvement over the five phantom directories it replaced. But it aligned the
file to a convention the actual factory does not use. The suffixes it now
carries (`-spec`, `-review`, `-gate`) and the `NNNN-` prefix are all absent from
the pack.

The existing artifacts on disk (`loyalty-points-spec.md`,
`loyalty-points-review.md`, `loyalty-points-gate.md`) follow the in-repo
convention, not the pack's — consistent with those artifacts having been written
by hand as specimens rather than produced by the factory.

## Resolution — APPLIED 2026-08-17

Option 1 (amend the repo to match the tool) was chosen on the project owner's
instruction. Five files were changed:

- **`.specify/memory/constitution.md`** — Article I's six-stage prose
  enumeration replaced with a seven-stage table. Version **1.2.0 → 2.0.0**.
- **`docs/PROJECT_MANIFEST.md`** — Task Inputs rewritten to seven rows with a
  Writes column.
- **`docs/SOFTWARE_FACTORY_MANIFEST.md`** — Factory Overview, Pipeline
  Sequence, Human Gates, prompt seeds (Validator seed added), Quality Gates
  (renumbered to seven), and Orchestrator Configuration.
- **`AGENTS.md`** — stage list and the architecture-doc naming row.
- **`docs/formula/loyalty-points-graph.yaml`** — `code` → `build`, `deploy` →
  `release`, a `validate` stage inserted, all paths de-affixed.

The three downstream discovery notes (DISC-010, DISC-014, DISC-016) had their
conclusions reversed. ADR-015 was partially superseded by
[ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md).

### Original recommendation, for the record

> Three coherent options:
>
> 1. **Amend the repo to match the tool.** Constitution Article I, both
>    manifests, `AGENTS.md`, and `docs/formula/loyalty-points-graph.yaml`
>    adopt the seven-stage roster and the pack's unsuffixed paths. Largest
>    edit, and a MINOR-or-MAJOR constitution amendment, but it ends with docs
>    that describe reality.
> 2. **Treat the in-repo six-stage pipeline as this project's own contract**
>    and state explicitly that the C1 pack is a different, richer pipeline
>    that maps onto it. Cheapest, but leaves a Reviewer enforcing filenames
>    the factory will not produce.
> 3. **Amend only the parts that are unambiguously wrong** — add the Validator
>    stage and `docs/validation/`, and drop the filename suffixes — while
>    leaving the Coder/Deployer names as this repo's vocabulary for
>    Builder/Release-gate. A middle path that fixes the mechanical mismatches
>    without a vocabulary rename.
>
> Whichever is chosen, DISC-010, DISC-014, and DISC-016 need rewriting, and
> ADR-015 needs a follow-up ADR recording that its path choice was superseded.

## Sources

- `../../packs/lessons/C1/agents/` — directory listing, seven agents
- `../../packs/lessons/C1/formulas/mol-release-delivery.toml` — seven `[[steps]]`
  with `artifact_path` metadata
- `README.md` — Formula Pipeline section, and the pack path it cites
- `.specify/memory/constitution.md` — Article I, six-stage enumeration
- `docs/PROJECT_MANIFEST.md` — Task Inputs table
- `docs/SOFTWARE_FACTORY_MANIFEST.md` — Pipeline Sequence, as reconciled by ADR-015
- `docs/formula/loyalty-points-graph.yaml` — six-stage in-repo graph
- `AGENTS.md` — stage-to-artifact list

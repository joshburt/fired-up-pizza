---
title: DISC-006 Three Competing Branch-Naming Schemes
type: discovery
tags:
  - discovery
  - naming
  - pipeline
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - AGENTS.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/formula/loyalty-points-graph.yaml
  - docs/factory-wiring.md
  - docs/releases/loyalty-points-gate.md
---

# DISC-006: Three Competing Branch-Naming Schemes

> [!success] RESOLVED 2026-08-17
> Fixed, not merely recorded. `<slug>-<feature>` won, per constitution
> Article IV. See **Resolution** below and
> [ADR-015](../Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md).
> The record below describes the pre-fix state.

## What was found

Three different branch-naming conventions exist across the project's
documentation. None of the described branches actually exist in the
repository.

## Evidence

### Format 1: `<slug>-<feature>`

`docs/PROJECT_MANIFEST.md` Conventions (line 70):

> Branches: `<slug>-<feature>` per work item; never commit directly to `main`

`AGENTS.md` Naming Conventions table:

> Feature branches | `<slug>-<feature>` | `loyalty-points-storage`

`docs/SOFTWARE_FACTORY_MANIFEST.md` Conventions Reference (line 81):

> Branches: `<slug>-<feature>` per work item; never commit directly to `main`

### Format 2: `fired-up-pizza-<feature>`

`docs/SOFTWARE_FACTORY_MANIFEST.md` Pipeline Sequence, Coder stage (line 23):

> Writes: `src/` on feature branch `fired-up-pizza-<feature>`

`docs/SOFTWARE_FACTORY_MANIFEST.md` Orchestrator Configuration (line 73):

> Branch strategy: feature branch per work item (`fired-up-pizza-<feature>`),
> merge after Deployer gate passes

### Format 3: `feat/<slug>`

`docs/formula/loyalty-points-graph.yaml` (lines 59-60, 69):

```yaml
output:
  type: feature_branch
  branch_prefix: feat/
```

```yaml
- branch: feat/<slug>
```

`docs/factory-wiring.md` (line 15):

```
C -->|branch feat/loyalty-points + src/ code| R[Reviewer]
```

`docs/releases/loyalty-points-gate.md` (line 3):

> Feature branch: `feat/loyalty-points`

### On-disk verification

```
$ git branch -a
* main
```

None of the branch formats produce any branches that exist in the repository.
Only `main` exists.

## Why it matters

An agent or contributor reading different documents will derive different
branch names for the same feature. The `loyalty-points-storage` format
(featuring the slug first) and the `fired-up-pizza-<feature>` format (using
the project name as a prefix) and the `feat/<slug>` format (GitHub-style
slash prefix) are mutually incompatible. A factory pipeline that expects one
format and receives another will fail to find the feature branch.

## Resolution — APPLIED 2026-08-17

One format was picked on the project owner's instruction: **`<slug>-<feature>`**,
per constitution Article IV. Three edits:

1. `docs/SOFTWARE_FACTORY_MANIFEST.md` — all three `fired-up-pizza-<feature>`
   mentions (Pipeline Sequence stage 4, Quality Gates stage 4, Orchestrator
   Configuration) changed to `<slug>-<feature>`. This file had been
   contradicting **its own** Conventions Reference, which already said
   `<slug>-<feature>`.
2. `docs/formula/loyalty-points-graph.yaml` — `branch_prefix: feat/` became
   `branch_pattern: <slug>-<feature>`; the key was renamed because a prefix and
   a template are different contracts. The reviewer stage's `branch: feat/<slug>`
   became `branch: <slug>-<feature>`.
3. `docs/factory-wiring.md` — the Mermaid edge label `branch feat/loyalty-points`
   became `branch loyalty-points-ledger`, so the diagram stops re-seeding the
   old shape.
4. `docs/gates/approve_deploy.md` — the approver's two verification commands
   used `feat/<slug>`; both now use `<slug>-<feature>`. This one was missed on
   the first pass and caught by a follow-up grep.

**Not changed:** the loyalty review report, the release gate, and
`factory-run-report.md` still say `feat/loyalty-points` and
`feat/order-history`. They are records of runs that never executed
([DISC-002](DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)), including
transcripts of `git merge-base` and `git merge-tree` calls that never ran.

The dividing line applied: a `feat/` reference was corrected if it **instructs
someone about a branch to create or a command to run**, and left alone if it
**reports on a branch that supposedly existed**.

Note the correction to this note's own framing: it originally observed that
`feat/<slug>` was "the most commonly used in practice." That counted the
illustrative artifacts as practice. No branch of any name has ever existed in
this repo's git history, which has two commits and only `main`.

Reasoning and rejected alternatives are in
[ADR-015](../Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md).

Original recommendation, for the record:

> Pick one format and update all documents to match. The `feat/<slug>` format
> is the most commonly used in practice (the formula yaml, factory-wiring, and
> release gate all use it), while `PROJECT_MANIFEST.md` and `AGENTS.md` use
> `<slug>-<feature>`.

## Sources

- `docs/PROJECT_MANIFEST.md` line 70 — `<slug>-<feature>` format
- `AGENTS.md` Naming Conventions table — `<slug>-<feature>` format
- `docs/SOFTWARE_FACTORY_MANIFEST.md` line 23 — `fired-up-pizza-<feature>` format
- `docs/SOFTWARE_FACTORY_MANIFEST.md` line 73 — `fired-up-pizza-<feature>` format
- `docs/formula/loyalty-points-graph.yaml` lines 60, 69 — `feat/<slug>` format
- `docs/factory-wiring.md` line 15 — `feat/loyalty-points` concrete example
- `docs/releases/loyalty-points-gate.md` line 3 — `feat/loyalty-points` concrete example
- `git branch -a` — only `main` exists
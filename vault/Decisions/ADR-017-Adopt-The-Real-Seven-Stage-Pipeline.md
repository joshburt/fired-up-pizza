---
title: ADR-017 Adopt the Real Seven-Stage Pipeline; Amend Constitution Article I
type: decision
tags:
  - decision
  - governance
  - pipeline
  - naming
  - architecture
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - .specify/memory/constitution.md
  - docs/PROJECT_MANIFEST.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/formula/loyalty-points-graph.yaml
  - AGENTS.md
  - README.md
  - vault/Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md
  - vault/Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md
  - vault/Decisions/ADR-002-Adopt-Minimal-Vault-Memory.md
---

# ADR-017: Adopt the Real Seven-Stage Pipeline; Amend Constitution Article I

## Context

[DISC-021](../Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md)
established that every pipeline description inside this repository disagreed with
the factory that actually operates on it.

`README.md` points at `packs/lessons/C1` and describes a seven-stage run. That
pack exists. Its `agents/` directory holds **seven** agents — `planner`,
`architect`, `designer`, `builder`, `validator`, `reviewer`, `release-gate` — and
its `mol-release-delivery` formula declares seven steps with explicit
`artifact_path` metadata.

Against that, constitution Article I — marked NON-NEGOTIABLE — enumerated six
stages with different names and different paths. Only the Planner's path matched.
The Architect, Designer, Reviewer, and Release-gate paths all carried affixes
(`NNNN-`, `-spec`, `-review`, `-gate`) that the pack does not use, and the
Validator stage was absent from the constitution entirely.

The practical consequence: Article I instructs the Reviewer stage to "verify
compliance with this constitution." A Reviewer obeying that instruction would
have rejected the factory's own correct output for writing
`docs/reviews/<slug>.md` instead of `docs/reviews/<slug>-review.md`, and would
have had no rule at all for the validation artifact.

## Decision

Amend the repository to match the tool. The seven-stage roster and the pack's
unaffixed artifact paths are now the documented pipeline.

| Stage | Agent | Artifact |
|---|---|---|
| 1 | Planner | `docs/plans/<slug>.md` |
| 2 | Architect | `docs/architecture/<slug>.md` |
| 3 | Designer | `docs/designs/<slug>.md` |
| 4 | Builder | `src/` plus tests, committed |
| 5 | Validator | `docs/validation/<slug>.md` |
| 6 | Reviewer | `docs/reviews/<slug>.md` |
| 7 | Release gate | `docs/releases/<slug>.md` |

Files changed:

- **`.specify/memory/constitution.md`** — Article I's six-stage prose
  enumeration replaced with the table above. Version **1.2.0 → 2.0.0**.
- **`docs/PROJECT_MANIFEST.md`** — Task Inputs rewritten to seven rows, with a
  Writes column added so each stage's output is stated rather than inferred.
- **`docs/SOFTWARE_FACTORY_MANIFEST.md`** — Factory Overview, Pipeline Sequence,
  Human Gates, per-agent prompt seeds (a Validator seed added), Quality Gates
  (renumbered to seven), and Orchestrator Configuration.
- **`AGENTS.md`** — stage list and the architecture-doc naming row.
- **`docs/formula/loyalty-points-graph.yaml`** — `code` stage renamed `build`
  with agent `builder`, a `validate` stage inserted writing
  `docs/validation/<slug>.md`, `deploy` renamed `release` with agent
  `release-gate`, all paths de-affixed, and `on_reject.route_to` retargeted from
  `code` to `build`.

### Why MAJOR rather than MINOR

Governance defines MAJOR as "backward incompatible principle
removal/redefinition." An artifact that was compliant under the old Article I —
`docs/designs/loyalty-points-spec.md` — is non-compliant under the new one. The
stage vocabulary changed, and a stage was added. That is a redefinition, not an
expansion, so 2.0.0 rather than 1.3.0.

### Existing artifacts keep their filenames

The loyalty artifacts on disk (`loyalty-points-spec.md`,
`loyalty-points-review.md`, `loyalty-points-gate.md`,
`loyalty-points-system.md`) were **not** renamed. They are hand-written
specimens, not factory output
([DISC-002](../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)),
and this applies the dividing line already set in
[ADR-015](ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md):
forward-looking conventions get corrected, backward-looking records do not.
Renaming them would also have required rewriting roughly twenty inbound links
across `docs/` and `vault/` for no gain in correctness.

One file needs no change at all:
`docs/architecture/loyalty-points-storage.md` already lacks a `NNNN-` prefix, so
it matches the newly adopted convention. It was the *documentation* that was
wrong about it, which is why
[DISC-010](../Discoveries/DISC-010-ADR-Filename-Breaks-NNNN-Convention.md) needed
its conclusion reversed rather than acted on.

## Consequences

- **Easier**: the documented pipeline is now the real one. A Reviewer enforcing
  Article I will accept the factory's output instead of rejecting it, and there
  is a stated rule for the validation artifact that previously had none.
- **Easier**: `docs/validation/` is now a documented output directory rather than
  an unexplained entry in the README tree.
- **Harder**: this repo's specimen artifacts now demonstrate a naming convention
  the repo no longer prescribes. Anyone copying `loyalty-points-spec.md` as a
  template will produce a non-conforming filename. The specimens' banners and
  DISC-002 mitigate this, but imperfectly.
- **Harder**: a MAJOR constitution bump invalidates nothing automatically, but it
  does mean any future reader comparing artifacts against Article I must check
  which version an artifact predates.
- **Partially supersedes ADR-015.** That ADR reconciled
  `docs/SOFTWARE_FACTORY_MANIFEST.md` to the *in-repo* convention, giving its
  paths `-spec`/`-review`/`-gate` suffixes. Those suffixes are now removed. The
  rest of ADR-015 stands: the five phantom directories it deleted
  (`work-packages/`, `docs/adr/`, `design/`, `review-reports/`,
  `release-gates/`) were wrong under either convention, and its branch-format
  decision (`<slug>-<feature>`) is untouched by this ADR.
- **Three discovery notes had their conclusions reversed**, not merely updated:
  DISC-010, DISC-014, and DISC-016. Each had treated an in-repo document as
  authoritative and the deviation as the defect. In all three the deviation was
  correct.

## Alternatives Considered

### Alternative 1: Declare the six-stage pipeline this project's own contract

Rejected. It is coherent — the repo could define a simpler pipeline that the
richer C1 pack maps onto — but it leaves Article I instructing the Reviewer to
enforce filenames the factory will never produce. The gap that DISC-021 found
would persist by design, and the next person to check would find the same
contradiction.

### Alternative 2: Middle path — add the Validator and drop affixes, keep "Coder" and "Deployer"

Rejected. It fixes the mechanical mismatches while preserving a vocabulary
mismatch, so `gc sling builder` would still be the command for what the docs call
the Coder. Half-aligned names are harder to reason about than either fully
aligned or frankly different ones.

### Alternative 3: Record DISC-021 and defer the decision

Rejected on the owner's instruction. Defensible while nobody runs the factory,
but the cost of the gap is paid the first time someone does, and the record
would have sat next to a constitution that contradicted it.

### Alternative 4: Rename the existing specimen artifacts too

Rejected. See "Existing artifacts keep their filenames" above.

## Revisit Trigger

Revisit if `packs/lessons/C1` changes its agent roster or its `artifact_path`
metadata, since this repository's documentation is now downstream of that pack
and would silently drift again. A cheap periodic check is to diff the stage list
in Article I against `ls packs/lessons/C1/agents/`.

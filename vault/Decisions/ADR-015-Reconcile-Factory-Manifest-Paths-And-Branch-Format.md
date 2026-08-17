---
title: ADR-015 Reconcile Factory-Manifest Artifact Paths and the Branch Format
type: decision
tags:
  - decision
  - pipeline
  - naming
  - governance
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/PROJECT_MANIFEST.md
  - docs/formula/loyalty-points-graph.yaml
  - docs/factory-wiring.md
  - .specify/memory/constitution.md
  - AGENTS.md
  - vault/Discoveries/DISC-005-Competing-Artifact-Path-Schemes.md
  - vault/Discoveries/DISC-006-Three-Competing-Branch-Naming-Schemes.md
  - vault/Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md
---

# ADR-015: Reconcile Factory-Manifest Artifact Paths and the Branch Format

> [!attention] PARTIALLY SUPERSEDED by ADR-017
> ADR-017 removed the `-spec`/`-review`/`-gate` suffixes and the `NNNN-`
> prefix that this ADR had introduced into `docs/SOFTWARE_FACTORY_MANIFEST.md`
> and `docs/formula/loyalty-points-graph.yaml`. The suffixes aligned the file
> to the in-repo convention, which was the stated goal and was an improvement
> over the five phantom directories it replaced — but the real C1 factory pack
> does not use them. ADR-017 de-affixed the paths to match the pack.
>
> **What still stands from this ADR:** the deletion of the five phantom
> directories (`work-packages/`, `docs/adr/`, `design/`, `review-reports/`,
> `release-gates/`) was correct under either convention and is untouched. The
> branch-format decision (`<slug>-<feature>`) is also untouched by ADR-017.
> This ADR's corrections to `docs/factory-wiring.md` and
> `docs/gates/approve_deploy.md` also remain valid.

## Context

Two findings described the same underlying problem: `docs/SOFTWARE_FACTORY_MANIFEST.md`
had drifted away from every other authority in the repo.

**[DISC-005](../Discoveries/DISC-005-Competing-Artifact-Path-Schemes.md)** — its
Pipeline Sequence named five artifact directories that appear nowhere else:
`work-packages/`, `docs/adr/`, `design/`, `review-reports/`, and
`release-gates/`. None of them exist on disk. Every artifact actually committed
uses the scheme in `docs/PROJECT_MANIFEST.md` Task Inputs and constitution
Article I: `docs/plans/`, `docs/architecture/`, `docs/designs/`, `docs/reviews/`,
`docs/releases/`.

**[DISC-006](../Discoveries/DISC-006-Three-Competing-Branch-Naming-Schemes.md)** —
three branch formats competed for one job:

| Format | Stated in |
|---|---|
| `<slug>-<feature>` | constitution Article IV, `docs/PROJECT_MANIFEST.md` (×2), `AGENTS.md`, **and `docs/SOFTWARE_FACTORY_MANIFEST.md`'s own Conventions Reference** |
| `fired-up-pizza-<feature>` | `docs/SOFTWARE_FACTORY_MANIFEST.md` Pipeline Sequence, Quality Gates, Orchestrator Configuration |
| `feat/<slug>` | `docs/formula/loyalty-points-graph.yaml` (`branch_prefix: feat/`), `docs/factory-wiring.md` diagram, and the loyalty review and release-gate artifacts |

The decisive detail is in the second row: `docs/SOFTWARE_FACTORY_MANIFEST.md`
**contradicted itself**. Its Conventions Reference already said
`<slug>-<feature>` while three other sections said `fired-up-pizza-<feature>`.
That makes those three an internal inconsistency in one file, not a competing
convention with a constituency.

## Decision

The constitution wins. Both drifts are reconciled to it rather than recorded and
left standing.

**In `docs/SOFTWARE_FACTORY_MANIFEST.md`** — five artifact paths rewritten to the
`docs/…/<slug>` scheme, and all three `fired-up-pizza-<feature>` mentions
changed to `<slug>-<feature>`, so the file now agrees with its own Conventions
Reference. A dated correction notice was added to its header.

**In `docs/formula/loyalty-points-graph.yaml`** — `branch_prefix: feat/` became
`branch_pattern: <slug>-<feature>`, and the reviewer stage's
`branch: feat/<slug>` became `branch: <slug>-<feature>`. The key was renamed
because the two are different contracts: a *prefix* is concatenated onto a name,
whereas Article IV specifies a *template* with the slug embedded. Keeping the key
`branch_prefix` with a template value would have been quietly wrong.

**In `docs/factory-wiring.md`** — the Mermaid edge label `branch feat/loyalty-points`
became `branch loyalty-points-ledger`. This is included because leaving a
`feat/`-shaped branch in the one diagram people actually look at would have
re-seeded the drift on the next read.

**In `docs/gates/approve_deploy.md`** — the approver's two verification commands
used `feat/<slug>` as a template (`git checkout feat/<slug> && npm test`, and a
`git merge-base` / `git merge-tree` invocation). Both now use
`<slug>-<feature>`. This file was missed on the first pass and caught by a
follow-up grep; it qualifies under the same forward-looking test as the formula
graph, because it instructs a future human on commands to actually run.

### What was deliberately not changed

The loyalty **review report** and **release gate** still say
`feat/loyalty-points`, and `factory-run-report.md` still says
`feat/order-history` — in prose, in `git merge-base` / `git merge-tree`
command transcripts, and in a "7 commits ahead of main" claim. These were left
alone because they are illustrative records of a run that never executed (see
[DISC-002](../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md));
no branch of any name was ever created. Rewriting a transcript of a fictional
command would make the artifact look more real than it is, which is the opposite
of what DISC-002 exists to warn about. Forward-looking specifications were
corrected; backward-looking records were not.

## Consequences

- **Easier**: one artifact-path scheme and one branch format across the
  constitution, both manifests, `AGENTS.md`, the formula graph, and the wiring
  diagram. A Planner or Builder reading any of them now writes to the same place.
- **Easier**: `docs/SOFTWARE_FACTORY_MANIFEST.md` is no longer self-contradictory,
  so it can be quoted without a reader having to guess which of its sections to
  trust.
- **Harder**: the repo now contains forward-looking docs that say
  `<slug>-<feature>` alongside historical artifacts that say
  `feat/loyalty-points`. That is an intentional split, but it will look like
  drift to anyone who has not read DISC-002 or this ADR. Both discovery notes
  and both corrected file headers point at each other to keep the split legible.
- **Harder**: `feat/<slug>` is the more common convention in the wider industry,
  so `<slug>-<feature>` will feel unusual to new contributors. That cost was
  accepted because the constitution is supreme and five sources already agreed
  with it; the alternative was amending the supreme document to match one YAML
  key.

## Alternatives Considered

### Alternative 1: Mark `docs/SOFTWARE_FACTORY_MANIFEST.md` superseded instead of editing it

Rejected. The file is not obsolete — its Per-Agent Prompt Seeds, Quality Gates,
Human Gates, and Orchestrator Configuration are all live, referenced content
with no equivalent elsewhere. Freezing a mostly correct file to avoid fixing six
lines would have made the good content harder to trust rather than easier.

### Alternative 2: Adopt `feat/<slug>` and amend the constitution

Rejected on the owner's decision. It is the more standard convention, but
adopting it meant amending constitution Article IV plus
`docs/PROJECT_MANIFEST.md`, `AGENTS.md`, and `docs/SOFTWARE_FACTORY_MANIFEST.md`'s
Conventions Reference — four files including the supreme one — so that one YAML
key and one diagram label could stay as they were.

### Alternative 3: Declare both branch shapes acceptable

Rejected. It would have removed the invariant rather than settling it, leaving
every future Builder stage free to pick either and no Reviewer able to call a
violation.

### Alternative 4: Also rewrite the loyalty review and gate artifacts

Rejected. See "What was deliberately not changed" above.

## Revisit Trigger

Revisit if a real orchestrator is ever wired to this repo and its branch-naming
implementation cannot express `<slug>-<feature>`, or if `feat/`-prefixed
branches start appearing in actual git history — at which point practice has
overruled the constitution and Article IV should be amended to match rather
than continue to be contradicted.

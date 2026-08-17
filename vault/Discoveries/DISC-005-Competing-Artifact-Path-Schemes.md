---
title: DISC-005 Two Competing Artifact-Path Schemes (Reported as Three)
type: discovery
tags:
  - discovery
  - pipeline
  - naming
  - conflict
  - drift
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/formula/loyalty-points-graph.yaml
  - docs/factory-wiring.md
---

# DISC-005: Two Competing Artifact-Path Schemes (Reported as Three)

> [!success] RESOLVED 2026-08-17
> Fixed, not merely recorded. `docs/SOFTWARE_FACTORY_MANIFEST.md` now uses the
> `docs/plans|architecture|designs|reviews|releases` scheme that the
> constitution, `docs/PROJECT_MANIFEST.md`, and every artifact on disk already
> used. See **Resolution** below and
> [ADR-015](../Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md).
> The record below describes the pre-fix state.

> [!attention] CONFLICT
> This finding was reported as "three competing schemes." The prior survey
> named `docs/formula/loyalty-points-graph.yaml` and `docs/factory-wiring.md`
> as a third scheme. On verification, those two files use the same directory
> paths as scheme (a) — they are not a third scheme. There are two genuinely
> competing directory-path schemes. The error is noted and corrected below.

## What was found

Two distinct pipeline artifact-path schemes exist across the project's
documentation files. The directories described by both schemes do not all
exist on disk. A third candidate was reported as a separate scheme but
actually shares its directory structure with scheme (a) and is not a
competing alternative.

## Evidence

### Scheme A — "manifest path" (used by PROJECT_MANIFEST.md + constitution)

| Stage | Artifact path |
|-------|---------------|
| Planner | `docs/plans/<slug>.md` |
| Architect | `docs/architecture/NNNN-<slug>.md` |
| Designer | `docs/designs/<slug>-spec.md` |
| Reviewer | `docs/reviews/<slug>-review.md` |
| Deployer | `docs/releases/<slug>-gate.md` |

Sources: `docs/PROJECT_MANIFEST.md` Task Inputs table (lines 88-99),
constitution Article I (lines 135-137).

### Scheme B — "factory manifest path" (SOFTWARE_FACTORY_MANIFEST.md)

| Stage | Artifact path |
|-------|---------------|
| Planner | `work-packages/fired-up-pizza.md` |
| Architect | `docs/adr/NNNN-fired-up-pizza.md` |
| Designer | `design/fired-up-pizza-spec.md` |
| Reviewer | `review-reports/fired-up-pizza-review.md` |
| Deployer | `release-gates/fired-up-pizza-gate.md` |

Source: `docs/SOFTWARE_FACTORY_MANIFEST.md` Pipeline Sequence (lines 9-31).

### Scheme C — reported as distinct, actually matches scheme A

The formula yaml (`docs/formula/loyalty-points-graph.yaml`) and
`docs/factory-wiring.md` use the same `docs/plans/`, `docs/architecture/`,
`docs/designs/`, `docs/reviews/`, `docs/releases/` directories — matching
scheme A exactly. The formula yaml's `branch_prefix: feat/` and the
factory-wiring's concrete `docs/architecture/0001-loyalty-points-storage.md`
reference are branch-naming and file-naming divergences, not directory-path
divergences. (Branch naming is covered in DISC-006.)

### Directory existence check

```
$ ls -d docs/plans/ docs/architecture/ docs/designs/ docs/reviews/ docs/releases/
docs/architecture/  docs/designs/  docs/plans/  docs/releases/  docs/reviews/

$ ls -d work-packages/ docs/adr/ design/ review-reports/ release-gates/
ls: work-packages/: No such file or directory
ls: docs/adr/: No such file or directory
ls: design/: No such file or directory
ls: review-reports/: No such file or directory
ls: release-gates/: No such file or directory
```

Only scheme A directories exist on disk. Scheme B directories do not exist.

## Why it matters

An agent reading `docs/SOFTWARE_FACTORY_MANIFEST.md` to understand where to
write its output will produce files at `work-packages/`, `docs/adr/`, `design/`,
`review-reports/`, or `release-gates/` — paths that do not exist and are
outside the scheme used by all other pipeline documentation. The agent would
need to cross-reference at least three documents to detect the conflict.

## Resolution — APPLIED 2026-08-17

The recommendation below was carried out on the project owner's instruction.
Scheme A is canonical; scheme B was the outlier and is gone.

Five paths in `docs/SOFTWARE_FACTORY_MANIFEST.md` were rewritten:

| Was (scheme B) | Now (scheme A) |
|---|---|
| `work-packages/fired-up-pizza.md` | `docs/plans/<slug>.md` |
| `docs/adr/NNNN-fired-up-pizza.md` | `docs/architecture/NNNN-<slug>.md` |
| `design/fired-up-pizza-spec.md` | `docs/designs/<slug>-spec.md` |
| `review-reports/fired-up-pizza-review.md` | `docs/reviews/<slug>-review.md` |
| `release-gates/fired-up-pizza-gate.md` | `docs/releases/<slug>-gate.md` |

The Quality Gates section's second reference to the review-report path was
corrected in the same pass, and a dated correction notice was added to the
file's header. No other file needed changing, because scheme B appeared nowhere
else in the repo. Reasoning and rejected alternatives are in
[ADR-015](../Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md).

**2026-08-17 postscript:** ADR-017 subsequently de-affixed the scheme A paths
that are shown as "Now" in the table above. The `NNNN-` prefix and the
`-spec`/`-review`/`-gate` suffixes were removed to match the C1 pack. The
canonical scheme is now `docs/<kind>/<slug>.md` for all stage artifacts. See
[ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md).

Original recommendation, for the record:

> Align `docs/SOFTWARE_FACTORY_MANIFEST.md` Pipeline Sequence with scheme A's
> directory paths, or decide which scheme is canonical and update the other
> documents to match. The artifact paths in the formula yaml already match
> scheme A, so scheme B is the outlier.

## Sources

- `docs/PROJECT_MANIFEST.md` Task Inputs table (lines 88-99)
- `.specify/memory/constitution.md` Article I (lines 135-137)
- `docs/SOFTWARE_FACTORY_MANIFEST.md` Pipeline Sequence (lines 9-31) for
  scheme B paths
- `docs/formula/loyalty-points-graph.yaml` — uses scheme A paths
- `docs/factory-wiring.md` — uses scheme A paths
- `ls -d` of all candidate directories — verified on disk
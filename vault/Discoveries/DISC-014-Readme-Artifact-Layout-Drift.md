---
title: DISC-014 README Artifact Layout Drift
type: discovery
tags:
  - discovery
  - drift
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - README.md
  - docs/PROJECT_MANIFEST.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/PROJECT_OVERVIEW.md
---

# DISC-014: README Artifact Layout Drift

> [!warning] CONCLUSION REVERSED (in part) 2026-08-17
> This note flagged `docs/validation/` as a "phantom entry" — a directory
> README lists but which does not exist. That part of the finding is
> **refuted**. `docs/validation/` is the Validator stage's output path in the
> real C1 factory pack (`packs/lessons/C1`). The directory is legitimately
> expected; it is absent only because no run has ever executed (see
> [DISC-002](DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)). The
> repo's other pipeline descriptions had omitted the Validator stage entirely,
> and README was correct to list it. See
> [DISC-021](DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md) and
> [ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md).
>
> **RESOLVED 2026-08-17 as to the rest.** Two real omissions
> (`docs/SOFTWARE_FACTORY_MANIFEST.md` and `docs/gates/`) were added to the
> Artifact Layout, along with `vault/`. The `retrospective-card.md` line fixed
> itself when [DISC-012](DISC-012-Retrospective-Filename-Mismatch.md) renamed the
> file. Two further claims in this note — that README omits
> `docs/PROJECT_OVERVIEW.md` and `docs/feedback/` — were **retracted**: both were
> listed all along. See **Resolution** at the end for the full four-claim
> accounting.

## What was found

`README.md`'s Artifact Layout block diverges from the tree on disk in
several ways. Two of the reported divergences turned out to be wrong on
verification: README DOES list `docs/feedback/` and `docs/PROJECT_OVERVIEW.md`,
contrary to the survey's claim. The verified drift: README lists
`docs/validation/` which does not exist; it does not mention `docs/gates/`
which exists; it does not mention `docs/SOFTWARE_FACTORY_MANIFEST.md` which
exists; and it named `retrospective-card.md` at the root when the file on disk
was `retrospective.md` (see DISC-012 — since resolved by renaming the file, so
this particular reference is now correct).

> [!warning] Two of this note's claims were overstated
> Re-checking the README tree line by line on 2026-08-17 showed it **does**
> list `docs/PROJECT_OVERVIEW.md` and **does** list `docs/feedback/`, and always
> did. Any statement below that README omits those two is wrong. The genuine
> omissions were only `docs/SOFTWARE_FACTORY_MANIFEST.md` and `docs/gates/`.

## Evidence

`README.md` Artifact Layout block (lines 57-73):

> ```text
> fired-up-pizza/
>   src/                         # app code
>   docs/
>     PROJECT_OVERVIEW.md
>     PROJECT_MANIFEST.md
>     factory-wiring.md
>     formula/                   # W3 graph design notes
>     plans/                     # Planner artifacts
>     architecture/              # Architect artifacts
>     designs/                   # Designer artifacts
>     validation/                # Validator artifacts, when present
>     reviews/                   # Reviewer artifacts
>     releases/                  # Release-gate artifacts
>     feedback/                  # Improvement signals
>   feedback-loops/              # W4 rule proposals
>   factory-run-report.md        # C1 run record
>   retrospective-card.md        # C1 retrospective
>   CLAUDE.md
>   DECISIONS.md
> ```

Actual contents of `docs/`:

```
$ ls docs/
architecture
designs
factory-wiring.md
feedback
formula
gates
plans
PROJECT_MANIFEST.md
PROJECT_OVERVIEW.md
releases
reviews
SOFTWARE_FACTORY_MANIFEST.md
```

`docs/gates/` contains `approve_deploy.md`:

```
$ ls docs/gates/
approve_deploy.md
```

`docs/validation/` does not exist:

```
$ ls docs/validation/
ls: docs/validation/: No such file or directory
```

`docs/feedback/` contains two files:

```
$ ls docs/feedback/
2026-04-18.md
2026-04-18.raw.md
```

Root-level markdown files (for the `retrospective-card.md` row):

```
$ ls *.md
AGENTS.md  CLAUDE.md  DECISIONS.md  factory-run-report.md  README.md
retrospective-card.md  tickets.md  workflow-card.md
```

### README claims vs. actual

| README Artifact Layout entry | Actual on disk | Verdict |
|---|---|---|
| `docs/PROJECT_OVERVIEW.md` | exists | README lists it correctly |
| `docs/PROJECT_MANIFEST.md` | exists | README lists it correctly |
| `docs/factory-wiring.md` | exists | README lists it correctly |
| `docs/formula/` | exists (`loyalty-points-graph.yaml`) | README lists it correctly |
| `docs/plans/` | exists | README lists it correctly |
| `docs/architecture/` | exists | README lists it correctly |
| `docs/designs/` | exists | README lists it correctly |
| `docs/validation/` | **does not exist** | README phantom entry |
| `docs/reviews/` | exists | README lists it correctly |
| `docs/releases/` | exists | README lists it correctly |
| `docs/feedback/` | exists (2 files) | README lists it correctly |
| `feedback-loops/` | exists (3 files) | README lists it correctly |
| `factory-run-report.md` | exists | README lists it correctly |
| `retrospective-card.md` | **file is `retrospective-card.md`** | README filename drift (DISC-012) |
| `CLAUDE.md` | exists (symlink) | README lists it correctly |
| `DECISIONS.md` | exists | README lists it correctly |
| *(not listed)* `docs/gates/` | exists (`approve_deploy.md`) | README omission |
| *(not listed)* `docs/SOFTWARE_FACTORY_MANIFEST.md` | exists | README omission |

## Why it matters

README is the front door of the reference project. Its layout block is the
map a newcomer uses to navigate the artifacts. One omission matters more than
the rest: `docs/gates/` — the home of the human approval gate justifications
the formula graph depends on (see DISC-017) — is invisible to anyone reading
README. A reader who trusts README's tree will never learn that `gates/`
exists at all. Meanwhile `docs/validation/`, which this note originally flagged
as a phantom entry, is now a documented output directory (the Validator stage's
home, absent only because no run has executed).

**Note:** this note's original framing flagged `docs/validation/` as a phantom
entry. That part of the finding is **refuted** (see the callout under the H1).
The remaining valid findings — `docs/gates/` and `docs/SOFTWARE_FACTORY_MANIFEST.md`
omitted, and `retrospective-card.md` → `retrospective-card.md` — still stand.

## Resolution — APPLIED 2026-08-17, with two claims retracted

This note ended up being right about less than it claimed. Final accounting of
its four assertions:

| Claim | Verdict |
|---|---|
| README lists `docs/validation/`, which does not exist | **Refuted.** It is the Validator's real output path per ADR-017, legitimately expected; absent only because no run has executed. README was correct. |
| README omits `docs/gates/` | **Upheld.** Added. |
| README omits `docs/SOFTWARE_FACTORY_MANIFEST.md` | **Upheld.** Added. |
| README omits `docs/PROJECT_OVERVIEW.md` and `docs/feedback/` | **Retracted.** Both were listed all along. The original survey misread the tree. |

Applied to `README.md`'s Artifact Layout: `SOFTWARE_FACTORY_MANIFEST.md` and
`gates/` added, plus `vault/` which had never been listed and is now a
substantial part of the repo. `validation/` was left in place, correctly.

The `retrospective-card.md` line resolved itself when DISC-012 renamed the file.

So of four claims: one refuted, two upheld and fixed, one retracted as a
misreading. Recording that split matters more than recording a clean "resolved",
because it shows the survey's error rate on this kind of line-by-line
comparison.

## Sources

- `README.md` — lines 57-73 (Artifact Layout)
- `ls docs/`, `ls docs/gates/`, `ls docs/validation/`, `ls docs/feedback/`,
  `ls *.md` command output
- Cross-reference: `vault/Discoveries/DISC-012-Retrospective-Filename-Mismatch.md`

---
title: ADR-004 Expand the Vault to Six Note Types and Subsume Existing Repo Content
type: decision
tags:
  - decision
  - governance
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - .specify/memory/constitution.md
  - vault/Decisions/ADR-002-Adopt-Minimal-Vault-Memory.md
  - vault/Decisions/ADR-003-Consolidate-Decisions-Into-Vault.md
  - vault/_meta/tags.md
  - docs/PROJECT_MANIFEST.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/factory-wiring.md
  - docs/formula/loyalty-points-graph.yaml
  - package.json
---

# ADR-004: Expand the Vault to Six Note Types and Subsume Existing Repo Content

## Context

ADR-002 adopted a deliberately minimal vault — `Decisions/` and `Sessions/`
only — and rejected "the full curriculum-repo vault machinery" as
disproportionate for a project with zero prior notes. Its stated revisit
trigger was: "if `Decisions/` exceeds roughly 10 notes without `Discoveries/`
ever being needed."

That trigger was not what fired. The project owner directed instead that the
vault absorb *all* existing repo content — documentation, code, concepts, and
patterns — rather than only decisions made from this point forward. Two facts
made the minimal shape insufficient for that instruction:

1. **Most of this repo's knowledge is not decision-shaped.** The order status
   state machine, the seven-stage pipeline, the cents convention, the review
   severity scale, and the ticket backlog are concepts, enforced patterns, and
   reference tables. Forcing them into ADR format ("Context / Decision /
   Consequences / Alternatives / Revisit Trigger") would misrepresent them —
   an ADR records a choice between alternatives, and "prices are integer cents"
   is a rule downstream agents must follow, not a live choice.
2. **A survey of the repo surfaced 17 candidate gap/drift/conflict findings**
   with no home under the two-type model. Examples: three mutually incompatible
   pipeline artifact-path schemes across `docs/PROJECT_MANIFEST.md`,
   `docs/SOFTWARE_FACTORY_MANIFEST.md`, and `docs/formula/loyalty-points-graph.yaml`;
   a `npm run type-check` reference in `docs/factory-wiring.md` for a script
   that does not exist in `package.json`. Article VI already requires conflicts
   be marked `> [!attention] CONFLICT` rather than silently resolved, but under
   the two-type model there was no note to mark them *in*.

## Decision

Expand the vault from two note types to six, and populate it by subsuming the
existing repo content:

| Directory | Filename pattern | `type:` | Holds |
|---|---|---|---|
| `Decisions/` | `ADR-NNN-Descriptive-Title.md` | `decision` | A choice made between alternatives, with stated reasons |
| `Sessions/` | `YYYY-MM-DD-topic.md` | `session` | Append-only work-round summary |
| `Concepts/` | `CON-NNN-Descriptive-Title.md` | `concept` | A thing this project has a name for and reasons about |
| `Patterns/` | `PAT-NNN-Descriptive-Title.md` | `pattern` | An enforced way of doing something, plus the failure it prevents |
| `Discoveries/` | `DISC-NNN-Descriptive-Title.md` | `discovery` | A gap, drift, or conflict actually found in the repo |
| `Reference/` | `REF-NNN-Descriptive-Title.md` | `reference` | A table or list mirrored from a source file, with a pointer to the original |

Three rules bound the expansion:

- **Originals stay authoritative.** `docs/PROJECT_MANIFEST.md` remains the
  single source of truth per Article I; `.specify/memory/constitution.md`
  remains supreme. Vault notes cite and link the originals and are **derived**,
  never a replacement. No file under `docs/`, `feedback-loops/`, or the repo
  root is modified, frozen, or deleted by this subsumption. A vault note that
  disagrees with its source is a bug in the note.
- **Every note carries a `sources:` frontmatter list.** Article VI already
  requires that every claim trace to a source; making the source list a
  required, machine-checkable frontmatter field turns that principle from an
  instruction into something a reviewer can verify at a glance.
- **`Reference/` notes are explicitly redundant and must say so.** Mirroring
  the tech stack table into the vault creates a second copy that can drift.
  Each `Reference/` note therefore states which file it mirrors and that the
  original wins on conflict.

## Consequences

- **Easier**: a reader can answer "what does this project believe about X?"
  from one directory tree, instead of reconstructing it from six `docs/`
  subdirectories, three root-level report files, and a frozen changelog. The
  drift and conflict findings get a durable home, so they stop being
  rediscovered on every pass.
- **Harder**: six note types is materially more surface area to keep current
  than two, and `Reference/` notes are duplicates by construction — exactly
  the drift mechanism ADR-001 was written to fix for `CLAUDE.md`. The
  mitigation is the "originals stay authoritative" rule plus the mandatory
  `sources:` field, not a promise to remember.
- **Harder**: ADR-002's minimality argument was correct on its own terms and
  is now overridden by a different priority (total coverage over low
  maintenance). If the vault is not maintained, this ADR will have made the
  problem worse rather than better, per Article VI's own warning that a stale
  note is worse than a missing one.
- This supersedes ADR-002's "Skip `Discoveries/` until a non-obvious constraint
  actually needs recording" and its rejection of a multi-type vault.
  ADR-002 is marked superseded rather than rewritten, matching how ADR-003
  handled the same situation.

## Alternatives Considered

### Alternative 1: Keep two types; force everything into ADR or Session format

Rejected. Recording "the order status flow is linear" as an ADR implies a
choice is open that the manifest states as settled, and recording the tech
stack table as a Session note misfiles a standing reference as a dated event.
Format mismatch was already flagged as a real cost in ADR-003's Consequences;
this would multiply it across roughly 60 notes instead of one.

### Alternative 2: Add only `Discoveries/`, skip `Concepts`/`Patterns`/`Reference`

Rejected as insufficient for the instruction given. It would capture the 17
gap/drift/conflict findings but leave the domain rules, enforced patterns, and
reference tables — the bulk of the repo's knowledge — unsubsumed, which was
the explicit goal.

### Alternative 3: Make the vault authoritative and freeze `docs/`

Rejected. Article I names `docs/PROJECT_MANIFEST.md` as the single source of
truth and the seven-stage pipeline reads its inputs from `docs/`; freezing those
files would require amending Article I and would break the factory pipeline
this project exists to demonstrate. The owner also explicitly chose to leave
originals untouched.

### Alternative 4: Generate the vault with a script from repo sources

Rejected for this pass. A generator would keep `Reference/` notes
automatically in sync, but the `Concepts`, `Patterns`, and `Discoveries` notes
require judgment a parser cannot supply — naming a pattern, identifying which
two files conflict, and deciding what a gap means. Adding a build script would
also introduce tooling that Article V's minimal-surface-area rule would need
to accommodate. Worth revisiting for `Reference/` alone if drift becomes real.

## Revisit Trigger

Revisit if any of these becomes true:

- A `Reference/` note is found stating something its source file contradicts —
  the duplication cost has come due, and those notes should be reduced to
  links or generated.
- A whole note type accumulates no notes across several work rounds, meaning
  it was speculative scaffolding after all.
- The vault is found stale for more than one work round (ADR-002's original
  trigger, still in force).

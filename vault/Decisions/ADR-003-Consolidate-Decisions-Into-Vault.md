---
title: ADR-003 Consolidate All Decisions into vault/Decisions; Freeze DECISIONS.md
type: decision
tags:
  - decision
  - governance
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - DECISIONS.md
  - README.md
  - .specify/memory/constitution.md
  - vault/Decisions/ADR-002-Adopt-Minimal-Vault-Memory.md
---

# ADR-003: Consolidate All Decisions into vault/Decisions; Freeze DECISIONS.md

## Context

ADR-002 deliberately kept two tiers: `DECISIONS.md` for sling-by-sling
`AGENTS.md`/prompt corrections, `vault/Decisions/` for broader
governance/architecture ADRs. The project owner overrode that split: solution
decisions now live only in `vault/Decisions/`. Maintaining two decision logs
with a boundary someone has to judge on every entry ("is this narrow enough
for DECISIONS.md, or does it need an ADR?") is exactly the kind of ambiguity
Article V (Minimal Surface Area, "ask, don't invent") warns against — and it
turned out to be unwanted complexity, not a needed distinction.

## Decision

`vault/Decisions/` is now the single place any decision — prompt correction
or architecture/governance call — gets recorded, as an
`ADR-NNN-Descriptive-Title.md` note. `DECISIONS.md` is **frozen** as of this
ADR: its existing entries (2026-04-07 through 2026-04-10) remain as-is, an
accurate historical record of the L1 calibration slings, but no new entries
are added to it. This supersedes ADR-002's "Alternatives Considered ·
Alternative 1," which is now the adopted approach, not the rejected one.

## Consequences

- **Easier**: one place to check for "has this been decided before,"
  matching the project owner's stated model. No per-entry judgment call about
  which log a decision belongs in.
- **Harder**: `DECISIONS.md`'s format (Context / What Happened / Changes /
  Lessons, keyed to a specific sling and bead ID) doesn't map one-to-one onto
  the ADR format (Context / Decision / Consequences / Alternatives / Revisit
  Trigger). A future prompt-correction decision recorded as an ADR will need
  to adapt the shape rather than copy `DECISIONS.md`'s template verbatim.
- `README.md`'s deliverables table still lists `DECISIONS.md` as the L1
  decision log — that is historically accurate (it *was* the decision log
  during L1) and is left as-is; it is not rewritten to match the new model.

## Alternatives Considered

Superseded from ADR-002 — see that note for the original two-tier reasoning,
now reversed by this ADR rather than deleted.

## Revisit Trigger

Revisit if the ADR format proves too heavy for a one-line prompt correction
in practice and slings start skipping the log entirely rather than writing a
full ADR.

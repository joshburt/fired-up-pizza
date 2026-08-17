---
title: ADR-002 Adopt a Minimal Vault for Durable Project Memory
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
  - AGENTS.md
  - .specify/memory/constitution.md
  - vault/_meta/tags.md
---

> [!attention] SUPERSEDED — twice. See [ADR-003](ADR-003-Consolidate-Decisions-Into-Vault.md)
> and [ADR-004](ADR-004-Expand-Vault-To-Six-Note-Types.md).
> First, the two-tier split below (`DECISIONS.md` for prompt corrections,
> `vault/Decisions/` for broader decisions) was reversed the same day by
> ADR-003: all decisions now go to `vault/Decisions/` only, and
> `DECISIONS.md` is frozen. Second, ADR-004 replaced this note's minimal
> two-directory shape — and its "skip `Discoveries/` until actually needed"
> rule — with six note types (`Decisions`, `Sessions`, `Concepts`,
> `Patterns`, `Discoveries`, `Reference`) in order to subsume existing repo
> content. This note's Context and Alternatives are kept as an accurate
> record of the original reasoning — the Decision section below no longer
> reflects current practice.

# ADR-002: Adopt a Minimal Vault for Durable Project Memory

## Context

`DECISIONS.md` already records history, but its own header scopes it
narrowly: "Running log of changes to `CLAUDE.md` (and later, agent pack
prompts)." No file recorded governance or architecture reasoning broader than
a single prompt correction — the decision behind ADR-001 (retiring
`CLAUDE.md`) had no home until this vault existed. The parent
`software-factory-intensive` repo, and the reference factories it surveyed
(`darkharbour`, `anvil`, `oldgrowth`), independently converged on a
Decisions/Discoveries/Sessions vault pattern for exactly this gap.

## Decision

Adopt a minimal version of that pattern at `vault/`: `Decisions/` for ADRs,
`Sessions/` for work-round summaries, frontmatter-tagged from a controlled
vocabulary in `_meta/tags.md`. Skip `Discoveries/` until a non-obvious
constraint actually needs recording — it can be added later without
restructuring anything. Skip the parent repo's three-tier Maps-of-Content
ceremony as disproportionate for a project this size. Constitution amended
to add Article VI codifying this.

## Consequences

- **Easier**: future governance or architecture decisions have a durable,
  greppable home instead of living only in a commit message or a chat
  transcript that scrolls away.
- **Harder**: a vault only pays off if it is maintained. An unmaintained
  vault is worse than none — per Article VI, a stale note must be marked
  stale rather than left standing as current.

## Alternatives Considered

### Alternative 1: Expand DECISIONS.md's scope to cover all decisions

Rejected at the time. Conflates two different audiences — prompt-tuning
history (`DECISIONS.md`'s existing, working format) and
architecture/governance reasoning (ADR-shaped, less frequent, different
readers) — and contradicts `DECISIONS.md`'s own header, which already
promises the narrower scope. **This rejection was overridden by [ADR-003](ADR-003-Consolidate-Decisions-Into-Vault.md)**:
the project owner opted for exactly this consolidation, judging the
two-tier boundary a worse cost than the format mismatch.

### Alternative 2: Port the full curriculum-repo vault machinery

Rejected as disproportionate — three-tier Maps of Content and a mechanical
vault-audit script make sense at `darkharbour`'s 63-ADR scale, not at a
reference project with zero prior notes. The parent repo used the same
reasoning when it adopted its own vault (see its ADR-001/ADR-002).

## Revisit Trigger

Revisit if `Decisions/` exceeds roughly 10 notes without `Discoveries/` ever
being needed, or if a vault note is ever found stale for more than one work
round.

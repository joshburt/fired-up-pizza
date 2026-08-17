---
title: ADR-001 Retire CLAUDE.md as a Duplicate; Symlink to AGENTS.md
type: decision
tags:
  - decision
  - governance
  - tooling
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - AGENTS.md
  - CLAUDE.md
  - .specify/memory/constitution.md
  - DECISIONS.md
---

# ADR-001: Retire CLAUDE.md as a Duplicate; Symlink to AGENTS.md

## Context

The constitution's Governance section (v1.0.0) named `CLAUDE.md` as "the
day-to-day agent-runtime guidance" file the constitution is the higher
authority over. In practice, `AGENTS.md` (the cross-tool, OpenCode-convention
file) had become the actual maintained operational file — richer, more
current, and the one agents in this session were reading — while `CLAUDE.md`
had staled to a 28-line stub duplicating a subset of `AGENTS.md`'s content
(pipeline stages, cents convention, Tailwind, conventional commits). Two files
claimed the same job; only one was being kept current.

## Decision

Delete `CLAUDE.md`'s standalone content and replace it with a symlink,
`CLAUDE.md -> AGENTS.md`, so any tool that specifically looks for `CLAUDE.md`
(e.g. Claude Code's default file discovery) resolves to the same canonical
content `AGENTS.md` already carries. Amend the constitution (v1.0.0 → v1.1.0)
to name `AGENTS.md`, not `CLAUDE.md`, as the file the constitution is the
higher authority over.

## Consequences

- **Easier**: one file to maintain; every tool that reads either name gets
  identical, current content. No more risk of the two drifting apart.
- **Harder**: if Claude Code-specific guidance is ever needed that must
  differ from the cross-tool `AGENTS.md` content, the symlink has to be
  broken deliberately and the divergence documented here or in a follow-up
  ADR — it can't happen silently the way the original drift did.

## Alternatives Considered

### Alternative 1: Keep both files, hand-synced

Rejected. This is exactly the mechanism that produced the drift this ADR
fixes — a hand-sync obligation with no enforcement is a hand-sync obligation
that gets skipped under time pressure.

### Alternative 2: Delete CLAUDE.md entirely, no symlink

Rejected. Breaks Claude Code's default entry-point convention for any
contributor using that specific tool, for no benefit over a symlink.

## Revisit Trigger

Revisit if genuinely Claude Code-specific guidance is ever needed that must
diverge from the AGENTS.md content every other tool reads.

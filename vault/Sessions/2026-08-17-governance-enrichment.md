---
title: 2026-08-17 Governance Enrichment
type: session
tags:
  - session
  - governance
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - AGENTS.md
  - CLAUDE.md
  - DECISIONS.md
  - .specify/memory/constitution.md
  - vault/Decisions/ADR-001-Retire-Claude-Md-Duplicate.md
  - vault/Decisions/ADR-002-Adopt-Minimal-Vault-Memory.md
  - vault/Decisions/ADR-003-Consolidate-Decisions-Into-Vault.md
---

# 2026-08-17: Governance Enrichment

## What happened

Reviewed this project's constitution and `AGENTS.md` against the sibling
factory repos in the `software-factory-intensive` ecosystem (`anvil`,
`darkharbour`, `oldgrowth`, `software-factory-intensive` itself) to find gaps
between what this repo documents and what more mature sibling repos had
already converged on.

## Findings

1. Constitution's Governance section named `CLAUDE.md` as the operational
   file it governed, but `AGENTS.md` had become the real, maintained file;
   `CLAUDE.md` had staled to a 28-line duplicate subset.
2. Article II didn't state two rules `AGENTS.md` already enforced:
   `noUncheckedIndexedAccess` handling and no-external-state-manager.
3. Article IV listed quality gates but not their required run order.
4. No durable-memory mechanism existed for governance/architecture reasoning
   broader than a single `AGENTS.md` prompt correction — that gap is what
   made finding #1 undocumented in the first place.

## Decisions made

- ADR-001: retire `CLAUDE.md`, symlink it to `AGENTS.md`.
- ADR-002: adopt this minimal vault.
- Constitution amended 1.0.0 → 1.1.0: Article II expanded, Article IV
  expanded, Article VI added, Governance section corrected.
- `AGENTS.md` restructured: added Where Truth Lives table, Naming
  Conventions, Commits, Memory Vault, Quick Reference, Known Open Items
  sections.
- `DECISIONS.md` given a scope note distinguishing it from `vault/Decisions/`.

## Follow-ups

None outstanding. `Discoveries/` is intentionally not yet created — see
ADR-002.

## Update (same day): decision-logging model corrected

The project owner overrode ADR-002's two-tier split: all decisions now live
only in `vault/Decisions/`; `DECISIONS.md` is frozen rather than continuing
as a second, narrower log. Recorded as ADR-003, which supersedes ADR-002's
original reasoning (marked, not deleted). Constitution amended again same
day, 1.1.0 → 1.1.1 (PATCH — scope correction, no new principle). `AGENTS.md`,
`DECISIONS.md`, and `vault/index.md` updated to match.

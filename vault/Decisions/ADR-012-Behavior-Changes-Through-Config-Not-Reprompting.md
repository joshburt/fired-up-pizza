---
title: ADR-012 Behavior Changes Through Config, Not Re-Prompting
type: decision
tags:
  - decision
  - governance
  - pipeline
  - feedback-loop
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - .specify/memory/constitution.md
  - DECISIONS.md
  - docs/reviews/loyalty-points-review.md
  - docs/formula/loyalty-points-graph.yaml
  - retrospective-card.md
---

> [!info] Backfilled record
> This ADR is a backfill written on 2026-08-17 documenting a governance
> decision that is codified in the constitution Article I and has been
> practiced since the first L1 sling. The decision's reasoning is recorded
> in the constitution; its practice is evidenced by `DECISIONS.md`, the
> loyalty-points review report, the formula graph, and the retrospective.

# ADR-012: Behavior Changes Through Config, Not Re-Prompting

## Context

Agent-driven development produces behavior changes through two mechanisms:
(a) committed config files (`AGENTS.md`, agent prompt templates, the
manifest) that persist across runs, or (b) ad-hoc re-prompting of a running
agent — typing a one-off correction into a live agent chat. The latter
produces behavior that disappears the next time the same prompt is sent.

The constitution Article I makes the choice explicit:

> Agent behavior changes MUST go through config files (`AGENTS.md`, agent
> prompts, the manifest) — never through ad-hoc re-prompting of a running
> agent.

And its rationale:

> Ad-hoc re-prompting produces behavior that disappears the next time the
> same prompt is sent; only committed config changes persist.

## Decision

All behavior changes to agents go through committed config files. The
evidence that this decision is real, not aspirational:

- **`DECISIONS.md` (four entries, 2026-04-07 through 2026-04-10)**: every
  sling correction was recorded as a `CLAUDE.md` change, not a chat
  correction. E.g., the 2026-04-07 entry added the cents convention and
  no-inline-styles rules to `CLAUDE.md` after a `parseFloat` bug; the
  2026-04-09 entry added the parameterized-SQL rule after a SQL-injection
  near-miss. Each entry names the rule added, the bead, and what happened
  on the next sling — the config-change loop, executed.
- **`docs/reviews/loyalty-points-review.md`**: the "Resolved Findings from
  Prior Slings" section records that Medium-1 and High-1 findings were
  resolved "via coder prompt edits" — updating
  `packs/lessons/C1/agents/builder/prompt.template.md` (commits `a7c3d19`,
  `b8e4f2a`), not by re-prompting the coder mid-run.
- **`docs/formula/loyalty-points-graph.yaml`**: rejection loops are config,
  not chat. The file's header comment states: "Any reviewer verdict other
  than APPROVE routes back to the coder via the on_reject rule — the loop
  is config, not chat." The `on_reject` block routes to the coder with
  `max_retries: 3`.
- **`retrospective-card.md`**: the C1 capstone run summary states "zero ad-hoc
  prompts" and that every correction was a committed prompt edit. "Pack
  prompts are the unit of truth. Every correction during this run was a
  prompt edit, committed with a conventional message, linked back to the
  bead."

## Consequences

- **Easier**: behavior changes persist across factory runs. A rule added in
  one sling is present in the next. Rejection loops are deterministic —
  the `on_reject` + `max_retries: 3` config in the formula graph defines
  exactly what happens when the Reviewer says REQUEST CHANGES.
- **Harder**: a config change is a code change — it must be committed with
  a conventional message, reviewed, and deployed like any other artifact.
  The discipline breaks if agents start "just telling" a running agent to
  behave differently; the behavior silently disappears on the next run.

## Alternatives Considered

### Alternative 1: Ad-hoc re-prompting as the primary correction mechanism

Rejected by Article I's rationale, quoted verbatim above: ad-hoc
re-prompting produces behavior that disappears the next time the same
prompt is sent. The `DECISIONS.md` lesson from 2026-04-07 is the same
lesson in practice:

> Re-slinging after `git reset --hard` is cheap — three slings from scratch
> was faster than a single session of ad-hoc corrections would have been.

### Alternative 2: Duplicate config in multiple files (CLAUDE.md + AGENTS.md)

Rejected. This is the drift mechanism ADR-001 was written to fix — two files
claiming the same job, only one kept current. Behavior changes go through
one config surface (`AGENTS.md`/prompt templates), not duplicated copies.

## Revisit Trigger

Revisit if a sling correction ever appears that is applied only in-chat and
not committed to a config file — that is the failure mode Article I exists
to prevent.

## Sources

- `.specify/memory/constitution.md` Article I — the rule and its rationale
- `DECISIONS.md` — four entries evidencing the config-change practice
- `docs/reviews/loyalty-points-review.md` — resolved findings via prompt
  edits
- `docs/formula/loyalty-points-graph.yaml` — `on_reject` / `max_retries`
  config
- `retrospective-card.md` — "zero ad-hoc prompts" evidence from the C1 run
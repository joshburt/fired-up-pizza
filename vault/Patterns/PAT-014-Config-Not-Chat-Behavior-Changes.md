---
title: PAT-014 Config Not Chat Behavior Changes
type: pattern
tags:
  - pattern
  - governance
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - .specify/memory/constitution.md
  - docs/formula/loyalty-points-graph.yaml
  - DECISIONS.md
  - retrospective-card.md
---

# PAT-014: Config Not Chat Behavior Changes

## The pattern

Agent behavior changes go through config files, never through ad-hoc
re-prompting of a running agent. The constitution (Article I) states: "Agent
behavior changes MUST go through config files (`AGENTS.md`, agent prompts,
the manifest) -- never through ad-hoc re-prompting of a running agent." The
formula graph states it as the operating rule: "the loop is config, not
chat." The retrospective describes the discipline: "the muscle memory was
*edit `packs/lessons/C1/agents/architect/prompt.template.md`* -- not
*re-prompt the agent*."

## The failure it prevents

The constitution's rationale: "Ad-hoc re-prompting produces behavior that
disappears the next time the same prompt is sent; only committed config
changes persist." Every L1 sling in DECISIONS.md demonstrates the fix: when
an agent failed (parseFloat, inline styles, string-interpolated SQL,
invented scope), the correction was written into `CLAUDE.md`/`AGENTS.md`, not
typed into the running session. The factory-run report's success criterion
is "Feature completed with zero ad-hoc prompts (all behavior from config)."

## How to comply

- When an agent misbehaves, edit the relevant prompt template or config file
  first, then re-sling.
- Commit the config change with a conventional commit message referencing the
  bead or feedback loop.
- Never correct behavior by typing instructions into a running agent session
  and leaving the prompt file unchanged.

## Enforcement

Process discipline. The factory-run report tracks "Total config edits during
the run" and "Ad-Hoc Prompts Used" (target: 0). Nothing automated.

## Sources

- `.specify/memory/constitution.md` — Article I (Manifest-Driven Pipeline)
- `docs/formula/loyalty-points-graph.yaml` — comment on the on_reject rule
- `DECISIONS.md` — each entry records a config change, not a re-prompt
- `retrospective-card.md` — Keep section
- Related: `../Concepts/CON-006-Seven-Stage-Agent-Pipeline.md`
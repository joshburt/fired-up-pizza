---
title: CON-013 Sling And Prompt Edit Cycle
type: concept
tags:
  - concept
  - governance
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - DECISIONS.md
  - docs/reviews/loyalty-points-review.md
  - feedback-loops/coder-missing-try-catch.md
  - feedback-loops/aggregate-vague-acceptance-criteria.md
  - feedback-loops/external-customer-points-discrepancy.md
  - retrospective-card.md
---

# CON-013: Sling And Prompt Edit Cycle

## What it is

A sling is one agent run on a bead. When a sling fails, the fix is not to
re-prompt the agent in chat but to edit the agent's prompt template and run the
sling again. `DECISIONS.md` documents this from the earliest runs. The
2026-04-07 entry describes the cycle explicitly: "Sling 1: Agent implemented
the total but called `parseFloat` on the price field... Sling 2: Fixed the
cents issue but used inline styles... Sling 3: Clean. `npm run lint && npm
test && npm run build` all green." Each failure produced a prompt edit, and the
lesson was recorded: "Re-slinging after `git reset --hard` is cheap — three
slings from scratch was faster than a single session of ad-hoc corrections
would have been."

The rule is now constitutional. `.specify/memory/constitution.md` (Article I):
"Agent behavior changes MUST go through config files (`AGENTS.md`, agent
prompts, the manifest) — never through ad-hoc re-prompting of a running
agent." The rationale: "Ad-hoc re-prompting produces behavior that disappears
the next time the same prompt is sent; only committed config changes persist."

`retrospective-card.md` states the practice from the capstone run: "Every
correction during this run was a prompt edit, committed with a conventional
message, linked back to the bead. When the Architect proposed a single-option
ADR, the muscle memory was *edit
`packs/lessons/C1/agents/architect/prompt.template.md`*, not *re-prompt the
agent*." `docs/reviews/loyalty-points-review.md` records the same pattern in
its "Resolved Findings from Prior Slings" section: findings were "flagged in
earlier Reviewer runs and resolved by updating
`packs/lessons/C1/agents/builder/prompt.template.md`". For example, the
idempotency rule added at commit `a7c3d19` and the Zod schema-validation rule
at commit `b8e4f2a`.

The feedback loops (CON-009) make the re-sling explicit in their actions. The
reactive loop says "Then re-sling the Coder against the same bead." The
aggregate loop says "Then regenerate any still-open work packages by
re-slinging the Planner." (The loop files predate ADR-017 and still use the
old "Coder" stage name; the stage is Builder.)

## Why it matters

The sling-and-prompt-edit cycle is how the factory improves. Every correction
becomes committed config that the next feature run inherits for free.
`retrospective-card.md`: "That's the W1→C1 discipline paying off. The two prompt
edits are now ambient: the next feature run inherits them for free."
`factory-run-report.md` reports the target as zero ad-hoc prompts, and the
Order History run achieved it: "Every correction during the run was encoded
into a pack prompt file and re-slung." The distinction between a sling failure
and a bead failure also matters: `DECISIONS.md` (2026-04-08) records that the
loyalty-indicator bead was killed rather than tightened, on the judgment that
"Not every sling failure is a prompt failure. Sometimes the bead itself is
wrong."

## Rules that follow from it

- "Agent behavior changes MUST go through config files (`AGENTS.md`, agent
  prompts, the manifest) — never through ad-hoc re-prompting of a running
  agent." (.specify/memory/constitution.md, Article I)
- "Re-slinging after `git reset --hard` is cheap — three slings from scratch
  was faster than a single session of ad-hoc corrections would have been."
  (DECISIONS.md, 2026-04-07)
- "Not every sling failure is a prompt failure. Sometimes the bead itself is
  wrong." (DECISIONS.md, 2026-04-08)
- "If the bead description is ambiguous about which files to touch, STOP and
  write a 3-line clarification question as a bead comment. Do not infer scope
  by adding new files." (DECISIONS.md, 2026-04-08)
- "Then re-sling the Coder against the same bead."
  (feedback-loops/coder-missing-try-catch.md, Action)
- The review report's "Resolved Findings from Prior Slings" section records
  how prompt edits fixed prior-sling findings.
  (docs/reviews/loyalty-points-review.md)

## Sources

- `DECISIONS.md`: the three L1 sling entries document the sling/prompt-edit
  loop, its costs, and the lessons that became rules.
- `docs/reviews/loyalty-points-review.md`: Resolved Findings from Prior
  Slings shows prompt-template edits resolving earlier-sling findings.
- `feedback-loops/*.md`: each loop's Action instructs a prompt edit and a
  re-sling of the target agent.
- `retrospective-card.md`: the capstone run's Keep section states the discipline
  ("not re-prompt the agent") and its value.

Related notes: [CON-009](CON-009-Feedback-Loop-Taxonomy.md),
[CON-012](CON-012-Bead-As-Unit-Of-Work.md),
[CON-007](CON-007-File-Based-Stage-Handoffs.md).
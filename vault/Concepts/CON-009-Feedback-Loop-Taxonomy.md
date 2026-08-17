---
title: CON-009 Feedback Loop Taxonomy
type: concept
tags:
  - concept
  - feedback-loop
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - feedback-loops/coder-missing-try-catch.md
  - feedback-loops/aggregate-vague-acceptance-criteria.md
  - feedback-loops/external-customer-points-discrepancy.md
---

# CON-009: Feedback Loop Taxonomy

## What it is

The project defines three categories of feedback loop, each with a different
trigger condition, action, and escalation path. The three categories are
defined by the three files under `feedback-loops/`:

1. **Reactive**: `feedback-loops/coder-missing-try-catch.md`. Trigger: "One
   occurrence in a single Reviewer run. Reactive loops are cheap — catching it
   on the first signal prevents the Coder from repeating the mistake on the
   next feature." The signal is a pattern in review reports: "Any High-severity
   finding whose title contains the substring `uncaught async` OR `unhandled
    promise rejection`." The target is the Builder prompt template
    (`packs/lessons/C1/agents/builder/prompt.template.md`); the loop's
    filename and trigger text predate the Builder rename and still say
    Coder. Action: append the imperative rule to the prompt, then re-sling
    the Builder against the same bead.

2. **Aggregate**: `feedback-loops/aggregate-vague-acceptance-criteria.md`.
   Trigger: "Five occurrences across three or more different features within
   one calendar week. Aggregate loops require repetition — a single vague AC is
   a nit; a pattern means the Planner prompt is under-constrained." The signal
   is a script that detects words like `fast`, `nice`, `clean`, `good`,
   `intuitive`, `simple`, or `obvious` in work package acceptance criteria.
   Target: the Planner prompt template and the project manifest. Action:
   tighten the Planner's Quality Gate and the manifest's Per-Feature Success
   section, then re-sling the Planner on any still-open features.

3. **External**: `feedback-loops/external-customer-points-discrepancy.md`.
   Trigger: "One email matching the pattern. External loops are always
   high-touch — every customer-reported bug opens a bead, even if the bug is
   already known." The signal is a support email whose subject contains
   `points`, `loyalty`, or `rewards` AND whose body contains a specific order
   number. Target: no automatic prompt edit. The loop's output is a new bead
   processed by the Planner like any feature request. Side effect: if the root
   cause is an agent prompt flaw, the external loop may trigger a reactive
   loop as a second-order effect.

## Why it matters

The taxonomy encodes the cost structure of each type of failure. Reactive loops
are cheap (one occurrence triggers them) because the cost of a Builder mistake
is low and the cost of repeating it across features is high. Aggregate loops
require a pattern (five occurrences across three features) because a single
vague AC is a nit, not a systemic prompt flaw. External loops always trigger
because a customer-reported bug is always worth investigating, even if the
root cause is already known. The factory-run report for the Order History
capstone (`factory-run-report.md`) lists all three rules as loaded at the
start of the run. None triggered, confirming the prompt edits from prior
feedback loops were effective.

## Rules that follow from it

- "One occurrence in a single Reviewer run. Reactive loops are cheap — catching
  it on the first signal prevents the Coder from repeating the mistake on the
  next feature." (feedback-loops/coder-missing-try-catch.md, Trigger)
- "Five occurrences across three or more different features within one calendar
  week. Aggregate loops require repetition — a single vague AC is a nit; a
  pattern means the Planner prompt is under-constrained."
  (feedback-loops/aggregate-vague-acceptance-criteria.md, Trigger)
- "One email matching the pattern. External loops are always high-touch —
  every customer-reported bug opens a bead, even if the bug is already known."
  (feedback-loops/external-customer-points-discrepancy.md, Trigger)
- Each feedback loop documents its Signal (source + pattern), Trigger
  threshold, Target (which file to edit), Action (what to do), and
  Verification (how to confirm the fix worked). (All three feedback-loops/*.md
  files, structural template.)

> [!question] UNDOCUMENTED
> All three feedback loops reference detection scripts under
> `feedback-loops/rules/` (`detect-vague-acs.sh`, `triage-customer-points.sh`,
> `audit-external.sh`). The `feedback-loops/rules/` directory does not exist in
> this repo. The scripts are described inline in the feedback-loop files but
> are not present on disk.

## Sources

- `feedback-loops/coder-missing-try-catch.md`: defines the Reactive category
  with its one-occurrence trigger, target, and action.
- `feedback-loops/aggregate-vague-acceptance-criteria.md`: defines the
  Aggregate category with its 5-occurrences-across-3-features trigger and
  the detection script.
- `feedback-loops/external-customer-points-discrepancy.md`: defines the
  External category with its single-email trigger and bead-creation action.

Related notes: [CON-013](CON-013-Sling-And-Prompt-Edit-Cycle.md),
[CON-006](CON-006-Seven-Stage-Agent-Pipeline.md).
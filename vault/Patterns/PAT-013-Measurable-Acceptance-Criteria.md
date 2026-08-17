---
title: PAT-013 Measurable Acceptance Criteria
type: pattern
tags:
  - pattern
  - quality-gate
  - feedback-loop
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - feedback-loops/aggregate-vague-acceptance-criteria.md
  - docs/PROJECT_MANIFEST.md
---

# PAT-013: Measurable Acceptance Criteria

## The pattern

Every Acceptance Criterion must be independently verifiable by running a
command or inspecting a specific artifact. Vague words are banned. The
feedback loop file states the detection pattern: "Any work package where at
least one Acceptance Criterion contains the words `fast`, `nice`, `clean`,
`good`, `intuitive`, `simple`, or `obvious` -- words that are not
measurable." The manifest's Success Criteria section codifies the rule:
"Every Acceptance Criterion names a measurable value or a comparable
artifact." "Fast" is not a criterion; "<N ms" is a criterion. "Looks good"
is not a criterion; "matches src/components/<FileName>.tsx" is a criterion.

## The failure it prevents

Five occurrences across five features in one week triggered the rule. The
history table in `feedback-loops/aggregate-vague-acceptance-criteria.md`
records them:

| Date | Feature | Vague terms found |
|---|---|---|
| 2026-04-10 | Loyalty Points v1 | "fast lookup", "nice balance UI" |
| 2026-04-11 | Menu Category v1 | "clean edit flow" |
| 2026-04-12 | Pizza Customization fixes | "intuitive toppings UI" |
| 2026-04-14 | Order Status Polling | "good status indicator" |
| 2026-04-15 | Order History | "fast pagination" (**trigger fired**) |

The trigger: "Five occurrences across three or more different features
within one calendar week. Aggregate loops require repetition -- a single
vague AC is a nit; a pattern means the Planner prompt is under-constrained.
As of 2026-04-15 the counter reached 5/5 -- triggered." The failure: a vague
AC ("fast") cannot be verified by a command, so the Reviewer and release-gate
stages have nothing objective to gate against.

## How to comply

- Read every AC and ask: "what command would prove this is met?" If the
  answer is "ask a human," rewrite the AC until the answer is a command.
- BAD: "Order lookup should be fast". GOOD: "Order lookup by phone returns
  in <200ms on a 10k-order fixture".
- BAD: "UI looks nice". GOOD: "Matches the visual style of
  src/components/OrderStatusCard.tsx -- same spacing, same border radius,
  same typography".

## Enforcement

> [!question] UNDOCUMENTED
> The intended detection script `feedback-loops/rules/detect-vague-acs.sh`
> does not exist in the repo (verified: `feedback-loops/` contains only three
> markdown files). The detection script shown in the feedback loop file is
> aspirational. Nothing automated currently enforces this rule. See
> `../Discoveries/DISC-011-Feedback-Loop-Detection-Scripts-Absent.md`.

The rule is enforced by the Planner prompt's Quality Gate section and the
Reviewer's spec-compliance checklist. Nothing automated.

## Sources

- `feedback-loops/aggregate-vague-acceptance-criteria.md` — Signal, Trigger,
  History table
- `docs/PROJECT_MANIFEST.md` — Success Criteria section
- Related: `../Discoveries/DISC-011-Feedback-Loop-Detection-Scripts-Absent.md`
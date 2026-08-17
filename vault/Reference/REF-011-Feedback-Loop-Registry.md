---
title: REF-011 Feedback Loop Registry
type: reference
tags:
  - reference
  - feedback-loop
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - feedback-loops/external-customer-points-discrepancy.md
  - feedback-loops/coder-missing-try-catch.md
  - feedback-loops/aggregate-vague-acceptance-criteria.md
---

# REF-011: Feedback Loop Registry

> [!info] Mirrored content
> This note mirrors the three files under `feedback-loops/`. Those files
> are authoritative; if any disagrees with this note, the source wins
> and this note is the defect.

## The Three Feedback Loops

| Filename | Category | Signal pattern | Trigger threshold | Target | Created | Last triggered |
|---|---|---|---|---|---|---|
| `external-customer-points-discrepancy.md` | External | Email subject contains `points`/`loyalty`/`rewards` AND body contains a specific order number | One email matching the pattern | No prompt edit; output is a new bead (Planner processes it) | 2026-04-16 | (none recorded) |
| `coder-missing-try-catch.md` | Reactive | High-severity finding titled with `uncaught async` OR `unhandled promise rejection` in `docs/reviews/*.md` | One occurrence in a single Reviewer run | `packs/lessons/C1/agents/builder/prompt.template.md` Error Handling section | 2026-04-12 | 2026-04-16 (Order History feature) |
| `aggregate-vague-acceptance-criteria.md` | Aggregate | Work package AC contains `fast`, `nice`, `clean`, `good`, `intuitive`, `simple`, or `obvious` in `docs/plans/*.md` | Five occurrences across three or more features within one calendar week (reached 5/5 on 2026-04-15) | `packs/lessons/C1/agents/planner/prompt.template.md` Quality Gate + `docs/PROJECT_MANIFEST.md` Success Criteria | 2026-04-10 | 2026-04-15 |

## Full History Rows

### external-customer-points-discrepancy.md

| Date | Customer | Order | Root cause | Resolution |
|---|---|---|---|---|
| 2026-04-16 | Maria C. | FUP-ORDER-8421 | UI showed stale balance on confirmation page (cache miss on first render) | Designer spec updated to require balance fetch with `revalidateOnMount: true`; re-slung Coder; customer replied with corrected balance |

### coder-missing-try-catch.md

| Run | Feature | Found by | Resolved by | Time cost |
|---|---|---|---|---|
| 2026-04-12 | Loyalty Points | Reviewer (sling 2) | Coder prompt edit + re-sling | ~8 min |
| 2026-04-14 | Menu Category CRUD | Reviewer (sling 1) | Rule caught it up front | 0 min — the prompt was already loaded |
| 2026-04-16 | Order History | Reviewer (sling 1) | Rule caught it up front | 0 min |

### aggregate-vague-acceptance-criteria.md

| Date | Feature | Vague terms found | Planner re-slung? |
|---|---|---|---|
| 2026-04-10 | Loyalty Points v1 | "fast lookup", "nice balance UI" | Yes — manually re-prompted (pre-rule) |
| 2026-04-11 | Menu Category v1 | "clean edit flow" | Yes — manually re-prompted (pre-rule) |
| 2026-04-12 | Pizza Customization fixes | "intuitive toppings UI" | Yes — manually re-prompted (pre-rule) |
| 2026-04-14 | Order Status Polling | "good status indicator" | Yes — manually re-prompted (pre-rule) |
| 2026-04-15 | Order History | "fast pagination" | Yes — manually re-prompted (pre-rule). **Trigger fired.** |
| 2026-04-16 | (rule applied) | — | — |

## Detection Scripts Absent

The loops reference detection scripts under `feedback-loops/rules/*.sh`:

- `feedback-loops/rules/triage-customer-points.sh`
- `feedback-loops/rules/detect-vague-acs.sh`
- `feedback-loops/rules/audit-external.sh`

These files do not exist on disk; `feedback-loops/` contains only the
three `.md` loop definitions.

> [!question] UNDOCUMENTED
> See
> `../Discoveries/DISC-011-Feedback-Loop-Detection-Scripts-Absent.md`
> for the full gap analysis.

## Sources

- `feedback-loops/external-customer-points-discrepancy.md`
- `feedback-loops/coder-missing-try-catch.md`
- `feedback-loops/aggregate-vague-acceptance-criteria.md`
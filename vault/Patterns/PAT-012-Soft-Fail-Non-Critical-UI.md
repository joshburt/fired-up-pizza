---
title: PAT-012 Soft Fail Non-Critical UI
type: pattern
tags:
  - pattern
  - frontend
  - loyalty-points
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/designs/loyalty-points-spec.md
  - docs/plans/loyalty-points-system.md
---

# PAT-012: Soft Fail Non-Critical UI

## The pattern

Non-critical UI components fail soft. When a fetch error occurs, the
component renders nothing and logs the error rather than showing an error
state or a skeleton. The design spec's edge-case table for
`LoyaltyBalance.tsx` states: "Fetch fails (network, 500) | Logs to
`console.error`. Renders `null`. Does not show a toast or modal." The fetch
timeout case is even more explicit: "Fetch takes >3s | Shows no skeleton.
The absence of the component is preferable to a confusion-inducing skeleton;
the confirmation page's core information is the order, not the balance."

## The failure it prevents

The pattern prevents a non-critical widget from blocking or confusing the
core page. The spec's reasoning is quoted above: "the confirmation page's
core information is the order, not the balance." A failed loyalty balance
fetch should not distract the customer from their order confirmation. The
work package's acceptance criteria (Story 2, AC 3) state: "If the balance
lookup fails, the page renders without the balance and logs the error -- it
does not block the confirmation."

## How to comply

- On mount, fetch the data. Set `error` state on failure.
- On error, return `null` from the component. Do not render a toast, a
  modal, a skeleton, or an error message.
- Log the error to `console.error` for debugging.
- The parent component must handle the `null` return gracefully (the
  component simply does not appear in the DOM).

## Enforcement

The test plan requires a test: "renders nothing on fetch error"
(`docs/designs/loyalty-points-spec.md`). The Reviewer checks "Edge cases
(empty, error, loading) are handled" (`docs/PROJECT_MANIFEST.md`). Nothing
automated.

## Sources

- `docs/designs/loyalty-points-spec.md` — Module 2 State, Edge cases
- `docs/plans/loyalty-points-system.md` — Story 2, AC 3
- Related: `../Concepts/CON-001-Fired-Up-Pizza-Product-Concept.md`
---
title: PAT-011 Try-Catch On Async Handlers
type: pattern
tags:
  - pattern
  - backend
  - feedback-loop
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - feedback-loops/coder-missing-try-catch.md
  - docs/reviews/loyalty-points-review.md
---

# PAT-011: Try-Catch On Async Handlers

## The pattern

Every exported or registered async function must wrap its body in try/catch.
The `catch` block must either re-throw as a typed error with a `cause` field,
or log with `console.error` and return a typed failure response. The feedback
loop file states the rule:

> Every `async` function that is exported or registered as a handler (Express
> route, React event handler, React Query mutation fn) must wrap its body in
> `try`/`catch`. The `catch` block must either: (a) re-throw as a typed
> error with the same name + a `cause` field, or (b) log with `console.error`
> and return a typed failure response. Never let an async function leak an
> unhandled rejection. The Reviewer will flag any `async` handler without an
> explicit `catch` as High severity.

## The failure it prevents

The signal pattern is: "Any High-severity finding whose title contains the
substring `uncaught async` OR `unhandled promise rejection`." An unhandled
rejection in an Express route crashes the process or leaves the request
hanging; in a React component it can cause silent data loss or partial
renders.

> [!attention] CONFLICT
> The feedback loop's history table claims a Loyalty Points occurrence:
> "2026-04-12 | Loyalty Points | Reviewer (sling 2) | Coder prompt edit +
> re-sling | ~8 min." The review report `docs/reviews/loyalty-points-review.md`
> does not corroborate this. Its resolved findings are Medium-1 (rollback
> idempotency) and High-1 (phone validation), both with different resolution
> text. The Loyalty Points review report's "Manifest Checks" show no mention
> of uncaught async handlers. See
> `../Discoveries/DISC-009-Try-Catch-History-Not-Corroborated.md`.

## How to comply

- Every exported async function starts with `try {` and ends with `catch`.
- In Express routes, catch with `(e) => { next(e) }` or `(e) => { res.
  status(500).json(...) }`.
- In React handlers, catch with `(e) => { console.error(...); }`.
- The feedback loop verification script checks: `grep -c "try \{"` on
  handler files increased after a re-sling.

## Enforcement

The feedback loop's own verification (grepping for `try {` in handler files).
The Reviewer flags any async handler without an explicit `catch` as High
severity. No automated tooling in the repo.

## Sources

- `feedback-loops/coder-missing-try-catch.md` — Signal, Action, History
- `docs/reviews/loyalty-points-review.md` — Resolved findings (no
  try/catch finding found)
- Related: `../Discoveries/DISC-009-Try-Catch-History-Not-Corroborated.md`
---
title: REF-004 Review Standards And Severity Scale
type: reference
tags:
  - reference
  - quality-gate
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
---

# REF-004: Review Standards And Severity Scale

> [!info] Mirrored content
> This note mirrors `docs/PROJECT_MANIFEST.md` (Review Standards
> section). That file is authoritative; if the two disagree, the source
> wins and this note is the defect.

## Spec Compliance

- Every shipped behavior maps to a bullet in the Designer's spec — no
  scope creep without an updated spec
- Domain Model entities/fields/relationships in code match Section 4 of
  this manifest
- Status transitions in code match the documented linear flow — no
  backtracking paths
- Pricing logic recomputes from MenuItem + Topping at display time (no
  cached `unit_price` on `OrderItem`)

## Style

- TypeScript strict mode — no `any` without an inline justification
  comment
- No inline `style={}` — Tailwind utility classes only
- Components are functional, hooks-based — no class components
- API route handlers are thin; business logic lives in `src/server/lib/`
  or `src/server/db/`
- All monetary values flow as cents through code, formatted to dollars
  only in display layer

## Security

- Phone numbers are normalized + validated before use as identity (E.164
  or documented format)
- All Express routes validate input shape before touching the DB (zod or
  equivalent)
- SQL access goes through parameterized statements only — no
  string-concatenated queries
- No customer PII (phone numbers) in client logs or error messages

## Severity Scale

- **Low**: cosmetic issues, minor inconsistencies
- **Medium**: functional gaps, missing edge cases, style violations
- **High**: data loss, security vulnerability, spec violation, broken
  status flow, pricing miscalculation

## Sources

- `docs/PROJECT_MANIFEST.md` — Review Standards section (Spec
  Compliance, Style, Security, Severity Scale)
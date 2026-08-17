---
title: REF-006 Success Criteria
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

# REF-006: Success Criteria

> [!info] Mirrored content
> This note mirrors `docs/PROJECT_MANIFEST.md` (Success Criteria
> section). That file is authoritative; if the two disagree, the source
> wins and this note is the defect.

## Per-Feature Success

- [ ] A customer can place an order end-to-end without making a phone
  call (browse -> customize -> submit)
- [ ] A customer can track an order through all four status stages
  (placed / preparing / ready / delivered) by phone-number lookup

## Factory-Level Success

- [ ] App starts on a clean clone with `npm install && npm run dev` —
  zero additional setup
- [ ] All Vitest + React Testing Library tests pass on a fresh checkout
- [ ] TypeScript strict mode (`tsc --noEmit`) and ESLint both pass
  without errors on every merged PR

## Sources

- `docs/PROJECT_MANIFEST.md` — Success Criteria section (Per-Feature
  Success, Factory-Level Success)
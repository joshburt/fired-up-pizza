---
title: REF-014 Frozen Decisions Log
type: reference
tags:
  - reference
  - governance
  - backlog
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - DECISIONS.md
  - vault/Decisions/ADR-003-Consolidate-Decisions-Into-Vault.md
---

# REF-014: Frozen Decisions Log

> [!info] Mirrored content
> This note mirrors `DECISIONS.md` and
> `vault/Decisions/ADR-003-Consolidate-Decisions-Into-Vault.md`. Those
> files are authoritative; if either disagrees with this note, the
> source wins and this note is the defect.

## FROZEN Status

`DECISIONS.md` is **frozen** as of 2026-08-17 per ADR-003. Its entries
(2026-04-07 through 2026-04-10) are historical record only — no new
entries are added there. All decisions going forward, prompt corrections
included, are recorded as ADRs in `vault/Decisions/`.

## The Four Entries

| Date | Bead ID | The mistake | The rule added | The lesson |
|---|---|---|---|---|
| 2026-04-07 | mc-a1b2c3 (Show Order Total in Cart, L1 calibration) | Sling 1 called `parseFloat` on the price field; Sling 2 used inline styles on the total span | "Prices are stored and manipulated as integer cents. Format to dollars only at render, using `formatCents(n: number): string` from `src/utils/format.ts`. Never call `parseFloat` on a price field." and "No inline styles. All styling goes through Tailwind utility classes. If a utility doesn't exist, extend `tailwind.config.ts` — do not inline." | CLAUDE.md is law only for imperatives ("NEVER X. Use Y instead." works; "Prefer X" is ignored); the helper's path must be named; re-slinging after `git reset --hard` is cheap |
| 2026-04-08 | mc-d4e5f6 (Add loyalty indicator to MenuCard, scoped out) | Agent invented a new `FeaturedBadge.tsx` component and modified `MenuCard.tsx`; no ticket mentioned "featured" | "If the bead description is ambiguous about which files to touch, STOP and write a 3-line clarification question as a bead comment. Do not infer scope by adding new files." | Not every sling failure is a prompt failure — sometimes the bead itself is wrong |
| 2026-04-09 | mc-g7h8i9 (Order lookup by phone, FUP-5 prep) | Sling 1 wrote raw SQL with string interpolation (`` `SELECT * FROM orders WHERE phone = '${phone}'` ``) — a SQL injection risk | "All SQL queries use `better-sqlite3`'s parameterized form: `db.prepare('SELECT ... WHERE phone = ?').all(phone)`. Never interpolate user input into a SQL string, even in helpers. If you need a dynamic column or table name, add it to an allow-list and look it up — never string-concat it." | Security rules need the specific idiom and the specific anti-pattern; CLAUDE.md is a memory, not a filter |
| 2026-04-10 | (L2 transition) | L1 complete; dev-agent loop reliable at ≤3 slings per feature | Splitting `CLAUDE.md` into per-agent pack prompts (L2: planner + architect) | Log continues to capture global `CLAUDE.md` decisions; per-agent prompt changes go in pack commit history |

## Related Patterns

The rules added map to enforced vault patterns:

- Cents + `formatCents` → `../Patterns/PAT-001-FormatCents-Render-Boundary.md`
- Ask-don't-invent → `../Patterns/PAT-006-Ask-Dont-Invent-Scope-Discipline.md`
- Parameterized SQL → `../Patterns/PAT-002-Parameterized-SQL-Only.md`
- Tailwind-only styling → `../Patterns/PAT-007-Tailwind-Utility-Classes-Only.md`

## Sources

- `DECISIONS.md` — the four frozen entries (2026-04-07 through
  2026-04-10)
- `vault/Decisions/ADR-003-Consolidate-Decisions-Into-Vault.md` — freeze
  notice
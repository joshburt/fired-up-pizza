---
title: PAT-002 Parameterized SQL Only
type: pattern
tags:
  - pattern
  - security
  - backend
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - DECISIONS.md
  - .specify/memory/constitution.md
  - docs/PROJECT_MANIFEST.md
---

# PAT-002: Parameterized SQL Only

## The pattern

All SQL access uses `better-sqlite3`'s parameterized form. The DECISIONS.md
2026-04-09 entry states the rule exactly:

> All SQL queries use `better-sqlite3`'s parameterized form:
> `db.prepare('SELECT ... WHERE phone = ?').all(phone)`. Never interpolate
> user input into a SQL string, even in helpers. If you need a dynamic column
> or table name, add it to an allow-list and look it up -- never string-concat
> it.

The constitution (Article III) makes it constitutional: "string-interpolated
or string-concatenated queries are forbidden, including in helpers. Dynamic
column/table names must go through an explicit allow-list lookup, never
string concatenation." The manifest's Security section repeats: "SQL access
goes through parameterized statements only -- no string-concatenated queries."

## The failure it prevents

An agent wrote a SQL injection vulnerability. DECISIONS.md 2026-04-09 records
the exact code: "Sling 1: Agent wrote raw SQL with string interpolation
(\`SELECT * FROM orders WHERE phone = '${phone}'\`). This is a SQL injection
risk; the project convention is parameterized queries via `better-sqlite3`'s
`.prepare(...).all(...)` pattern."

## How to comply

- Use `db.prepare('SELECT ... WHERE phone = ?').all(phone)` -- always the
  `?` placeholder, never template literals or string concatenation.
- For dynamic column or table names, maintain an allow-list (e.g. a Set of
  permitted column names) and look up the value before using it. Never
  concatenate a variable into a column/table name position.
- Verify every `.prepare()` call in a diff has no `${...}` or `+` operator
  inside the SQL string.

## Enforcement

Nothing automated today. There is no eslint config file to detect
string-interpolated SQL. The Reviewer's Security checklist catches it:
"SQL access goes through parameterized statements only -- no
string-concatenated queries" (`docs/PROJECT_MANIFEST.md`).

## Sources

- `DECISIONS.md` — 2026-04-09 entry (the exact violation and the rule added)
- `.specify/memory/constitution.md` — Article III (Monetary & Data Integrity)
- `docs/PROJECT_MANIFEST.md` — Security section, Review Standards
- Related: `../Discoveries/DISC-003-Missing-Build-Config-Files.md`
---
title: PAT-010 Zod Validation at API Boundary
type: pattern
tags:
  - pattern
  - security
  - backend
  - conflict
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/reviews/loyalty-points-review.md
  - docs/PROJECT_MANIFEST.md
  - package.json
---

# PAT-010: Zod Validation at API Boundary

## The pattern

Every API handler validates all query params and body fields using Zod
schemas before touching the database. The review report's High-1 resolution
states the rule added to the Builder prompt: "Every API handler must validate
all query params and body fields using Zod schemas under src/api/schemas/.
No handler may read req.query directly without passing it through a schema."
The manifest's Security section requires: "All Express routes validate input
shape before touching the DB (zod or equivalent)."

## The failure it prevents

The review report records a resolved High-1 finding: "Phone validation
missing at API layer in sling 2." The failure: an API endpoint accepted a
`phone` query param without validating its format, length, or presence.
Missing input validation at the API boundary opens the door to SQL injection
(the phone param is used directly in a query) and to malformed data
propagating into the database.

## How to comply

- Create a Zod schema file under `src/api/schemas/` for each endpoint's
  params and body.
- Every handler starts by calling `schema.parse(req.query)` or
  `schema.parse(req.body)`. If parsing fails, return a 400 before any
  database call.
- Never read `req.query.phone` or `req.body.someField` directly. Always
  access validated values from the parsed schema output.

## Enforcement

> [!attention] CONFLICT
> The review report's resolved High-1 finding prescribes Zod schemas under
> `src/api/schemas/`. The manifest's Security section says "zod or
> equivalent." But `package.json` lists no `zod` dependency -- neither in
> `dependencies` nor `devDependencies`. The required tool is not in the
> project's dependency manifest. For the pattern to be followed, `zod` must
> be added to `package.json` first.

The Reviewer checks "API endpoints validate all input" and "User input
sanitized" (`docs/PROJECT_MANIFEST.md` Review Standards). Nothing automated.

## Sources

- `docs/reviews/loyalty-points-review.md` — Resolved High-1 finding
- `docs/PROJECT_MANIFEST.md` — Security section, Review Standards
- `package.json` — dependencies (zod is absent)
- Related: `../Discoveries/DISC-003-Missing-Build-Config-Files.md`
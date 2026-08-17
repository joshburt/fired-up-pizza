---
title: CON-005 Money As Integer Cents
type: concept
tags:
  - concept
  - money
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - DECISIONS.md
---

# CON-005: Money As Integer Cents

## What it is

Every monetary value in the codebase is stored and computed as an integer
number of cents. Dollars are never stored, never computed with, and never
passed between functions. The dollar string a customer sees is produced at the
render boundary and only there, using a helper called `formatCents` that
lives in `src/utils/format.ts`.

`docs/PROJECT_MANIFEST.md` (Conventions) states it as "store and compute in
**cents** internally; format as dollars only at display boundaries." The
constitution (Article III) makes it non-negotiable: "Prices are stored and
manipulated as integer cents everywhere in code. They are converted to a dollar
display string only at the render boundary, using the project's `formatCents`
helper — `parseFloat` MUST NOT be called on a price field."

The rule was paid for. `DECISIONS.md` (2026-04-07) describes the first L1
sling where the agent "implemented the total but called `parseFloat` on the
price field. Project convention is cents-as-integer internally, formatted as
dollars at render time. Agent didn't know the convention." The rule was added
to `CLAUDE.md` after that sling and has been enforced since.

## Why it matters

The constitution (Article III rationale) explains: "Money and customer PII are
the two categories of bug this project cannot tolerate — silent price
corruption and SQL injection are both irreversible-in-production classes of
failure." A floating-point rounding error on a price (e.g., `0.1 + 0.2 !==
0.3`) would produce a wrong total, and a `parseFloat` on a field that is
already in cents would produce a wrong total 100x larger. The cents convention
makes both categories of error impossible at the type level. The manifest's
Review Standards list "All monetary values flow as cents through code,
formatted to dollars only in display layer" and "Pricing logic recomputes from
MenuItem + Topping at display time (no cached `unit_price` on `OrderItem`)" as
style and spec-compliance checks respectively.

> [!question] UNDOCUMENTED
> The helper `formatCents` is referenced in `DECISIONS.md` (2026-04-07) and
> the constitution, but `src/utils/format.ts` does not exist in this repo.
> `AGENTS.md` lists it as a known open item: "create it the first time a price
> needs to render as a dollar string." See
> [PAT-001](../Patterns/PAT-001-FormatCents-Render-Boundary.md).

## Rules that follow from it

- "Pricing: store and compute in **cents** internally; format as dollars only
  at display boundaries." (docs/PROJECT_MANIFEST.md, Conventions)
- "Prices are stored and manipulated as integer cents everywhere in code. They
  are converted to a dollar display string only at the render boundary, using
  the project's `formatCents` helper — `parseFloat` MUST NOT be called on a
  price field." (.specify/memory/constitution.md, Article III)
- "All monetary values flow as cents through code, formatted to dollars only in
  display layer." (docs/PROJECT_MANIFEST.md, Review Standards, Style)
- "Pricing logic recomputes from MenuItem + Topping at display time (no cached
  `unit_price` on `OrderItem`)." (docs/PROJECT_MANIFEST.md, Review Standards,
  Spec Compliance)
- "Prices are stored and manipulated as integer cents. Format to dollars only
  at render, using `formatCents(n: number): string` from `src/utils/format.ts`.
  Never call `parseFloat` on a price field."
  (DECISIONS.md, 2026-04-07 entry)

## Sources

- `docs/PROJECT_MANIFEST.md`: Conventions, Domain Model (base_price in cents,
  price in cents), Review Standards (Style, Spec Compliance).
- `.specify/memory/constitution.md`: Article III makes the cents rule
  non-negotiable and names the `formatCents` helper.
- `DECISIONS.md`: 2026-04-07 entry records the origin of the rule and the
  sling history that produced it.

Related notes: [CON-003](CON-003-Domain-Model-Entities.md),
[CON-010](CON-010-Loyalty-Points-System.md).
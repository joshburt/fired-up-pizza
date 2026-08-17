---
title: PAT-004 Recompute Prices at Display Time
type: pattern
tags:
  - pattern
  - money
  - domain
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - docs/architecture/loyalty-points-storage.md
---

# PAT-004: Recompute Prices at Display Time

## The pattern

Order pricing is recomputed from `MenuItem` + `Topping` at display time. The
manifest's Domain Model section states: "prices are **recomputed from the
menu at display time** rather than cached on `OrderItem`. The schema stores
only references; display logic joins through MenuItem + Topping." The
constitution (Article III) makes it non-negotiable: "unit prices are never
cached on `OrderItem`." The `SOFTWARE_FACTORY_MANIFEST` Stage 4 quality
gate repeats: "pricing recomputes from MenuItem + Topping at display time
(no `unit_price` cached on OrderItem)."

## The failure it prevents

No recorded incident in this project. The rule prevents a class of data
corruption the constitution calls "silent price corruption ... irreversible-
in-production." If `unit_price` were cached on `OrderItem` at order time,
menu price changes or corrections would not retroactively apply to in-flight
orders. The manifest accepts the trade-off: "historical orders reflect current
menu prices, not the price at the time of order."

## How to comply

- The `OrderItem` schema stores only `menu_item_id` and `topping_ids[]` --
  never a `unit_price` column.
- At display time, join `OrderItem` -> `MenuItem` and `Topping` to compute
  the total. Do not read a cached price from the `OrderItem` row.
- If a query returns a price alongside order data, it must be a computed
  column, not a stored one.

## Enforcement

Reviewer Spec Compliance checklist: "Pricing logic recomputes from MenuItem +
Topping at display time (no cached `unit_price` on `OrderItem`)"
(`docs/PROJECT_MANIFEST.md`). Nothing automated.

## Sources

- `docs/PROJECT_MANIFEST.md` — Domain Model, Review Standards
- `.specify/memory/constitution.md` — Article III
- `docs/SOFTWARE_FACTORY_MANIFEST.md` — Stage 4 quality gate
- `docs/architecture/loyalty-points-storage.md` — ADR-0001 (Option A rationale)
- Related: `../Concepts/CON-005-Money-As-Integer-Cents.md`
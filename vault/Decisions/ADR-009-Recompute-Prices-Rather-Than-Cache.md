---
title: ADR-009 Recompute Prices Rather Than Cache
type: decision
tags:
  - decision
  - money
  - domain
  - architecture
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - docs/PROJECT_OVERVIEW.md
  - docs/SOFTWARE_FACTORY_MANIFEST.md
  - .specify/memory/constitution.md
---

> [!info] Backfilled record
> This ADR is a backfill written on 2026-08-17 documenting a pricing-rule
> decision that is recorded in `docs/PROJECT_MANIFEST.md` § Domain Model
> and § Review Standards. It is also constitutionalised in the constitution
> Article III and enforced as a Builder-stage quality gate in
> `docs/SOFTWARE_FACTORY_MANIFEST.md`.

# ADR-009: Recompute Prices Rather Than Cache

## Context

When an order item is stored, the question is whether to snapshot the price
at the time of order (a cached `unit_price` on `OrderItem`) or store only
references to `MenuItem` and `Topping` and recompute the price at display
time.

## Decision

Prices are recomputed from the menu at display time; no price is cached on
`OrderItem`. Quoted verbatim from `docs/PROJECT_MANIFEST.md` § Domain Model:

> Pricing rule: prices are **recomputed from the menu at display time**
> rather than cached on `OrderItem`. The schema stores only references;
> display logic joins through MenuItem + Topping. Trade-off accepted:
> historical orders reflect current menu prices, not the price at the time
> of order.

The constitution Article III states the rule as a non-negotiable:

> Order pricing is recomputed from `MenuItem` + `Topping` at display time;
> unit prices are never cached on `OrderItem`.

`docs/SOFTWARE_FACTORY_MANIFEST.md` enforces it at the Builder stage
(Stage 4): "pricing recomputes from MenuItem + Topping at display time (no
`unit_price` cached on OrderItem)."

## Consequences

- **Easier**: the schema stays simple — `OrderItem` stores only references.
  A menu price change takes effect immediately on every order, including
  in-flight ones. No price-caching migration when a menu item is edited.
- **Harder**: every order display requires a join through `MenuItem` and
  `Topping`, which is slightly slower than reading a cached column.
  Correctness and consistency are prioritised over read performance.
- **Harder (author analysis)**: there is a historical-accuracy cost. Because
  prices are recomputed at display time, a menu price change retroactively
  changes what an old order appears to have cost — an order placed at $9.50
  will display at $10.00 after a price rise, even though the customer was
  charged $9.50. The manifest records this trade-off explicitly ("historical
  orders reflect current menu prices, not the price at the time of order"),
  but the deeper analysis — e.g., what this means for order history
  accuracy, refunds, or staff disputes — is the author's inference, not a
  recorded rationale.

## Alternatives Considered

### Alternative 1: Cache `unit_price` on `OrderItem` at order time

Rejected. Caching would make order history historically accurate but
introduces the risk of drift — a menu price change would not affect existing
orders, and the cached value could become stale. It also adds a `unit_price`
column whose correctness must be maintained across menu edits. The
`docs/PROJECT_MANIFEST.md` review standards explicitly flag "no cached
`unit_price` on `OrderItem`" as a spec-compliance check.

### Alternative 2: Store a price-snapshot table (order price history)

Rejected. This would require a separate table to store the price at the time
of each order, adding complexity that contradicts the MVP's minimal-surface
constraint. The manifest's acceptance of the "current menu prices" trade-off
indicates this option was never seriously considered.

## Revisit Trigger

Revisit if order-history accuracy becomes a customer-facing requirement —
for example, if the business needs to show what a customer actually paid for
a historical order, or if a pricing dispute requires reconstructing the
price at time of order.

## Sources

- `docs/PROJECT_MANIFEST.md` § Domain Model — the canonical rule and its
  trade-off statement
- `docs/PROJECT_MANIFEST.md` § Review Standards — "no cached `unit_price`"
  spec-compliance check
- `.specify/memory/constitution.md` Article III — constitutionalised rule
- `docs/SOFTWARE_FACTORY_MANIFEST.md` Stage 4 — Builder-stage enforcement
- `docs/PROJECT_OVERVIEW.md` §4 — the open question that conflicts with the
  settled rule; linked discovery notes the drift
- `../Discoveries/DISC-015-Project-Overview-Open-Questions-Superseded.md`
  (referenced discovery)
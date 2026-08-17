---
title: CON-003 Domain Model Entities
type: concept
tags:
  - concept
  - domain
  - backend
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
---

# CON-003: Domain Model Entities

## What it is

The MVP domain model has four core entities, all defined in
`docs/PROJECT_MANIFEST.md` (Domain Model):

- **MenuItem**: `id`, `name`, `description`, `base_price` (cents), `category`,
  `available` (boolean)
- **Topping**: `id`, `name`, `price` (cents), `available` (boolean)
- **Order**: `id`, `phone_number`, `status`
  (`placed | preparing | ready | delivered | cancelled`), `created_at`
- **OrderItem**: `id`, `order_id` (→ Order), `menu_item_id` (→ MenuItem),
  `size`, `crust`, `topping_ids[]` (→ Topping)

Two more concepts exist but are deliberately not entities. **Customer** is
"identified by `phone_number` only — no separate Customer entity," and
**Staff** is "role-only — no separate Staff entity for MVP." The constitution
restates this: "`Customer` and `Staff` are not separate entities for the MVP; a
customer is identified solely by phone number, and staff access is role-only."

## Why it matters

The entities are the vocabulary every pipeline stage uses. The Planner prompt
decomposes features "touching MenuItem, Order, OrderItem, and Topping
entities," the Designer prompt names the same four, and the Builder prompt
persists "MenuItem, Order, and OrderItem records"
(`docs/SOFTWARE_FACTORY_MANIFEST.md`, Per-Agent System Prompt Seeds). The
manifest's Review Standards require "Domain Model entities/fields/relationships
in code match Section 4 of this manifest," so the entity list is a review
checklist, not just documentation. The deliberate absence of Customer and
Staff entities is itself a decision: identity lives on the phone number (see
CON-004) and staff access is a role, not a table.

## Rules that follow from it

- "**Customer**: identified by `phone_number` only — no separate Customer
  entity." (docs/PROJECT_MANIFEST.md, Domain Model)
- "**Staff**: role-only — no separate Staff entity for MVP."
  (docs/PROJECT_MANIFEST.md, Domain Model)
- "Prices are **recomputed from the menu at display time** rather than cached
  on `OrderItem`. The schema stores only references; display logic joins
  through MenuItem + Topping. Trade-off accepted: historical orders reflect
  current menu prices, not the price at the time of order."
  (docs/PROJECT_MANIFEST.md, Domain Model)
- "Domain Model entities/fields/relationships in code match Section 4 of this
  manifest" (docs/PROJECT_MANIFEST.md, Review Standards)
- "`Customer` and `Staff` are not separate entities for the MVP; a customer is
  identified solely by phone number, and staff access is role-only."
  (.specify/memory/constitution.md, Technology & Domain Constraints)

## Sources

- `docs/PROJECT_MANIFEST.md`: Domain Model defines the four entities, their
  fields, the non-entities, and the recompute-from-menu pricing rule; Review
  Standards make the section a compliance check.

Related notes: [CON-002](CON-002-Order-Lifecycle-State-Machine.md),
[CON-004](CON-004-Phone-Number-As-Customer-Identity.md),
[CON-005](CON-005-Money-As-Integer-Cents.md).

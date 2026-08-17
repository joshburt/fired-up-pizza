---
title: CON-001 Fired Up Pizza Product Concept
type: concept
tags:
  - concept
  - domain
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_OVERVIEW.md
  - docs/PROJECT_MANIFEST.md
  - README.md
---

# CON-001: Fired Up Pizza Product Concept

## What it is

Fired Up Pizza is a web application for a small neighborhood pizza restaurant.
`docs/PROJECT_OVERVIEW.md` §1 describes it as a system that "wants to let
customers order online and let staff manage the flow of orders without paying
for a third-party platform." Two audiences use the same application. Customers
browse the menu, customize pizzas (size, crust, toppings), place an order
against their phone number, and track its status from "placed" through
"delivered." Staff manage menu items, watch incoming orders, and advance order
status as pizzas move through the kitchen.

The product replaces a phone-only ordering workflow. `docs/PROJECT_OVERVIEW.md`
§1 states the current workflow "loses orders, garbles customizations, and
can't tell customers when food is ready," and that the business value is
concrete: "fewer lost orders, fewer angry phone calls, and a single canonical
view of every order." `docs/PROJECT_MANIFEST.md` (Overview) calls the MVP a
replacement for "a phone-only workflow that loses orders and leaves customers
in the dark."

This is a greenfield build with no external auth provider, no payment
processor, and no real-time infrastructure. `docs/PROJECT_OVERVIEW.md` §1:
"MVP is deliberately lean so the restaurant can run it themselves on a single
machine." In this repo, the source tree is a scaffold: `src/main.tsx` is the
only code file, and `README.md` frames the repository as the "Reference project
for the Software Factory Intensive" with "completed example artifacts from the
workshop, labs, and capstone" in `docs/`.

## Why it matters

Every other concept note in this vault is downstream of this one. The
state machine (CON-002), the domain entities (CON-003), the identity model
(CON-004), the money convention (CON-005), and the MVP constraints (CON-014)
all exist to serve one product decision: a single-machine web app that
replaces the restaurant's phone workflow, run by the restaurant itself with
zero infrastructure. The factory pipeline that produces the app (CON-006,
CON-007) exists because the repo is an input project for a 7-agent factory to
operate on, per `README.md` and `docs/SOFTWARE_FACTORY_MANIFEST.md`.

## Rules that follow from it

- "Customers browse the menu, customize pizzas (size, crust, toppings), place
  an order against their phone number, and track its status from 'placed'
  through 'delivered'. Staff use the same application to manage menu items,
  watch incoming orders, and advance order status as pizzas move through the
  kitchen." (docs/PROJECT_OVERVIEW.md §1)
- "The business value is very concrete: fewer lost orders, fewer angry phone
  calls, and a single canonical view of every order."
  (docs/PROJECT_OVERVIEW.md §1)
- "No external auth provider, no payment processor, and no real-time
  infrastructure. MVP is deliberately lean so the restaurant can run it
  themselves on a single machine." (docs/PROJECT_OVERVIEW.md §1)
- "The MVP replaces a phone-only workflow that loses orders and leaves
  customers in the dark, and is intentionally lean enough to run on a single
  machine via `npm install && npm run dev`. No cloud, no payment processor,
  no external auth." (docs/PROJECT_MANIFEST.md, Overview)
- "It is a small pizza-ordering app with completed example artifacts from the
  workshop, labs, and capstone." (README.md)

## Sources

- `docs/PROJECT_OVERVIEW.md`: §1 defines the product, the two audiences, and
  the replaced phone-only workflow; §2 sets the size, stack, and constraints.
- `docs/PROJECT_MANIFEST.md`: Overview restates the product in one paragraph;
  the rest of the manifest is the authoritative detail for it.
- `README.md`: frames the repo as the reference/input project for the factory
  and names the example artifact chain.

Related notes: [CON-002](CON-002-Order-Lifecycle-State-Machine.md),
[CON-003](CON-003-Domain-Model-Entities.md),
[CON-014](CON-014-Minimal-Surface-Area-MVP.md).

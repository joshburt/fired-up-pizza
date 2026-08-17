---
title: ADR-006 MVP Exclusions and Zero-Setup Requirement
type: decision
tags:
  - decision
  - architecture
  - domain
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - docs/PROJECT_OVERVIEW.md
  - .specify/memory/constitution.md
---

> [!info] Backfilled record
> This ADR is a backfill written on 2026-08-17 documenting a set of
> exclusion decisions made during initial project scoping and encoded in
> multiple source files. The constraints list lives in
> `docs/PROJECT_MANIFEST.md` § Constraints; the same list is repeated in
> `docs/PROJECT_OVERVIEW.md` §2 and codified in the constitution Article V.

# ADR-006: MVP Exclusions and Zero-Setup Requirement

## Context

From the outset, Fired Up Pizza was scoped to replace a single restaurant's
phone-only ordering workflow. The defining constraint is captured in
`docs/PROJECT_OVERVIEW.md` §1: "MVP is deliberately lean so the restaurant
can run it themselves on a single machine." The constitution Article V
generalises this: "keep the app runnable by one person with zero
infrastructure."

Seven specific capabilities were excluded from the MVP, and one positive
requirement was imposed.

## Decision

The MVP accepts the following constraints. They are quoted verbatim from
`docs/PROJECT_MANIFEST.md` § Constraints:

> - No online payment processing — pay-at-counter model only
> - No SMS or push notifications — order status visible only via in-app polling
> - No multi-location support — single-restaurant scope
> - No external auth provider — customer identity is phone number lookup only
> - No external database server — SQLite single-file only
> - No real-time infrastructure (websockets, SSE) — polling or manual refresh is acceptable
> - No container, no cloud deployment target for MVP
> - Must run with `npm install && npm run dev` — zero additional setup steps

The constitution Article V restates and constitutionalises these:

> New work MUST NOT introduce: online payment processing, SMS/push
> notifications, multi-location support, an external auth provider, an
> external database server, real-time infrastructure (websockets/SSE), or
> container/cloud deployment tooling — unless the manifest's Constraints
> section is first amended to lift that specific restriction.

## Consequences

- **Easier**: the app can be run by a single restaurant owner on a single
  machine with no cloud bill, no third-party service dependencies, and no
  DevOps knowledge. The "pay at counter" model eliminates PCI compliance
  scope. No real-time infrastructure means no WebSocket server or pub/sub
  broker to maintain.
- **Harder**: every exclusion is a feature a customer might reasonably
  expect. No online payment means orders are not confirmed until the
  customer arrives and pays. No push notifications means staff or customers
  must poll or manually refresh for status changes. Single-location means
  the codebase will need structural changes if the restaurant expands.
- **Harder (honest)**: the zero-setup promise is currently unverifiable.
  `npm install` would populate `node_modules/`, but the missing build-config
  files (`tailwind.config.js`, `postcss.config.js`, `vite.config.ts`,
  `eslint.config.js`, `.prettierrc`) mean `npm run dev` would likely fail.
  See `../Discoveries/DISC-003-Missing-Build-Config-Files.md`.

## Alternatives Considered

### Alternative 1: Include online payments via Stripe from MVP

Rejected. The manifest's overview states the business model explicitly:
"pay-at-counter model only." Adding a payment processor would introduce PCI
compliance scope, webhook handling, and a third-party dependency — all
contrary to the "single machine" constraint. The decision is documented in
the manifest but the reasoning is not itemised; the inference above is the
author's analysis, not a recorded rationale.

### Alternative 2: Use Postgres instead of SQLite

Rejected. This would require an external database server, violating the
"zero additional setup" and "no external database server" constraints. The
choice is documented in the manifest's Tech Stack table; the reasoning
(operational simplicity, no server to install or configure) is not stated
explicitly in any source.

> [!question] UNDOCUMENTED
> No source records the reasoning behind each individual exclusion beyond
> the overarching "single machine, zero infrastructure" principle. The
> seven exclusions are stated as a list; their per-item rationale (e.g. why
> SMS was rejected but polling was accepted, why containers were rejected
> but a local Vite dev server was not) is not recorded in any source.

## Revisit Trigger

Revisit when the restaurant grows beyond single-location or when a
customer-facing feature requires one of the excluded capabilities. The
manifest's Constraints section must be amended before any exclusion is
lifted, per constitution Article V.

## Sources

- `docs/PROJECT_MANIFEST.md` § Constraints — the canonical exclusion list
- `.specify/memory/constitution.md` Article V — constitutionalised
  constraint list and its rationale
- `docs/PROJECT_OVERVIEW.md` §2 — resource constraints, stated as project
  boundaries
- `../Discoveries/DISC-003-Missing-Build-Config-Files.md` — the zero-setup
  promise is unverifiable without build config files
---
title: CON-004 Phone Number As Customer Identity
type: concept
tags:
  - concept
  - domain
  - security
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - docs/PROJECT_OVERVIEW.md
---

# CON-004: Phone Number As Customer Identity

## What it is

A customer is identified solely by their phone number. No separate Customer
entity, no login, no password, no OAuth provider. The project has two rules
that govern how phone numbers are handled: they must be normalized and
validated before use as identity, and they must never appear in client logs or
error messages.

`docs/PROJECT_OVERVIEW.md` §4 acknowledges this is an MVP-only choice: "Phone
number as identity: adequate for MVP, but will almost certainly need something
sturdier (magic link, OTP) if the restaurant grows. The factory's ADRs should
make it easy to swap this out later."

## Why it matters

Phone number is the lookup key for Orders (the `phone_number` field on the
`Order` entity per CON-003), the key for loyalty points (CON-010, CON-011),
and the O(N) table scan avoidance target for the SQLite access pattern. The
constitution (Article III rationale) classifies PII alongside money: "Money
and customer PII are the two categories of bug this project cannot tolerate —
silent price corruption and SQL injection are both irreversible-in-production
classes of failure." A phone number leaked into a log or error response is a
PII breach, and the manifest's Severity Scale grades "security vulnerability"
as **High**.

## Rules that follow from it

- "Phone numbers are normalized + validated before use as identity (E.164 or
  documented format)." (docs/PROJECT_MANIFEST.md, Review Standards, Security)
- "No customer PII (phone numbers) in client logs or error messages."
  (docs/PROJECT_MANIFEST.md, Review Standards, Security)
- "Phone numbers are normalized and validated before being used as customer
  identity, and MUST NOT appear in client logs or error messages."
  (.specify/memory/constitution.md, Article III)
- "Customer identified by phone number only — no separate Customer entity."
  (docs/PROJECT_MANIFEST.md, Domain Model)

## Sources

- `docs/PROJECT_MANIFEST.md`: Domain Model establishes phone as identity;
  Review Standards (Security) require normalization/validation and prohibit
  PII in logs.
- `.specify/memory/constitution.md`: Article III restates both rules at the
  constitutional level and names PII as a class of bug the project cannot
  tolerate.
- `docs/PROJECT_OVERVIEW.md`: §4 documents the trade-off and the planned
  future upgrade path.

Related notes: [CON-003](CON-003-Domain-Model-Entities.md),
[CON-010](CON-010-Loyalty-Points-System.md),
[CON-014](CON-014-Minimal-Surface-Area-MVP.md).
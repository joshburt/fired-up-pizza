---
title: ADR-010 Phone-Only Customer Identity
type: decision
tags:
  - decision
  - domain
  - security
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
> This ADR is a backfill written on 2026-08-17 documenting a domain-model
> decision that was made during initial project scoping and is recorded in
> `docs/PROJECT_MANIFEST.md` § Domain Model and § Constraints. It is
> constitutionalised in the constitution § Technology & Domain Constraints
> and § III (PII handling).

# ADR-010: Phone-Only Customer Identity

## Context

The MVP has no customer accounts, no login, and no external auth provider.
Customers are identified by a phone number. This avoids building an account
system, password hashing, session management, or a user database — the
phone number is the key to the order. There is also no separate Staff
entity; staff access is role-based.

## Decision

The manifest records the domain model, quoted verbatim from
`docs/PROJECT_MANIFEST.md` § Domain Model:

> - **Customer**: identified by `phone_number` only — no separate Customer entity
> - **Staff**: role-only — no separate Staff entity for MVP

The constitution § Technology & Domain Constraints states the same rule:

> `Customer` and `Staff` are not separate entities for the MVP; a customer
> is identified solely by phone number, and staff access is role-only.

The manifest's Constraints section adds the scope boundary:

> - No external auth provider — customer identity is phone number lookup only

## Consequences

- **Easier**: no account system, no password storage, no email or OTP
  verification infrastructure. Order lookup is a single query by phone
  number. The MVP ships without any auth dependency, consistent with the
  zero-setup constraint.
- **Harder**: a phone number is weak identity. Anyone who knows or guesses a
  phone number can look up that person's order history. There is no
  mechanism to distinguish "the customer" from "someone who knows the
  customer's number."
- **Harder (PII burden)**: because phone numbers are the identity key, they
  are PII and must be handled under the project's PII rules. The constitution
  Article III and the manifest's Review Standards require: normalize +
  validate before use as identity (E.164 or documented format), and never
  log phone numbers client-side or in error messages.

## Alternatives Considered

### Alternative 1: Full account system (username/password or email-based)

Rejected. This would require user management, password hashing, session
storage, and a login flow — all contrary to the MVP's "no external auth
provider" and minimal-surface constraints. The phone-only model is
explicitly an MVP simplification, not a long-term identity strategy.

### Alternative 2: Magic-link / OTP-based identity

Not adopted for the MVP. `docs/PROJECT_OVERVIEW.md` §4 records that a
phone-only identity "will almost certainly need something sturdier (magic
link, OTP) if the restaurant grows," and that the factory's ADRs should
make it easy to swap the identity mechanism later. No source records this
as a rejected option at MVP time — it is a forward-looking concern, not a
decision made.

## Revisit Trigger

Revisit when the restaurant grows or when any feature requires stronger
identity than a phone number. The trigger comes from
`docs/PROJECT_OVERVIEW.md` §4, quoted verbatim:

> **Phone number as identity**: adequate for MVP, but will almost certainly
> need something sturdier (magic link, OTP) if the restaurant grows. The
> factory's ADRs should make it easy to swap this out later.

## Sources

- `docs/PROJECT_MANIFEST.md` § Domain Model — no Customer/Staff entities
- `docs/PROJECT_MANIFEST.md` § Constraints — no external auth provider
- `.specify/memory/constitution.md` § Technology & Domain Constraints —
  constitutionalised rule
- `.specify/memory/constitution.md` Article III — phone normalization and
  PII logging rules
- `docs/PROJECT_MANIFEST.md` § Review Standards (Security) — E.164
  validation and no-PII-in-logs checks
- `docs/PROJECT_OVERVIEW.md` §4 — the open question used as the Revisit
  Trigger
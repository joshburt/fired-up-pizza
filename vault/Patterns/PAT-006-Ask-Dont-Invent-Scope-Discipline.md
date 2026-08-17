---
title: PAT-006 Ask Don't Invent Scope Discipline
type: pattern
tags:
  - pattern
  - governance
  - pipeline
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - DECISIONS.md
  - .specify/memory/constitution.md
  - AGENTS.md
---

# PAT-006: Ask Don't Invent Scope Discipline

## The pattern

When a ticket or bead is ambiguous about which files to touch, stop and ask
a clarifying question. Do not infer scope by adding new files or components.
AGENTS.md states: "If a feature/ticket is ambiguous about which files to
touch, stop and ask a clarifying question. Do not infer scope by adding new
files or components (this is a recurring failure mode)." The constitution
(Article V) makes it constitutional: "When a feature request or bead is
ambiguous about scope or which files to touch, the agent MUST stop and ask a
clarifying question rather than inferring scope by inventing new files or
components."

## The failure it prevents

DECISIONS.md 2026-04-08 records the exact failure:

> Sling 1: Agent invented a new `FeaturedBadge.tsx` component inside
> `src/components/` and modified `MenuCard.tsx` to import it. No ticket
> mentioned "featured." The agent filled in ambiguity on its own.

The bead was killed rather than tightened because "the feature itself was
under-specified." The rule added was: "If the bead description is ambiguous
about which files to touch, STOP and write a 3-line clarification question
as a bead comment. Do not infer scope by adding new files."

## How to comply

- Read the ticket or bead. Identify every file it names.
- If the ticket does not name a file or component, or if the scope boundary
  is unclear, write a 3-line clarification question.
- Do not create files the ticket did not ask for. Do not modify files the
  ticket did not reference.
- If the ticket says "add a badge to menu cards" but does not name the
  component file, ask before creating one.

## Enforcement

Reviewer Spec Compliance checklist: "Every shipped behavior maps to a bullet
in the Designer's spec -- no scope creep without an updated spec"
(`docs/PROJECT_MANIFEST.md`). Nothing automated.

## Sources

- `DECISIONS.md` — 2026-04-08 entry (the exact failure and the rule added)
- `.specify/memory/constitution.md` — Article V (Minimal Surface Area)
- `AGENTS.md` — Conventions section
- Related: `../Concepts/CON-006-Seven-Stage-Agent-Pipeline.md`
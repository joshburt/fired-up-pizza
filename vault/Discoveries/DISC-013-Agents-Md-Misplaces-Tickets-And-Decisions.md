---
title: DISC-013 AGENTS.md Misplaces tickets.md and DECISIONS.md
type: discovery
tags:
  - discovery
  - drift
  - governance
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - AGENTS.md
  - tickets.md
  - DECISIONS.md
  - vault/Decisions/ADR-001-Retire-Claude-Md-Duplicate.md
---

# DISC-013: AGENTS.md Misplaces tickets.md and DECISIONS.md

> [!success] RESOLVED 2026-08-17
> Fixed, not merely recorded. `AGENTS.md` now places `tickets.md` and
> `DECISIONS.md` at the repo root in both its opening paragraph and its "Where
> Truth Lives" table. The record below describes the pre-fix state; see
> **Resolution** at the end for exactly what changed.

## What was found

`AGENTS.md` is the operational guide agents read first, yet both its opening
paragraph and its "Where Truth Lives" table place `tickets.md` and
`DECISIONS.md` under `docs/`. Both files are actually at the repo root.
`docs/tickets.md` and `docs/DECISIONS.md` do not exist. The misplacement is
explicit in the table for `tickets.md` (`docs/tickets.md`) and contextual in
the opening paragraph, which lists `tickets.md` and `DECISIONS.md` inside a
sentence that begins "The real content lives in `docs/`". The `DECISIONS.md`
row of the table itself carries no `docs/` prefix, so the table's placement of
`DECISIONS.md` is by context rather than by written path.

The irony worth recording: ADR-001 and the constitution designate `AGENTS.md`
as the single canonical operational file, and that file contains path drift
about the very files it points readers to.

## Evidence

`AGENTS.md` opening paragraph (lines 14-16):

> The real content lives in `docs/`: `PROJECT_MANIFEST.md`
> (single source of truth), `tickets.md` (backlog), `DECISIONS.md` (log of
> recurring agent mistakes and the rules added for them).

`AGENTS.md` "Where Truth Lives" table (lines 41-43):

> | `docs/PROJECT_MANIFEST.md` | Tech stack, domain model, conventions, review standards, release criteria — the manifest the constitution's Article I points at |
> | `docs/tickets.md` | Backlog — the unit of work a Planner picks up |
> | `DECISIONS.md` | **Frozen.** Historical L1 decision log (2026-04-07 to 2026-04-10) only — no new entries, see Memory Vault below |

Actual location of both files — repo root, not `docs/`:

```
$ ls tickets.md DECISIONS.md
DECISIONS.md
tickets.md
```

The `docs/` paths do not exist:

```
$ ls docs/tickets.md docs/DECISIONS.md
ls: docs/DECISIONS.md: No such file or directory
ls: docs/tickets.md: No such file or directory
```

ADR-001 context (vault/Decisions/ADR-001-Retire-Claude-Md-Duplicate.md,
lines 33-39) — the decision that made `AGENTS.md` the canonical source:

> Delete `CLAUDE.md`'s standalone content and replace it with a symlink,
> `CLAUDE.md -> AGENTS.md`, so any tool that specifically looks for `CLAUDE.md`
> (e.g. Claude Code's default file discovery) resolves to the same canonical
> content `AGENTS.md` already carries.

The constitution's Governance section (`.specify/memory/constitution.md`,
line 334) reinforces the same role:

> Use `AGENTS.md` for day-to-day agent-runtime guidance; this
> constitution is the higher-level authority `AGENTS.md` must not contradict.

## Why it matters

`AGENTS.md` is the first file an agent reads, and its "Where Truth Lives" table
is meant to be the map of where each authority lives. A Planner looking for the
backlog — "the unit of work a Planner picks up" — will look under `docs/` for
`tickets.md` and find nothing, because the table's own description of the file
points at the wrong directory. The same paragraph that declares "the real
content lives in `docs/`" then names two files that do not. For a file whose
entire purpose is to prevent agents from getting lost, this is exactly the kind
of drift that sends an agent to the wrong place on first contact. It also
undercuts ADR-001's premise that a single canonical operational file removes
ambiguity — the canonical file is itself ambiguous about two paths it
references.

## Resolution — APPLIED 2026-08-17

Corrected on the project owner's instruction, in the same round that recorded
it. Two edits to `AGENTS.md`:

1. The opening paragraph no longer places all three files under `docs/`. It now
   reads that the real content "is `docs/PROJECT_MANIFEST.md` (single source of
   truth) plus two files at the repo root: `tickets.md` (backlog) and
   `DECISIONS.md`", and closes with an explicit warning: "Note the paths:
   neither `tickets.md` nor `DECISIONS.md` lives under `docs/`."
2. The "Where Truth Lives" table row `docs/tickets.md` became
   `tickets.md` (repo root).

The `DECISIONS.md` table row needed no change; it never carried a `docs/`
prefix. Nothing else in `AGENTS.md` was touched by this fix.

Original recommendation, for the record:

> If ever corrected, `AGENTS.md`'s opening paragraph and "Where Truth Lives"
> table would name `tickets.md` and `DECISIONS.md` at the repo root, matching
> the files on disk.

## Sources

- `AGENTS.md` — lines 14-16, 41-43
- `tickets.md` — exists at repo root, confirmed by `ls`
- `DECISIONS.md` — exists at repo root, confirmed by `ls`
- `vault/Decisions/ADR-001-Retire-Claude-Md-Duplicate.md` — lines 33-39
- `.specify/memory/constitution.md` — line 334

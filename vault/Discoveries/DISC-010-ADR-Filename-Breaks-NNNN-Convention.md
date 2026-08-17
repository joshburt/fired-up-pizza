---
title: DISC-010 ADR Filename Breaks NNNN Convention
type: discovery
tags:
  - discovery
  - naming
  - drift
  - conflict
  - loyalty-points
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/architecture/loyalty-points-storage.md
  - AGENTS.md
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - docs/plans/loyalty-points-system.md
  - docs/factory-wiring.md
---

# DISC-010: ADR Filename Breaks NNNN Convention

> [!warning] CONCLUSION REVERSED 2026-08-17
> This note treated the documented `NNNN-` prefix convention as authoritative
> and the file's un-prefixed name as the defect. The real C1 factory writes
> `docs/architecture/<slug>.md` with **no** numeric prefix, so the file on disk
> was right and the documented convention was wrong. The convention has been
> changed to match the tool; the file was never touched. See
> [DISC-021](DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md) and
> [ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md).

## What was found

The documented convention for architecture decision records is
`docs/architecture/NNNN-<slug>.md` — a numeric prefix followed by a
hyphen and the slug. The actual file is `docs/architecture/loyalty-points-storage.md`
with no numeric prefix. Its own H1 title is "ADR-0001 · Loyalty Points
Storage", and the plan document references it at a path that does not exist.

## Evidence

### Convention (three sources)

`AGENTS.md` Naming Conventions:

> Architecture docs | `docs/architecture/NNNN-<slug>.md` |
> `docs/architecture/0001-loyalty-points-storage.md`

`docs/PROJECT_MANIFEST.md` Task Inputs (line 96):

> Designer | Architect ADR + Domain Model + Conventions sections |
> `docs/architecture/NNNN-<slug>.md`

Constitution Article I (lines 135-136):

> Architect (`docs/architecture/NNNN-<slug>.md`)

### Actual file

```
$ ls docs/architecture/
loyalty-points-storage.md
```

The file is `loyalty-points-storage.md`. No numeric prefix exists.

### Internal claims

The file's own H1 title (line 1):

> # ADR-0001 · Loyalty Points Storage

The document considers itself "ADR-0001" but the filename does not reflect
this.

### References to the non-existent path

`docs/plans/loyalty-points-system.md` Open Questions (line 79):

> This is the architectural decision the Architect will resolve in
> `docs/architecture/0001-loyalty-points-storage.md`.

`docs/factory-wiring.md` (line 13, 27, 72):

> A -->|docs/architecture/0001-loyalty-points-storage.md| D[Designer]
> Architect | ... | `docs/architecture/0001-loyalty-points-storage.md`
> | Architect → Designer | `docs/architecture/0001-loyalty-points-storage.md`

The path `docs/architecture/0001-loyalty-points-storage.md` does not exist:

```
$ ls docs/architecture/0001-loyalty-points-storage.md
ls: docs/architecture/0001-loyalty-points-storage.md: No such file or directory
```

## Why it matters

An agent reading the naming convention expects to find a file with a numeric
prefix. It will not find one by that pattern. The plan and factory-wiring
documents both reference a path that does not exist. A reader who follows
those links will get a 404 / file-not-found error.

## Resolution — CONCLUSION REVERSED 2026-08-17

The C1 pack writes `docs/architecture/<slug>.md` with no numeric prefix, so
the file on disk (`docs/architecture/loyalty-points-storage.md`) matched the
real convention while violating the documented one. The documentation was
fixed, not the file. The `docs/architecture/NNNN-<slug>.md` convention in
`AGENTS.md`, `docs/PROJECT_MANIFEST.md`, and `.specify/memory/constitution.md`
Article I was changed to `docs/architecture/<slug>.md`.

The plan's reference to `docs/architecture/0001-loyalty-points-storage.md` is
**still a dangling path** and remains a genuine (smaller) defect. That path
was never created and does not match the revised convention. The plan's
reference is a broken link, not a filename that was ever correct.

All three files that referenced the non-existent path
(`docs/plans/loyalty-points-system.md`, `docs/factory-wiring.md`) still
reference it. Those references are now stale twice over: the path never
existed, and the convention no longer uses a prefix. Fixing them is outside
the scope of this vault pass.

### Original recommendation, for the record

> Rename `docs/architecture/loyalty-points-storage.md` to
> `docs/architecture/0001-loyalty-points-storage.md` to match both the
> convention and the file's own internal "ADR-0001" title. Update all
> references in `docs/plans/loyalty-points-system.md` and
> `docs/factory-wiring.md` to use the correct path.

## Sources

- `docs/architecture/loyalty-points-storage.md` — actual filename via
  `ls docs/architecture/`, H1 title "ADR-0001"
- `AGENTS.md` Naming Conventions — `NNNN-<slug>.md` convention
- `docs/PROJECT_MANIFEST.md` line 96 — `docs/architecture/NNNN-<slug>.md`
- `.specify/memory/constitution.md` Article I lines 135-136 — `NNNN-<slug>.md`
- `docs/plans/loyalty-points-system.md` line 79 — references
  `docs/architecture/0001-loyalty-points-storage.md`
- `docs/factory-wiring.md` lines 13, 27, 72 — references
  `docs/architecture/0001-loyalty-points-storage.md`
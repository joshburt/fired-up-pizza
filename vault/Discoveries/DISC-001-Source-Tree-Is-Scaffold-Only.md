---
title: DISC-001 Source Tree Is Scaffold-Only
type: discovery
tags:
  - discovery
  - scaffold
  - drift
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - src/main.tsx
  - docs/PROJECT_MANIFEST.md
  - AGENTS.md
---

# DISC-001: Source Tree Is Scaffold-Only

> [!success] ACCEPTED AS PROJECT STATE 2026-08-17
> Not a defect to repair. This is what the repo currently *is*; it closes when the
> app is built, which the backlog now tracks. See **Resolution** below.

## What was found

The `src/` directory contains exactly one file, `main.tsx` (25 lines), which
renders a static hero header and a "coming soon" paragraph. The intended layout
of `src/client/`, `src/server/`, `src/shared/`, and `tests/` does not exist.
The utility file `src/utils/format.ts` (home of `formatCents`, referenced by
`AGENTS.md` and the constitution) does not exist.

## Evidence

`ls -R src/` output:

```
main.tsx
```

`src/main.tsx` (25 lines) renders only:

```tsx
<p className="text-gray-600">
  Welcome to Fired Up Pizza. The menu is coming soon — this project is
  built by the Software Factory.
</p>
```

`src/utils/format.ts` does not exist:

```
$ ls src/utils/format.ts
ls: src/utils/format.ts: No such file or directory
```

The intended subdirectories are absent:

```
$ ls src/client/ src/server/ src/shared/ tests/
ls: src/client/: No such file or directory
ls: src/server/: No such file or directory
ls: src/shared/: No such file or directory
ls: tests/: No such file or directory
```

The proposed structure in `docs/PROJECT_MANIFEST.md` (Project Structure,
lines 24-47) shows `src/client/`, `src/server/`, `src/shared/`, and
`tests/` as the intended layout. `AGENTS.md` (Intended structure, under
"Conventions that will bite you if missed") also describes the same layout
and notes that "the actual tree today is just `src/main.tsx`."

## Why it matters

Anyone reading the review reports or release-gate artifacts — which describe
source files like `src/db/pointsLedger.ts`, `src/components/LoyaltyBalance.tsx`,
and `src/api/loyalty.ts` — will find that none of those files exist. The
project is a scaffold with rich workshop documentation describing features
as if implemented. A contributor who reads the manifest or AGENTS.md to
understand the project structure will find a described layout that does not
match the on-disk reality.

## Resolution — ACCEPTED AS PROJECT STATE, 2026-08-17

No change made, and none is appropriate. `src/main.tsx` being the only code file
is not drift between two documents — it is the repository's actual condition, and
one that `AGENTS.md` already states openly ("the source tree is currently a
**scaffold**"). There is nothing to reconcile.

What was done instead, across this session, is to stop the scaffold state from
misleading anyone:

- `README.md` now opens with **What Is Real vs Illustrative**, stating in the
  first paragraph that the application has not been built, with the evidence.
- Seven artifacts carry banners separating specimen output from specification
  (see [DISC-002](DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)).
- The prerequisite that actually blocks building anything is now tracked as
  **FUP-15** (see [DISC-003](DISC-003-Missing-Build-Config-Files.md)).
- `REF-003` records the intended tree alongside the real one, so the gap is
  legible rather than implied.

This note closes when the application is implemented. Until then it is an
accurate description of the starting point, which is exactly what a reference
project's discovery record should say.

Original recommendation, for the record:

> Either implement the intended directory structure and move `main.tsx` into
> `src/client/`, or update `docs/PROJECT_MANIFEST.md` Project Structure and
> `AGENTS.md` Intended structure to match the actual single-file scaffold
> state. Create `src/utils/format.ts` when a price first needs to render as
> a dollar string (per existing convention documented in AGENTS.md).

## Sources

- `src/main.tsx` — the sole source file, verified by `ls -R src/` and file read
- `docs/PROJECT_MANIFEST.md` lines 24-47 — proposed project structure
- `AGENTS.md` — Intended structure section, known-open-item for `format.ts`
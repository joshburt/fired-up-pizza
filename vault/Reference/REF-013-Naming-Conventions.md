---
title: REF-013 Naming Conventions
type: reference
tags:
  - reference
  - naming
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - AGENTS.md
  - docs/PROJECT_MANIFEST.md
  - .specify/memory/constitution.md
  - vault/Decisions/ADR-004-Expand-Vault-To-Six-Note-Types.md
  - vault/Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md
---

# REF-013: Naming Conventions

> [!info] Mirrored content
> This note mirrors `AGENTS.md` (Naming Conventions section), the
> convention statements in `docs/PROJECT_MANIFEST.md` and the
> constitution, and the filename patterns in
> `vault/Decisions/ADR-004-Expand-Vault-To-Six-Note-Types.md`. Those
> files are authoritative; if any disagrees with this note, the source
> wins and this note is the defect.

## The Naming Table

From `AGENTS.md` Naming Conventions:

| Thing | Convention | Example |
|---|---|---|
| Non-component files | kebab-case | `menu-card.ts` |
| React components | PascalCase | `MenuCard.tsx` |
| Test files | co-located, `.test.ts`/`.test.tsx` suffix | `menu-card.test.ts` |
| Feature branches | `<slug>-<feature>` | `loyalty-points-storage` |
| Planner artifacts | `docs/plans/<slug>.md` | `loyalty-points-system.md` |
| Architecture docs | `docs/architecture/<slug>.md` | `loyalty-points-storage.md` |
| Designer artifacts | `docs/designs/<slug>.md` | `loyalty-points-spec.md` |
| Validator artifacts | `docs/validation/<slug>.md` | `loyalty-points-validation.md` |
| Reviewer artifacts | `docs/reviews/<slug>.md` | `loyalty-points-review.md` |
| Release-gate artifacts | `docs/releases/<slug>.md` | `loyalty-points-gate.md` |
| Vault ADRs | `vault/Decisions/ADR-NNN-Descriptive-Title.md` | `ADR-001-Retire-Claude-Md-Duplicate.md` |
| Vault sessions | `vault/Sessions/YYYY-MM-DD-topic.md` | `2026-08-17-governance-enrichment.md` |
| Vault concepts | `vault/Concepts/CON-NNN-Descriptive-Title.md` | `CON-002-Order-Lifecycle-State-Machine.md` |
| Vault patterns | `vault/Patterns/PAT-NNN-Descriptive-Title.md` | `PAT-002-Parameterized-SQL-Only.md` |
| Vault discoveries | `vault/Discoveries/DISC-NNN-Descriptive-Title.md` | `DISC-001-Source-Tree-Is-Scaffold-Only.md` |
| Vault reference | `vault/Reference/REF-NNN-Descriptive-Title.md` | `REF-001-Tech-Stack.md` |

## Supporting Convention Statements

From `docs/PROJECT_MANIFEST.md` Conventions:

- File naming: kebab-case for non-component files (`order-service.ts`);
  PascalCase for React components (`OrderCard.tsx`)
- Test files: co-located, suffix `.test.ts` / `.test.tsx`

From `.specify/memory/constitution.md` Development Workflow:

- File naming: kebab-case for non-component files, PascalCase for React
  components; test files are co-located with `.test.ts` / `.test.tsx`
  suffix.

From `vault/Decisions/ADR-004`:

- `Decisions/` → `ADR-NNN-Descriptive-Title.md`
- `Sessions/` → `YYYY-MM-DD-topic.md`
- `Concepts/` → `CON-NNN-Descriptive-Title.md`
- `Patterns/` → `PAT-NNN-Descriptive-Title.md`
- `Discoveries/` → `DISC-NNN-Descriptive-Title.md`
- `Reference/` → `REF-NNN-Descriptive-Title.md`

## Known Non-Violations and Historical Specimens

The existing specimen artifacts keep their old `-spec`/`-review`/`-gate`
names deliberately. They are hand-written specimens
([DISC-002](../Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md)),
not factory output, and per
[ADR-017](../Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md) the
forward-looking convention was corrected while backward-looking records were
not. `loyalty-points-spec.md`, `loyalty-points-review.md`, and
`loyalty-points-gate.md` therefore do not match the current `docs/<kind>/<slug>.md`
scheme, and that is intended.

> [!attention] CONFLICT
> Three branch naming schemes competed as of the subsumption survey:
> AGENTS.md and the manifest say `<slug>-<feature>`, `docs/factory-wiring.md`
> uses `feat/loyalty-points` (slash prefix), and
> `docs/SOFTWARE_FACTORY_MANIFEST.md` used `fired-up-pizza-<feature>`. The
> conflict was resolved by
> [ADR-015](../Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md):
> `<slug>-<feature>` won. See
> `../Discoveries/DISC-006-Three-Competing-Branch-Naming-Schemes.md`.

## Sources

- `AGENTS.md` — Naming Conventions table
- `docs/PROJECT_MANIFEST.md` — Conventions section
- `.specify/memory/constitution.md` — Development Workflow section
- `vault/Decisions/ADR-004-Expand-Vault-To-Six-Note-Types.md` — six
  filename patterns
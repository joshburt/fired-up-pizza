---
title: REF-003 Intended Source Tree Layout
type: reference
tags:
  - reference
  - scaffold
  - architecture
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - AGENTS.md
  - src/main.tsx
---

# REF-003: Intended Source Tree Layout

> [!info] Mirrored content
> This note mirrors `docs/PROJECT_MANIFEST.md` (Project Structure
> section) and `AGENTS.md` (Intended structure section). Those files are
> authoritative; if either disagrees with this note, the source wins and
> this note is the defect.

## Intended Layout (per manifest)

From `docs/PROJECT_MANIFEST.md` Project Structure (proposed, update when
scaffolded):

```
fired-up-pizza/
├── src/
│   ├── client/              # React app (customer + staff views)
│   │   ├── components/      # Shared UI components
│   │   ├── pages/           # Route-level views
│   │   ├── hooks/           # Custom React hooks
│   │   └── lib/             # Client-side helpers
│   ├── server/              # Express REST API
│   │   ├── routes/          # /api/v1/* handlers
│   │   ├── db/              # better-sqlite3 access + migrations
│   │   └── lib/             # Server-side helpers
│   └── shared/              # Types/schema shared client+server
├── tests/                   # Vitest specs (mirror src/ layout)
├── docs/
│   ├── plans/               # Planner output
│   ├── architecture/        # Architect ADRs
│   ├── designs/             # Designer specs
│   ├── reviews/             # Reviewer reports
│   └── releases/            # Deployer release gates
├── package.json
├── vite.config.ts
└── tsconfig.json
```

## Intended Layout (per AGENTS.md)

From `AGENTS.md` (Intended structure section):

```
src/
  client/     # React app (components/, pages/, hooks/, lib/)
  server/     # Express REST API (routes/, db/, lib/)
  shared/     # Types/schema shared client+server
tests/        # Vitest specs mirroring src/
```

## Actual Tree (verified)

The source tree is a scaffold. The only code file on disk is:

```
src/main.tsx   (25 lines — a minimal React shell with a header and
                welcome message)
```

All other directories (`src/client/`, `src/server/`, `src/shared/`,
`tests/`) do not exist. The manifest's Project Structure diagram is
marked "(proposed — update when scaffolded)" to indicate this.

> [!question] UNDOCUMENTED
> See `../Discoveries/DISC-001-Source-Tree-Is-Scaffold-Only.md` for the
> full gap analysis.

## Sources

- `docs/PROJECT_MANIFEST.md` — Project Structure section
- `AGENTS.md` — What this repo is, Intended structure section
- `src/main.tsx` — verified actual file count and structure
---
title: REF-001 Tech Stack
type: reference
tags:
  - reference
  - tooling
  - architecture
  - backend
  - frontend
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/PROJECT_MANIFEST.md
  - package.json
---

# REF-001: Tech Stack

> [!info] Mirrored content
> This note mirrors `docs/PROJECT_MANIFEST.md` (Tech Stack section) and
> `package.json`. Those files are authoritative; if either disagrees with
> this note, the source wins and this note is the defect.

## Manifest Tech Stack

From `docs/PROJECT_MANIFEST.md` Tech Stack table:

| Layer | Technology | Notes |
|---|---|---|
| Frontend | React 18 + TypeScript | Vite build tooling |
| Styling | Tailwind CSS | Utility-first, no component library, no inline styles |
| State | React hooks + Context | No external state manager |
| Routing | React Router v6 | Customer-facing + staff dashboard share routes |
| Backend | Node.js + Express | REST API |
| Database | SQLite via `better-sqlite3` | Single file, zero external DB server |
| Testing | Vitest + React Testing Library | Unit + component tests |
| Linting | ESLint + Prettier | TypeScript strict mode required |

## package.json Version Pins

From `package.json` dependencies and devDependencies. These are the actual
declared ranges, not the manifest's layer descriptions.

### Dependencies

| Package | Version range |
|---|---|
| react | ^18.3.1 |
| react-dom | ^18.3.1 |
| react-router-dom | ^6.28.0 |
| express | ^4.21.0 |
| better-sqlite3 | ^11.6.0 |

### DevDependencies

| Package | Version range |
|---|---|
| @types/react | ^18.3.12 |
| @types/react-dom | ^18.3.1 |
| @types/express | ^5.0.0 |
| @types/better-sqlite3 | ^7.6.12 |
| @testing-library/react | ^16.1.0 |
| @testing-library/jest-dom | ^6.6.3 |
| @vitejs/plugin-react | ^4.3.4 |
| autoprefixer | ^10.4.20 |
| eslint | ^9.15.0 |
| postcss | ^8.4.49 |
| prettier | ^3.4.2 |
| tailwindcss | ^3.4.16 |
| typescript | ^5.7.2 |
| vite | ^6.0.1 |
| vitest | ^2.1.8 |

## Notes

The manifest's Tech Stack table is a high-level description of what
technology choices were made. The package.json version pins are the
concrete declarations the build system resolves. They are different kinds
of claim: the manifest says "use React 18" (the version family), while
package.json says `^18.3.1` (the exact semver range). Both are accurate
within their purpose.

## Sources

- `docs/PROJECT_MANIFEST.md` — Tech Stack table
- `package.json` — full dependency and devDependency listings
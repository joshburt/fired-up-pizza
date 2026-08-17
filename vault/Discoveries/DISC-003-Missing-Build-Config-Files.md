---
title: DISC-003 Missing Build-Config Files
type: discovery
tags:
  - discovery
  - tooling
  - drift
  - scaffold
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - package.json
  - src/main.tsx
  - .specify/memory/constitution.md
  - docs/PROJECT_MANIFEST.md
---

# DISC-003: Missing Build-Config Files

> [!success] TRACKED 2026-08-17
> Not fixable by documentation. Filed as **FUP-15** (P0) in `tickets.md`, since
> it blocks every feature ticket and contradicts Article V. See **Resolution**
> below.

## What was found

`package.json` declares `tailwindcss`, `postcss`, `autoprefixer`, `vite`,
`eslint`, `prettier`, `vitest`, and `typescript` as devDependencies, but
no configuration file exists for any of them. `node_modules/` is also absent.

## Evidence

`package.json` devDependencies (lines 29-37):

```json
"autoprefixer": "^10.4.20",
"eslint": "^9.15.0",
"postcss": "^8.4.49",
"prettier": "^3.4.2",
"tailwindcss": "^3.4.16",
"typescript": "^5.7.2",
"vite": "^6.0.1",
"vitest": "^2.1.8"
```

Config file verification (all absent):

```
$ for f in tailwind.config.js tailwind.config.ts tailwind.config.cjs \
  postcss.config.js postcss.config.cjs \
  vite.config.ts vite.config.js \
  eslint.config.js eslint.config.mjs \
  .prettierrc .prettierrc.json .prettierrc.yaml .prettierrc.yml .prettierrc.js \
  vitest.config.ts vitest.config.js; do
  [ -e "$f" ] && echo "EXISTS: $f" || echo "absent: $f"
done
absent: tailwind.config.js
absent: tailwind.config.ts
...
```

`node_modules/` absent:

```
$ ls node_modules
ls: node_modules: No such file or directory
```

No CSS files exist anywhere in the project:

```
$ ls **/*.css
zsh: no matches found
```

No `@tailwind` directives exist anywhere. `src/main.tsx` uses Tailwind
utility classes (`min-h-screen`, `bg-orange-50`, `bg-red-700`, `text-white`,
`p-6`, `text-3xl`, `font-bold`, `text-orange-200`, `max-w-4xl`, `mx-auto`,
`text-gray-600`) but imports no CSS file — the only <link> in `index.html`
is the `<title>` tag.

A `tsconfig.json` does exist (with strict mode and `noUncheckedIndexedAccess`
enabled), and an `index.html` exists.

## Why it matters

Three consequences are verifiable or inferable:

1. **Tailwind classes cannot compile.** `src/main.tsx` uses Tailwind utility
   classes, but there is no `tailwind.config.*`, no `@tailwind` directives
   in any CSS file, and `index.html` has no Tailwind CDN link. These classes
   would be inert or cause a build error. (Inference: without a config file
   and PostCSS integration, the Vite build cannot process Tailwind.)

2. **`npm run lint` relies on ESLint v9's flat-config convention.**
   `eslint ^9.15.0` defaults to `eslint.config.js`, which does not exist.
   Without it, the `lint` script (`eslint src/ --ext .ts,.tsx`) is likely to
   fail or produce an error. (Inference: ESLint v9 errors when no flat config
   is found; this is not confirmed without `node_modules` installed.)

3. **The constitution's Article V promise is unverifiable.** The constitution
   states: "The MVP runs on a single machine with `npm install && npm run dev`
   and no other setup." Without `node_modules/` or any build config files,
   this claim cannot be tested. (Observation: `npm install` would install
   dependencies, but the missing config files would still cause build failures
   at `npm run dev`.)

## Resolution — TRACKED AS FUP-15, 2026-08-17

This finding cannot be closed by editing a document: the fix is to write the
missing configuration, which is implementation work. It was therefore filed as a
ticket rather than annotated away.

**FUP-15: Create the build configuration so the app actually runs** — priority
**P0**, above every feature ticket, because nothing in FUP-1 through FUP-6 can be
built or verified until it lands. Its acceptance criteria require the full
Article IV ladder (`lint` → `test` → `build`) to exit 0 in order, and call out
specifics this note established: ESLint v9 needs a flat `eslint.config.js`, and
`src/main.tsx` uses Tailwind classes while importing no stylesheet, so the
utilities cannot compile.

P0 was chosen deliberately. The other findings filed in this session got P1 or P2;
this one gates the whole backlog and falsifies a constitutional promise
(Article V: the app "runs on a single machine with `npm install && npm run dev`
and no other setup"), which is stronger than a missing feature.

Original recommendation, for the record:

> Run `npm install` to populate `node_modules/`, then create the missing config
> files for each tool: `tailwind.config.js` (with `content: ["./src/**/*.{ts,tsx}"]`
> and the theme), `postcss.config.js` (with `tailwindcss` and `autoprefixer`
> plugins), `vite.config.ts` (with `@vitejs/plugin-react`), `eslint.config.js`
> (flat config for TypeScript + React), `.prettierrc` (with project preferences),
> and `vitest.config.ts` (or extend from `vite.config.ts`). Add a CSS entry
> point with `@tailwind base; @tailwind components; @tailwind utilities;` and
> import it from `main.tsx`.

## Sources

- `package.json` — devDependencies declaration (lines 29-37)
- `src/main.tsx` — Tailwind classes used without any CSS import or directives
- `.specify/memory/constitution.md` Article V — "npm install && npm run dev"
  promise
- `index.html` — no CSS link or Tailwind CDN
- `tsconfig.json` — exists with strict mode, but no build config companion files
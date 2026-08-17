# AGENTS.md — Fired Up Pizza

## What this repo is

Reference project for a 6-agent software factory. It is a greenfield pizza
ordering app, but the source tree is currently a **scaffold** — `src/main.tsx`
is the only code file. The real content lives in `docs/`: `PROJECT_MANIFEST.md`
(single source of truth), `tickets.md` (backlog), `DECISIONS.md` (log of
recurring agent mistakes and the rules added for them).

An OpenCode agent here is a stand-in for one of the six factory stages
(Planner → Architect → Designer → Coder → Reviewer → Deployer). Each stage
reads its inputs from the repo and writes its output as a committed file:

- Planner → `docs/plans/<slug>.md`
- Architect → `docs/architecture/NNNN-<slug>.md`
- Designer → `docs/designs/<slug>-spec.md`
- Coder → `src/` implementation
- Reviewer → `docs/reviews/<slug>-review.md`
- Deployer → `docs/releases/<slug>-gate.md`

Read `docs/PROJECT_MANIFEST.md` **before** any work — it defines tech stack,
domain model, conventions, review standards, and release criteria. When docs
and code disagree, the docs are authoritative for now (this is an input
project meant to be operated on by the capstone factory, not a mature
codebase).

## Commands

```sh
npm run dev         # vite dev server (only way to run the app)
npm run test        # vitest run (single pass, no watch)
npm run test:watch  # vitest watch
npm run lint        # eslint src/ --ext .ts,.tsx
npm run format      # prettier --write src/
npm run build       # tsc && vite build
```

Verification order matters: **`npm run lint` → `npm test` → `npm run build`**.
The build runs `tsc` first, so it is also the typecheck gate. There is no
separate `type-check` script (some docs mention one; it does not exist — use
`npm run build`).

## Conventions that will bite you if missed

These are documented because agents have failed on each one in the past
(`DECISIONS.md`):

- **Prices are integer cents everywhere in code.** Never call `parseFloat` on
  a price field. Format to dollars only at the render boundary using
  `formatCents(n: number): string` (defined in `src/utils/format.ts` per
  `DECISIONS.md`; note that file does not exist yet — create it when needed).
- **No inline `style={}` attributes.** Tailwind utility classes only. If a
  utility is missing, extend `tailwind.config.ts`.
- **No string-interpolated SQL.** All queries use `better-sqlite3`'s
  parameterized form: `db.prepare('SELECT ... WHERE phone = ?').all(phone)`.
  Dynamic column/table names go through an allow-list, never string concat.
- **Ask, don't invent.** If a feature/ticket is ambiguous about which files to
  touch, stop and ask a clarifying question. Do not infer scope by adding new
  files or components (this is a recurring failure mode).
- **TypeScript strict + `noUncheckedIndexedAccess`.** Array/object index
  access yields `T | undefined` — handle the undefined, don't suppress with
  `any` (allowed only with an inline justification comment).
- **No class components, no external state manager.** Functional hooks-based
  components; state via React hooks + Context.

## Domain rules (from the manifest — treat as fixed)

- Order status is linear: `placed → preparing → ready → delivered`;
  `cancelled` reachable from any non-terminal state. **No backtracking.**
- Customers identified by phone number only (no Customer/Staff entities in MVP).
- Prices recomputed from `MenuItem` + `Topping` at display time — never cache
  a `unit_price` on `OrderItem`.
- Money flows as cents through code; dollar formatting only in the display
  layer.
- API routes: `/api/v1/<resource>`. Route handlers stay thin; logic goes in
  `src/server/lib/` or `src/server/db/`.
- Commit on feature branches (`<slug>-<feature>`), never directly on main.
  Conventional commits only (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`,
  `chore:`).
- MVP constraints: no payments, no SMS/push, no multi-location, no external
  auth, SQLite-only, no websockets/SSE, no containers/cloud. Must run with
  `npm install && npm run dev` and nothing else.

## Intended structure (per manifest — not yet built)

```
src/
  client/     # React app (components/, pages/, hooks/, lib/)
  server/     # Express REST API (routes/, db/, lib/)
  shared/     # Types/schema shared client+server
tests/        # Vitest specs mirroring src/
```

The actual tree today is just `src/main.tsx`. Follow the intended layout
above when adding code, not the current emptiness.
</content>

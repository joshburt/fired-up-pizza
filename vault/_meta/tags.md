# Vault Tag Vocabulary

Controlled tag list for `vault/` frontmatter, per constitution Article VI.
Add a tag here before using it in a note — don't invent tags inline.

## Note-type tags

One of these MUST appear on every note, matching its `type:` field.

| Tag | Meaning |
|---|---|
| `decision` | Any `Decisions/` ADR |
| `session` | Any `Sessions/` work-round summary |
| `concept` | Any `Concepts/` note — a thing this project has a name for |
| `pattern` | Any `Patterns/` note — an enforced way of doing something |
| `discovery` | Any `Discoveries/` note — a gap, drift, or conflict found in the repo |
| `reference` | Any `Reference/` note — a mirrored table or list from a source file |

## Subject tags

Zero or more per note, describing what the note is about.

| Tag | Meaning |
|---|---|
| `governance` | Changes to constitution, AGENTS.md, or how agents are told to behave |
| `tooling` | Choices about scripts, config files, or dev tooling |
| `architecture` | Structural or design choices about the app itself |
| `security` | Decisions touching SQL injection, PII, auth, or data integrity |
| `domain` | Pizza-ordering business rules — orders, menu, pricing, customers |
| `money` | Anything touching prices, cents, totals, or currency formatting |
| `pipeline` | The seven-stage agent factory, its stages, artifacts, and handoffs |
| `quality-gate` | Lint/test/build gates, review standards, release criteria |
| `human-gate` | The two human approval checkpoints in the pipeline |
| `feedback-loop` | The reactive/aggregate/external feedback-loop mechanism |
| `loyalty-points` | The loyalty-points feature and its artifact chain |
| `frontend` | React, Tailwind, component, and UI concerns |
| `backend` | Express, SQLite, API route, and server-side concerns |
| `testing` | Vitest, React Testing Library, test structure and coverage |
| `drift` | Documentation that no longer matches the code or config it describes |
| `conflict` | Two sources in this repo that state incompatible things |
| `scaffold` | The gap between the intended project structure and what exists |
| `backlog` | Tickets, beads, and untracked work |
| `naming` | File, branch, and artifact naming conventions |

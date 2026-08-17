---
title: Vault Index
type: reference
tags:
  - reference
  - governance
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - .specify/memory/constitution.md
  - AGENTS.md
  - vault/_meta/tags.md
  - vault/Decisions/ADR-004-Expand-Vault-To-Six-Note-Types.md
---

# Vault Index

Derived knowledge base for `fired-up-pizza`, per constitution Article VI and
[ADR-004](Decisions/ADR-004-Expand-Vault-To-Six-Note-Types.md). 84 notes across
six types, plus this index and the tag vocabulary in
[`_meta/tags.md`](_meta/tags.md).

> [!warning] This vault is derived, not authoritative
> `docs/PROJECT_MANIFEST.md` is the single source of truth (Article I) and
> `.specify/memory/constitution.md` is supreme. Every note here cites the files
> it draws from. **Where a note and its source disagree, the source wins and
> the note is the defect.** Never edit a `docs/` file to match a note here.

Every note is `status: draft`, `source: agent`. No human has reviewed any of
them; only a human may set `canonical`.

## Reading order

1. **New to the repo?** [CON-001](Concepts/CON-001-Fired-Up-Pizza-Product-Concept.md)
   for what the app is, then [CON-006](Concepts/CON-006-Seven-Stage-Agent-Pipeline.md)
   for how work flows through it.
2. **About to write code?** Read all of `Patterns/`. Each note names the failure
   it prevents, and most of those failures actually happened here.
3. **Confused by a document?** Check `Discoveries/` before believing it.
   Twenty-one notes record where this repo contradicts itself or its own code.
4. **About to make an architectural call?** Skim `Decisions/` first; it may
   already be decided.

## Start here: the notes that reframe the repo

| Note | Why it matters |
|---|---|
| [DISC-001](Discoveries/DISC-001-Source-Tree-Is-Scaffold-Only.md) | `src/main.tsx` is the only code file. The documented source tree does not exist. |
| [DISC-002](Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md) | The loyalty review and release gate describe files, branches, commits, and test runs that were never created. **Resolved 2026-08-17** — `README.md` and the artifacts themselves now say so. |
| [DISC-021](Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md) | **RESOLVED.** The constitution and both manifests described a six-stage pipeline. The factory that actually runs on this repo has seven stages and writes different filenames. Amended per ADR-017. |

## Decisions

`ADR-NNN-Title.md` — a choice made between alternatives, with reasons.
ADR-001 through ADR-004 are governance decisions made in the vault's own
sessions. ADR-005 through ADR-013 are **backfills**: decisions the project had
already made and was enforcing, but had never written down in ADR form.

| Note | Summary |
|---|---|
| [ADR-001](Decisions/ADR-001-Retire-Claude-Md-Duplicate.md) | Retired `CLAUDE.md` as a hand-maintained duplicate; it is now a symlink to `AGENTS.md` |
| [ADR-002](Decisions/ADR-002-Adopt-Minimal-Vault-Memory.md) | **Superseded by ADR-003 and ADR-004.** Originally adopted a minimal two-tier vault |
| [ADR-003](Decisions/ADR-003-Consolidate-Decisions-Into-Vault.md) | Consolidated all decisions into `vault/Decisions/`; froze `DECISIONS.md` |
| [ADR-004](Decisions/ADR-004-Expand-Vault-To-Six-Note-Types.md) | Expanded the vault to six note types and subsumed existing repo content |
| [ADR-005](Decisions/ADR-005-Loyalty-Points-Storage-Append-Only-Ledger.md) | Loyalty points stored in an append-only `points_ledger` table, not denormalized or materialized |
| [ADR-006](Decisions/ADR-006-MVP-Exclusions-And-Zero-Setup.md) | The MVP exclusion list and the `npm install && npm run dev` zero-setup promise |
| [ADR-007](Decisions/ADR-007-Tech-Stack-Selection.md) | React 18 + TypeScript on Vite, Tailwind, Express, SQLite, Vitest |
| [ADR-008](Decisions/ADR-008-Linear-Order-Status-No-Backtracking.md) | Order status is linear; backtracking is out of scope, staff cancel and re-create |
| [ADR-009](Decisions/ADR-009-Recompute-Prices-Rather-Than-Cache.md) | Recompute order pricing at display time; never cache `unit_price` on `OrderItem` |
| [ADR-010](Decisions/ADR-010-Phone-Only-Customer-Identity.md) | A customer is a phone number; no Customer or Staff entity in the MVP |
| [ADR-011](Decisions/ADR-011-Loyalty-Redemption-Out-Of-Scope.md) | Redemption deferred; the ledger's `redeem` type reserves room for it |
| [ADR-012](Decisions/ADR-012-Behavior-Changes-Through-Config-Not-Reprompting.md) | Agent behavior changes go through committed config, never ad-hoc re-prompting |
| [ADR-013](Decisions/ADR-013-Two-Human-Gates-Placement.md) | Exactly two human gates: after Architect, and after Reviewer |
| [ADR-014](Decisions/ADR-014-Unfiltered-Sum-Is-The-Loyalty-Balance-Formula.md) | An unfiltered `SUM(points)` is the loyalty balance; the plan's filtered formula was corrected |
| [ADR-015](Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md) | Factory-manifest artifact paths and the branch format reconciled to the constitution |
| [ADR-016](Decisions/ADR-016-Layered-Latency-Budgets-For-Balance-Lookup.md) | The three balance-lookup latency figures are layered budgets, not competing values |
| [ADR-017](Decisions/ADR-017-Adopt-The-Real-Seven-Stage-Pipeline.md) | Adopted the real C1 factory's seven-stage roster; de-affixed artifact paths; constitution v2.0.0 |

## Concepts

`CON-NNN-Title.md` — a thing this project has a name for and reasons about.

| Note | Summary |
|---|---|
| [CON-001](Concepts/CON-001-Fired-Up-Pizza-Product-Concept.md) | What the app is: a pizza ordering app replacing a phone-based workflow |
| [CON-002](Concepts/CON-002-Order-Lifecycle-State-Machine.md) | `placed → preparing → ready → delivered`, `cancelled` from any non-terminal state |
| [CON-003](Concepts/CON-003-Domain-Model-Entities.md) | MenuItem, Topping, Order, OrderItem, and the deliberate absence of Customer/Staff |
| [CON-004](Concepts/CON-004-Phone-Number-As-Customer-Identity.md) | Phone number as sole customer identity, and the PII rules that follow |
| [CON-005](Concepts/CON-005-Money-As-Integer-Cents.md) | Money is integer cents in code, dollars only at the render boundary |
| [CON-006](Concepts/CON-006-Seven-Stage-Agent-Pipeline.md) | Planner → Architect → Designer → Builder → Validator → Reviewer → Release gate |
| [CON-007](Concepts/CON-007-File-Based-Stage-Handoffs.md) | Each stage writes a committed file before the next starts |
| [CON-008](Concepts/CON-008-Human-Approval-Gates.md) | The two human approval checkpoints and what they are for |
| [CON-009](Concepts/CON-009-Feedback-Loop-Taxonomy.md) | Reactive, Aggregate, and External feedback loops and their trigger thresholds |
| [CON-010](Concepts/CON-010-Loyalty-Points-System.md) | Earn one point per whole dollar, keyed by phone; rollback on cancellation |
| [CON-011](Concepts/CON-011-Append-Only-Points-Ledger.md) | The `points_ledger` table, its `type` CHECK constraint, and balance as SUM |
| [CON-012](Concepts/CON-012-Bead-As-Unit-Of-Work.md) | A bead is the tracked unit of work an agent picks up |
| [CON-013](Concepts/CON-013-Sling-And-Prompt-Edit-Cycle.md) | A sling is one agent run; failures are fixed by editing prompts, not chatting |
| [CON-014](Concepts/CON-014-Minimal-Surface-Area-MVP.md) | The exclusion list and the zero-setup promise |

## Patterns

`PAT-NNN-Title.md` — an enforced practice, stated with the failure it prevents.
Most of these exist because an agent already made the mistake once.

| Note | Summary |
|---|---|
| [PAT-001](Patterns/PAT-001-FormatCents-Render-Boundary.md) | Format cents to dollars only at the render boundary; never `parseFloat` a price |
| [PAT-002](Patterns/PAT-002-Parameterized-SQL-Only.md) | Parameterized SQL only; dynamic identifiers through an allow-list |
| [PAT-003](Patterns/PAT-003-Thin-Route-Handlers.md) | Route handlers stay thin; logic lives in `src/server/lib/` or `src/server/db/` |
| [PAT-004](Patterns/PAT-004-Recompute-Prices-At-Display-Time.md) | Recompute prices from MenuItem + Topping; never cache `unit_price` |
| [PAT-005](Patterns/PAT-005-Lint-Test-Build-Verification-Ladder.md) | Verify in the fixed order lint → test → build |
| [PAT-006](Patterns/PAT-006-Ask-Dont-Invent-Scope-Discipline.md) | Ambiguous scope means stop and ask, never infer by adding files |
| [PAT-007](Patterns/PAT-007-Tailwind-Utility-Classes-Only.md) | Tailwind utilities only; no inline `style={}` |
| [PAT-008](Patterns/PAT-008-Strict-TypeScript-No-Suppression.md) | Strict mode plus `noUncheckedIndexedAccess`; handle `undefined`, never suppress |
| [PAT-009](Patterns/PAT-009-Idempotent-Rollback.md) | A second rollback with the same arguments must be a no-op |
| [PAT-010](Patterns/PAT-010-Zod-Validation-At-API-Boundary.md) | Validate every query param and body field at the API boundary |
| [PAT-011](Patterns/PAT-011-Try-Catch-On-Async-Handlers.md) | Every async handler wraps its body in try/catch |
| [PAT-012](Patterns/PAT-012-Soft-Fail-Non-Critical-UI.md) | Non-critical UI renders nothing on failure rather than blocking the page |
| [PAT-013](Patterns/PAT-013-Measurable-Acceptance-Criteria.md) | Acceptance criteria must be independently verifiable; no vague adjectives |
| [PAT-014](Patterns/PAT-014-Config-Not-Chat-Behavior-Changes.md) | Change agent behavior in committed config, not by re-prompting |
| [PAT-015](Patterns/PAT-015-Feature-Branches-And-Conventional-Commits.md) | Feature branches only; conventional commits; commit only when asked |
| [PAT-016](Patterns/PAT-016-Co-Located-Tests.md) | Tests co-located with a `.test.ts` / `.test.tsx` suffix |

## Discoveries

`DISC-NNN-Title.md` — a gap, drift, or conflict actually found in this repo.
Most record a problem and suggest a resolution that was deliberately **not**
applied. **All twenty-one are now closed**, on the owner's instruction, though
"closed" means five different things: fixed, conclusion reversed, tracked as a
ticket, accepted as project state, or accepted as unresolvable. The distinction
matters — see each note's Resolution section. Fixed outright: DISC-002 (illustrative artifacts labelled), DISC-004 (`type-check`
references), DISC-005 and DISC-006 (artifact paths and branch format), DISC-007
(the balance-formula bug), DISC-008 (layered latency budgets), DISC-012
(retrospective filename), DISC-013 (the `AGENTS.md` path drift), DISC-014
(README layout), DISC-018, DISC-019, DISC-020 (untracked work filed as FUP-7
through FUP-14), and DISC-021 (repo amended to the real seven-stage pipeline).

Three of those — DISC-010, DISC-014, DISC-016 — were **conclusion reversals**
after verifying the real C1 factory pack, and DISC-014 additionally had two
claims **retracted** as misreadings. Each keeps its original evidence and
recommendation quoted, because a reversed finding is only useful if you can see
why it was believed.

Closed by other means: **DISC-003** tracked as FUP-15 (P0) because the fix is
implementation, not documentation; **DISC-001** accepted as the project's actual
state, which closes only when the app is built; **DISC-009** accepted as
unresolvable, since two records disagree and no third exists to break the tie;
**DISC-011** resolved by labelling its detection scripts illustrative rather than
writing tooling Article V would have to accommodate.

Four notes carry no `RESOLVED` banner but a `TRACKED`, `ACCEPTED`, or
`CONCLUSION REVERSED` one instead. That is deliberate: a finding closed by
deciding not to act on it is a different outcome from one closed by fixing it, and
flattening the two would misrepresent the record.

| Note | Summary |
|---|---|
| [DISC-001](Discoveries/DISC-001-Source-Tree-Is-Scaffold-Only.md) | **ACCEPTED as project state.** `src/main.tsx` is the only code file; closes when the app is built |
| [DISC-002](Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md) | **RESOLVED.** Review, gate, run report, and retrospective describe work never executed; README section + 7 banners added |
| [DISC-003](Discoveries/DISC-003-Missing-Build-Config-Files.md) | **TRACKED as FUP-15 (P0).** No build config exists, so the app cannot run |
| [DISC-004](Discoveries/DISC-004-Type-Check-Script-Does-Not-Exist.md) | **RESOLVED.** Two docs required `npm run type-check`; both now use `npm run build` |
| [DISC-005](Discoveries/DISC-005-Competing-Artifact-Path-Schemes.md) | **RESOLVED.** Two competing artifact-path schemes; factory manifest realigned per [ADR-015](Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md) |
| [DISC-006](Discoveries/DISC-006-Three-Competing-Branch-Naming-Schemes.md) | **RESOLVED.** Three branch-name formats; `<slug>-<feature>` adopted per [ADR-015](Decisions/ADR-015-Reconcile-Factory-Manifest-Paths-And-Branch-Format.md) |
| [DISC-007](Discoveries/DISC-007-Balance-Formula-Conflict-Plan-Vs-Design.md) | **RESOLVED.** Plan and design defined the points balance incompatibly; plan corrected per [ADR-014](Decisions/ADR-014-Unfiltered-Sum-Is-The-Loyalty-Balance-Formula.md) |
| [DISC-008](Discoveries/DISC-008-Latency-Budget-Stated-Three-Ways.md) | **RESOLVED.** 1s / 200ms / 3s govern different layers; relationship now stated in all three artifacts per [ADR-016](Decisions/ADR-016-Layered-Latency-Budgets-For-Balance-Lookup.md) |
| [DISC-009](Discoveries/DISC-009-Try-Catch-History-Not-Corroborated.md) | **ACCEPTED as unresolvable.** Two records disagree; no third source can break the tie |
| [DISC-010](Discoveries/DISC-010-ADR-Filename-Breaks-NNNN-Convention.md) | **REVERSED.** The ADR filename matched the real factory; the documented `NNNN-` convention was changed to match. The plan's dangling `0001-` reference remains. |
| [DISC-011](Discoveries/DISC-011-Feedback-Loop-Detection-Scripts-Absent.md) | **RESOLVED by labelling.** Scripts are illustrative; both citing loops now say so |
| [DISC-012](Discoveries/DISC-012-Retrospective-Filename-Mismatch.md) | **RESOLVED.** Everything referenced `retrospective-card.md`; the file was `retrospective.md` and has been renamed |
| [DISC-013](Discoveries/DISC-013-Agents-Md-Misplaces-Tickets-And-Decisions.md) | **RESOLVED.** `AGENTS.md` put `tickets.md` and `DECISIONS.md` under `docs/`; both paths corrected |
| [DISC-014](Discoveries/DISC-014-Readme-Artifact-Layout-Drift.md) | **RESOLVED**, 1 claim refuted + 2 retracted. `docs/validation/` was legitimate; `SOFTWARE_FACTORY_MANIFEST.md`, `gates/`, `vault/` added to README |
| [DISC-015](Discoveries/DISC-015-Project-Overview-Open-Questions-Superseded.md) | **RESOLVED.** Two settled questions now annotated SETTLED in place; two remain genuinely open |
| [DISC-016](Discoveries/DISC-016-Six-Vs-Seven-Stage-Pipeline.md) | **REVERSED.** README's seven-stage roster was right; the repo's other sources were wrong and were amended |
| [DISC-017](Discoveries/DISC-017-Dangling-Approve-Architect-Gate-Reference.md) | **RESOLVED.** `docs/gates/approve_architect.md` written; both human gates now justified |
| [DISC-018](Discoveries/DISC-018-Untracked-Low-Severity-Findings.md) | **RESOLVED.** Five Low-severity findings, now filed as FUP-7 |
| [DISC-019](Discoveries/DISC-019-Loyalty-Out-Of-Scope-Items-Untracked.md) | **RESOLVED.** Four deferred loyalty items, now FUP-8 through FUP-11 |
| [DISC-021](Discoveries/DISC-021-Repo-Pipeline-Docs-Disagree-With-Real-C1-Factory.md) | **RESOLVED.** Repo pipeline docs disagreed with the real C1 pack; constitution, manifests, and formula graph amended to seven-stage roster. ADR-017. |
| [DISC-020](Discoveries/DISC-020-Stale-Harvest-Cycle-2026-04-17.md) | **RESOLVED (filing).** Six draft beads accounted for — 3 were duplicates, 3 became FUP-12 to FUP-14; the process gap itself persists |

## Reference

`REF-NNN-Title.md` — a table mirrored from a source file. **Redundant by
construction.** Each note names the file it mirrors; the original always wins.

| Note | Mirrors |
|---|---|
| [REF-001](Reference/REF-001-Tech-Stack.md) | `docs/PROJECT_MANIFEST.md` stack table and `package.json` pins |
| [REF-002](Reference/REF-002-NPM-Scripts.md) | `package.json` scripts and the required run order |
| [REF-003](Reference/REF-003-Intended-Source-Tree-Layout.md) | The intended `src/` layout versus the actual tree |
| [REF-004](Reference/REF-004-Review-Standards-And-Severity-Scale.md) | Review checklists and the Low/Medium/High scale |
| [REF-005](Reference/REF-005-Release-Criteria.md) | Required and informational release checks |
| [REF-006](Reference/REF-006-Success-Criteria.md) | Per-feature and factory-level success criteria |
| [REF-007](Reference/REF-007-Ticket-Backlog.md) | `tickets.md`, FUP-1 through FUP-6 |
| [REF-008](Reference/REF-008-Agent-Prompt-Seeds.md) | The seven per-agent system prompt seeds |
| [REF-009](Reference/REF-009-Pipeline-Artifact-Paths.md) | The single canonical artifact-path scheme, plus the pre-2026-08-17 historical schemes |
| [REF-010](Reference/REF-010-Loyalty-Points-Artifact-Chain.md) | The six loyalty artifacts on disk |
| [REF-011](Reference/REF-011-Feedback-Loop-Registry.md) | The three feedback loops and their history tables |
| [REF-012](Reference/REF-012-Spec-Kit-Tooling.md) | `.specify/` workflow, scripts, templates, and commands |
| [REF-013](Reference/REF-013-Naming-Conventions.md) | File, branch, artifact, and vault naming conventions |
| [REF-014](Reference/REF-014-Frozen-Decisions-Log.md) | The four frozen `DECISIONS.md` entries |

## Sessions

`YYYY-MM-DD-topic.md` — append-only work-round summaries.

| Note | Summary |
|---|---|
| [2026-08-17 governance enrichment](Sessions/2026-08-17-governance-enrichment.md) | Produced ADR-001 through ADR-003 and constitution v1.1.0 / v1.1.1 |
| [2026-08-17 vault subsumption](Sessions/2026-08-17-vault-subsumption.md) | Produced ADR-004, constitution v1.2.0, and 76 new notes; then fixed DISC-007 and DISC-013 |

## Conventions

- **Required frontmatter**: `title`, `type`, `tags`, `created`, `updated`,
  `sources`. An empty `sources` list makes a note invalid.
- **Tags** come from [`_meta/tags.md`](_meta/tags.md) and must include the
  note's own type tag. Add a tag there before using it.
- **Status lifecycle**: `draft` → `reviewed` (an agent may self-promote after
  verifying its own claims) → `canonical` (human only).
- **Nothing is invented.** Gaps are marked `> [!question] UNDOCUMENTED`,
  disagreeing sources `> [!attention] CONFLICT` with both sides quoted, and
  outdated notes `> [!warning] STALE`. Conflicts are never resolved silently.

Current callout counts: 13 notes with `CONFLICT`, 17 with `UNDOCUMENTED`, 1
with `STALE`.

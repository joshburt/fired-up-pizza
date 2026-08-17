---
title: REF-012 Spec Kit Tooling
type: reference
tags:
  - reference
  - tooling
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - .specify/init-options.json
  - .specify/integration.json
  - .specify/workflows/speckit/workflow.yml
  - .specify/workflows/workflow-registry.json
  - .specify/scripts/bash/check-prerequisites.sh
  - .specify/scripts/bash/create-new-feature.sh
  - .specify/scripts/bash/setup-plan.sh
  - .specify/scripts/bash/setup-tasks.sh
  - .specify/scripts/bash/common.sh
  - .specify/templates/spec-template.md
  - .specify/templates/plan-template.md
  - .specify/templates/tasks-template.md
  - .specify/templates/checklist-template.md
  - .specify/templates/constitution-template.md
  - .opencode/commands/speckit.checklist.md
  - .opencode/commands/speckit.plan.md
  - .opencode/commands/speckit.converge.md
  - .opencode/commands/speckit.analyze.md
  - .opencode/commands/speckit.constitution.md
  - .opencode/commands/speckit.clarify.md
  - .opencode/commands/speckit.implement.md
  - .opencode/commands/speckit.specify.md
  - .opencode/commands/speckit.tasks.md
  - .opencode/commands/speckit.taskstoissues.md
---

# REF-012: Spec Kit Tooling

> [!info] Mirrored content
> This note mirrors the files under `.specify/` and the `.opencode/`
> speckit commands. Those files are authoritative; if any disagrees with
> this note, the source wins and this note is the defect.

## spec-kit Version

From `.specify/init-options.json`:

- `speckit_version`: `0.14.2`
- `ai`: `opencode`
- `feature_numbering`: `sequential`
- `here`: `true`
- `integration`: `opencode`
- `script`: `sh`

From `.specify/integration.json`:

- `version`: `0.14.2`
- `integration_state_schema`: `1`
- `installed_integrations`: `["opencode"]`
- `integration`: `opencode`
- `default_integration`: `opencode`
- opencode settings: `script`: `sh`, `invoke_separator`: `.`

## Full SDD Cycle Workflow

From `.specify/workflows/speckit/workflow.yml` and
`.specify/workflows/workflow-registry.json`:

- Workflow id: `speckit`
- Name: Full SDD Cycle
- Version: `1.0.0`
- Author: GitHub
- Description: "Runs specify → plan → tasks → implement with review
  gates"
- Source: bundled
- Installed at: `2026-08-17T19:46:01.250963+00:00`
- Requires speckit_version: `>=0.8.5`
- Integration `any` list: `["claude", "copilot", "gemini", "opencode"]`
- Inputs: `spec` (string, required), `integration` (default "auto"),
  `scope` (enum full/backend-only/frontend-only, default "full")

Steps (5):

1. `specify` — command `speckit.specify`
2. `review-spec` — **human gate**; message "Review the generated spec
   before planning."; options approve/reject; on_reject abort
3. `plan` — command `speckit.plan`
4. `review-plan` — **human gate**; message "Review the plan before
   generating tasks."; options approve/reject; on_reject abort
5. `tasks` — command `speckit.tasks`
6. `implement` — command `speckit.implement`

The two human gates are `review-spec` (after specify) and `review-plan`
(after plan). Both abort on reject.

## Bash Scripts

From `.specify/scripts/bash/`:

| Script | Purpose |
|---|---|
| `check-prerequisites.sh` | Consolidated prerequisite checking for the Spec-Driven Development workflow |
| `create-new-feature.sh` | Create a new feature (supports `JSON_MODE=false` flag parsing) |
| `setup-plan.sh` | Setup for plan generation (parses command line arguments) |
| `setup-tasks.sh` | Setup for task generation (parses command line arguments) |
| `common.sh` | Common functions and variables for all scripts |

## Templates

From `.specify/templates/`:

| Template | Purpose |
|---|---|
| `spec-template.md` | Feature specification template |
| `plan-template.md` | Implementation plan template |
| `tasks-template.md` | Task list template |
| `checklist-template.md` | Review checklist template |
| `constitution-template.md` | Project constitution template |

## .opencode Commands (10)

From `.opencode/commands/`, description lines verbatim:

| Command | Description |
|---|---|
| `speckit.checklist.md` | Generate a custom checklist for the current feature based on user requirements. |
| `speckit.plan.md` | Execute the implementation planning workflow using the plan template to generate design artifacts. |
| `speckit.converge.md` | Assess the current codebase against the feature's spec, plan, and tasks, then append any remaining unbuilt work as new tasks to tasks.md so implement can complete it. |
| `speckit.analyze.md` | Perform a non-destructive cross-artifact consistency and quality analysis across spec.md, plan.md, and tasks.md after task generation. |
| `speckit.constitution.md` | Create or update the project constitution from interactive or provided principle inputs, ensuring all dependent templates stay in sync. |
| `speckit.clarify.md` | Identify underspecified areas in the current feature spec by asking up to 5 highly targeted clarification questions and encoding answers back into the spec. |
| `speckit.implement.md` | Execute the implementation plan by processing and executing all tasks defined in tasks.md |
| `speckit.specify.md` | Create or update the feature specification from a natural language feature description. |
| `speckit.tasks.md` | Generate an actionable, dependency-ordered tasks.md for the feature based on available design artifacts. |
| `speckit.taskstoissues.md` | Convert existing tasks into actionable, dependency-ordered GitHub issues for the feature based on available design artifacts. |

## Missing Pieces

No `specs/` directory exists on disk, and no `.specify/feature.json`
exists. The tooling is installed but no feature has been run through it
yet in this repo.

> [!question] UNDOCUMENTED
> The workflows, scripts, and templates are present, but no feature
> artifacts (spec.md, plan.md, tasks.md under `specs/`) and no
> `.specify/feature.json` exist yet. Nothing in the sources states why.

## Sources

- `.specify/init-options.json`
- `.specify/integration.json`
- `.specify/workflows/speckit/workflow.yml`
- `.specify/workflows/workflow-registry.json`
- `.specify/scripts/bash/*.sh`
- `.specify/templates/*.md`
- `.opencode/commands/speckit.*.md`
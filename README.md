# Fired Up Pizza

Reference project for the Software Factory Intensive. It is a small pizza-ordering app with example artifacts from the workshop, labs, and capstone.

The reference project is the input project. The capstone factory that operates on it lives in [`../../packs/lessons/C1`](../../packs/lessons/C1).

## What Is Real vs Illustrative

**Read this before trusting any artifact in this repo.**

The application is a working Python 3.11+ / FastAPI application with SQLAlchemy 2.0 async. It builds, type-checks under `mypy --strict`, and its test suite passes: **20 unit + 42 integration tests green**, with `tests/system/` and `tests/ui/` skipping unless a container stack is running. The hand-written SDK under `src/fired_up_pizza/client/` is populated.

The pipeline artifacts below are a different matter. They are **specimen output** -- realistic examples of what each factory stage produces, written to teach the pipeline. They are not a record of executed work:

| Artifact | Claims | Reality |
|---|---|---|
| [`docs/reviews/loyalty-points-review.md`](docs/reviews/loyalty-points-review.md) | `APPROVE`, 15 tests passing, 4 files implemented, commit SHAs | None of the named source files exist in the form described (the review describes the *old* React/TypeScript stack) |
| [`docs/releases/loyalty-points-gate.md`](docs/releases/loyalty-points-gate.md) | Gate `PASS` 6/6, branch "7 commits ahead of main", 87% coverage | No such branch ever existed |
| [`factory-run-report.md`](factory-run-report.md) | A complete 78-minute Order History run reaching the release gate | **No order-history artifacts exist at all** -- not a plan, ADR, design, review, or gate |
| [`retrospective-card.md`](retrospective-card.md) | Retrospective of that same Order History run | Same run; same absence |

These are **specifications** -- legitimate as design intent, but nothing implements them yet:

| Artifact | Status |
|---|---|
| [`docs/plans/loyalty-points-system.md`](docs/plans/loyalty-points-system.md) | Work package. Not implemented. |
| [`docs/architecture/loyalty-points-storage.md`](docs/architecture/loyalty-points-storage.md) | Accepted ADR. The decision is real; its "verified with a local synthetic benchmark: 5ms p95 on 50k rows" was never run. |
| [`docs/designs/loyalty-points-spec.md`](docs/designs/loyalty-points-spec.md) | Design spec. Not implemented. |

Governance files -- `docs/PROJECT_MANIFEST.md`, `.specify/memory/constitution.md`, `AGENTS.md`, `tickets.md`, `DECISIONS.md` -- describe real, binding rules and are maintained.

Full detail on this gap, and every other inconsistency found in the repo, is recorded in [`vault/`](vault/index.md); start with [`DISC-002`](vault/Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md) and [`DISC-001`](vault/Discoveries/DISC-001-Source-Tree-Is-Scaffold-Only.md).

## Quickstart

```bash
make install          # install dependencies
make setup-hooks      # enable git hooks
make db-upgrade       # apply database migrations
make run              # start the dev server (uvicorn, reload enabled)
```

Then open http://localhost:8000 in your browser.

## Run It With The Capstone Factory

From the curriculum repository root:

```bash
cp my-factory/pack.toml.template my-factory/pack.toml
cp my-factory/city.toml.template my-factory/city.toml
```

Set the active factory to C1 in `city.toml`:

```toml
[defaults.rig.imports.factory]
source = "../packs/lessons/C1"
```

Register the city and add this project as the rig:

```bash
cd my-factory
gc register .
gc rig add ../reference-project/fired-up-pizza
gc --rig fired-up-pizza import remove factory
gc --rig fired-up-pizza import add ../packs/lessons/C1 --name factory
gc doctor --fix
```

Start an end-to-end run:

```bash
gc sling planner \
  "Add customer order history: customers can view prior orders by email" \
  --on mol-release-delivery
```

Watch progress:

```bash
gc events --follow
gc session list
gc session peek fired-up-pizza/factory.planner
```

## Artifact Layout

```text
fired-up-pizza/
  src/fired_up_pizza/          # app code (Python package)
  docs/
    PROJECT_OVERVIEW.md
    PROJECT_MANIFEST.md
    SOFTWARE_FACTORY_MANIFEST.md
    factory-wiring.md
    formula/                   # W3 graph design notes
    plans/                     # Planner artifacts
    architecture/              # Architect artifacts
    designs/                   # Designer artifacts
    validation/                # Validator artifacts, when present
    reviews/                   # Reviewer artifacts
    releases/                  # Release-gate artifacts
    feedback/                  # Improvement signals
    gates/                     # Human-gate justifications
  feedback-loops/              # W4 rule proposals
  vault/                       # Derived knowledge base (see vault/index.md)
  factory-run-report.md        # C1 run record
  retrospective-card.md        # C1 retrospective
  AGENTS.md
  CLAUDE.md
  DECISIONS.md
```

## Reference Deliverables

| Session | Deliverable | Example |
|---|---|---|
| W1 | Workflow card | [`workflow-card.md`](workflow-card.md) |
| L1 | Project instructions and decision log | [`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md), [`DECISIONS.md`](DECISIONS.md) |
| W2 | Factory map | [`docs/factory-wiring.md`](docs/factory-wiring.md) |
| L2 | Plan and architecture | [`docs/plans/loyalty-points-system.md`](docs/plans/loyalty-points-system.md), [`docs/architecture/loyalty-points-storage.md`](docs/architecture/loyalty-points-storage.md) |
| L3 | Design and implementation | [`docs/designs/loyalty-points-spec.md`](docs/designs/loyalty-points-spec.md), [`src/fired_up_pizza/`](src/fired_up_pizza/) |
| W3 | Formula design | [`docs/formula/loyalty-points-graph.yaml`](docs/formula/loyalty-points-graph.yaml) |
| L4 | Review and release gate | [`docs/reviews/loyalty-points-review.md`](docs/reviews/loyalty-points-review.md), [`docs/releases/loyalty-points-gate.md`](docs/releases/loyalty-points-gate.md) |
| W4 | Feedback-loop rules | [`feedback-loops/`](feedback-loops/) |
| C1 | Run report and retrospective | [`factory-run-report.md`](factory-run-report.md), [`retrospective-card.md`](retrospective-card.md) |

## Formula Pipeline

The C1 lesson pack routes the capstone run through:

```text
Planner -> Architect -> Designer -> Builder -> Validator -> Reviewer -> Release Gate
```

The formula graph lives at [`../../packs/lessons/C1/formulas/mol-release-delivery.toml`](../../packs/lessons/C1/formulas/mol-release-delivery.toml).

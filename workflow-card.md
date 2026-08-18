# My AI Workflow Card — Fired Up Pizza

Written by the project owner before L1. This is the "W1 artifact" that gets converted into `CLAUDE.md` (dev-agent instructions) during L1, and later split across per-agent pack prompts in L2–L4.

---

## 1. Prompt Template

Every prompt I paste into my coding agent for this project includes, in order:

- **Target**: a file path under `src/fired_up_pizza/` or a ticket ID (`FUP-3`, etc.). No "the cart thing."
- **Acceptance criteria**: pasted verbatim from the ticket. If I'm inventing the AC on the fly, I write them down first and paste the exact text.
- **Stack constraints**: "Python 3.11+ / FastAPI, SQLAlchemy 2.0 async, mypy strict, NumPy docstrings, prices in integer cents." These never change.
- **Reference files**: two similar existing files the agent should read first for pattern-matching (e.g., for a new service I'd reference `src/fired_up_pizza/services/loyalty_service.py` and `src/fired_up_pizza/services/order_service.py`).
- **Testing hint**: "pytest + pytest-asyncio. `tests/<tier>/test_<name>.py` file."

## 2. Context Reset Rule

I start a fresh session when any of these triggers:

- The conversation has 10+ back-and-forths. Context has drifted.
- The agent contradicts something from earlier in the same session. Context is polluted.
- I'm switching from a customer-facing feature to a staff-facing feature (or vice versa). The domain model in scope is different.
- The agent proposes something I'd reject (new dependency, new architecture pattern, schema change). Better to throw away the session and restart with that constraint encoded up front.

I do **not** reset between small slices of the same feature -- resetting too aggressively loses useful context.

## 3. Iteration Loop

Every feature follows this loop. If I skip a step I have to say why in the commit body.

1. **Plan first.** The agent reads the spec and the two reference files, then writes a 3-line plan as a bead comment before any code.
2. **I confirm or redirect** the plan. If the plan invents new patterns or touches files outside scope, I reject and clarify.
3. **Agent writes code in one-slice increments.** A slice is one service, one repository, one router, or one test module. Never all three at once.
4. **I run the gates after every slice**: `make format && make lint && make typecheck && make security && make test`. All must exit 0.
5. **If a gate fails**, I update the spec or `AGENTS.md` with the missing constraint, `git reset --hard HEAD`, and re-sling. I do not type "oh and also please X" into chat.
6. **If a gate passes**, the agent commits with a conventional message (`feat(cart): show order total`) and moves to the next slice.
7. **When all slices land**, the agent opens a PR. I review; if I find issues that would repeat, I push them into `AGENTS.md` or pack prompts rather than leaving a PR comment.

## 4. Decision Checkpoint

Decisions I keep for myself (the agent may propose; I decide):

- Database schema changes (we have `customers`, `pizzas`, `orders`, `order_items`, `loyalty_accounts`, `loyalty_transactions` -- adding a column is a decision).
- New package or dependency additions. PyPI is rich; bar for pulling something in is high.
- API contract changes (URL shape, request/response shape). Any change here potentially breaks the client-server contract.
- Architecture patterns I haven't used elsewhere in the codebase (new layer pattern, new provider wiring scheme).
- Anything that touches money formatting or order total math.

Decisions the agent owns:

- Function-level implementation details within a file.
- Test case design (which cases to write, how to structure fixtures).
- Error-message wording for user-facing error states (as long as it matches the existing voice -- cheerful, specific, non-technical).
- File organization within a module (if it's adding a sub-module, that's the agent's call).
- Choosing between equivalent idiomatic approaches in Python or FastAPI.

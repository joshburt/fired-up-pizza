# Human Gate · approve_architect

**Stage:** after Architect, before Designer
**Bead command to approve:** `bd approve <bead-id>`
**Bead command to reject:** `bd reject <bead-id> --comment "..."`

Referenced as the justification file for the architect gate in
`docs/formula/loyalty-points-graph.yaml`. Written 2026-08-17; the gate itself
predates it and is defined in `docs/SOFTWARE_FACTORY_MANIFEST.md` § Human Gates
and `docs/factory-wiring.md` § Human Gates.

## Why this gate exists

The ADR is the blast radius for a feature. Everything downstream — the Designer's
module boundaries, the Builder's schema, the Validator's test surface — is written
against the decision the Architect commits to. `docs/factory-wiring.md` puts it
plainly: "downstream work is expensive if the decision is wrong."

The Architect is authorized to choose between alternatives. It is not authorized
to decide *without* alternatives, and that is the specific failure this gate
catches. Three things an Architect stage can produce that look complete and are
not:

- **A single-option ADR.** An ADR naming one approach with no rejected
  alternatives is a decision with no reasoning attached. It reads as confident
  and is unreviewable.
- **An unacknowledged trade-off.** A decision that solves the stated problem
  while silently accepting a cost the work package never agreed to — an extra
  table, a cached field, a new dependency.
- **A decision that answers a different question.** The work package's Open
  Questions section names what needs resolving. An ADR can be internally sound
  and still not resolve it.

None of these fails a lint, a test, or a build. A human reading two pages catches
all three.

## What the approver must verify

| Check | How |
|---|---|
| The ADR resolves the work package's Open Question | Read `docs/plans/<slug>.md` § Open Questions, then confirm the ADR's Decision section addresses it by name |
| At least three alternatives are listed where a scaling or access-pattern question exists | Count the `### Alternative` / Options entries. One-option ADRs are rejected — this is a standing rule in the Architect prompt |
| Each rejected alternative states *why* it was rejected | A list of options with no rejection reasons is a menu, not a decision |
| Trade-offs are named, including the unwelcome ones | The ADR's Consequences section must carry negatives, not only positives |
| The decision respects the manifest's Constraints | Cross-check `docs/PROJECT_MANIFEST.md` § Constraints — no new external service, no cached price, no infrastructure the MVP excludes |
| Any measurement it cites was actually taken | An ADR citing a benchmark that was never run is worse than one citing none; see `vault/Discoveries/DISC-002-Loyalty-Pipeline-Artifacts-Are-Illustrative.md` |

Reject with a comment naming the specific missing alternative or trade-off. A
bare "needs more detail" gives the Architect nothing to act on and costs a full
sling.

## Worst case if the gate is skipped

This is not hypothetical. It happened on the Order History capstone run and was
caught here.

`factory-run-report.md` records: "Architect sling 1 returned a single-option ADR
(only proposed cursor pagination). Rejected; architect prompt edited with the ≥3
options rule; re-slung." The Architect's prompt at the time said "consider
alternatives," which the retrospective identifies as the root cause: "That's an
aspiration. The fix was 'list at least three alternatives when a scaling question
exists; one-option ADRs are rejected.'"

Had the gate passed that ADR, the Designer would have specified against cursor
pagination, the Builder would have implemented it, and the Validator would have
tested it — all correctly, against an unexamined decision. The cost of reversing
it rises at every stage. Rejecting at the gate cost one re-sling.

## When this gate can be removed

This gate can be lifted to fully automated only when **all three** of the
following are true:

1. A mechanical check enforces the alternatives rule — an ADR with fewer than
   three alternatives on a scaling question fails without a human reading it.
2. A mechanical check confirms every rejected alternative carries a stated
   reason.
3. Several consecutive runs show no ADR reaching this gate with a missing
   trade-off, establishing the Architect prompt is constraining output rather
   than the gate compensating for it.

Until then, the few minutes a human spends reading an ADR is cheaper than the
alternative, which is discovering the wrong decision three stages downstream.

---
title: DISC-020 Stale Harvest Cycle 2026-04-17
type: discovery
tags:
  - discovery
  - backlog
  - feedback-loop
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - docs/feedback/2026-04-18.raw.md
  - docs/feedback/2026-04-18.md
  - tickets.md
---

# DISC-020: Stale Harvest Cycle 2026-04-17

> [!success] RESOLVED 2026-08-17
> The six unfiled draft beads are now tracked: three had already become other
> work (Drafts 2, 3, 6) and the remaining three are **FUP-12**, **FUP-13**,
> and **FUP-14** in `tickets.md`. See **Resolution** below.

## What was found

`docs/feedback/2026-04-18.raw.md` signal A4 reports that a previous harvest
cycle (2026-04-17) closed steps 1-3 with close-reasons citing
`docs/feedback/2026-04-17.md` and `docs/feedback/2026-04-17.raw.md` — but
those files do not exist. Step 4 (file-beads) remains open. The raw file's own
conclusion is that the cycle did not produce upstream beads.

Additionally, the recursive finding: the 2026-04-18 harvest that discovered
this gap proposed six draft beads of its own (Drafts 1-6 in
`docs/feedback/2026-04-18.md`), and none of those appear to have been filed
either — the same process-discipline gap repeated one cycle later. Verified
against `tickets.md`: none of the six proposed bead titles match any entry in
the repo's in-repo backlog.

## Evidence

`docs/feedback/2026-04-18.raw.md` A4 (lines 108-116):

> ### A4 · Stale harvest cycle left mid-flight
>
> Source: `bd show fupr2-vqt`.
> - Previous harvest (2026-04-17) closed steps 1–3 with `close_reason`s
>   referencing `docs/feedback/2026-04-17.md` and `.raw.md` — but those files
>   do not exist on disk. Step 4 (file-beads) is still open.
> - Either the files were deleted after the run, or the close reasons
>   overstated what happened. Either way, the cycle did not produce upstream
>   beads. This is a process-discipline gap, not a feature bug.

`docs/feedback/` on disk contains only the two 2026-04-18 files:

```
$ ls docs/feedback/
2026-04-18.md
2026-04-18.raw.md
```

No `2026-04-17.md` or `2026-04-17.raw.md` exists. The A4 report is verified.

The 2026-04-18 harvest classification table (`docs/feedback/2026-04-18.md`,
row 4, line 18) also documents the same cycle gap:

> | 4 | docs | p1 | Previous harvest (fupr2-vqt) closed steps 1–3 claiming files in `docs/feedback/` exist, but the files are absent. Step 4 (file-beads) is still open and no beads were filed from the claimed drafts. | Close `fupr2-vqt` and `fupr2-vqt.4` with an explicit note that the cycle did not produce beads and that 2026-04-18 supersedes it. | n/a — handled in file-beads step |

**Recursive finding — the same gap repeated one cycle later:**

The 2026-04-18 harvest proposed six draft beads in `docs/feedback/2026-04-18.md`
(Drafts 1-6). The draft titles, verbatim from the Proposed beads section:

1. "Define promotion threshold: `DECISIONS.md` prompt edit →
   `feedback-loops/*.md` reactive rule"
2. "Accessibility + style sweep: resolve 5 Low findings from loyalty and
   order-history review reports"
3. "File one tracking bead per loyalty out-of-scope item (redemption, backfill,
   admin UI, anti-abuse)"
4. "Audit all 6 pack prompts for aspirational (non-imperative) lines; convert
   to measurable rules"
5. "Designer spec rule: customer-visible monetary/points components must set
   `revalidateOnMount: true`"
6. "README note: workshop-reference artifacts reference source files not
   present in this tree"

The in-repo backlog (`tickets.md`) contains six tickets (FUP-1 through FUP-6:
menu display, pizza customization, shopping cart, order placement, order status
tracking, order history). None of the six draft titles matches any of these or
any other entry in `tickets.md`. The same gap that A4 records for the 2026-04-17
cycle — the harvest proposed beads, the beads were never filed — is reproduced
by the 2026-04-18 harvest itself.

Verification note: bead state is managed by an external `bd` tool; the in-repo
verification of "not filed" is limited to absence from `tickets.md`. The draft
beads exist as proposals within the repo; no evidence of their being committed
to a backlog exists.

## Why it matters

The harvest mechanism exists to close the loop between observation and action.
When a harvest cycle closes steps 1-3 and produces draft beads in step 4, but
the beads are never filed, the loop is broken at its last step — the same
failure mode the raw file's A4 labels "a process-discipline gap, not a feature
bug." The recursive finding is stronger: the very harvest that discovered the
previous cycle's gap failed to file its own draft beads, meaning the pattern
did not self-correct. The 2026-04-18 harvest (row 4) assigned the cycle-gap
cleanup to "n/a — handled in file-beads step" of its own cycle, which means
the cleanup was supposed to happen during the same step that also failed to
file the six draft beads. The process-discipline gap has now persisted across
two consecutive harvest cycles.

## Resolution — APPLIED 2026-08-17

The 2026-04-18 harvest's six draft beads are now all accounted for. Filing them
revealed that **three were duplicates of other findings**, so only three needed
new tickets:

| Draft | Disposition |
|---|---|
| Draft 1 — prompt-edit promotion threshold | **FUP-12** |
| Draft 2 — accessibility/style sweep | Same work as DISC-018 → **FUP-7** |
| Draft 3 — track loyalty out-of-scope items | Same work as DISC-019 → **FUP-8** to **FUP-11** |
| Draft 4 — audit prompts for aspirational lines | **FUP-13** |
| Draft 5 — `revalidateOnMount` on balance UIs | **FUP-14** |
| Draft 6 — README note on hypothetical source paths | **Already done** — completed as the DISC-002 fix on 2026-08-17 |

This is the substantive correction to this note. The finding was framed as "six
unfiled beads," and the follow-up plan derived from it counted thirteen untracked
items across DISC-018, DISC-019, and DISC-020. Both counts double-counted: the
three discoveries describe overlapping work. The true unique remainder was eight
items, now **FUP-7** through **FUP-14**.

The underlying process gap this note records is unchanged and is **not** fixed by
filing these tickets: a harvest cycle closed its steps citing files that were
never created, and no mechanism prevents that recurring. FUP-12 is the closest
thing to a structural fix, since it at least defines when a signal must be
promoted rather than left to judgment.

## Original recommendation, for the record


This note changes nothing. If ever acted on, the six draft beads from the
2026-04-18 harvest would be filed in the backlog, and the process would be
reviewed to ensure that step 4 (file-beads) of future harvests is treated as
a required output rather than a suggestion. Filing beads is out of scope for
this record-only pass.

## Sources

- `docs/feedback/2026-04-18.raw.md` — A4 (lines 108-116)
- `docs/feedback/2026-04-18.md` — row 4 (line 18); Drafts 1-6 (lines 28-149)
- `tickets.md` — full backlog, no entries matching the six draft beads
- `ls docs/feedback/` — command output showing only 2026-04-18 files
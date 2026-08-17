---
title: DISC-012 Retrospective Filename Mismatch
type: discovery
tags:
  - discovery
  - naming
  - drift
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - README.md
  - retrospective-card.md
  - docs/feedback/2026-04-18.md
  - docs/feedback/2026-04-18.raw.md
---

# DISC-012: Retrospective Filename Mismatch

> [!success] RESOLVED 2026-08-17
> Fixed by renaming `retrospective.md` to `retrospective-card.md`, matching the
> file's own H1 and the five citations that already used that name. See
> **Resolution** below. Evidence quotes describe the pre-fix state.

## What was found

`README.md` refers to the C1 retrospective as `retrospective-card.md` in two
places (Artifact Layout tree and the Reference Deliverables table).
`docs/feedback/2026-04-18.md` and `docs/feedback/2026-04-18.raw.md` also cite
`retrospective-card.md` as evidence. The file on disk was `retrospective.md`,
and its own H1 is "Retrospective Card · Capstone Run (Order History)" — the
word "Card" lived inside the file, not in its filename. At the time of the
finding, no file named `retrospective-card.md` existed.

## Evidence

Root-level markdown files:

```
$ ls *.md
AGENTS.md
CLAUDE.md
DECISIONS.md
factory-run-report.md
README.md
retrospective.md
tickets.md
workflow-card.md
```

At that point there was a `retrospective.md` and no `retrospective-card.md`.

`README.md` Artifact Layout (line 69):

>     retrospective-card.md        # C1 retrospective

`README.md` Reference Deliverables (line 86):

```text
| C1 | Run report and retrospective | [`factory-run-report.md`](factory-run-report.md), [`retrospective-card.md`](retrospective-card.md) |
```

(Shown as a code block rather than a blockquote so the two markdown links are
reproduced verbatim without resolving relative to this note's directory.)

`docs/feedback/2026-04-18.md` Draft 1 (line 34):

>   - **Evidence:** `retrospective-card.md` "Question" section (2026-04-16);

`docs/feedback/2026-04-18.md` Draft 4 (line 97):

>   - **Evidence:** `retrospective-card.md` "Change" section: "flag any line

`docs/feedback/2026-04-18.raw.md` collection-methods note (line 15):

> - Inspection of `retrospective-card.md`, `factory-run-report.md`, `DECISIONS.md`

`docs/feedback/2026-04-18.raw.md` A1 (line 73) and A5 (line 120) likewise cite
`retrospective-card.md` "Question" / "Change" sections.

The file that actually existed, `retrospective.md`, line 1:

> # Retrospective Card · Capstone Run (Order History)

So the "Card" in the citation refers to the document's title, and every one of
the six referencing lines uses the non-existent filename.

## Why it matters

`retrospective-card.md` was a dead link everywhere it appeared — README's tree
and table, and the feedback harvest's evidence citations. A reader clicking
either README link gets a 404, and the harvest's Draft 1/Draft 4 evidence
trails point at a file name that does not exist, making it harder to trace the
proposed beads back to the retrospective content. This is a small naming drift,
but README and the harvest are exactly the two places a future operator will
look to understand the C1 run. It also interacts with DISC-014: README's
Artifact Layout drift is not confined to directories, it extends to this
root-level file name.

## Resolution — APPLIED 2026-08-17

Fixed by **renaming the file**, not by rewriting the references:
`retrospective.md` → `retrospective-card.md`.

That direction was chosen because the filename was the lone dissenter. Five
citations (two in `README.md`, two in `docs/feedback/2026-04-18.md`, three in
`docs/feedback/2026-04-18.raw.md`) and the file's own H1 all said "retrospective
card". Rewriting five references to match one filename would also have meant
editing the two feedback files, which are historical harvest records — and the
rule applied throughout this session has been to correct forward-looking
conventions and leave backward-looking records intact. Renaming the file made
those historical citations correct retroactively, which is the better outcome:
they were never wrong.

References updated to the new filename: `README.md` (the "What Is Real vs
Illustrative" row added earlier that day), `tickets.md` FUP-13's source line, and
eight vault notes that cited it in `sources:` frontmatter or prose.

> [!warning] This note was briefly corrupted during its own fix
> The bulk rename was applied with a regex across all markdown, which rewrote
> the evidence quotes *in this note* — the very text recording that the file used
> to be called `retrospective.md`. At one point the note read "There is a
> `retrospective-card.md` and no `retrospective-card.md`." The evidence above has
> been restored by hand to state the pre-fix truth. `vault/` is untracked by git,
> so there was no committed copy to revert to. The lesson: a blind repo-wide
> rename is unsafe in a knowledge base whose job is to quote old names.

Original recommendation, for the record:

> If ever fixed, the three source files would point `retrospective-card.md`
> references at `retrospective.md` (or the file would be renamed to match its
> title).

## Sources

- `README.md` — lines 69, 86
- `retrospective-card.md` — line 1 (H1)
- `docs/feedback/2026-04-18.md` — lines 34, 97
- `docs/feedback/2026-04-18.raw.md` — lines 15, 73, 120
- `ls *.md` command output

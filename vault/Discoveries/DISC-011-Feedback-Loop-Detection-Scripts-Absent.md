---
title: DISC-011 Feedback-Loop Detection Scripts Are Absent
type: discovery
tags:
  - discovery
  - feedback-loop
  - tooling
  - drift
created: 2026-08-17
updated: 2026-08-17
status: draft
source: agent
sources:
  - feedback-loops/aggregate-vague-acceptance-criteria.md
  - feedback-loops/external-customer-points-discrepancy.md
  - feedback-loops/coder-missing-try-catch.md
---

# DISC-011: Feedback-Loop Detection Scripts Are Absent

> [!success] RESOLVED 2026-08-17
> Resolved by labelling, not by writing the scripts. Both loop files that cite
> `feedback-loops/rules/*.sh` now carry a banner stating the scripts are
> illustrative. See **Resolution** below.

## What was found

Two of the three files in `feedback-loops/` name detection or audit shell
scripts under `feedback-loops/rules/`, and the directory `feedback-loops/rules/`
does not exist. Three distinct script paths are referenced across the two
files: `feedback-loops/rules/detect-vague-acs.sh`,
`feedback-loops/rules/triage-customer-points.sh`, and
`feedback-loops/rules/audit-external.sh`. The third loop file,
`feedback-loops/coder-missing-try-catch.md`, does not reference any script
under `feedback-loops/rules/`; its Verification section uses inline shell
commands instead.

Consequence: the "Verification" sections that depend on those scripts describe
a mechanism that cannot run from this tree. Those loops are documentation
rather than executable automation.

## Evidence

Directory listing of `feedback-loops/` (three files, no `rules/` subdirectory):

```
$ ls -la feedback-loops/
total 24
drwxr-xr-x   5 joshburt  staff   160 Aug 16 16:57 .
drwxr-xr-x  21 joshburt  staff   672 Aug 17 13:31 ..
-rw-r--r--   1 joshburt  staff  3509 Aug 16 16:57 aggregate-vague-acceptance-criteria.md
-rw-r--r--   1 joshburt  staff  2093 Aug 16 16:57 coder-missing-try-catch.md
-rw-r--r--   1 joshburt  staff  3078 Aug 16 16:57 external-customer-points-discrepancy.md
```

`feedback-loops/rules/` does not exist:

```
$ ls -la feedback-loops/rules/
ls: feedback-loops/rules/: No such file or directory
```

No shell scripts exist anywhere under `feedback-loops/`:

```
$ find feedback-loops -name "*.sh"
(no output)
```

Script references in `feedback-loops/aggregate-vague-acceptance-criteria.md`
(lines 14 and 80-81):

> Detection script: `feedback-loops/rules/detect-vague-acs.sh`

> ## Verification
>
> - `feedback-loops/rules/detect-vague-acs.sh` passes on all new work packages
>   committed after the rule landed.

Script references in `feedback-loops/external-customer-points-discrepancy.md`
(lines 14 and 65):

> Detection script: `feedback-loops/rules/triage-customer-points.sh`

> - A weekly audit (`feedback-loops/rules/audit-external.sh`) confirms no
>   unprocessed customer-reported beads are older than the SLA.

For contrast, `feedback-loops/coder-missing-try-catch.md` Verification
section (lines 41-44) uses inline commands, not a script:

> ## Verification
>
> - `grep -c "try \{" src/api/orders.ts` increased by at least 1 after re-sling
> - `docs/reviews/<slug>-review.md` no longer contains the High-severity finding
> - `git log --oneline packs/lessons/C1/agents/builder/prompt.template.md` shows
>   the rule was added in a commit referencing this feedback loop

## Why it matters

Each feedback-loop document describes a detection mechanism as part of its
trigger or verification story. The aggregate loop says the counter "reached
5/5 — triggered" and its Verification asserts `detect-vague-acs.sh` will pass
on new work packages. The external loop's Verification asserts a weekly audit
via `audit-external.sh`. None of these scripts can be run from this repo
because the directory they are said to live in does not exist. A reader or a
future factory operator who tries to reproduce or rely on the loops' detection
will find only prose, not automation. The loops document intent; they do not
enforce it.

The reported finding said all three loop notes reference detection scripts
under `feedback-loops/rules/`. That is overstated for the third file:
`coder-missing-try-catch.md` references no `feedback-loops/rules/` script. The
core claim — the scripts' home directory does not exist — is fully verified.

## Resolution — APPLIED 2026-08-17

The scripts were **not** written. A banner was added to the top of
`feedback-loops/aggregate-vague-acceptance-criteria.md` and
`feedback-loops/external-customer-points-discrepancy.md` stating that the
`feedback-loops/rules/*.sh` paths do not exist, that the shell shown is an
example of the check the loop would automate, and that the loop is enforced today
by the agent prompt it targets rather than by tooling.

`feedback-loops/coder-missing-try-catch.md` needed no banner: it cites no script.
Its verification step is a `grep`, run by hand.

Reasons for labelling rather than implementing:

- **The loops already work without them.** Each loop's actual mechanism is an
  edit to an agent prompt. `feedback-loops/coder-missing-try-catch.md`'s history
  shows the reactive loop paying off with no script involved: after the prompt
  edit, the next two features cost "0 min — Rule caught it up front."
- **Constitution Article V.** Adding three shell scripts, plus whatever invokes
  them, is new surface area on a project whose stated constraint is that it runs
  with `npm install && npm run dev` and nothing else.
- **They would be untestable here.** `triage-customer-points.sh` shells out to a
  `gmail-cli` and `bd create`; neither exists in this repo. A committed script
  that cannot run is a worse artifact than a documented intention, and would have
  reproduced the exact problem DISC-002 exists to warn about.

No ticket was filed for writing them. If the loops ever stop being enforceable by
prompt alone, that is the trigger to revisit — not the mere absence of the files.

Original recommendation, for the record:

> This note changes nothing. If automation is ever wanted, the two files that
> name scripts would need either the `feedback-loops/rules/` directory created
> with the named scripts or the script references removed or pointed at existing
> tooling. That decision belongs to a maintainer and is out of scope for this
> record-only pass.

## Sources

- `feedback-loops/aggregate-vague-acceptance-criteria.md` — lines 14, 80-81
- `feedback-loops/external-customer-points-discrepancy.md` — lines 14, 65
- `feedback-loops/coder-missing-try-catch.md` — lines 41-44 (no script ref)
- `ls -la feedback-loops/` and `ls -la feedback-loops/rules/` command output

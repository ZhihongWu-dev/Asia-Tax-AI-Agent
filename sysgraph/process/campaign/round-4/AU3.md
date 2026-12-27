> **Historical record.** A report of round 4 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 4 (closing): auditor AU3". It describes the working tree of
> that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open
> defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to
> "round 4"). Line numbers are those of the tree at the time of writing. Current instead: the closing of each defect
> in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 4 (closing): auditor AU3

2026-12-27, read-only. Base: HEAD `5c94492` plus the uncommitted working tree. Read first: `BRIEF-AUDIT.md`, `CAMPAIGN.md` (including §12),
then the originals each item points to. Only after that did I read `round-4/R.md`. No secret was opened.

## Checks run

| Command | Last lines |
|---|---|
| `python sysgraph/tools/build.py --check` (tax env, `PYTHONDONTWRITEBYTECODE=1 tax_db=folder`) | `checked, nothing written in 5.3 s`. T, L, R, A, W are 0 in every column. `nodes=5542 edges=25796 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=855fe0cd2010f704` |
| `git status --short \| md5sum`, before and after | `2da3460262d2c765c8ff62624f1a9e19` both times |

## 1. F8 and R's round-4 tie-break

| Item | Verdict | Evidence |
|---|---|---|
| F8 | PASS | `optimization/tools/optimize.py:5` now reads `[--moves 'holding_pct(100)']`. This is the form the help (`:2852`) and `move_order` (`:197`) use |
| R-4: code | PASS | `tie_key` (`optimize.py:199-209`) returns `sum(n for n, _ in moves)` first, then the node path, then each hop's moves as (count, move.csv row, argument position), then each hop's restructuring. The `tie` of `check.py:200-202` has the same four parts in the same order |
| R-4: spec | PASS | §4.2 "Equal labels" puts "fewer moves over the whole path first" before the node path in both languages (en `:151`, zh `:149`). It gives the same reason, that a common continuation adds the same number of moves to both labels. The dated notes (en `:430`, zh `:426`) say the expected best stays jp:company→sg:company→sg:individual with one move |
| Golden row | PASS | `git diff --stat HEAD -- optimization/optimization_test.csv` is empty: the row is back to HEAD. `CAMPAIGN.md` §12, first amendment, says so ("`optimization/optimization_test.csv` is unchanged from HEAD"). No law-content file is changed |

## 2. The supervisor's records against the code and the reports

**OWNER.md (8 rows): PASS.**
- **Each DEFECTS row marked "Owner decision" points to an existing OWNER row.** DEFECTS rows 4, 37, 46 and 57 point to OWNER row 2; row 8 to row 4; row 14 to row 1; row 39 to row 5. Rows 7, 9, 15, 28, 38 and 55, closed otherwise, cite OWNER rows 2, 3, 7, 6, 2 and 8 for their remaining parts.
- **Row 2's patches exist.** Its items 4, 7, 37, 38, 46 and 57 match the six files in `campaign/kit-patches/` (`L-04`, `L-07`, `L-37`, `L-38`, `L-46`, `L-57`).
- **The evidence lines I opened hold:**
  - row 3: `database/tools/build.py:36` imports `xfa_text`;
  - row 4: `database/.pulled` exists;
  - row 6: the interpreter path is at `.mcp.json:4, 12` and in `front_agent_spec.md:115`;
  - row 8: `orchestrate.py:859-862` is the full-rewrite fallback, `panel.py:1213-1216` copies the last edition's blocks, and
    `pack.py:52` is `carries_baseline`.

**REGISTER.md: PASS.**
- **U11 to U15 are gone from the code.** `check.py` has no `and False` or `placeholder`. `git grep` over `apps/web/src`, `apps/api` and
  `agent` finds none of the 12 upload codes of U12, nor `attachmentWarnings`, `case_limit` or `attachmentText`.
- **U16 holds:** the archive files are byte-identical to the HEAD blobs (my round 1).
- **U17 holds:** `validation/program_results.py` exists.
- **The two Kept rows I proposed are there:** THIRD_PARTY_NOTICES at `:57` and `.node-version` at `:58`.
- **`Owners.groups` is listed under Candidates**, with `kit-patches/L-46-owner-groups.patch` and OWNER row 2.
- Observation, not a finding: U17 says the scratchpad scripts are "retired". They still sit in the scratchpad root (`program_results.py`,
  `assemble_program.py`). CAMPAIGN §7 kept them only until R had moved the generator, so K2 may now delete them.

**CAMPAIGN.md §12: PASS.**
- The first amendment matches the code (`tie_key`), the spec notes and the unchanged golden row.
- The second amendment describes what happened (my round-2 write was refused).

**DEFECTS.md: FINDINGS S1-S3.**
- **What I recounted.** A recount of the 70 rows gives these closings: Fixed 53, Owner decision 7, Out of scope 3, By design 3 (2 + 1 "By design, closed"), Closed 2, Closed (not confirmed) 2. Every row carries a closing.
- **What I checked against the reports:**
  - the markings of my workers' rows hold (1, 11, 12, 14, 15, 16, 30, 42-45, 68, 69);
  - row 70 holds;
  - row 29 is "audited AU2, AU3", where AU3 audited the routing only (round-1/AU3.md), not the fix. Acceptable.

## Findings

**S1 (DEFECTS.md, header and counts are stale).**
- `DEFECTS.md:8` still ends "Nothing is fixed.", while 53 rows are marked Fixed.
- The counts line (`:83`) still gives "verdict confirmed 56 … impact doc 26, flow 22, hygiene 17, scope 2". A recount of the 70 rows gives
  confirmed 59, partly 9, not confirmed 2, and impact doc 26, flow 24, hygiene 17, scope 2, result 1.

Fix: one sentence in the header saying the campaign closed every row on 2026-12-27, and the counts recomputed.

**S2 (DEFECTS.md, earlier interim notes still say "open" after the closing).** Five rows keep text from before the campaign that
contradicts the closing in front of it. A later agent reading the row could cite the old state, which is the risk the owner named.
- **Row 9:** "Closed … duplicated constants by design … tests OWNER row 3", and later "the duplicated constants and the missing tests
  stay open".
- **Row 17:** "Fixed … item 1 … item 8 … item 9 are checked", and later "Still open: §7 items 1 (precondition), 8 (…) and 9 (diff.json)
  are described but not checked".
- **Row 33:** "Fixed …", and later "the rest stays open".
- **Row 36:** "Fixed …", and later "the rest stays open".
- **Row 41:** "Fixed … the UI parts too", and later "the UI parts (unused upload codes, case_limit, Attachment id) are not".

Fix: mark the older notes as superseded (for example "Earlier note, superseded by the closing above:"), or drop the sentences.

**S3 (the ledger lacks the campaign).** `sysgraph/process/LEDGER.md` is unchanged against HEAD (`git status --short` on it is empty)
and has no campaign row: `grep -n AU3` finds nothing.
- CAMPAIGN §8.2 has the supervisor record a ledger row per round.
- The second amendment of §12 says an auditor report that could not be written "is summarised in the ledger". That applies to my
  round-2 report (F1-F6 PASS, F7), which is in no file. DEFECTS rows 68 and 70 cite AU3's audit of rounds 2 and 3.

Fix: the campaign rows in LEDGER.md, including the summary of AU3 round 2. If they are planned for the commit, write them before
it.

## Hard limits

- **Law content:** `git status` lists no `rule/*.csv`, `database/*.csv`, `optimization/*.csv` or `export/mapping.csv` file.
- **Goals documents:** unchanged.
- **Secrets:** no secret path appears apart from `.env.example`.

VERDICT: FINDINGS (3: S1-S3, all in the supervisor's records; F8 and R-4 PASS; OWNER.md, REGISTER.md and CAMPAIGN §12 PASS; graph check clean)

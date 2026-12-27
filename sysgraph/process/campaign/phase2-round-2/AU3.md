verdict: PASS (0 findings; P2-1 to P2-5 closed; one correction of my own round-1 evidence, §3)
hash: 8ca8589c15a4a9dc

# Campaign phase 2, audit round 2: auditor AU3

Baseline: HEAD `fe4ac12` plus the uncommitted working tree. Read-only; nothing but this file was written in the repo.

## 1. Graph

`python sysgraph/tools/build.py --check`:
`nodes=5581 edges=26195 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=8ca8589c15a4a9dc`.
This is your hash.

`--check --block A --stale` and `--check --block L --stale` list every stale mention as "explained", citing
`sysgraph/blocks/A/dismissed.jsonl:94-99` and `sysgraph/blocks/L/dismissed.jsonl:44-46`. All blocks report 0 in every
column.

`git status --short | md5sum` was the same before and after my runs (`4e270a59…`). I did not run selftest; the 538/0
figure is yours.

## 2. Re-check of P2-1 to P2-5

- **P2-1: PASS.** `HISTORY.md:20` now cites the check by name: "no identity has the removed polish tools (2026-11-06)" in
  `agent/tools/test_case_server.py`. That check is at `test_case_server.py:78`, which is where HISTORY §5 (line 96) says
  it moved.
- **P2-2: PASS.** The `CHARTER.md` header (lines 1-16) now uses anchors instead of line numbers. I checked each:
  - The docstring of `mirrored` in `query.py:236` says "What a mirrors edge says is mirrored … CHARTER.md §7".
  - The STATUS line "By the kind of their source (charter §7: …" is at `sg_out.py:490`.
  - `sysgraph_spec.md` §2.3 (heading at :153) holds "The obligations are the charter's §7 (O1 to O14)" at :160 and
    "(charter §7, clauses 1 to 4)" at :165.
  - `sysgraph_spec.md` §4.1 (heading at :277) holds the header row "| question (charter §9.2) |" at :282. The text had
    moved again since round 1 (from 281 to 282), so the anchor is the right fix.
  - `sg_curated.py:1-2` cites gates G1, G3, G4, G6 and G7 of §9.
- **P2-3: PASS.** `archive/README.md` exists. It carries the historical-record header and one row per part:
  - `polish-stage-2026-11-06/`: 6b07c54 and 9b33b6e, with `orchestration_cli_spec.md` §13 at :405;
  - `brand-marks-2026-12-27/`: fe4ac12, with `BrandMark` in `Brand.tsx`.

  It says the other archives that texts name are not in this repository; `ls archive/` shows only the two parts.
  W's graph row is `sysgraph/blocks/W/file_attrs.jsonl:85` (role doc, generated false), and its note matches the README.
  `NAMING.md:74` records the README.
- **P2-4: PASS.** `agent/case_mcp_spec.md:181` now reads "open to the analysis identity and the program (until
  2026-11-12; since then the program's step only, see the change of 2026-11-12 below)". `.zh.md:179` says the same, and
  so does the §13 table row of `orchestration_cli_spec.md` and `.zh.md` ("until 2026-11-12, §15"). The sections these
  sentences point to exist:
  - `case_mcp_spec.md:187` "## Change (2026-11-12) …", whose bullet at :191 reads "`render_pdf` is the program's step:
    refused for the analysis identity";
  - `.zh.md:185`;
  - `orchestration_cli_spec.md:428` and `.zh.md:426` (§15, 2026-11-12).

  The current code agrees: `case_server.py:1020-1021` refuses every identity but `front`, which is the program's
  identity. Git history agrees as well. Both `6b07c54` (2026-11-07) and `0bd08bf` (2026-11-08) read
  `if self.agent not in ("analysis", "polish", "front")`. `9b13f82` (committed 2026-11-15) reads
  `not in ("polish", "front")`. The spec dates the change by its own change section (2026-11-12). The commit is three
  days later; I did not verify why. The note A added at `orchestration_cli_spec.md` §6 "Build record" (:164, "A dated record, superseded
  where it names the polish agent or the final comparison …") appears in both languages (`git diff`).
- **P2-5: PASS.** The CHARTER row (`HISTORY.md:22`) now gives the "Current position" first and keeps N3's first version
  only under "History of this row". The current position matches the tree: `grep -n -i charter` finds nothing in
  `build.py` or `sg_cand.py`, and the citations it lists are those verified under P2-2.

## 3. Correction of my round-1 evidence (supreme rule 2)

My round-1 finding P2-4 said the analysis identity was never allowed `render_pdf`, citing "In that commit's code, too,
the method allowed only `polish` and `front`". That evidence was wrong. I read the line that `9b33b6e` removed, which
was the state left by `9b13f82`, not the state of `6b07c54`. `git show 6b07c54:agent/tools/case_server.py`, line 901,
allows `("analysis", "polish", "front")`.

The finding itself held, because the sentence described an access that no longer exists, with no label. A's fix, which
dates the old access, is the correct one; my proposed text ("open to the program only") would have been wrong for the
dated section.

## 4. NAMING.md (N2)

- `grep -noE` for `file:NN` patterns and for "line N" finds no line numbers left in NAMING.
- The anchor of the `run_codex.ps1` row, `$taxProject = Split-Path -Parent $PSScriptRoot`, is in `agent/run_codex.ps1`
  (1 match).
- The `archive/` row (`:74`) is updated, as stated in §2.
- §4's "resolved" items are true:
  - `.codex/README.md` contains none of the four quoted phrases (`grep -c` = 0);
  - the AGENTS points were verified in round 1;
  - the `render.yaml` item holds: `README.md:57` names it, `git ls-files` has no `render.yaml`, and
    `sysgraph/schema/scope.csv:2-4` marks the cloud deployment `not_maintained`.

## 5. Dismissal rows for stale archive mentions

The reasons in all nine rows are true:

- **A rows 94-98** (`retrieval_spec.md` :63 and :297, `.zh.md` :61 and :295, `textutil.py:2-3`). Each text says the
  archive is not in this repository: `textutil.py:2-3` reads "not in this repository: it stays in the owner's earlier
  working copy", and I checked the retrieval specs in round 1. The rows also claim that the path exists in the owner's
  earlier copy. `ls -d` confirms both
  `C:/Coding/Projects/TUM/project_study_self/archive/old-model-2026-10-31/official/tools/graph.py` and `…/literature/notes`.
- **A row 99.** `agent/备忘.md:78` describes the polish agent, the spec moved in `9b33b6e`, and the memo is the owner's
  (OWNER.md row 9).
- **L rows 44-46.** `database/session_log.md:3` reads "One section per session, appended at the end". Line 148 is under
  "## 2026-11-07 merge …" (:145), line 169 is under "## 2026-11-07 repairs after the merge …" (:165), and line 197 is
  under "## 2026-11-08 the last scans …" (:195), as the rows say. `archive/before-cloud-merge-2026-11-07` is not in the
  checkout, and it is not in `project_study_self/archive/` either (`ls`: no such file). The L rows claim only that it is
  outside this repository, which is true.

## 6. Other checks in HISTORY

- The line numbers left in HISTORY (§5, `HISTORY.md:102`) were re-read:
  - `agent/备忘.md:3` and `ui/备忘.md:3` both say "不是规范";
  - `database/session_log.md:3` is quoted in §5 above;
  - `.codex/README.md:5` names `agent/harness.gpt-luna.json`;
  - `sg_base.py:49` is `OUTSIDE = "sysgraph/process/"`;
  - `agent/备忘.md:17` and `:78` were verified in round 1.
- The row for `harness.gpt-luna` (`HISTORY.md:51`) cites `orchestration_cli_spec.md` §14, which holds gpt-luna at :426.
- HISTORY §5 still records `errors=1` (the then-missing W row) and "A 6, L 3" unexplained stale mentions. These are dated
  states that are now resolved (§1), so they are not a finding.

## 7. Purpose check: outdated files a future agent could still take for current

I found no unlabelled outdated file outside the owner's three, which OWNER.md already lists:

- **`agent/备忘.md` and `ui/备忘.md`** (OWNER row 9): partly outdated, unlabelled by the owner's rule. Both say "不是规范"
  at line 3. `agent/README.md:21`, `ui/README.md:3` and `AGENTS.md:23` say they are memos, not specifications.
- **`临时方向.md`** (OWNER row 10): its line 3 calls it "当前的工作方向", while its table "现状（2026-11-26…）" (:20) is
  superseded by its own 2026-12-18 list (:38-48). It is the one file most likely to mislead. Nothing points to it from
  `AGENTS.md` or `README.md` (`grep`: no match), and it waits on the owner.

Undated polish mentions in current agent docs: `git grep -i polish` over `agent/*_spec.md`, `.codex/README.md`,
`README.md` and `agent/prompts` leaves only `orchestration_cli_spec.md:166` (under the dated-record note of §6 "Build record", :164) and
:407-422 (inside §13 "No polish …", 2026-11-06). Every other hit carries a date, a superseded note or an old-case
qualifier.

## 8. Notes (not findings)

- The header of `archive/README.md` says "Every file under this folder is a removed part". The READMEs themselves are
  not removed parts. This is a wording nit with no effect on use.
- `9b13f82` (2026-11-15) differs from the spec's change date of 2026-11-12. The spec dates its changes by its change
  sections. Not verified further.

VERDICT: PASS

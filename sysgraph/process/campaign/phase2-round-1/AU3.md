verdict: FAIL (5 findings, all minor; no regression, no hard-limit breach)
hash: dfb761829a86f495

# Campaign phase 2, audit round 1: auditor AU3

Baseline: HEAD `fe4ac12` plus the uncommitted working tree. Scope: `campaign/NAMING.md`, the 9 new folder READMEs and the
root `README.md` rows, `campaign/HISTORY.md` and the N3 headers, `OWNER.md` rows 9-11, `cleanup/REGISTER.md`,
`defects/DEFECTS.md`, `AGENTS.md` Layout, Conventions and Checks. Read-only; nothing but this file was written in the repo.

## 1. Graph

`python sysgraph/tools/build.py --check` (also `--check --block A|L|W --stale`, all zero rows):
`nodes=5578 edges=26182 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=dfb761829a86f495`.
That is the baseline hash. `git status | md5sum` was the same before and after my runs.

## 2. What passed (with evidence)

- **Bodies unchanged.** `git diff --numstat -- archive sysgraph/process` gives 118 files, 0 deleted lines in every one
  except `cleanup/REGISTER.md` (6+/2-, the two row edits in §4 below). Every hunk is one insert at the top (`-0,0 +1,N`).
  The exceptions are explained. The construction audit reports `round-{1..4}/audit/A{C,F,S}.md` insert after line 3,
  because lines 1-2 are the verdict and the hash; `HISTORY.md:10-12` states this. `OWNER.md` appends rows at line 16.
  `DEFECTS.md` gets only a 4-line header.
- **Commits cited in the headers.** Every 7-8 hex token in the added lines (`git diff -U0 ... | grep ^+`) resolves to a
  commit whose date and subject match the header text: `18e1b56`, `47b7d29`, `5c94492`, `6231c76`, `6b07c54`, `77f99c4`,
  `84a726f`, `9b33b6e`, `9ba8385`, `a4a291d`, `cb9d112`, `ce1dc4b`, `d847bc6`, `fe4ac12`. The only other match, `20261102`,
  is a case date, not a hash. Two dates differ from the commit dates, and both headers disclose it:
  - `6b07c54` is dated 2026-11-07, while the polish stage ended on 2026-11-06. The header names both dates
    (`archive/polish-stage-2026-11-06/README.md:1-4`; the 2026-11-06 date is at `agent/orchestration_cli_spec.md:405`).
  - `a4a291d` is dated 2026-12-27, while its brief is dated 2026-12-26. The header says so.
- **Header sample (26 files).** For each file I checked the quoted title against its `# ` line, the stop date against git
  or LEDGER, and the "current instead" against the tree:
  - **archive:** `archive/polish-stage-2026-11-06/README.md`, `polish_agent_spec.md`, `archive/brand-marks-2026-12-27/README.md`.
    `git show --stat fe4ac12` shows the SVG move. `BrandMark` is at `apps/web/src/components/Brand.tsx:2`. No code
    references `logo-mark`.
  - **construction:** `round-1/construct/T-1b.md`, `round-1/convert/RULINGS-2b.md`, `round-1/review/TAKEOVER-3.md`,
    `round-2/audit/AC.md`, `round-3/fix/T.md`, `round-4/audit/AC.md`. `LEDGER.md` row "4 | MINORS" reads "Construction of
    round 1 closed.", and the rounds are dated 2026-12-25.
  - **defects:** `defects/BRIEF-VERIFY.md`, `V2-result.md`. `6231c76` appears 2 times in V2-result.md. LEDGER:91 holds
    "Every DEFECTS row carries its closing".
  - **maintenance:** `2026-12-26-defect-13`, `2026-12-26-defects-23-31`, `2026-12-27-defect-17`, `2026-12-27-codex-agents`,
    `2026-12-27-polish-leftovers`, `2026-12-27-unused-parts`. Each quoted title matches line 8 of its file, and
    `sysgraph_spec.md:329` is "## 5. Maintenance".
  - **campaign:** `round-1/W.md`, `round-2/AU2.md`, `round-4/AU3.md`, `BRIEF-AUDIT.md`. LEDGER:88-91 holds the rows
    "CAMPAIGN phase 1, round 1..4".
  - **live lists:** `LEDGER.md`, `DEFECTS.md`, `REGISTER.md`.
  - **partly historical:** `CHARTER.md`. `query.py:235` is `def mirrored`, whose docstring at :236 cites charter §7.
    `sg_out.py:490`, `selftest.py:1` and `sysgraph_spec.md:160, 165` are as stated.
  - **label removed:** `case_end2end/README.md`.
- **case_end2end/expected.** I re-ran the README's "Regenerating" commands into scratch with the `tax` interpreter. All 9
  files are byte-identical to the tree after CR stripping. The README has no history header (`git diff` shows none), and
  its table matches `eval_cn-hk_as_is.txt`: line 17 is `MISSING:owner_safe_harbour`, line 43 is
  `hk|company|final|* floor=8.25 ceiling=16.5`, and line 48 lists the pending items.
- **Stale archive paths that HISTORY §4 reported are now explained in the text.** `agent/retrieval_spec.md:63, 297`, the
  `.zh.md` at 61 and 295, and `agent/tools/textutil.py:2` now say the archive "is not in this repository".
  `database/session_log.md` is a dated log. The dated build records in current specs carry a superseded note:
  `agent/case_mcp_spec.md:170, 172` and `agent/orchestration_cli_spec.md:164`.
- **Folder READMEs and root rows.**
  - Folder contents and command claims checked: `.claude`, `agent` (`comm` against `git ls-files agent/tools`: no
    difference), `apps`, `database` (ignored items confirmed by `git check-ignore`), `optimization`, `rule`, `sysgraph`,
    `ui` and `validation`.
  - Root `README.md` and `AGENTS.md` rows:
    - `case_end2end_jp/` holds only `README.md`, `facts.json` and `prompt.md`;
    - each of the two `archive/` folders has a README, and `git grep` finds no `.py`, `.ts`, `.tsx`, `.json` or `.ps1`
      file reading `archive/polish` or `archive/brand`;
    - `sysgraph/sysgraph_spec.md` and `.zh.md` exist;
    - `test_check.py:2` says "four checks ... §7 items 1, 4, 8, 9", which matches the AGENTS Checks comment;
    - `make_codex.instruction` exists at `agent/tools/make_codex.py:23`.
  - `.codex/README.md` Run section now matches the code: `orchestrate_codex.py:104-116` has `front|run|status|call` and
    `--harness`, and `agent/harness.json:2` sets the default backend to `codex`, with qwen3.8-flash and qwen3.8-max for
    analysis and review_legal. This was the stale text that NAMING §4 reported.
- **NAMING sample.** The cited sources and Leave reasons I checked hold:
  - `run_codex.ps1:3` uses `Split-Path -Parent $PSScriptRoot`;
  - `export/export.py:30` holds `TABLES`;
  - `selftest.py` is cited at `sysgraph_spec.md:218` (§3.2) and `CHARTER.md:254`;
  - `case001` is in `front_agent_spec.md`, its `.zh.md`, `.claude/agents/front.md` and the tracked `.claude/agents.json`;
  - `BrandLoader.css` is the only Pascal-case sheet in `apps/web/src`;
  - `sysgraph/process/` is outside the graph (`sg_base.py:49`).
- **OWNER rows 9-11.**
  - Row 9: `agent/备忘.md:17` names `archive/old-model-2026-10-31`, and `:78` describes the polish agent.
  - Row 10: the `临时方向.md` table at :20 is dated 2026-11-26, and items 4 and 7 at :45 and :48 are recorded done on
    2026-12-19 and 2026-12-21.
  - Row 11: `goals.en.md` has "optimisation" at :21, 45 and 52, and "the database" at :58.
  - All three rows are true and leave the decision to the owner.
- **REGISTER.**
  - P7 is restored. `apps/api/server.py:57` has `OLD_NODE_AGENT = {"polish": "polish", ...}`, and it is used at :646.
    `RunPanel.tsx:29` has `polish: "Polish agent"`, `zh.ts:56` has "润色 Agent", and `Conversation.tsx:67` looks up
    `AGENT_LABEL[block.agent]`.
  - The Kept row now counts 13 run logs. `ls cases/CASE-20261102-a032c0/log/runs` gives polish 6, review_final 5 and
    review_final_legal 2 `.jsonl` files, each with an `.err` beside it.
- **DEFECTS.** Only the header was added, and it is consistent with the live-list wording of LEDGER and REGISTER.

## 3. Findings

**P2-1 (minor, HISTORY.md: stale line number).** `campaign/HISTORY.md:19` says `agent/tools/test_case_server.py:55`
checks that no identity has the removed polish tools. In the working tree that check is at `test_case_server.py:73`:
W's `remove_tree`/`checks` split added lines 31-54 (`git diff -- agent/tools/test_case_server.py`). The archived spec's
own header names no line number, so only HISTORY is affected. Fix: cite `:73`, or the check's name.

**P2-2 (minor, CHARTER header and HISTORY: stale line number).** `CHARTER.md:9` and `HISTORY.md:21` say the spec's
question table cites charter §9.2 at `sysgraph_spec.md:279`. Line 279 is text about `impact`. The table header
"| question (charter §9.2) |" is at `sysgraph_spec.md:281` (`grep -n "§9.2"`). Fix: cite `:281`.

**P2-3 (minor, N12 not met for `archive/`, not recorded).** `NAMING.md:25` (N12) says: "Every top-level folder git
tracks has a short `README.md`". `archive/` has none (`test -f archive/README.md`: no), although each of its two folders
has one. `NAMING.md:72` left the top-level README to N3. `HISTORY.md` neither adds one nor lists the gap, and the breaks
table in NAMING §2 does not carry it. A reader of `archive/` still learns what it is from `README.md` (row `archive/`)
and `AGENTS.md:25`, so the purpose risk is low. Fix: add `archive/README.md`, or record `archive/` as a Leave row in
NAMING §2 with its reason.

**P2-4 (minor, pre-existing; purpose check: an outdated statement in a current spec, unlabelled).**
`agent/case_mcp_spec.md:181` reads "`render_pdf`: open to the analysis identity and the program", and
`agent/case_mcp_spec.zh.md:179` says "分析身份和程序可调". The code disagrees:
- `case_server.py:1020-1021` refuses every identity but `front`, which the comment calls the program's identity
  ("render_pdf is the program's step");
- `test_case_server.py:73` asserts that no MCP identity is offered `render_pdf`;
- the same spec's own table at `:100` names only "the program (the orchestrator's render step)".

`git log -L181,181:agent/case_mcp_spec.md` dates the sentence to `6b07c54`. In that commit's code, too, the method
allowed only `polish` and `front`, never analysis (`git show 9b33b6e -- agent/tools/case_server.py`, the removed line
`if self.agent not in ("polish", "front")`). The section "Change (2026-11-06)" carries no superseded note, so a later
agent could cite it as current. Owner: block A. Fix: "open to the program only (the orchestrator's render step)", in en
and zh.

**P2-5 (minor, HISTORY.md: superseded text kept in the same cell).** The CHARTER row at `HISTORY.md:21` first says "§4
to §9 are still cited as the specification by the docstrings of `sysgraph/tools/*.py` (`build.py:1` §6, `sg_cand.py:1`
§7, `selftest.py:1` §6 and G1 of §9, `sg_out.py:464` §8 phase 3)". It then corrects this in "Update 2026-12-27 (T,
phase 2)": the docstrings now cite `sysgraph_spec.md`, and §4, §6 and §8 are no longer cited. The tree agrees with the
update. `grep -n -i charter` on `build.py` and `sg_cand.py` finds nothing, and `sg_out.py` cites the charter only at
:490 (§7). A reader who stops before the update gets the old state, which is the kind of misquote N3 exists to prevent.
Fix: drop or strike the superseded half and keep only the updated statement.

## 4. Notes (not findings)

- `campaign/BRIEF-AUDIT.md` is labelled historical (phase 1), but the coordinator reuses it for phase 2. Its header
  already points to `CAMPAIGN.md` §8 and §9 for phase 2, and the coordinator acknowledged this.
- `HISTORY.md` §5 records `errors=19` and `NAMING.md` §4 records the stale `.codex/README.md` lines and the AGENTS gaps.
  Both describe their writing time and have since been resolved (graph `errors=0`; .codex and AGENTS fixed, §2 above).
  They are dated working records, so they are acceptable as they are.
- Not verified: that `eval_cn-hk_bo_yes_ppt_no.txt` and `eval_cn-hk_safe_harbour_parent.txt` are identical for the
  legal reason NAMING gives (both regenerate identically, §2); whether each item of `rule/library_gaps.md` is still open,
  which HISTORY also marks as not verified.

VERDICT: FAIL (5 minor findings: P2-1 to P2-5)

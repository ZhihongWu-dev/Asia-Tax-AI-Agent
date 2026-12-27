verdict: FAIL (2 minor findings; every decision row is carried out as written; no upload)
hash: 4be6151c62573e06

# Owner-decision round 1: auditor AU3

**Baseline.** HEAD `4e5c69c` plus the uncommitted working tree.

**Scope.** I checked the decisions in `sysgraph/process/campaign/OWNER.md`, "Decisions (2026-12-27)", rows 1-11, and
their consequences. I also checked the header of the backup repository's `AGENTS.md`.

**Read-only.** I wrote nothing but this file in the repository and scratch files under my scratch folder. I did not
open `.env`, `key.md`, `database/.env` or anything under `.codex/runtime*`. I did not fetch, so no git refs changed.

## 1. Graph

`python sysgraph/tools/build.py --check`:
`nodes=5589 edges=26281 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=4be6151c62573e06`.
This is your hash.

`git status --short | md5sum` was the same before and after the run.

## 2. The eleven decisions, each against the tree

### Rows 1 and 11: done as written

The `goals.en.md` diff touches only these places:
- the spelling at :21, :45 and :52 ("optimization");
- principle 8 at :58 ("the library", "front, analysis and review agents (the polish agent was removed on 2026-11-06)");
- principle 10 is unchanged in en; in zh, 数据库 → 法规库;
- the three rows of §6 at :83-85.

The quotes at :13-14 are unchanged.

The claims in the new §6 rows hold:
- **11 jurisdictions:** `rule/STATUS.md` "Rules by jurisdiction" lists cn, hk, sg, id, vn, my, th, ae, jp, kr, in.
- **Relocation:** §4.11 of the optimization layer spec is dated 2026-12-19 (`optimization_layer_spec.md:324`).
  `relocate.py` was added in `4a0cdfd`, dated 2026-12-20. The only company exit rule is `cn.exit.company.liquidation`
  (D-cn-11 at `rule/decision.csv:206`); otherwise the flag `company_exit_not_covered` is set (`relocate.py:246`).
- **Exit tax:** the nine `<jur>.absent.individual.exit` records are in `database/decision.csv` (ae, cn, hk, id, in, my,
  sg, th, vn). `kr.exit.departure` is in `rule/rule.csv`.
- **The open list:** "Still to collect" matches `临时方向.md` item 6 ("仍缺：新加坡 s43(6)…").

`目标.md` was changed in the same way, in 6 lines. Line 3 of `goals.en.md` reads "This English text is the master
(since 2026-11-20)", as the row says.

### Row 2: done as written, locally only

All eight patches in `kit-patches/` are applied: `git apply -R --check` succeeds and the forward `--check` fails for
L-04, L-07, L-08, L-37, L-38, L-39, L-46 and L-57.
- Every target is an ignored kit file. `git status` shows no tracked `database/` file changed.
- The four modified `.patch` files differ from HEAD only in line endings (`git diff --ignore-cr-at-eol --stat` is
  empty). The new `kit-patches/.gitattributes` (`*.patch -text`) keeps them byte for byte.

**Nothing was uploaded, by the local evidence:**
- `upload.py:21` says the snapshot `database/.pulled/` is "written by pull.py and after every upload". Every file in it
  is dated 2026-11-20 19:25 (`ls --full-time`), so no upload ran after that date.
- That a network write never happened cannot be shown from the disk: not verified.
- `database/tools/__pycache__/pull.cpython-311.pyc` is dated 2026-12-27 18:03:57, so `pull.py` was run or imported
  today. Its remote calls are reads (`pull.py:80-85`, `GET /storage/v1/object/...`).

### Row 3: nothing done, as written

`find database apps/web -newer` the last audit file lists only the 16 patch targets and that `.pyc`. There is no new test
file.

### Row 4: done as written

`pull.py:28-30` (docstring), `load_owner` (:203-220) and the work-tree refusal (:359-360) do the following:
- the local `owner.py` is run;
- the remote's is only compared ("! the remote's tools/owner.py differs …");
- `--update` inside a git work tree needs `--to`.

### Row 5: done as written

- The kit's `AGENTS.md`, lines 32-36, end with "an agent working in the project's main repository does not run
  `upload.py` unless the project lead asks".
- The task sheet's step 10 says the same, in en (`collection_task_sheet.en.md:39`) and in zh (`采集任务单.md:37`,
  "主仓库里工作的智能体…不运行 `upload.py`").
- The repository's `AGENTS.md:59` says the split is intended.

### Row 6: done as written

`README.md` has one new paragraph. It names the files that hold the path:
- `.mcp.json`: 11 occurrences;
- `.claude/settings.json`: 2;
- `.claude/mcp/*.json`: 4 each;
- the front spec, en and zh: 1 each.

It also says `make_agents.py` regenerates `.claude/mcp`, `.claude/agents` and `agents.json`, which matches
`make_agents.py:6-7, 71-83`.

### Row 7: nothing done, as written

No file under `apps/web/` changed (`git status`).

### Row 8: done as written

- `panel.clear_blocks` (`panel.py:1227-1240`) removes the three agent blocks, their `.prev` copies, `briefing.md` and
  `briefing.sources.json`, then rebuilds the panel.
- `agent_node` calls it on both fallbacks (`orchestrate.py:869-876`, `node in ("analysis", "review_draft")`).
- `pack.carries_baseline` has its docstring updated.
- `rewrite_checks` (`test_orchestrate.py:196`, called at :341) holds 5 checks.
- Orchestration spec §9.6, rows `analysis` and `review_draft`, describe the change in en and zh.

### Row 9: done as written

- `agent/备忘.md` gets +2 lines and `ui/备忘.md` +5. Both are inserts at the top only, so the bodies are unchanged.
- Their pointers are true: the polish spec is in `archive/polish-stage-2026-11-06/`, and orchestration spec §8 is the
  web host (`orchestration_cli_spec.md:176`).

### Row 10: done as written

- One blockquote was inserted above the table, between the heading at `临时方向.md:20` and the table.
- Its claim holds: items 1-6 say "2026-12-19 完成" and item 7 says "2026-12-21 完成" (`临时方向.md:43-49`).

## 3. Records and conventions

- **DEFECTS row 55** (`DEFECTS.md:70`) is true: "decided 2026-12-27 (option 2): the fallback removes the copied blocks
  and the draft first (`panel.clear_blocks`; 5 checks …)".
- **HISTORY.md §3** has three updates (`ui/备忘.md` lines 1-4; the `临时方向.md` line; goals rows 1 and 11), and all three
  are true.
- **`AGENTS.md:56` is true.**
  - "change only with the owner's consent (`goals.en.md` §7)": `goals.en.md:92` reads "This file changes only with the
    user's consent".
  - "updated on 2026-12-27 by the owner's delegated decision (OWNER.md row 1)" and the memo sentence (row 9) also match.
- **`AGENTS.md:59` is true** (row 5, above).
- **LEDGER** has no row for this decision round (`git diff` of `LEDGER.md` is empty). Nothing in it became false that I
  found.
- **REGISTER:** see F2.

## 4. Graph rows changed today

**L (114 edges changed, 1 new).**
- The new edge, `pull.py::main` reads `database/.pulled/`: its note cites lines 163-165, 196 and 367, and all three are
  as stated.
- In a sample of changed notes every line reference is right:
  - `upload.py` :70, 549, 602, 678, 695, 700, 701, 309-311, 444, 733-749;
  - `pull.py` :80, 85, 234, 273-286, 312;
  - kit `AGENTS.md` :55 and :58;
  - task sheet :211.

**W (27 edges: 23 requotes, 4 notes; nodes).** The four notes are true:
- the memos' header, dated 2026-12-27;
- the goals' master rule, stated by its first paragraph;
- 目标.md changed with goals.en.md.

The changed `req` nodes quote the new goals text.

**R.** It re-signed the 11 goals edges. The record is `phase2-round-1/R.md`, "Addendum 2". The addendum's remark that
the absence list "names cn/hk/sg/th only" describes goals.en.md before W's later change; the row now names nine
jurisdictions. The addendum is dated by its hash `5c16acd9…`, so this is not a finding.

**A.** Its five changed edges have true quotes, and the `clear_blocks` edge is new and true. Three notes keep stale line
numbers; see F1.

## 5. The backup repository's `AGENTS.md` (outside the repository)

`C:\Coding\Projects\TUM\project_study_self\AGENTS.md` was modified 2026-12-27 18:00:39 and has 54 lines.

**The rest is unchanged.** From "## The project" to the end, the file is byte-identical, CR stripped, to the text of that
file as it stood at the start of this session. `diff`: identical. Line 1 `# AGENTS.md` is kept.

**The header's claims:**
- **"Backup copy … as of 2026-11-07": true.**
  - The backup's `merge_guide.en.md` and `README.md` are identical to commit `31cb9a1` (2026-11-07 08:23, "Bring the
    README, AGENTS.md and merge guide up to the Codex executor").
  - Its top-level files are dated 2026-11-07 08:30. The exceptions are later: `database/` 2026-11-08, `archive/`
    2026-12-20, `cases/` 2026-12-27.
- **"The current project is …Asia-Tax-AI-Agent (branch `ui-shell` …)": true.** `git branch --show-current` gives
  `ui-shell`.
- **"…pushed to `LiZiheng`": not verified.** `ui-shell` has no upstream. The local `origin/LiZiheng` (`30c5bb6`,
  2026-11-03) is stale and contains neither HEAD nor `ec3525b`, and I did not fetch.
- **"the guide was superseded on `LiZiheng` (commit `ec3525b`)": in part.**
  - `ec3525b` (2026-11-17) renames `merge_guide.en.md` to `deploy_guide.en.md`, and it is an ancestor of HEAD.
  - The guide's later removal is `77f99c4` (2026-12-26, "AGENTS.md drops the deploy section"; `git log --
    deploy_guide.en.md`).
  - That `ec3525b` is on the remote `LiZiheng` is not verified, for the same reason.
- **"the cloud deployment is no longer maintained (owner, 2026-12-25)": verified from a file.**
  `sysgraph/schema/scope.csv:2` reads `scope.cloud-deployment,,not_maintained,2026-12-25`.

## 6. Findings

**F1 (minor, graph block A: stale line numbers in the notes of edges changed today).** The rows were requoted, but their
notes still give line numbers that do not match the files.

`sec:agent/retrieval_spec.md#14 --mirrors--> sec:goals.en.md#4.3`:
- The note says "rows 257-259 against goals.en.md:58, 59, 61".
- The rows for items 8, 9 and 11 are at `retrieval_spec.md:255-257` (`grep -n "§4.3 item 8"` gives 255; :257 is
  item 11).
- The goals lines are right.

`sec:…#9.6 --specifies--> orchestrate.py::asked_full`:
- The note says "the analysis notebooks (lines 700-702) and review.md (lines 698-699)".
- `asked_full` starts at `orchestrate.py:705`. review.md is read at :709-710 and the notebooks from :711. Lines 698-702
  belong to another function, the one with `impact.json`.

`sec:…#9.6 --specifies--> orchestrate.py::agent_node`:
- The note says "line 780", "lines 790-793" and "lines 794-797".
- `agent_node` starts at :782. `changes_since_review` is called at :801, and the light-intake sentence is at :804-808.

These numbers were already wrong at HEAD (`git show HEAD:agent/tools/orchestrate.py`: `asked_full` at 705, `agent_node`
at 782). `build.py` checks quotes, not notes.

Fix: renumber, or use anchors as the other blocks now do.

**F2 (minor, purpose check: records still show decided owner questions as open).** Only DEFECTS row 55 was updated.
- **DEFECTS rows 4, 8, 14, 37, 39, 46 and 57** (`DEFECTS.md:19, 23, 29, 52, 54, 61, 72`) still close with "**Owner
  decision** (`campaign/OWNER.md` row …)" and describe the open question.
  - Row 14 still gives the state of the goals as "5 jurisdictions, polish agent, relocation "in progress"". That text
    has been replaced in `goals.en.md:58, 83-84`.
  - Rows 4, 37, 46 and 57 say the change "is written as" a patch, but the patches are now applied locally (§2, row 2).
  - Rows 8 and 39 do not name the new patches L-08 and L-39.
- **REGISTER, Kept row `Owners.groups`** (`REGISTER.md:68`) says "removal written as … L-46 …, waiting for the owner
  (`campaign/OWNER.md` row 2)". L-46 is applied: the reverse check passes, and `def groups(self, table, rows)` is gone
  from `database/tools/owner.py`. The part is removed locally. It stays in the bucket's kit until the owner's upload.

A later agent reading these rows would take the questions as still open.

Fix:
- add the decision and its state to each row, e.g. "decided 2026-12-27 (OWNER row 2): applied locally, upload waits
  for the owner";
- move the REGISTER row out of Kept, noting that the bucket copy waits for the upload.

## 7. Notes (not findings)

- `database/tools/__pycache__/pull.cpython-311.pyc` (2026-12-27 18:03:57) was left by today's run. It is a cleaners'
  item.
- The header of `OWNER.md` (line 3, "nothing in this list is changed until the owner decides") now sits above a
  "Decisions" section. It is consistent as written.

VERDICT: FAIL (2 minor findings: F1 graph block A notes, F2 DEFECTS/REGISTER rows still open after the decisions)

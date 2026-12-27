verdict: FINDINGS (2)
hash: 4be6151c62573e06

# Owner-decision round 1: auditor AU1 (rows 1-11 of `OWNER.md`, "Decisions (2026-12-27)")

## Scope and method

- **Tracked files:** `git diff 4e5c69c` of `goals.en.md`, `目标.md`, `AGENTS.md`, `README.md`, `临时方向.md`, `agent/备忘.md`, `ui/备忘.md` and `agent/orchestration_cli_spec.md` (+ `.zh.md`).
- **Git-ignored kit texts:** read directly, and compared with `kit-patches/L-08*` and `L-39*`. These are `database/kit_root/AGENTS.md`, `collection_task_sheet.en.md`, `采集任务单.md`, `database_spec.en.md` §4.5 and `数据库规范.md`.
- **What I wrote:** only this file and scratch.
- **Graph check:** the hash above is the one `python sysgraph/tools/build.py --check` printed, with `errors=0 warnings=0`.

## (1) Goals: only current-state statements changed, each true and dated

**What changed.**
- `goals.en.md` and `目标.md` changed in three places:
  - §6, the current-state column of three rows (jurisdictions, relocation, exit tax);
  - principle 8 (the polish agent removed; "the library");
  - the spelling "optimization" (`goals.en.md:21`, `:45`, `:52`), plus 数据库→法规库 in `目标.md` (`:35`, `:56`, `:58`).
- No `>` quote line changed in either file, so the supervisor's verbatim quotes are untouched (`goals.en.md:9-15`, `目标.md:7-13`). "database" in the quotes stays.
- The goals themselves (§2, §4 principles 1-7 and 9-11, §5, §7) are unchanged.
- Principle 8 changes only its description of the agent layer, with a date. Rows 1 and 11 of `OWNER.md` authorise exactly these changes. `goals.en.md:92` requires the user's consent, and the owner delegated it ("不是你代我决定嘛？…").

**Each changed statement is true:**

| Statement | Evidence |
|---|---|
| 11 jurisdictions (2026-12-27, `rule/STATUS.md`) | `rule/STATUS.md` "Rules by jurisdiction" has 11 rows: cn hk sg id vn my th ae jp kr in |
| The polish agent was removed 2026-11-06 | `archive/polish-stage-2026-11-06/` holds its spec; `make_agents.py:19` "2026-11-06: no polish agent" |
| Relocation of the paying company is built (2026-12-19, spec §4.11, `relocate.py`) | Spec heading `optimization/optimization_layer_spec.md:324` "### 4.11 Relocating the paying company (2026-12-19)"; `relocate.py` was added in `4a0cdfd` (2026-12-20, "Relocation routes: individual moves, company relocation, real-structure cases") |
| Company exit cell for the Mainland only (D-cn-11); elsewhere `company_exit_not_covered` | `rule/rule.csv` has one `cn|company|exit|*` rule and no other company exit cell; `rule/decision.csv:206` is D-cn-11; `relocate.py:246` appends `company_exit_not_covered`; spec `:328` |
| Each other jurisdiction tried; rows compared per 100 of pre-tax profit | Spec §4.11 "The company there" and "Comparison basis" |
| Still to collect: s43(6), pioneer, small-profit, 15% high-tech, UAE free zone (`临时方向.md` item 6) | `临时方向.md:49`, "仍缺：新加坡 s43(6)、中国小型微利、高新 15%、阿联酋合格自由区、新加坡先锋企业等优惠待采集" |
| Individual exit: Japan and Korea in the rule layer; Korea `kr.exit.departure` since 2026-12-20 (`4a0cdfd`) | `rule/rule.csv` has `jp|individual|exit|*` (2 rules) and `kr|individual|exit|*` (1 rule, `:453`); `git show 4a0cdfd -- rule/rule.csv` adds `kr.exit.departure` |
| The other nine jurisdictions have `<jur>.absent.individual.exit` | `database/decision.csv` has 9 such rows: cn hk sg th ae in my vn id |

**Dated:** every new statement carries a date or a commit, except the nine absence records (F2).

**English and Chinese match:**
- The three rows of §6 and principle 8 match clause for clause.
- `目标.md:35` and `:58` now say 法规库, where the English already said "the library" (`goals.en.md:35`, `:60`). Parity is better than before.

## (2) Terms follow `GLOSSARY.md`

- The changed texts use "optimization" and "the library"; the Chinese uses 法规库, as in the agent specs (`git grep -l 法规库`: analysis, retrieval and review specs in `.zh.md`).
- `AGENTS.md` and `README.md` add no new term.
- **The glossary itself no longer matches the files (F1).**

## (3) Memo headers and the `临时方向.md` line

- **Bodies unchanged.** The diff of the three files only adds lines: 9 insertions, 0 deletions (`git diff --stat`, and no `-` body line).
- **`agent/备忘.md:1`:**
  - "the polish agent ('润色 Agent') was removed on 2026-11-06": true. The body still describes it at `:80` and `:83`.
  - "its spec is in `archive/polish-stage-2026-11-06/`": that folder holds `polish_agent_spec.md` and `.zh.md`.
  - "`archive/old-model-2026-10-31/` is not in this repository": `archive/` holds only `README.md`, `brand-marks-2026-12-27` and `polish-stage-2026-11-06`. The body cites it at `:19`.
  - The "Current instead" files exist, including `agent/README.md`.
- **`ui/备忘.md:1-4`:**
  - "the chat, the run panel and the report panel in `apps/web/`": `apps/web/src/components/` has `ChatMenu.tsx`, `RunPanel.tsx` and `ReportPanel.tsx`.
  - "`agent/orchestration_cli_spec.md` §8": that is "## 8. Web host" (`:176`).
- **The `临时方向.md` line** (above the 2026-11-26 table): "items 1 to 7 as done between 2026-12-19 and 2026-12-21". This is true. In "商定的做法（2026-12-18）", items 1-6 carry "2026-12-19 完成", item 6 also records 2026-12-20, and item 7 carries "2026-12-21 完成".

## (4) English and Chinese match in every changed spec or kit text

- **Orchestration spec, §9.6 rows `analysis` and `review_draft`** (en `:291-292`, zh `:289-290`): they match, including the dated note on the old behaviour. The code they name exists:
  - `panel.clear_blocks` at `agent/tools/panel.py:1227`;
  - its call at `agent/tools/orchestrate.py:873`.
- **L-39:** `git apply -R --check` on the patch succeeds, so the patch is in the working files. The added sentence says the same in the English task sheet (step 10, `:39`) and the Chinese one (第 10 步, `:37`). `database/kit_root/AGENTS.md:36-37` carries it in English. That file has no Chinese copy: `kit_root/CLAUDE.md` is a 5-line pointer to `@AGENTS.md`.
- **L-08:** `git apply -R --check` succeeds. The two added sentences of §4.5 say the same in `database_spec.en.md` and `数据库规范.md`. `pull.py` does what they say:
  - it uses `load_owner` on this folder's `owner.py` and only compares the remote's, printing the line counts (`database/tools/pull.py:203-217`);
  - `git_work_tree` (`:225`) leads to a refusal without `--to` (`:359-361`).
- **`AGENTS.md:56` and `:59`:** these lines are true.
  - The goals change only with consent (`goals.en.md:92`).
  - The memo headers are dated (above).
  - The kit's own instructions are "its `AGENTS.md` and task sheet step 10" (`kit_root/AGENTS.md:33-37`, task sheet `:39`).

## (5) README's interpreter-path line

`README.md:36` names these holders:
- `.mcp.json`;
- `.claude/settings.json` (the hooks);
- `.claude/mcp/*.json`;
- the front agent's prompt in `agent/front_agent_spec.md` (+ `.zh.md`).

`git grep -l "Anaconda/envs/tax/python.exe"` confirms that each of them holds the path, and that `.claude/agents/front.md` and `.claude/agents.json` hold it too.

`make_agents.py` does what the line says:
- it reads `.mcp.json` (`:71`) and writes `.claude/mcp/<name>.json` (`:75`);
- it writes `.claude/agents/<name>.md` from the specs (`:19`, `:80`) and `.claude/agents.json` (`:83-84`);
- it does not read or write `.claude/settings.json`, and the line says to edit that file by hand.

The line is true.

**Not a finding:** the path also appears in documentation examples that no program reads:
- the `.mcp.json` sample of `agent/case_mcp_spec.md:152-158` (+ zh);
- the start command at `agent/orchestration_cli_spec.md:178` (+ zh);
- `apps/README.md:18`;
- sysgraph records.

On another machine they would show the old path but change nothing. The supervisor may want to add "(and in examples in the specs and `apps/README.md`)".

## Findings

**F1 (glossary, stale after rows 1 and 11).** `GLOSSARY.md` still describes the goals before the change:
- **`:11-12`:** "`optimisation` appears only in the owner's `goals.en.md`". `goals.en.md` no longer contains it. `git grep -i optimisation` outside `sysgraph/process` finds it only in the sysgraph W block data.
- **`:64`, "library" row:** it lists `goals.en.md:58` as a place that says "the database". Line 58 now says "the library holds official originals".
- **`:150-151`, §10:** both "Align or keep" items are still listed as open, but `OWNER.md` row 11 decided them and `goals.en.md` was aligned.
- **Suggested fix:** correct the three places and mark §10's two items "decided 2026-12-27, `OWNER.md` row 11, aligned".
- **Related observation, not counted separately:** four nodes in `sysgraph/blocks/W/nodes.jsonl` (`req:goals.en.md#1.2-1`, `#1.2-5`, `#4-2`, `#4-6`) still have "optimisation" in their `label` or in a `state_basis` that quotes `goals.en.md`. For example, `#1.2-5` has "goals.en.md principle 2: 'The optimisation is exact…'". That quote no longer matches the file. Their `ev` quotes were updated, which is why the graph check passes, but `--check` does not read `state_basis`.

**F2 (goals, statement not dated).** The exit-tax row says "the other nine jurisdictions have absence records for an individual's exit (`database/decision.csv`, `<jur>.absent.individual.exit`)" with no date (`goals.en.md:85`, `目标.md:83`).
- **Why a date matters here:** the row's status column says "Built 2026-11-02", which belongs to Japan's rule. The records are of different ages:
  - `git log -S` dates `cn` and `th` to `3401499` (2026-11-04);
  - it dates `my` and `id` to `6231c76` (2026-12-25).
- **Suggested fix:** date it as checked, like the jurisdiction row: "(2026-12-27, `database/decision.csv`)". Apply it in both languages.

Scratch emptied at the end of this audit.

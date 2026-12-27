# Campaign 2026-12-27: bring the system to "no significant problem, waiting for the owner"

Supervisor: the main session, acting for the owner. Written 2026-12-27 at commit `5c94492` (branch `ui-shell`).
Every agent of the campaign reads this file to the end before doing anything and re-opens the part it needs instead of
trusting its memory of it. Where a message and this file differ, this file applies. Where it is silent, unclear or wrong,
say so in your report: the supervisor decides and amends it here (§12, dated).

## 1. The owner's order (2026-12-27), and the stop condition

The owner asked the supervisor to lead five working agents and three auditors until the system has no significant
problem left and waits for the owner's next design and development instructions; then three agents bring every file,
name and term of the system into one consistent standard and mark archived and historical material in detail (so that
later agents do not cite a wrong history); two agents keep the project's temporary caches clean (this project only).

**Done** means all of these hold at the same time:

1. Every row of `sysgraph/process/defects/DEFECTS.md` is marked **Fixed** (with the date and what changed), or closed
   with a recorded reason: **By design**, **Out of scope** (owner, 2026-12-25: cloud deployment and sign-in are not
   maintained), or **Owner decision** (listed in `OWNER.md` of this folder with the question, the options and the
   evidence). Nothing is closed by silence.
2. The full checks pass (§6), the system graph builds twice with an equal hash, 0 errors, 0 warnings, 0 open candidates,
   0 uncountersigned; selftest passes.
3. The three auditors give PASS on the same round, on the fixes (phase 1) and again on the normalisation (phase 2).
4. Everything is committed and pushed to `origin LiZiheng` (§8). `git status` is clean.

## 2. The two supreme rules

They bind the supervisor and every agent. The owner's words, verbatim:

> **至高规定一：先检验条件，再提决策**
> 当你提出逻辑时：条件N→决策R。你必须对条件N进行存在性和充分性检验（思考或根据数据研究），这决定了R需不需要因为N存在或N本身存不存在，也决定了你这条逻辑的必要性。
>
> **至高规定二：先读原记录，不凭记忆**
> 一切涉及引用或基于历史记录、历史数据、或当前规则、设计等一切存在于环境中但不属于你原生自带的知识的回答或工作，严禁依赖记忆，禁止使用记忆或上下文进行，必须查到并阅读了原记录或原数据后再进行
>
> 也就是说，要求、文献、数据、此前的决定，都要读到原件再用。记忆、摘要、之前的输出、子代理的汇报只当线索；查数要写明口径和出处；找不到原记录就说“未核实”。

In this campaign:

- **Rule 1.** A defect row, a brief, a register entry or another agent's report is a lead. Before you fix, open the code or
  text it points to and confirm the defect is there now and that your change is needed and sufficient. If it is not there
  any more, say so with the evidence and close it as such; do not "fix" what is not broken.
- **Rule 2.** Every claim in a report names the file and line (or the command and its output) it rests on. "Not verified"
  is an allowed answer; a guess is not.

## 3. Hard limits (the owner's standing rules; they override any brief)

- Never open, print, copy or commit `.env`, `key.md`, `database/.env` or anything under `.codex/runtime/` or
  `.codex/claude-runtime/`. Never put a key value in a file, log or report.
- `database/tools/upload.py` never runs. Nothing is uploaded to Supabase. The kit files under `database/tools/` that git
  ignores (`.gitignore:84`; tracked there are only `dbsource.py`, `find.py`, `mcp_server.py`, `test_mcp_server.py`) reach
  the collectors only through an upload the owner approves: **do not edit them**. For a defect in a kit file, write the
  proposed change as a patch under `sysgraph/process/campaign/kit-patches/` and list it in `OWNER.md`.
- Law content is not code: `rule/*.csv`, `database/*.csv`, `optimization/*.csv`, `export/mapping.csv` and the specs'
  legal positions are not changed to make a test pass. A number, rate, condition or citation that looks wrong goes to
  `OWNER.md` with the evidence. Generated library files (`clause.csv`, `files.csv`, `text/`, `database.sqlite`,
  `STATUS.md` under `database/`) are never edited by hand.
- Cloud deployment and sign-in/registration are not maintained (owner, 2026-12-25): leave that code in place, do not fix it.
- The goals documents (`goals.en.md`, `目标.md`) are the owner's: propose changes in `OWNER.md`, do not edit them.
- No Baidu components. English for authored text; a spec change updates the English master and its `.zh.md` together.
- Stop only processes you started. No end-to-end LLM case runs (they cost the owner money and hours) unless the
  supervisor asks for one. Never push to `main`; only the supervisor commits and pushes (§8).
- Unused parts: a part that does no harm but serves no one is recorded in `sysgraph/process/cleanup/REGISTER.md` with the
  evidence, then removed or archived (owner, 2026-12-27). A part with a consumer outside code is recorded and kept.
- Temporary files: each agent keeps its scratch under the session scratchpad
  `C:/Users/L8770/AppData/Local/Temp/claude/f85b62f735f29ba8/00bebc49-e04d-4a3e-b33b-70107585aae2/scratchpad/campaign/<your id>/`
  and empties it when its task ends.

## 4. Roster and ownership

| Id | Role | Edits |
|---|---|---|
| T | worker (the graph's toolsmith) | `sysgraph/tools/`, and for this campaign the UI code `apps/web/` for the items given to it (§5); W keeps the graph rows of `apps/`, T sends W a change note for each changed file |
| L | worker (library) | `database/` (tracked files only, §3), `export/`, `.cache/` |
| R | worker (rule and optimisation) | `rule/`, `optimization/`, `validation/` |
| A | worker (agents) | `agent/`, `.claude/`, `.codex/` (not `runtime/`), `.mcp.json` |
| W | worker (web host and root) | `apps/api/`, `case_end2end*/`, `ui/`, root files (README.md, AGENTS.md, requirements.txt, .gitignore, THIRD_PARTY_NOTICES, …) except the goals documents |
| AU1 | auditor | read-only; audits L and T |
| AU2 | auditor | read-only; audits R and A |
| AU3 | auditor | read-only; audits W, the cross-file consistency (spec vs code vs README vs AGENTS.md) and the graph |
| N1 | normaliser (phase 2) | terminology and naming in text: specs, READMEs, docstrings, UI strings, comments |
| N2 | normaliser (phase 2) | files and layout: file and folder names, folder READMEs, stray or duplicate files |
| N3 | normaliser (phase 2) | archived and historical material: headers that say what it is, when it stopped being current and what replaced it |
| K1 | cleaner | caches inside the repository (§7) |
| K2 | cleaner | this project's temporary folders outside the repository (§7) |

A file is edited only by the agent that owns its path. A change another agent's file needs is asked for in your report
(the supervisor routes it). The graph's curated rows of a block are edited only by that block's worker (as in
`sysgraph/process/CHARTER.md` §5 and `sysgraph/sysgraph_spec.md` §5), and cross-block edges are countersigned.

## 5. Phase 1: the work list

Read each row in `DEFECTS.md` (and its evidence in `defects/V*-result.md` or the ledger) before you start it. Numbers are
the defect numbers.

| Worker | Items |
|---|---|
| R | 17 (rest: §7 item 1 precondition, item 8 interest_cap / fine bounds / total_N, item 9 diff.json: add each check with a tampered-copy test, or correct the spec where the check would be wrong), 19 and 64, 20, 21, 22 (move the generator of `validation/program_results.json` into `validation/`: the scripts `program_results.py` and `assemble_program.py` in the scratchpad root are the sources, read them and the note in `validation/`), 35, 36, 48, 61 (doc drift only; rule.csv is law content), and the test-output hygiene of `check.py --tests` (it leaves 45 product folders under `optimization/products/`) |
| A | 24, 25, 26, 28, 33 (rest), 50, 51, 52, 54, 55, 59, 62, 66 |
| L | 2, 5, 6, 7, 9 (rest), 38, 53, 58, 60, 63; kit items 4, 8, 37, 39, 57 and `Owners.groups` as patches only (§3) |
| W | 11, 14 (to `OWNER.md`), 15, 16, 29 (without opening any secret), 43, 44, 45, and the scope rows 1, 12, 30 (close as Out of scope with the owner's rule; fix only what is documentation of maintained parts) |
| T | 40, 41 (the UI parts), 42, 65; graph tooling support for the other workers on request |

A row may turn out to belong to another worker: say so, do not edit outside your paths. For every item record in your
round report: verified-now (yes/no, with evidence), change (files, what), tests run and their result, graph rows
changed, and the DEFECTS.md marking you propose. The supervisor writes the markings into `DEFECTS.md` and the ledger.

**Graph upkeep.** After your code changes, bring your block's curated layer in line (`sysgraph/sysgraph_spec.md` §5.1,
§5.2) and finish at `python sysgraph/tools/build.py --check --block <yours>` with 0 errors and 0 open candidates of yours.
Only `--check`; the plain build and selftest are the supervisor's.

## 6. Checks

Each worker runs the checks of its area after its changes (from `AGENTS.md`, section Checks):

- R: `python rule/tools/build.py --root rule --db database`, `python rule/tools/test_mcp_server.py`,
  `python optimization/tools/test_mcp_server.py`, `python optimization/tools/check.py --products <a test product dir>`.
  **Not** `check.py --tests` / `--counterfactual` (about 100 minutes, and parallel runs collide in
  `optimization/products/`): the supervisor runs them once per round in the background.
- A: `python agent/tools/test_case_server.py`, `python agent/tools/test_orchestrate.py`, `python agent/tools/test_codex.py`.
- L: `python database/tools/test_mcp_server.py --root database`.
- W and T: `cd apps/web && npm run build` (not `npm ci` unless dependencies changed), a syntax check of `apps/api`.
- Environment: `C:/Coding/Anaconda/envs/tax/python.exe -X utf8`, with `PYTHONDONTWRITEBYTECODE=1` and `tax_db=folder`.

## 7. Cleaners

Run by the supervisor at the end of each round, never while a check runs. They delete only what is listed here, list
what they deleted (path and size), and never open file contents.

- **K1 (inside the repository):** `__pycache__/` folders and `*.pyc`; the test product folders `optimization/products/test-*`
  once the round's checks are done; `apps/web/dist` is **not** deleted (the host serves it); nothing under `cases/`
  except a test case left by a test (the name starts with `CASE-CODEX-NATIVE-` or another prefix a test documents),
  nothing tracked by git, nothing under `.codex/`.
- **K2 (outside the repository):** in `%TEMP%` only the folders this project's tests create (`taxcase-*`, `taxorch-*`,
  and others a test of this repository documents by name); in the session scratchpad the `campaign/<id>/` folders of
  agents whose task ended. Keep in the scratchpad root: `sysgraph/`, `rules.txt`, `supervisor-notes.md`, and the root
  `*.py` scripts until R has moved the generator (§5). Nothing of other projects or other sessions.

## 8. Rounds, audit and commits

1. Workers fix their items and write `sysgraph/process/campaign/round-<n>/<id>.md`.
2. The supervisor builds the graph, runs the long checks, records the ledger row.
3. The auditors audit independently, read-only: each gets the diff of its workers and the defect evidence, not the
   workers' conclusions. Per item: PASS or FINDING (what, where, evidence). Report in `round-<n>/<auditor>.md`.
4. Findings go back to the workers; repeat until all three auditors PASS in one round.
5. The supervisor commits each audited round and pushes `ui-shell:LiZiheng` (the owner's authorisation of 2026-12-27:
   no more asking between steps). The cleaners run.
6. Phase 2 (normalisers) follows the same loop, then the final audit, commit and the report to the owner.

## 9. Phase 2: normalisation (after phase 1 is audited)

- N1: one glossary (`sysgraph/process/campaign/GLOSSARY.md`) of the system's terms as the code and specs use them now;
  every authored text brought in line with it. Verbatim law quotes are not touched; client-facing strings keep their
  meaning; the Chinese files follow their English masters.
- N2: names of files and folders against one convention, recorded in `sysgraph/process/campaign/NAMING.md`; a rename is
  done only when every reference (code, specs, tests, the graph) changes with it and the checks pass, otherwise it is
  recorded and left. Every top folder has a short README saying what it is.
- N3: every archived or historical file (`archive/`, superseded specs, the construction records under
  `sysgraph/process/`, old case material, memos) gets a header: what it is, the date it stopped being current, what is
  current instead, and "do not cite as the current design". Recorded in `sysgraph/process/campaign/HISTORY.md`.
- Normalisers edit through the owner of each path (§4): they write their changes as a list per worker, or, when the
  supervisor assigns it, edit directly and tell the owner for the graph rows.

## 10. Health of the loop

- An agent stuck on one item for long reports it and moves on; the supervisor decides.
- Disagreement between a worker and an auditor is settled by the supervisor from the original record.
- Each round's report says what was left and why.

## 11. Files of this folder

`CAMPAIGN.md` (this file), `OWNER.md` (questions for the owner), `kit-patches/`, `round-<n>/`, and in phase 2
`GLOSSARY.md`, `NAMING.md`, `HISTORY.md`.

## 12. Amendments

- **2026-12-27, the golden row `exit_jp.best`.** After R made the move.csv precondition run (defect 17), the row failed
  on an exact tie (both routes 5 / 5, equal on every ranking key) because renumbered edges changed which equal label the
  search kept. The spec's own notes of 2026-11-11 and 2026-11-12 record that this row's expected path was chosen from such
  a tie, and the owner's practice was to update it with a dated note. The supervisor decided, for the owner: equal labels
  are kept deterministically, and the spec says so with a dated note. After AU2's round-3 finding R-4 the key is: fewest
  moves over the whole path first (do not ask the client to keep more than needed, the lesson of 2026-11-12), then the
  path, then per hop fewer moves in move.csv order with numeric arguments, then restructuring. With it the row's original
  expectation (the Singapore route, `5 5`) holds again, and `optimization/optimization_test.csv` is unchanged from HEAD.
- **2026-12-27, reports the session may not write.** The session's permission check refused the supervisor writing an
  auditor's report file for it (and once refused the auditor's own write). An auditor's report then stays in its
  hand-back and is summarised in the ledger; the supervisor does not write it in the auditor's name.

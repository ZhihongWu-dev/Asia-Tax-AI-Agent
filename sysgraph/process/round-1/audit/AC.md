verdict: FAIL
hash: 9092a0a4e80f5caa

> **Historical record.** A working paper of the system graph's construction, the audit of round 1: "Audit AC
> (completeness), round 1". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit AC (completeness), round 1

Auditor AC, independent of the builders. Contract: `sysgraph/process/CHARTER.md` (read in full), rulings S115 to S127
(`sysgraph/process/round-1/review/RULINGS-3.md`), brief `sysgraph/process/round-1/audit/BRIEF-AUDIT.md` (parts "For
every auditor" and "AC"). Seed 4101 throughout. Repository HEAD 6231c76. I changed nothing outside these two files, ran
none of the system's programs, opened no secret file, and wrote nothing to git.

The build: `python sysgraph/tools/build.py --check` printed, at the start and again at the end of the audit,
`nodes=5521 edges=25177 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=9092a0a4e80f5caa`,
with every block's row at 0.

## Gates

| Gate | Result | In one line |
|---|---|---|
| G0 (my lens) | PASS | `git status --short` shows only `?? sysgraph/`, at the start and at the end |
| G2 | PASS | 981 universe files, 0 uncovered, 0 covered twice; 33 local files all exist; 0 file nodes without a role |
| G5 | PASS | 0 open candidates; 20 of 159 dismissals sampled, all 20 sound |
| G6 | PASS | build check holds; 5 test/spec files checked by hand, all have true targets |
| G9 files | **FAIL** | 28 of 32 files show no missing §7 relation: 87.5 %, below the 90 % the gate asks; none lacks a `generates`, `tests` or file-level `specifies` |
| G9 paths | PASS | all 7 paths hold leg by leg with stations; every printed walk is the mechanism in the originals |
| G11 (my lens) | PASS | every coverage and candidate number of `STATUS.md` I recounted matches |

Findings: 1 major (AC-R1-01, the G9 files threshold), 3 minor (AC-R1-02 to 04, the four files behind it). No blocker.
The verdict depends on all four files: without any one of them the ratio would be 29/32 = 90.6 % and G9 files
would pass. So each of them is stated below with the condition I checked.

## G0

`git status --short` printed only `?? sysgraph/` (start and end of the audit); `git rev-parse --short HEAD` = 6231c76.

## G2: coverage

Method: `git ls-files -co --exclude-standard` = 1059 lines; less the 78 under `sysgraph/process/` = 981 (the universe,
charter §6). My own read-only script matched each file against the file nodes of `sysgraph/out/nodes.csv` and the
member globs of the set nodes.

- Covered by a file node: 300 (of 333 file nodes; the other 33 are local files). Covered as a set member: 681 (brand 4,
  `case_end2end/documents/S*` 16, `case_end2end/documents/real/*` 5, `database/ocr` 18, `database/raw` 319,
  `database/text` 319). Uncovered: 0. Covered twice: 0.
- File nodes by `tracked`: yes 235, new 65, no 33. All 33 declared local files exist on disk (I tested `.env` and
  `key.md` for existence only, never opened them); each has a file node; none is also in the universe.
- File nodes without a role: 0.
- The 6 sets are homogeneous: `database/raw` holds law originals (pdf, html, json, xml, one xls form, one doc);
  `text` and `ocr` hold txt; no code, spec, prompt, config or table sits in a set.
- Git-ignored runtime items (`database/.pulled/`, `database/.clause_before.csv`, `apps/web/tsconfig.tsbuildinfo`,
  `.cache/`, `export/out/`) are `pat` nodes, as charter §6 asks.

## G5: reconciliation

`query.py candidates` lists 0 open candidates; `build.py --check` says `open_candidates=0`.
`query.py sample --what dismissals --n 20 --seed 4101 --spread` gave 20 of the 159 dismissals
(`blocks/<B>/dismissed.jsonl` line numbers): A:27, A:70, A:81, L:24, L:40, R:12, R:7, T:1, W:3, A:43, A:69, A:75,
L:6, L:41, R:16, R:6, T:8, W:1, A:7, A:71. I opened the code at each. All 20 reasons are true, among them:
`agent/tools/orchestrate.py:424-435` (keep_reviewed, with the pattern edges); `agent/tools/harness.py:53-68` with
`agent/harness.json` (env_key); `agent/tools/test_codex.py:21,45,117,195-196` (unittest);
`database/samples/slicers-2026-10-23/run_slicers.py:11,55-56,62`; `database/tools/slicers/_template.py:1` with
`database/tools/build.py:1627,1631,1639`; `git grep` finds only the definitions of `clause_label`
(`rule/tools/common.py:372`) and `role_label` (`optimization/tools/optimize.py:1503`); `sysgraph/tools/sg_base.py:25,36-39`;
`apps/web/src/worldMap.ts:5,33` with `apps/web/package.json:22`; `apps/web/src/components/AuthPage.tsx:14,55-70`;
`agent/tools/test_case_server.py:34-36,89`; `agent/tools/codex_mcp.py:99-101`; `database/viewer/server.py:15,132,160-168`;
`agent/tools/orchestrate_codex.py:23-27`. Wrong dismissals: 0 of 20.

## G6: tests and specs

The build check holds (it would report a test file or spec without targets). By hand, 5 files: 
`validation/build_hand_calculation.py` (tests `optimization/tools/optimize.py` and `relocate.py`, true by its imports
and calls); `case_end2end/expected/eval_hk-sg_onward.txt` (expects `cmd:rule/tools/eval.py`, generated by that
command, true); `agent/case_mcp_spec.md` (72 `specifies`); `goals.en.md` (6 `specifies`; `translates` to `目标.md`,
the direction `goals.en.md:3` states); `database/database_mcp_spec.en.md` (18 `specifies`); also
`rule/rule_mcp_spec.md` (19). Targets checked by sample in each: true.

## G9 files

**Sample.** My script `pick.py` (deleted at the end): `random.Random(4101)`, weighted sampling without replacement,
key `-u**(1/w)` per file; weights code 3, spec 3, test 2; config, prompt, table, doc, schema, expected, example, memo 1;
spec_translation, lockfile, log, asset 0; secrets excluded; first 4 files per block, then filled to 30 over all blocks.
Because the 4 picks of block T were all tables or notes, I added 2 seeded T code files
(`random.Random(4101).sample` of T's code files): 32 files in all.

| # | File | Block | How read |
|---|---|---|---|
| 1 | sysgraph/blocks/L/dismissed.jsonl | T | in part; all rows checked by program |
| 2 | case_end2end/README.md | W | in full |
| 3 | sysgraph/blocks/T/nodes.jsonl | T | in full |
| 4 | sysgraph/blocks/R/NOTES.md | T | in full |
| 5 | sysgraph/blocks/A/countersign.jsonl | T | in part; all 216 rows checked by program (keys, all `confirm`) |
| 6 | agent/orchestration_cli_spec.md | A | sections 1-8, 9.7, 9.11, 15, 17 read; the rest by headings |
| 7 | database/tools/owner.py | L | in full |
| 8 | database/superseded.csv | L | head, and `git grep` of its readers |
| 9 | database/tools/dbsource.py | L | in full |
| 10 | apps/web/src/locales/errors.ts | W | in full |
| 11 | database/tools/pairs.py | L | in full |
| 12 | rule/rule.sqlite | R | schema read-only (tables rule, variable, predicate, decision, rule_test) |
| 13 | optimization/tools/lever_audit.py | R | in full |
| 14 | apps/web/src/locale.tsx | W | in full |
| 15 | apps/web/src/styles.css | W | by grep for url, @import, @font-face (none) |
| 16 | agent/tools/doc_parse.py | A | in full |
| 17 | agent/tools/panel.py | A | lines 1-200, 976-1010, 1095-1160; the rest by an AST scan of I/O lines per function |
| 18 | agent/analysis_agent_spec.md | A | in full |
| 19 | rule/tools/rule_tool.py | R | in full |
| 20 | rule/tools/trace.py | R | in full |
| 21 | database/tools/merge.py | L | in full |
| 22 | apps/web/src/chat-polish.css | W | by grep as #15 (none) |
| 23 | database/tools/slicers/_template.py | L | in full |
| 24 | database/tools/slicers/my.py | L | in full |
| 25 | apps/api/feed.py | W | in full |
| 26 | apps/web/src/components/FileWindow.tsx | W | in full |
| 27 | apps/web/src/App.tsx | W | in full |
| 28 | sysgraph/blocks/L/countersign.jsonl | T | in part; all 224 rows checked by program |
| 29 | agent/case_mcp_spec.md | A | lines 1-60, 127-204, and headings |
| 30 | database/coverage/pairs.csv | L | head, and grep of its writers and readers |
| 31 | sysgraph/tools/sg_text.py | T | head, the table/csv/sqlite helpers, translations, function list |
| 32 | sysgraph/tools/sg_map.py | T | in full |

For each file I listed with my script `at.py` every edge whose source or target is the file or one of its symbols,
sections or tables, and compared it with what the file does (O1 to O14 of charter §7, with S115 to S127).

**Result.** 28 files: no relation lacking. 4 files: a relation lacking.

- #14 `apps/web/src/locale.tsx`: reads and writes browser `localStorage` (lines 52, 61); no node or edge (AC-R1-03).
- #18 `agent/analysis_agent_spec.md`: §3 restates the rule of `agent/orchestration_cli_spec.md:477`; no `mirrors`
  edge (AC-R1-04).
- #23 `database/tools/slicers/_template.py` and #24 `database/tools/slicers/my.py`: not governed by
  `conv:collector-side-not-in-git`, which governs every other local collector-side file (AC-R1-02).

28/32 = 87.5 %, below 90 %: the sampled threshold is exceeded (AC-R1-01, major). None of the 32 lacks a `generates`,
`tests` or file-level `specifies` (S116).

Checked with no lack, and worth naming: `orchestrate.py::keep_reviewed` has its `reads` onto
`pat:cases/<case>/intake/documents/<name>` (`out/edges.csv` line 17316); `Case.after_block` holds `writes` onto
`briefing.md` and `panel.json` by clause 3, the facts from `self.facts_of(cd)` reaching `panel.build`
(`agent/tools/case_server.py:851`, `agent/tools/panel.py:989`), which is true.

## G9 paths (charter §9.1)

For each path I read the mechanism in the originals first, then asked `query.py path` with stations (symbols and
artefacts, spec §4.2). Every walk below is the mechanism, every step true by the line it cites, which I opened.

1. **Message to intake, and to the analysis agent.**
   `path "api:POST /api/cases/{case_id}/messages" agent:front "pat:cases/<case>/intake/facts.json" --flow`:
   `handled_by` send_message (`apps/api/server.py:762`); `runs` agent:front (`server.py:773`, `Turn(case_id, prompt,
   "front")`); `uses` tax-case-front (`agent/tools/make_agents.py:27`); `offers` write_intake
   (`agent/tools/case_server.py:1693`); `exposes` Case.write_intake (`:1717`); `writes` facts.json (`:622`,
   `write_with_prev(path, content)`). Then `path <messages api> "cmd:agent/tools/orchestrate_codex.py run"
   flow:orchestrate.analysis agent:analysis --flow`: send_message `calls` start_run (`server.py:840`, after
   `START in reply` at the turn's end); start_run `invokes` the run command (`server.py:491`, codex; `:489` the Claude
   path); the command `runs` flow:orchestrate.dispatch (`orchestrate_codex.py:127` `orch.run_case`;
   `orchestrate.py:1049`); dispatch `flows_to` analysis (`orchestrate.py:735`, status ran); analysis `runs`
   agent:analysis (`orchestrate.py:55`, NODE_AGENT). The same from `api:POST /api/cases/{case_id}/run`
   (resume_run `calls` start_run, `server.py:919`). Holds.
2. **Intake to products.** Stations facts.json, `orchestrate.py::run_input`, `run_input.json`,
   `optimization/tools/mcp_server.py::State.run`, `ranking.json`, `--flow`: run_input `reads` facts.json
   (`orchestrate.py:551`) and `writes` run_input.json (`:567`); State.run `reads` it (`mcp_server.py:141`, the input
   the orchestrator hands at `orchestrate.py:577`) and `writes` the products (`:156`, `o.run(out)` into the folder it
   names at `:148`); `calls` Optimizer.run (`:156`). The orchestrator reaches it: flow:orchestrate.run, run_node,
   optimizer_run (`orchestrate.py:880`), `uses` the tool run (`:577`). Holds. (Without stations the shortest walk
   goes through `client_copy` and `rounds.json`, which is not the mechanism; spec §4.2 states this, so no finding.)
3. **Products to PDF.** agent:analysis `reads` `hops/<id>.json` (`agent/analysis_agent_spec.md:21`); `uses`
   tax-case-analysis, `offers` write_block (`case_server.py:1740`), `exposes` Case.write_block (`:1753`), `calls`
   panel.write_block (`:829`), `writes` blocks (`panel.py:877`). Then `--carry` with stations: blocks, read_block
   (`reads`, `panel.py:761`), panel.build (`calls` read_block, `:988`), `writes` briefing.md (`:1001`); and
   `--flow`: Case.client_copy `reads` briefing.md (`case_server.py:1054`), `writes` briefing.polished.md (`:1055`);
   render_pdf.main `reads` it (`render_pdf.py:361`), `writes` briefing.pdf (`:374`). The render step:
   flow:orchestrate.render `runs` cmd render_pdf (`orchestrate.py:909` `case().render_pdf`, which launches the script
   at `case_server.py:1088`). The products reach panel.build too (`panel.py::Parts` reads brief.json, `:379`). Holds.
4. **Library and rule tables to products; rule build.** `--carry`: param.csv, Context.eval (`reads`,
   `rule/tools/eval.py:212`), eval_cell (`:424`), eval_flow (`:634`); rule.csv, RuleSet (`reads`, `eval.py:48`),
   apply_anti_abuse (`:551`) into eval_flow (`:645`); eval_flow, Optimizer.eval_hop (`calls`,
   `optimization/tools/optimize.py:479`), build_graph (`:788`), Optimizer.run (`:2406`), `writes` tax.json
   (`:2409`). Rule build `--flow`: rule.csv and variable.csv, `rule/tools/build.py::main` (`reads`, `:441`, the tables
   read at line 441's `read_csv(root / (name + ".csv"))`), `writes` rule.sqlite (through write_sqlite, `:379-383`) and
   STATUS.md (through write_status, `:403`). Holds. (Without stations the carry walk from eval.py takes the code
   chain `optimize.py imports eval.py`, `generates` ranking.json; with symbol stations it is the data chain.)
5. **Library build to an agent.** `--flow`: cmd database build, main (`exposes`, `database/tools/build.py:2221`),
   `writes` clause.csv (`:2282`); law_index.build `reads` clause.csv (`agent/tools/law_index.py:213`) and `writes`
   `database/index/law.sqlite` (`:200`). `--carry`: law.sqlite, Reader.get (`reads`, `agent/tools/read_core.py:773`,
   the statement on table clause), `exposes` the tool get (`read_server.py:57`), `offers` by tax-read-analysis and
   tax-read-front (`:52`), `uses` by agent:analysis and agent:front (`make_agents.py:27-28`). Holds.
6. **UI component to handler.** Seeded choice (`random.Random(4101).sample` of the 8 components with `calls_api`):
   RunPanel, ReportPanel; plus Composer. Composer `calls_api` messages (`Composer.tsx:106`, through onSend, App,
   `api.stream`), `handled_by` send_message (`server.py:762`); ReportPanel `calls_api` GET panel (`ReportPanel.tsx:211`,
   `api.panel`, `api.ts:87`), `handled_by` panel_state (`server.py:963`); RunPanel `calls_api` GET briefing.pdf
   (`RunPanel.tsx:175`, the link `run.report` that `server.py:625` fills with `report_url`), `handled_by` report
   (`server.py:986`). Holds.
7. **Remote library.** `--carry`: param.csv, upload.py local_tables (`reads`, `database/tools/upload.py:123`), main
   (`calls`, `:396`/`:408`), `writes` ext:supabase (`:408`, clause 3: main hands the rows to upload_all and upload_jur,
   `:458`, `:460`). Readers: ext:supabase, Remote.rows (`reads`, `database/tools/dbsource.py:95`), law_index.read_csv
   (`calls`, `law_index.py:62`), law_index.build (`:211`), `writes` law.sqlite; ext:supabase, rule `common.py::Library`
   (`reads`, `:336`, the constructor's `self.remote.rows`), RuleSet (`eval.py:43`), eval_cell, eval_flow. Pull:
   ext:supabase, pull.get (`reads`, `pull.py:75`), pull.update (`calls`, `:215`), `writes` param.csv (`:286`,
   `(db / (n + ".csv")).write_bytes`). Holds.

Walks asked in all: 31 legs; each leg's printed walk with stations is the mechanism. Plain walks that took another
route are noted above; the spec documents that stations are needed for that (§4.2), so they are not findings.

## G11 (my lens)

Recounted from `out/nodes.csv`, `out/candidates.csv` and `git ls-files | wc -l` = 916: `STATUS.md`'s 981 universe
files, 916 tracked, file nodes 235/65/33, 6 sets with 681 members, 0 without role, 134 patterns of which 18 folders,
60 req; candidates call 23+3, cli 86, data 454+134, dynload 3, env 50+3, mcpserver 25, mcptool 80, nocaller 66+19,
proc 25, route 22: 993 rows, 0 open. All match.

## Seen in the system

Nothing within my lens. (The three browser keys of AC-R1-03 each stay inside one file; the sign-in key in
`apps/web/src/auth.tsx:52` is in `scope.accounts`, out of maintenance.)

## Suggestions

- `database/tools/dbsource.py::Remote.object` (lines 201-211) sends a request to the storage REST endpoint and holds
  `reads ext:supabase` but no `depends_on`; only `Remote._connect` (line 70) has one. L's NOTES state a policy; a
  second `depends_on` would make the storage dependency visible.
- `apps/api/feed.py::Tail.read` holds a `reads` edge although it reads the path it is handed (S118); for AF to judge.
- The charter does not settle whether `sysgraph/tools/build.py::main`, which hands the text `sg_map` returns to
  `sg_out.write`, owes a `writes` onto `MAP.md` by clause 3. A ruling would help.
- Fixing AC-R1-02 at the folders (`dir:database/tools/slicers/`, `dir:database/viewer/`, `dir:database/samples/`,
  `dir:database/kit_root/`) would cover the 11 nodes and any new file there.

verdict: PASS
hash: ea100856e680b1da

> **Historical record.** A working paper of the system graph's construction, the audit of round 2: "Audit AC
> (completeness), round 2". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit AC (completeness), round 2

Auditor AC. Contract: `sysgraph/process/CHARTER.md`, rulings S115 to S127 (`round-1/review/RULINGS-3.md`) and S128 to
S130 (`process/LEDGER.md` lines 323-325), the round-1 brief `round-1/audit/BRIEF-AUDIT.md` (read again to the end) as
changed by `round-2/audit/BRIEF-AUDIT-2.md`. Seed 4201. HEAD 6231c76. I wrote only this file and `AC.jsonl`, ran none
of the system's programs, opened no secret file, and wrote nothing to git.

`python sysgraph/tools/build.py --check` printed at the start and at the end:
`nodes=5526 edges=25264 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=ea100856e680b1da`.

## Round-1 findings

| Finding | State | Evidence on the current build |
|---|---|---|
| AC-R1-01 (major, G9 files 28/32) | **closed** | Its three causes are closed (below). The gate holds on a new sample this round: 28/30 = 93.3 % |
| AC-R1-02 (collector-side conv, 11 files) | **closed** | `conv:collector-side-not-in-git` now governs `dir:database/kit_root/`, `dir:database/samples/`, `dir:database/tools/slicers/` and `dir:database/viewer/` (`out/edges.csv`, rows with the evidence `AGENTS.md:27`). `query.py brief --all` of `database/tools/slicers/my.py`, `database/viewer/index.html`, `database/kit_root/CLAUDE.md` and `database/samples/slicers-2026-10-23/README.md` each lists the rule once |
| AC-R1-03 (browser localStorage) | **closed** (by ruling S129) | S129 (`LEDGER.md:324`): not modelled, a store outside the checkout. The limit is now in `sysgraph_spec.md:465-468` and `sysgraph_spec.zh.md:397-399` (item 15), naming locale.tsx, RunPanel.tsx and auth.tsx. One place is missing from the list: see AC-R2-03 |
| AC-R1-04 (analysis spec restates orchestration §17) | **closed** | `sec:agent/analysis_agent_spec.md#3 --mirrors--> sec:agent/orchestration_cli_spec.md#17` (evidence `analysis_agent_spec.md:25` and `orchestration_cli_spec.md:477`) and `--> #15` (evidence `:41` and `:446`), each with `what` and a note. I read both pairs of lines: they say the same thing. The sibling sweep (`fix/A.md` lines 76-87) finds only restatements in shared wording, as it says itself. One reworded sibling remains: AC-R2-01 |

## Gates

| Gate | Result | In one line |
|---|---|---|
| G0 (my lens) | PASS | `git status --short` shows only `?? sysgraph/`, at the start and at the end |
| G2 | PASS | 981 universe files, 0 uncovered, 0 covered twice; 33 local files all exist; 0 file nodes without a role |
| G5 | PASS | 0 open candidates; 20 new dismissals (of 161) sampled by seed 4201, all 20 sound |
| G6 | PASS | the build check holds; 6 files checked by hand, every target true |
| G9 files | PASS | 28 of 30 new seeded files show no missing §7 relation (93.3 %); none lacks a `generates`, `tests` or file-level `specifies` |
| G9 paths | PASS | all 7 paths hold leg by leg on the new build; path 6 also with 2 UI components drawn by seed 4201 |
| G11 (my lens) | PASS | every coverage and candidate number in `STATUS.md` matches my recount |

Findings this round: 0 blocker, 0 major, 3 minor (AC-R2-01 A, AC-R2-02 L, AC-R2-03 T).

## G0

`git status --short` gave `?? sysgraph/` only (start and end). `git rev-parse --short HEAD` gave 6231c76.

## G2: coverage

`git -c core.quotepath=off ls-files -co --exclude-standard` gives 1068 lines. Less the 87 under `sysgraph/process/`,
that leaves 981. Without `core.quotepath=off`, git quotes the 8 paths with Chinese names and they fail to match. That is
a quirk of my listing, not of the graph. My read-only script matched the 981 against the file nodes and the set globs
of `out/nodes.csv`:
- uncovered: 0; covered twice: 0;
- file nodes: 333, with tracked yes 235, new 65, no 33;
- set members: 681 (brand 4, `documents/S*` 16, `documents/real/*` 5, `ocr` 18, `raw` 319, `text` 319);
- all 33 local files exist (`.env` and `key.md` were checked for existence only) and none is in the universe;
- 0 file nodes without a role.

The sets hold the same kinds of file as in round 1: raw holds law originals (pdf 154, html 114, do 12, json 11,
rtf 9, htm 7, xml 7, aspx 3, xls 1, doc 1); text and ocr hold txt. None holds code, a spec, a prompt, a config or a
table.

## G5: reconciliation

`query.py candidates`: 996 rows, 0 open; 161 dismissed. I ran
`query.py sample --what dismissals --n 20 --seed 4201 --spread`. It returned 8 items from round 1 (A:70, L:40, T:1,
A:71, R:16, R:6, W:1, A:69), so I replaced them with the next new ones from `--n 40` with the same seed. The 20 judged
(`blocks/<B>/dismissed.jsonl` line numbers):

A:44, A:84, L:13, R:8, R:4, W:2, A:35, A:85, L:29, L:39, T:17, A:56, A:77, L:12, R:10, R:5, A:22, A:78, L:8, R:14.

I opened the code at each:
- `test_case_server.py:36,73` (temporary cases root);
- `git grep -w` finds only the definitions of `unchanged_from` (`reasons.py:206`), `scenario_words` (`sections.py:72`),
  `Checker.chain` (`check.py:179`) and `Optimizer.inserts` (`optimize.py:1041`); there is no `.groups(` call on an
  Owners object;
- `run_slicers.py:11,47,55,112`, with the edge onto `pat:database/samples/<name>/<id>.<ext>` (`edges.csv` 2934);
- `check.py:320,349,383,417,419`, with the edge onto `pat:optimization/products/test-<id>/`;
- `test_mcp_server.py:24,35,107` (a work folder outside the checkout);
- `atlasMap.ts:5,30` (an asset of the npm package);
- `sections.py:727` (inside the folder pattern `sections/`, which `assemble` reads);
- `upload.py:70` (a bucket name);
- `sg_text.py:555` (a name suffix);
- `test_codex.py:21,22,93,103,195-196` (unittest; paths the test expects to be refused);
- `access.py:13,76` (a name compared, never opened).

Wrong: 0 of 20.

## G6: tests and specs

The build check holds. By hand:
- `agent/tools/test_orchestrate.py`: tests `orchestrate.py` symbols; it imports `orchestrate as orch` (line 22) and
  calls `orch.run_case` (line 113ff).
- `rule/tools/test_mcp_server.py`: tests the 14 tools of `rule/tools/mcp_server.py` (TOOLS, lines 21-22; `what_if` at
  line 95).
- `optimization/optimization_test.csv` and `counterfactual_test.csv`: test and expect `Optimizer.run`. The rows name an
  input and an expected best structure; `check.py run_tests` runs each.
- `optimization/optimization_layer_spec.md`: specifies `check.py`, `relocate.py`, `move.csv` and the products.
- `agent/retrieval_spec.md`: specifies the read tools, the indexes and the packs.

Every target I opened is true.

## G9 files

**Sample.** My script `pick.py` (deleted at the end) works as in round 1:
- `random.Random(4201)`, weighted sampling without replacement, key `-u**(1/w)`;
- weights: code 3, spec 3, test 2; config, prompt, table, doc, schema, expected, example and memo 1; the rest 0;
- the 32 files of round 1 excluded; 4 per block first, then filled to 30.

| # | File | Block | How read |
|---|---|---|---|
| 1 | optimization/examples/case001_valued.json | R | references by grep, head and tail |
| 2 | apps/web/index.html | W | in full |
| 3 | agent/tools/codex_adapter.py | A | in full |
| 4 | apps/web/src/components/ClauseDialog.tsx | W | in full |
| 5 | sysgraph/tools/sg_out.py | T | AST scan of I/O lines per function |
| 6 | apps/web/src/components/HintButton.tsx | W | in full |
| 7 | optimization/examples/case_remit_sg.json | R | references by grep, head |
| 8 | apps/web/src/components/worldMap.ts | W | in full |
| 9 | optimization/tools/check.py | R | AST scan of I/O lines, compared line by line with the edges |
| 10 | sysgraph/tools/sg_walk.py | T | AST scan |
| 11 | agent/tools/log_hook.py | A | in full |
| 12 | database/tools/slicers/in.py | L | in full |
| 13 | sysgraph/tools/query.py | T | AST scan, plus grep of what `sample` and `cut` read |
| 14 | database/decision.csv | L | head, and `git grep` of its readers and writers |
| 15 | database/tools/pull.py | L | AST scan; lines 70-92, 120-200, 205-310 and 311-341 read |
| 16 | agent/tools/textutil.py | A | lines 1-60 and the AST scan |
| 17 | sysgraph/tools/sg_base.py | T | AST scan |
| 18 | database/viewer/index.html | L | grep for fetch, src, href, localStorage, script |
| 19 | agent/front_agent_spec.md | A | in full |
| 20 | optimization/tools/optimize.py | R | AST scan of I/O lines (2827 lines), compared with the edges; load_moves and main read |
| 21 | apps/web/src/components/ChatMenu.tsx | W | in full |
| 22 | apps/web/src/hooks/useWorkspace.ts | W | in full |
| 23 | apps/web/src/attachments.ts | W | in full |
| 24 | apps/web/src/components/ReportPanel.tsx | W | imports, API calls and links by grep (293 lines) |
| 25 | apps/web/src/run-panel.css | W | grep for url, @import, @font-face (none) |
| 26 | apps/web/src/components/AnswerText.tsx | W | in full |
| 27 | apps/web/src/hooks/useRun.ts | W | in full |
| 28 | sysgraph/schema/dims.csv | T | in full |
| 29 | sysgraph/tools/sg_curated.py | T | AST scan |
| 30 | database/tools/upload.py | L | AST scan of I/O lines, compared with every reads, writes, invokes and depends_on edge |

For each file my script `at.py` listed every edge that touches the file or its symbols, sections and tables. I
compared that list with what the file does, by O1 to O14 of charter §7 and the rulings.

**Result.** 28 files lack nothing. 2 files lack a relation:
- #19 `agent/front_agent_spec.md` §4 restates the front's read allowlist, which `access.py` enforces. It has no
  `mirrors` and no `specifies` edge for that (AC-R2-01).
- #15 `database/tools/pull.py` makes its own HTTP requests to the Supabase bucket, but no symbol of the file has a
  `depends_on` edge to `ext:supabase` (AC-R2-02).

28/30 = 93.3 % is at least the 90 % the gate needs. None of the 30 lacks a `generates`, `tests` or file-level
`specifies`.

Checked and not counted:
- the viewer page's `localStorage` (`database/viewer/index.html:89,107`) falls under S129, so no relation is owed;
  the spec's list of places omits it (AC-R2-03);
- `navigator.clipboard` in `AnswerText.tsx:20` is the user's clipboard, an output at a place outside the checkout
  (S119);
- `pull.py fresh` writes into the folder the user names with `--to` (S119);
- TypeScript calls and JSX renders without an edge (Glossary and CountryPage render `CiteChip`) are a limit the spec
  states (§6, `sysgraph_spec.md:430`).

## G9 paths (charter §9.1)

I re-ran on the new build every station query of round 1. Each printed the same steps at the same lines; I list them
again below. I had opened those lines in round 1. The tracked files are unchanged since (HEAD 6231c76, `git status` shows
nothing outside `sysgraph/`). The git-ignored local files that git cannot vouch for I re-opened at the cited lines:
`upload.py:123,396,408`, `database/tools/build.py:2221,2282` and `pull.py:215,286`; each line is the same. Newly opened this round: `optimize.py:2400-2412` (`Optimizer.run` writes the products through
`products(out, cands, lab)`), `Glossary.tsx:18-21`, `server.py:1018-1020`, `AuthPage.tsx:62-66` and
`server.py:88-96,636-638`.

1. messages, send_message (`server.py:762`), runs agent:front (`:773`), uses tax-case-front (`make_agents.py:27`),
   write_intake (`case_server.py:1693`, `:1717`), writes facts.json (`:622`). Then send_message calls start_run
   (`server.py:840`), which invokes `orchestrate_codex.py run` (`:491`) or `orchestrate.py run` (`:489`, from
   resume_run `:919`). The run command runs dispatch (`orchestrate_codex.py:127`; `orchestrate.py:1049`); dispatch
   flows to analysis (`orchestrate.py:735`), which runs agent:analysis (`:55`).
2. facts.json, run_input (`orchestrate.py:551`, writes run_input.json at `:567`), State.run (reads at
   `mcp_server.py:141`, writes the products at `:156`). Reached from flow:orchestrate.run through run_node and
   optimizer_run (`:880`) and the tool run (`:577`).
3. Products to agent:analysis (`analysis_agent_spec.md:21`); write_block (`case_server.py:1740`, `:1753`, `:829`;
   `panel.py:877`); `--carry` blocks, read_block, panel.build, briefing.md (`panel.py:761`, `:988`, `:1001`);
   client_copy (`case_server.py:1054-1055`); render_pdf.main (`render_pdf.py:361`, `:374`); render runs the renderer
   (`orchestrate.py:909`).
4. `--carry` param.csv, Context.eval, eval_cell, eval_flow, Optimizer.eval_hop, build_graph, Optimizer.run, tax.json
   (`eval.py:212,424,634`; `optimize.py:479,788,2406,2409`); rule.csv, apply_anti_abuse, eval_flow (`eval.py:551,645`);
   rule build (`rule/tools/build.py:441`, writing rule.sqlite and STATUS.md).
5. Library build writes clause.csv (`database/tools/build.py:2221,2282`); law_index.build (`law_index.py:213`,
   `:200`); `--carry` law.sqlite, Reader.get, the tool get, tax-read-analysis, agent:analysis (`read_core.py:773`,
   `read_server.py:57,52`, `make_agents.py:28`).
6. Composer (`Composer.tsx:106`, send_message). New by seed 4201 (`random.Random(4201).sample` of the 8 components with
   `calls_api`): Glossary `calls_api` GET atlas/glossary (`Glossary.tsx:20`), handled by atlas_glossary
   (`server.py:1018`); AuthPage `calls_api` POST auth/login (`AuthPage.tsx:65`), handled by login (`server.py:636`) and
   by the middleware own_page_only (`server.py:92`; out of maintenance, `scope.accounts`, and still true).
7. `--carry` param.csv, local_tables, main, ext:supabase (`upload.py:123`, `:396`/`:408`); ext:supabase, Remote.rows,
   law_index.read_csv, build, law.sqlite (`dbsource.py:95`, `law_index.py:62,211,200`); ext:supabase, Library, RuleSet
   (`common.py:336`, `eval.py:43`); ext:supabase, pull.get, update, param.csv (`pull.py:75,215,286`).

## G11 (my lens)

`STATUS.md` lines 29-50 and 135-162 against my recount from `out/nodes.csv` and `out/candidates.csv` and
`git ls-files | wc -l` = 916:
- 981 universe files, 916 tracked;
- file nodes 235 / 65 / 33;
- 6 sets with 681 members, 0 without a role;
- 134 patterns, 18 of them folders; 60 req;
- candidates: call 23+3, cli 86, data 455+136, dynload 3, env 50+3, mcpserver 25, mcptool 80, nocaller 66+19,
  proc 25, route 22, which is 996 rows with 0 open.

All match.

## Seen in the system

Nothing within my lens.

## Suggestions

- `optimization/tools/optimize.py::load_moves` (line 215) opens the path it is handed (`read_csv(path)`) and holds a
  `reads` onto `move.csv`. By S118 the edge belongs at the caller that names the file (`Optimizer.__init__`, line 280,
  which also has it). This is for AF to judge.
- L's policy keeps `depends_on` onto the remote at the two symbols that open a connection for the others. A standalone
  script with its own requests (`pull.py`), and `dbsource.py::Remote.object` (lines 201-211, its own `requests.get`),
  fall outside that policy. A sentence in L's NOTES on requests made outside those two symbols would settle it.

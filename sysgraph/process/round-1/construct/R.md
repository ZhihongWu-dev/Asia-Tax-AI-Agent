> **Historical record.** A working paper of the system graph's construction, round 1, phase 1 (build): "Round 1, phase
> 1 (BUILD): report of builder R". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Round 1, phase 1 (BUILD): report of builder R

Block R = `rule/`, `optimization/`, `validation/`. Branch `ui-shell`, HEAD `6231c76`, 2026-12-25. Everything I wrote is in
`sysgraph/blocks/R/` and this file; `git status --short` shows only `?? sysgraph/`. Never opened: `.env`, `key.md`, anything
under `cases/`, `rule/rule.sqlite`, `validation/hand_calculation.xlsx` (binary). Nothing of the system was run.

## Delivered

| Path | Rows | What |
|---|---|---|
| `sysgraph/blocks/R/file_attrs.jsonl` | 51 | one role per file of the block |
| `sysgraph/blocks/R/nodes.jsonl` | 121 | `cmd` 27, `mcptool` 31, `pat` 31, `conv` 26, `ext` 5, `env` 1 |
| `sysgraph/blocks/R/edges.jsonl` | 667 | `specifies` 167, `reads` 130, `exposes` 122, `governs` 64, `writes` 48, `tests` 47, `checks` 42, `generates` 34, `expects` 7, `depends_on` 5, `imports` 1 |
| `sysgraph/blocks/R/dismissed.jsonl` | 13 | data candidates that no truthful edge can account for, each with what the occurrence is |
| `sysgraph/blocks/R/NOTES.md` | 59 lines | the block: what it is, entry points, stores, layers, unverified, proposals |

No `sets.jsonl` and no `local_files.jsonl`. Condition checked: `git ls-files rule optimization validation` lists 51 files,
and `git status --short --ignored` on the three folders shows nothing else but two bytecode folders
(`optimization/products/` exists and is empty); no folder of the block holds bulk files of one kind that would make a set.

## Counts, with definition and source

- **Rows** = lines of the four JSON Lines files, counted by the generator's printout and again by reading the files back
  (2026-12-25): 51, 121, 667, 13. Roles: code 13, test 4, table 9, example 13, spec 4, spec_translation 4, doc 2,
  expected 1, asset 1; `generated=true` for `rule/rule.sqlite`, `rule/STATUS.md`, `validation/hand_calculation.xlsx`.
- **Evidence items** = `{path, quote}` objects in the `ev` lists: 1,068 (201 on nodes, 867 on edges) from 28 files, 26 of
  the block plus `.mcp.json` and `.gitignore`. Status of all 788 nodes and edges: `verified`; 0 `unverified`.
- **Build check** = `python sysgraph/tools/build.py --check --block R --candidates --cut` (writes nothing), last run after
  my last change: block R `errors 0, warnings 0, open_candidates 0, unverified 0, cut_to_sign 294`. Whole graph at that
  moment, other blocks still writing: `nodes=5226 edges=21644 errors=49 warnings=0 open_candidates=59
  uncountersigned=602 unverified=3 hash=a2a9488237fa5626` (errors: block T 49, all other blocks 0).
- **Candidates of block R** (the build's list, rows with block R, in-memory build of the same moment): 145 = `cli` 27,
  `mcptool` 31, `data` 87. Accounted for by a node or an edge: 132 (27, 31, 74); dismissed: 13 (`data`); open: 0.
- **Cut edges written by R** (the build's cut list, rows with writer R): 31 = L 22 (`reads` of six library tables and
  `database/database.sqlite`), A 8 (`reads` 2 of `pat:cases/<case>/intake/facts.json`, `specifies` 3 and `governs` 2 of
  the `mcp:` nodes of my modules, `expects` 1 of the report's figures table), W 1 (`reads` of `.env` by
  `optimization/tools/fx.py::env_value`).
- **Cut edges R has to sign in phase 2** (same list, R among the signers): 294 = A 159 (`offers` 48, `reads` 88,
  `documents` 17, `served_by` 4, `imports` 2), W 131 (`realised_by` 59, `governs` 24, `documents` 12, `expects` 11,
  `reads` 11, `generates` 9, `specifies` 4, `checks` 1), L 4 (`reads`). These numbers move while others write.
- **Tables** (rows by `csv.DictReader`, 2026-12-25): `rule/rule.csv` 453 (453 distinct rule ids), `rule/variable.csv` 94,
  `rule/predicate.csv` 11, `rule/decision.csv` 205, `rule/rule_test.csv` 1,368, `optimization/move.csv` 6,
  `optimization/optimization_test.csv` 12, `optimization/counterfactual_test.csv` 33; 13 files in `optimization/examples/`.
- **The program's nodes of block R** at the last check: file 51, dir 6, sym 347, sec 143, table 13, rule 453, var 94,
  lawdec 106, slot 9 (in-memory build, nodes with `block == "R"` by kind).

## Method

1. Inventory from `git ls-files`, then every code file read in full, the specs after it.
2. The sources are written by a generator in my scratch folder, not by hand. Every evidence item is a needle that must
   hit exactly one line of the original (or a named n-th hit); the quote is that line, stripped. While a needle misses or
   an id is malformed nothing is written. After writing, the files are read back and every quote is searched again in
   its file (last run: 0 bad items; 6 quotes occur on 2 or 3 lines, within the build's limit).
3. Self-checks before writing: the rules of T's loader that I read in `sysgraph/tools/sg_curated.py` and `sg_cand.py`
   (first evidence in block R, id forms, curated `imports` only with `dynamic=yes`, no edge the program extracts itself,
   every `sym`, `sec`, `file`, `dir` end known to the last build, one generator per generated artefact, a target for
   every test file and table, every dismissal key present in the candidate list).
4. Checks on the written files, 2026-12-25: for all 209 `reads`, `writes`, `checks`, `depends_on` and `tests` edges with
   a symbol as source, the first quote lies inside that symbol's own lines (`ast` spans); for all 140 edges with a spec
   section as source, the first quote lies inside that section. The 64 `exposes` edges whose quote is outside the source
   symbol quote the dispatch line of the entry point, by design; 9 of them, one or two calls removed from the tool, say so
   in the note.
5. Read by eye, one by one, with their evidence: all 34 `generates`, all 64 `governs`, all 47 `tests`, all 42 `checks`,
   all 7 `expects`, the 27 file-level `specifies`, the 31 cut edges, and a seeded sample (seed 20261225) of 29 edges of
   the other types. Result: no wrong edge; nine `exposes` edges got a note and one a second quote.
6. Every item of "Seen in the system" was opened again at its line on 2026-12-25 before this report was written.

## Decisions (each with the condition checked)

1. **One pattern per kind of product file, at the case-run location** `pat:cases/<case>/intake/products/<run>/…`. The
   same function writes the files wherever a run goes (`Optimizer.products`, `optimization/tools/optimize.py:2419`), so the
   nested sub-runs (`conduct/<name>/`, `relocation/<id>/`), the test directories (`optimization/products/test-<id>/`) and
   the command-line directory (`optimization/products/<case>/`) are folder patterns "of the same layout"; a read inside
   them points at the folder pattern and names the file in its note. Consequence: 3 dismissals in
   `optimization/tools/check.py`.
2. **`optimization/tools/optimize.py` is the one generator of all 31 patterns.** Checked: outside that module no code of
   the block writes into a products directory (grep for every write call in the other 16 scripts: only
   `rule/tools/build.py`, `rule/tools/common.py::write_csv`, the three `--out` scripts, the MCP test's work folder and
   the workbook). `writes` edges go from the 14 functions that hold the `jdump` line, collect the items it writes or
   choose the directory: in `optimize.py` `Optimizer.products`, `run`, `evaluate`, `conduct_runs`, `build_graph`,
   `path_weight`, `exposure`, and the module's `diff` and `main`; `relocate.study`; `check.run_tests`; the MCP
   `State.run`, `State.evaluate`, `State.diff`.
3. **`cmd` node = the script, or the subcommand where the build's candidate key names one** (`optimize.py` 5,
   `query.py` 9); 15 scripts have a `__main__` block, `common.py` and `relocate.py` have none.
4. **`offers` and `served_by` are block A's**, as the brief says; I write `exposes` (the registering function and the
   code behind each tool) and section-level `specifies` to the 31 tools.
5. **Placeholders**: `<id>` for a file named by a candidate, branch or edge id or a jurisdiction code (the MCP spec
   writes `hops/<id>.json` itself), `<name>` for the conduct key. Block A now uses these ids (138 ends of its edges are
   nodes of mine; 0 with my prefixes that I do not declare, apart from its own two patterns, see below).
6. **A CSV or sqlite file is addressed by its `file:` node**; the program's `table:` nodes hang under it. Block A does
   the same. The charter does not decide between the two: a point for the supervisor if a query needs one form.
7. **Third-party packages are not `ext` nodes** (`mcp` in the two MCP modules, `openpyxl` in the hand calculation):
   O8 names programs, services and model endpoints, and no block models a package. The five `ext` nodes are the
   exchange-rate sources `optimization/tools/fx.py` calls. The remote library is reached through
   `database/tools/dbsource.py` (block L), whose own edge to `ext:supabase` carries it; my code gets no such edge.
8. **Not written, because the program extracts them**: static imports and calls (8 curated `imports` removed again),
   the four `translates`, D7. One curated `imports` stays: `optimization/tools/relocate.py` takes the rule evaluator as
   `ev` out of `optimize`'s namespace inside three functions, which the program does not see.

## What the graph now says about the block (the brief's questions)

| Question | Answer in the graph |
|---|---|
| Products of a run, who writes each | 31 `pat` nodes, each with one `generates` from `optimization/tools/optimize.py` and a `writes` from the function with the `jdump` line; `specifies` from §2 of the layer spec |
| How the optimizer calls the rule layer | the program's `imports` and `calls` across the `sys.path` statements (30 `calls`, 5 `imports` from `optimization/` and `validation/` into `rule/`), plus the one dynamic import |
| How both read the library | 22 cut `reads` into block L from `Library`, `Library.clause`, `Library.clause_label`, the rule MCP `State`, `Query.version`, the rule build, `fx.fx_rule`, `fx.library_currencies`, the optimizer MCP `State.run`; each note says that with `tax_db=supabase` the same table comes through `dbsource` |
| What the rule build generates and checks | `generates` `rule/rule.sqlite` and `rule/STATUS.md`; `checks` from `main` and eight check functions to the five tables and to three conventions; `tests` to `rule/rule.csv` and `rule/tools/eval.py` |
| Which test tests what | `rule/rule_test.csv` (1,368 rows, run by the rule build, one `eval_cell` per row); `optimization/optimization_test.csv` (12) and `optimization/counterfactual_test.csv` (33), run by `optimization/tools/check.py`, one `Optimizer.run` per row into `optimization/products/test-<id>/`; `check.py --products` checks 14 product patterns; the two MCP tests call 14 of 14 and 15 of 17 tools; the hand calculation is an offline cross-check |
| MCP tools and role filters | 31 `mcptool` nodes; `run` and `diff` only with `--role front` (a `conv` node, checked by the MCP test); `--only` keeps the named tools |
| Which spec section governs what | 140 section-level `specifies` from 30 sections, besides the program's `implements` (85 from block R code) |
| Hand calculation | reads `validation/program_results.json`, generates the workbook; the JSON `expects` three product patterns and block A's figures table |

## Files read

In full: the 8 scripts of `rule/tools/`, the 8 of `optimization/tools/`, `validation/build_hand_calculation.py`, the four
English specs of the block, `optimization/move.csv`, `.gitignore`, `database/tools/dbsource.py`; `sysgraph/process/CHARTER.md`,
`sysgraph/process/LEDGER.md`, the six schema tables, `sysgraph/tools/build.py`, `sg_base.py`, `sg_universe.py`,
`sg_curated.py`, `sg_cand.py`, T's report.
In part: the five rule tables and the two test tables (header, sampled rows, counts by program), the four `.zh.md`
translations (head and the master statement), the 13 examples (keys), `validation/program_results.json` (note and
`source` fields), `rule/STATUS.md` (head), `rule/library_gaps.md` (head), `.mcp.json` (the four entries that run my
modules), `.env.example` (key names), `sysgraph/tools/sg_text.py` and `query.py` (the parts on mentions and paths),
`agent/tools/case_server.py:185-192`, `agent/tools/impact.py` (head, the list of functions, line 173),
`agent/tools/read_index.py` (lines 8 and 199), `agent/orchestration_cli_spec.md:232-236`, the source files of blocks A, L
and W (as leads for ids).
Never opened: see the first paragraph.

## Unverified

Nothing in the sources is marked `unverified`. Two things I could not establish, and no edge rests on them:

- how `optimization/examples/fx_case001.json` was produced: it has the nine keys `fx.py` writes (`fx.py:226-227`), four
  example inputs name it, no record of the run exists;
- which command produced the runs behind `validation/program_results.json`: its `source` fields name a run id, or the
  day, the commit and the library version; `git grep` finds no script that writes the file.

Three outputs have no pattern because their place is the caller's free choice: `--out` of `optimization/tools/fx.py`,
`savings_map.py` and `lever_audit.py`.

## Open, and what I need from others

- **Supervisor, charter §9.1 path 4** ("the library tables → the rule build → `rule/rule.sqlite` → the evaluator → the
  optimizer"): no code reads `rule/rule.sqlite`. Checked: `git grep "rule\.sqlite"` over the tracked files hits only
  `rule/tools/build.py` (lines 4, 11, 380, 422), `rule/STATUS.md` and the rule spec with its translation; a grep of
  the Python files on disk in `database/tools`, its `slicers`, `export`, `apps/api`, `agent/tools` hits nothing. The
  chain that exists is: library tables → `Library` (`rule/tools/common.py`) and the rule tables → `RuleSet`
  (`rule/tools/eval.py`) → the optimizer; the rule build checks the same tables and writes `rule.sqlite` and
  `STATUS.md` beside it. The graph cannot truthfully hold the path as worded; the path needs an amendment or a ruling
  before auditor AC tests it.
- **L**: countersign 22 `reads`.
- **A**: countersign 8. Its two patterns inside a products directory are its own and correct as far as I checked the
  writing lines (`agent/tools/read_index.py:199`, `agent/tools/impact.py:173`). `agent/tools/case_server.py:190-191`
  parses the coverage-gap lines of the generated `rule/STATUS.md` (A's edge): the format of those lines is a contract
  between `rule/tools/build.py::write_status` and that function.
- **W**: countersign `fx.env_value reads file:.env`.
- **T**: calls the extractor does not resolve, each checked absent in an in-memory build of today, with the call line:
  `relocate.company_tax`, `stays_resident`, `liquidation` → `eval.eval_cell` (`optimization/tools/relocate.py:56, 84,
  182`, through `from optimize import ev`); `Checker.rerun_hops` → `eval.eval_cell` (`optimization/tools/check.py:112`,
  `op.ev.eval_cell`); in `optimization/tools/mcp_server.py`: `State.run` → `dbsource.online`, `dbsource.remote`
  (lines 144-146, `fxmod.dbsource…`), `State.run` → `Optimizer.run` (156), `State.evaluate` → `Optimizer.evaluate`
  (176), `State.product_check` → `Checker.run_all` (305); `savings_map.main` → `Query`
  (`optimization/tools/savings_map.py:75`); `Optimizer.conduct_runs` → `Optimizer.run`
  (`optimization/tools/optimize.py:2653`, `child.run(sub)`). I file them in the review file of phase 2.
- **Phase 2 for me**: 294 countersignatures, the ring review of block A, the mechanical review of my turf.

## Seen in the system

Each item was read at the lines named on 2026-12-25. None was changed.

1. `optimization/tools/test_mcp_server.py:24` sets `DEFAULT_WORK` to an absolute path in the temporary folder of one past
   session under a user profile; `--work` defaults to it (line 35) and the folder is removed and rebuilt at the start
   (lines 38-41). On another machine the test needs `--work`.
2. `optimization/tools/fx.py:175, 243` read the key `bot_api_key` from `.env` (`env_value`, line 88); `.env.example` does
   not list it (0 hits).
3. `.mcp.json:151` configures a third process `tax-opt-calc` with `--only` (line 165). None of the four optimization
   spec files mentions `--only` or `tax-opt-calc` (0 hits); the role table of `optimization/optimization_mcp_spec.md` §4
   knows two processes. That process names itself `tax-opt` (`optimization/tools/mcp_server.py:330`); the filter's
   comment cites `agent/retrieval_spec.md` §5.3 (line 332).
4. `optimization/optimization_layer_spec.md` §8, line 404, documents `optimize.py run --facts … --destinations … --date …`
   with one switch per input; the code's `run` takes `--input` and `--out` (`optimization/tools/optimize.py:2796-2797`),
   which the "Input file" paragraph of the same section describes (line 411). The two parts of §8 disagree.
5. Same spec, §6: "The CLI is `optimization/tools/optimize.py`" (line 356) heads a table of 14 functions; the CLI has
   five subcommands (`optimize.py:2795`; the status note at line 413 calls the others internal). Row "`version` → version.json"
   (line 373): the subcommand prints the rule layer's version and writes nothing (`optimize.py:2803-2804`).
6. Same spec, §7 item 10 (line 397) gives the columns of `optimization/optimization_test.csv` as `test_id, facts,
   destinations, date, answers, expect`; the header is `test_id,input,expect`.
7. `optimization/tools/check.py:110-116`: the comparison of `penalty/` with a fresh `eval_cell` ends in `pass`, with the
   comment "values checked in exposure()"; the class has no method `exposure` (the exposure totals are compared in
   `tax_rank`, lines 215-222). §7 item 2 of the spec (line 388) lists that comparison as a check.
8. `optimization/tools/check.py:257`: `used = any(… and False …)  # placeholder`; the value is not used afterwards.
9. `optimization/tools/check.py` contains none of the words `precondition`, `interest_cap`, `fine_min`, `fine_max`,
   `diff.json`, `x-` (grep counts 0), which §7 items 1, 8 and 9 of the spec (lines 387, 394, 396) name. Whether those
   parts are checked under other names I did not establish.
10. Both MCP specs say "FastMCP of the Python `mcp` package" (`rule/rule_mcp_spec.md:38`,
    `optimization/optimization_mcp_spec.md:41`); the code imports `MCPServer` from `mcp.server.mcpserver`
    (`rule/tools/mcp_server.py:159`, `optimization/tools/mcp_server.py:326`).
11. `optimization/tools/optimize.py:2419`: the parameter `extra_only` of `Optimizer.products` occurs nowhere else in
    `optimization/tools/`.
12. `rule/rule.sqlite` is written at every rule build (`rule/tools/build.py:487`) and read by no code (see "Open").
13. `optimization/optimization_mcp_spec.md:80`: "No changes to existing product files (`evaluate` only adds …)".
    `Optimizer.evaluate` ends with `return self.products(out, cands)` (`optimize.py:2741`), which writes the files of
    the directory again under the same names; "only adds" can hold for the entries, not for the files.
14. The optimizer MCP test calls 15 of the 17 tools, not `scenarios` and `penalty` (the `call(…, "<tool>"` lines of
    `optimization/tools/test_mcp_server.py`); the rule MCP test calls all 14.
15. `requirements/<cand_id>.json` has two writers with two shapes: `Optimizer.products` writes `version`, `cand_id`,
    `requirements` (`optimize.py:2485`), the `requirements` subcommand writes `cand_id`, `requirements` (line 2821);
    the spec says "Each file carries `version` in its header" (`optimization/optimization_layer_spec.md:337`).
16. `optimization/optimization_mcp_spec.md:19`: the run id is "date + first 8 characters of the input hash"; the code
    hashes the input together with `optimize.py`, `rule/rule.csv` and `database/param.csv`, or the remote digest of the
    parameter table (`optimization/tools/mcp_server.py:141-147`).
17. `input.json` is written into every products directory (`optimize.py:2506`) and read back by `evaluate`,
    `requirements` (line 2811) and the MCP module (`optimization/tools/mcp_server.py:212`); neither optimization spec
    names it (0 hits).
18. `rule/tools/build.py:487-488` writes `rule.sqlite` and `STATUS.md` before it returns 1 on errors (line 494): a
    failed build still replaces both generated files.
19. `rule/tools/query.py:224` declares `--json` (usage text, line 14) and never reads it.
20. `agent/orchestration_cli_spec.md:234` says the preview card `update.json` comes "from a new optimization-layer
    subcommand `card`"; the optimizer has no such subcommand (`optimize.py:2795`), the card is computed and written by
    `agent/tools/impact.py` (function `card`, line 134; write at line 173). The spec is block A's.

## Schema proposals

None open. The one this block needs, `tests` from `rule/rule_test.csv` to the rule nodes written by the program, is
T's proposal 1, which the supervisor accepted as ruling S3 (`sysgraph/process/LEDGER.md`). My own count agrees with the
ruling's: test_id = `<rule_id>.<n>` (`rule/rule_layer_spec.md:133`, `rule/tools/build.py:340`); all 1,368 rows resolve to
one of the 453 rules; 426 rules have rows, 27 have none.

Two proposals I had drafted and dropped after reading the build's output (R1.3: no machinery for a condition that does
not occur): curated dynamic `calls` (the program resolves the cross-layer calls except the ones listed for T above), and
a `documents` edge for `rule/library_gaps.md` (the program's `refers_to` edges from its sections to `database/` files
and `rule/tools/trace.py` already carry the relation).

## Cache hygiene

Scratch folder (charter §10) deleted at the end of the phase, the generator with it: from now on the JSON Lines files
are the only source of block R, and a fix is a patch of them, verified by the build. Every Python run used
`PYTHONDONTWRITEBYTECODE=1`; no `__pycache__` under `sysgraph/`. The bytecode folders inside `rule/tools/` and `optimization/tools/` carry dates from
2026-11-12 to 2026-12-20: they are older than this work, git-ignored, and I left them alone (the repository outside
`sysgraph/` is read-only for builders). `optimization/products/` is empty.

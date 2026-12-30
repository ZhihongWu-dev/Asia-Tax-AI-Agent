# Block R: `rule/`, `optimization/`, `validation/`
Builder R, campaign round 1 of 2026-12-27 (defects 17, 19-22, 35, 36, 48, 61, 64; uncommitted). This folder holds 55 file roles (three folder READMEs added in phase 2), 126 nodes, 958 edges and 31
dismissals (rows of its JSONL files). `python sysgraph/tools/build.py --check --block R --candidates --stale` then: every column 0.

## What it is
- **`rule/`** is the law as data, read-only for every caller. Five authored tables: `rule.csv` 453 rows, `variable.csv` 96, `predicate.csv` 11,
  `decision.csv` 206, `rule_test.csv` 1376 (`csv.DictReader`). `tools/common.py`: the vocabulary and `Library` (six library tables, from the folder
  or the remote through `database/tools/dbsource.py`); `eval.py` the evaluator (`RuleSet`, `eval_cell`, `eval_flow`, `eval_transfer`); `query.py`,
  `rule_tool.py`, `trace.py` the other read-only functions; `build.py` checks, runs the golden tests, generates `STATUS.md`.
- **`optimization/`**: `tools/optimize.py` (`Optimizer`) enumerates structures and evaluates every hop through `rule/tools/eval.py`; `relocate.py`
  is the relocation study that `Optimizer.run` calls; `fx.py` fetches exchange rates (five `ext` nodes); `check.py` checks a products directory and
  runs `optimization_test.csv` (12 rows) and `counterfactual_test.csv` (36), removing each test's products folder after its row (2026-12-27);
  `test_check.py` tests three of its checks on tampered copies; no test covers `savings_map.py` and `lever_audit.py` (hand-run tools).
- **`validation/`**: `build_hand_calculation.py` reads `program_results.json` (written by `program_results.py` since 2026-12-27; the present content
  is from 2026-12-20), generates `hand_calculation.xlsx`.

## Entry points
- 29 `cmd` nodes: one per script with a `__main__` block (17 of 19; not `common.py`, `relocate.py`); for `optimize.py` (five subcommands) and
  `query.py` (nine) the node is the subcommand. 31 `mcptool` nodes: 14 of `rule/tools/mcp_server.py`, 17 of `optimization/tools/mcp_server.py`;
  this block writes `exposes` (115; by S115 the declaring function and what it calls itself), A `offers`, `served_by`. `run`, `diff`: front only.

## Stores
- Authored: the five rule tables, `move.csv` (6 rows), the two test tables, 13 example files, `rule/library_gaps.md` (a memo to L). Generated
  and in git: `rule/STATUS.md` (by `rule/tools/build.py`), `validation/hand_calculation.xlsx`. `rule/STATUS.md` is read by block A's
  `agent/tools/case_server.py::rule_jurisdictions`. `rule.sqlite`, which no code read, was dropped on 2026-12-27 (`cleanup/REGISTER.md`).
- Runtime: 32 `pat` nodes, 31 by `optimize.py`: `pat:cases/<case>/intake/products/<run>/`, its 19 files, five families `<folder>/<id>.json`,
  `relocation.json`, `diff.json`, sub-runs `conduct/<name>/`, `relocation/<id>/`; the same layout at `optimization/products/test-<id>/` and
  `…/<case>/`, plus `optimization/products/<case>/fx.json` by `fx.py` (S119). A pattern names a place (S120): case patterns for case runs (MCP
  tools), `optimization/products/<case>/` for command-line runs (`optimize.py`, `check.py --products`, `diff`), `test-<id>/` for test rows; no
  file nodes there (the folder edge's note names the files). A CSV is its `file:` node (S27), with `table:` and `tests` (S3: 426 rules) under it.

## Where the data edges sit, and the charter's paths on this turf (charter §7; rulings S52, S55, S78 to S82)
- 228 `reads`, 121 `writes`. Own access: 105, 38. Loaded content: 79 `reads` of rows taken by attribute of a `Library`, `RuleSet` or `Optimizer`
  (24 also call or build it); `Optimizer.moves`, `fx`, `favourable` serve 2 or 3 of 89 methods: no class edge (S99). Class: 23 (constructor loads),
  6 on the remote; 12 at `cmd`/file nodes; 3 build a reader's path. `writes`: 4 build a folder's path; clause 3: 76 with `through`, 2 on `--out`; 1 cmd.
- Path 4, folder mode: `database/param.csv` → `Context.eval` (loaded content) → `eval_cell` → `eval_flow` → `Optimizer.eval_hop` → `candidate_hops`
  → `Optimizer.products` → a product file. Ask `--carry`: returned rows reach the caller, `calls` flows only downwards.
- Paths 4 and 7, remote mode: `ext:supabase` → `Library`, `RuleSet`, `RuleTool`, `Tracer`, `Query`, `Optimizer` (class edges with the attribute
  `when`) → their methods. Limit (S82): five functions handed the library (`rule/tools/build.py::check_decisions`, `coverage`, `operand_type`,
  `write_status`; `savings_map.py::standard_input`) are reached only round the folder's tables.
- Path 2: `…/intake/facts.json` → `orchestrate.run_input` (A) → `…/intake/run_input.json` → `State.run` → a product file: 2 steps with `--carry`
  (it hands the input down, S79); `--flow` through `Optimizer.run` → `Optimizer.products`; `optimize.py run` is not on it. Rule tables →
  `rule/tools/build.py::main` → `STATUS.md`: either flag. 56 edges carry `dynamic=yes` (one `imports`, 55 `calls`).
- On the case products folder as a whole (S78, S84): the `generates`, `State.run` (names it), `Optimizer.run` (clears, fills it); both `evaluate`
  rewrite files of an existing one (edges there: 16, 13). `build_graph`, `path_weight`, `exposure` fill `Optimizer.hops_store`: no `writes`, `calls`.

## Kept consistent by hand (`mirrors`, 42)
- 9 from a spec rule to the house rule it restates (S17: English master, authored text, quotes, law tables, goals' "not done", Python twice; 2 `conv`).
- 7 example inputs derived by hand from a case or another example; the MCP test's stand-in of `facts.json` (S31); `flat_facts`, which repeats its
  layout; 6 of the hand calculation (three example inputs, one case's facts, the library's quotes typed in, decision D-cn-11).
- 18 for names and constants written out where their source is not read: ids and names of parameters, variables, rules and one law document in
  `optimize.py`, `relocate.py`, `savings_map.py`, `check.py`, `rule/tools/eval.py`, `common.py`, `mcp_server.py`; `JUR_CCY`, `CCY_ALIAS`, `SUBJECTS`,
  `SLOTS`, the lever audit's two sets; §3 of the two MCP specs; `fx_case001.json`; `optimize.py` `TERMS` (spec §0, S132). None where it is read.

## Not modelled (S119: a place only the user names, or outside the checkout), sections without an edge (O9, S132), unverified
- `optimization/tools/savings_map.py::main` writes `--out` (line 82; usage line 6 `--out <file.csv>`), `optimization/tools/lever_audit.py::main`
  `--out` (line 84; usage line 6 `--out <file.md>`); `rule/tools/trace.py::main` reads `--items` (line 155; usage line 9, help line 140); the
  `--work` root of `optimization/tools/test_mcp_server.py` (by default a new temporary folder taxopt-mcptest-*, removed at the end); the
  temporary folders of `optimization/tools/test_check.py` (taxopt-checktest-*) and `validation/program_results.py` (taxval-*).
- Governing no single thing, so no section edge: `rule_layer_spec` §0 (the layer as a whole), §1 and §8 (overview and index of §2 to §10), §9
  (simplified examples, not copies of `rule.csv`); `optimization_layer_spec` §4.9 (size estimates). The MCP specs' §1, §3, §7 (rule §4) specify the server.
- 31 dismissals: 3 candidates the MCP tests give to be refused, 10 product reads where no file node is (3 `check.py`, 7 MCP-test work root),
  18 files in the temporary folders of `test_check.py` (12) and `program_results.py` (6).
  Not opened: the workbook, `cases/`. Unverified: the origin of `fx_case001.json`. Schema proposals: none.

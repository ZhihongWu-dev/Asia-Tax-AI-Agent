> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Round 1, phase 2 (CONVERT): report of builder R". It records the state of the graph and the repository on
> 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Round 1, phase 2 (CONVERT): report of builder R

Block R = `rule/`, `optimization/`, `validation/`. Branch `ui-shell`, HEAD `6231c76`, 2026-12-25. Everything I wrote is in
`sysgraph/blocks/R/` and this file; `git status --short` shows only `?? sysgraph/`. Never opened: `.env`, `key.md`, anything
under `cases/`, `rule/rule.sqlite`, `validation/hand_calculation.xlsx` (binary). Nothing of the system was run, and never
the plain `build.py`: only `--check` and `--out <my scratch folder>`.

## Delivered

| Path | Rows | Change in this phase |
|---|---|---|
| `sysgraph/blocks/R/edges.jsonl` | 821 | 667 + 155 new − 1 removed; the notes of 2 phase-1 edges rewritten |
| `sysgraph/blocks/R/nodes.jsonl` | 123 | + 2 `conv` (restated rules of the optimization spec that had no node) |
| `sysgraph/blocks/R/dismissed.jsonl` | 3 | 13 − 10: ten data candidates are edges now |
| `sysgraph/blocks/R/file_attrs.jsonl` | 51 | unchanged |
| `sysgraph/blocks/R/NOTES.md` | 60 lines | rewritten to the present state |

**Done-condition.** `python sysgraph/tools/build.py --check --block R --candidates`, run after the last change to my
sources: block R `errors 0, warnings 0, open_candidates 0, cut_to_sign 332, unverified 0`; whole graph `nodes=5388
edges=24009 errors=0 warnings=0 open_candidates=0 uncountersigned=785 unverified=0 hash=26044c19161795fc` (all five
blocks 0 errors and 0 open candidates). Run again at 11:33, after the notes and this report were written: the same row
for R, whole graph `nodes=5389 edges=24021 errors=0 warnings=0 open_candidates=0 uncountersigned=785 unverified=0
hash=a47cdc118c5f5ad3`. That line moves without a change of my sources: the program also reads the text under
`sysgraph/` (the sections of my notes are nodes of block T), and T changed `sysgraph/tools/sg_text.py` in between
(11:31). `--check` never broke.

## Counts, with definition and source

- **Rows** = lines of the JSON Lines files, read back by program after the last change: 821, 123, 3, 51. Edge types:
  `specifies` 171, `reads` 151, `exposes` 122, `calls` 77, `governs` 67, `writes` 48, `tests` 46, `checks` 43, `mirrors` 41,
  `generates` 34, `documents` 8, `expects` 7, `depends_on` 5, `imports` 1. Node kinds: `mcptool` 31, `pat` 31, `conv` 28,
  `cmd` 27, `ext` 5, `env` 1. All 944 nodes and edges have status `verified`.
- **Phase 2 difference** = keys (src, type, dst) of the present file against my copy of the phase-1 file: 155 new (`calls`
  77, `mirrors` 41, `reads` 21, `documents` 8, `specifies` 4, `governs` 3, `checks` 1), 1 removed (`tests`). 78 edges
  carry `dynamic=yes` (77 `calls`, 1 `imports`).
- **Evidence items** = `{path, quote}` objects in the `ev` lists: 1,429 (204 on nodes, 1,225 on edges) from 49 files, 12
  of them outside the block (`.gitignore`, `.mcp.json`, `AGENTS.md`, `agent/front_agent_spec.md`,
  `agent/tools/orchestrate.py`, `case_end2end_jp/facts.json`, `database/doc.csv`, `database/jurisdiction.csv`,
  `database/param.csv`, `database/tools/build.py`, `database/tools/dbsource.py`, `goals.en.md`). The build finds every
  quote (errors 0).
- **Last test build** (`build.py --out <scratch>`, hash `26044c19161795fc`, the same as the check after my last source
  change); the numbers
  below are counted from its `edges.csv`, `nodes.csv`, `cut.csv`, `candidates.csv`, `violations.csv`:
  - curated edges written by R: 821, of them cut 64 = L 36 (`reads` 22, `mirrors` 7, `calls` 6, `documents` 1), A 16
    (`mirrors` 4, `reads` 4, `specifies` 5, `governs` 2, `expects` 1), W 12 (`mirrors` 11, `reads` 1). New in this phase:
    33 (L 14, W 11, A 8).
  - cut edges R has to sign in phase 3 (R among the signers): 332 = A 172 (`reads` 93, `offers` 48, `documents` 17,
    `served_by` 4, `calls` 4, `mirrors` 4, `imports` 2), W 147 (`realised_by` 59, `governs` 24, `documents` 14, `expects`
    11, `reads` 10, `generates` 9, `mirrors` 8, `calls` 7, `specifies` 4, `checks` 1), L 8 (`mirrors` 4, `reads` 4), T 5
    (`reads` of the five rule tables by `sysgraph/tools/sg_law.py`). It was 317, 321 and 327 at my three checks before
    this one: the number moves while others convert.
  - candidates with block R: 145 = `cli` 27, `mcptool` 31, `data` 87; accounted 142, dismissed 3, open 0.
  - violations: 0 rows (at the check before, 52 rows, all of block T).
  - mechanical edges with block R: 6,539 (`contains` 1,253, `calls` 780, `cites` 752, `uses_var` 680, `uses_param` 618,
    `in_jur` 559, `in_slot` 453, `tests` 426, `refers_to` 379, `interpreted_by` 289, `uses_pred` 213, `implements` 85,
    `imports` 34, `cochanges` 7, `overrides` 7, `translates` 4); the program's nodes of block R: file 51, dir 6, sym 347,
    sec 143, table 13, rule 453, var 94, lawdec 106, pred 11, slot 9.
- **Tables** (rows by `csv.DictReader`, 2026-12-25): `rule/rule.csv` 453, `rule/variable.csv` 94, `rule/predicate.csv`
  11, `rule/decision.csv` 205 rows with 106 distinct ids, `rule/rule_test.csv` 1,368, `optimization/move.csv` 6,
  `optimization/optimization_test.csv` 12, `optimization/counterfactual_test.csv` 33; 13 files in `optimization/examples/`.

## Method

Read first, from the files: the charter (in full at the start of the phase; §4.1, §4.5, §6 to §9, §12, §13 again before
this report), the ledger's section "Scope" and the rulings S1 to S51, `blocks/T/NOTES.md`, `construct/T-1b.md` §2 item 9
and §4, my `construct/R.md`, the six schema files. Then one re-runnable patch script in my scratch folder: it took the
three phase-1 files, applied every conversion below, looked up each quote in its file at the line I had read, and
wrote the files with `json.dumps(obj, ensure_ascii=False)`; a second, small one of the same make added the five last
`mirrors` (conversion 3). After each step `--check`; for the paths a test build and
`query.py --snapshot <dir> path … --flow | --carry`. Every line number in this report was opened today; where a query is
quoted, it ran on the last test build (every path, impact and brief query was repeated on it after my last change).

## The conversions

### 1. S16: the eleven calls

All ten of T's edges are right; the eleventh is mine. Checked on the last test build against the line in the code and
the function around it (`ast`):

| Line | Call in the code | Edge on the build | |
|---|---|---|---|
| `optimization/tools/relocate.py:56` | `ev.eval_cell(opt.rs, "%s\|company\|final\|*" …` | `company_tax --calls--> eval.py::eval_cell`, mech, exact | right |
| `relocate.py:84` | `ev.eval_cell(opt.rs, "%s\|company\|residence\|*" …` | `stays_resident --calls--> eval_cell`, mech, exact | right |
| `relocate.py:182` | `ev.eval_cell(opt.rs, "%s\|company\|exit\|*" …` | `liquidation --calls--> eval_cell`, mech, exact | right |
| `optimization/tools/check.py:112` | `op.ev.eval_cell(self.opt.rs, stored["slot_key"] …` | `Checker.rerun_hops --calls--> eval_cell`, mech, exact | right |
| `optimization/tools/mcp_server.py:144` | `fxmod.dbsource.online(self.db)` | `State.run --calls--> dbsource.py::online`, mech, exact, count 2 (lines 144, 145) | right |
| `mcp_server.py:146` | `fxmod.dbsource.remote().digest("param")` | `State.run --calls--> dbsource.py::remote`, mech, exact (and `--calls--> Remote.digest`, mech, by name) | right |
| `mcp_server.py:156` | `summary = o.run(out)` | `State.run --calls--> Optimizer.run`, mech, name | right |
| `mcp_server.py:176` | `summary = o.evaluate(p, nodes, list(moves or []))` | `State.evaluate --calls--> Optimizer.evaluate`, mech, name | right |
| `mcp_server.py:305` | `fails = chk.Checker(p).run_all()` | `State.product_check --calls--> Checker.run_all`, mech, exact | right |
| `optimization/tools/savings_map.py:75` | `q = op.Query(op.RULE, op.DB)` | `main --calls--> query.py::Query` and `Query.__init__`, mech, exact | right |
| `optimization/tools/optimize.py:2653` | `child.run(sub)` after `child = copy.copy(self)` (2649) | `Optimizer.conduct_runs --calls--> Optimizer.run`, curated, `dynamic=yes` | written |

The cause of the eleventh is general (an object the extractor cannot type), so I looked for its other occurrences
before stopping at one (R1.1: the ruling's condition, "a call the extractor cannot see", holds far beyond one line).
An `ast` scan of the block's scripts with a table of 37 receiver expressions in 14 files, each receiver's class read in
the code first (`self.rs`, `rs`, `opt`, `opt.rs`, `st.q`, `st.tool`, `self.lib`, `self.remote`, `o`, …), compared with
the build's `calls`; plus two hand-overs of bound methods read in the code: `Checker.run_all` calls its seven checks
through a tuple (`optimization/tools/check.py:287-289`), and three `Query` methods are handed to `State.guard`
(`rule/tools/mcp_server.py`). Result: **77 curated `calls` with `dynamic=yes`**, 34 distinct callers, 44 distinct
targets; by caller's file: `rule/tools/eval.py` 14, `rule/tools/mcp_server.py` 14, `rule/tools/test_mcp_server.py` 11,
`optimize.py` 9, `relocate.py` 8, `check.py` 7, `query.py` 5, `savings_map.py` 4, `common.py` 4, `build.py` 1. Six are
cut into block L's `Remote` (`rows`, `clauses`, `clause` twice, `digest`, `version`). What the scan settles and what
not: it sees a call whose receiver is written as one of the 37 expressions; a receiver under another name, or a call
through `getattr`, it does not see. Its weight: of the 12 callers of `RuleSet.pvalue` on the build the program gives 2.
If the extractor later resolves one of them, the build reports the pair as redundant and I remove mine.

### 2. S3 and S5: the program's `tests` and `pred`

- Removed: `file:rule/rule_test.csv --tests--> file:rule/rule.csv`. Condition checked: it repeated the program's edges
  for 426 rules and said too much for 27. My count from the table: 426 of the 453 rule ids are named by a `test_id`
  (text before the last dot, the reading of `rule/tools/build.py:340`), 27 are not; the build has 426 mechanical `tests`
  edges onto `rule:` nodes. After the removal `impact file:rule/rule.csv` still names the test table ("`table:rule/rule_test.csv`
  … +425 more edges … 1368 tests in all"), the rule build and `optimization/counterfactual_test.csv`.
- No curated edge of mine touches a `rule:` or `pred:` node (0 of 821); the build holds 11 `pred` nodes and 213
  `uses_pred` edges, all the program's. `file:rule/rule_test.csv --tests-->` and `--expects--> eval.py::eval_cell` stay:
  they say what the table tests as code, which the program does not write.

### 3. O13, S23, S17, S31: `mirrors` (41, all new)

Rule I applied (R1.1, R1.3): an edge where two places are kept the same by hand and no carrying edge already leads from
the original to the copy's file. So none where the copy's file imports the original's file, and none where a script
itself reads the table whose names it writes out: the import or the read puts the file at distance 1 of the original.
Block A drew the same line (`convert/A.md`, D3).

| Group | n | What |
|---|---|---|
| S17 | 9 | a rule my specs restate → W's house rule: English master (`rule/rule_layer_spec.md:3` → `AGENTS.md:60`); authored text and quotes (`:7` → `AGENTS.md:61`, two targets); law tables not changed to pass a test (`optimization/optimization_layer_spec.md:398` → `AGENTS.md:62`); the three "not done" items (`optimization_layer_spec.md:22` → `goals.en.md:75, 76, 77`); Python 3.11 (`rule_layer_spec.md:297`, `optimization_layer_spec.md:408` → `AGENTS.md:41`). Two `conv` nodes added for restatements that had none, with 3 `governs` and 1 `checks` |
| S23 | 7 | example inputs derived by hand: `case001.json` ← `case_end2end/facts.json` (its line 3 names it); `case_jp_sg_individual.json` ← `case_end2end_jp/facts.json`; `case001_valued.json` and `case_relocate_group.json` ← `case001.json`; `case_remit_sg.json` ← a case's `facts.json` (the pattern); `case_remit_sg_open.json` ← `case_remit_sg.json`; `case_remit_sg_received.json` ← `case_remit_sg_open.json` |
| S31 | 2 | the stand-in of `facts.json` that `optimization/tools/test_mcp_server.py::main` builds (line 41); `rule/tools/mcp_server.py::flat_facts`, which repeats the layout of `facts.json` (line 51) |
| hand calculation | 6 | `cn_reloc`, `jp_exit`, `kr_exit` type in the inputs of three example files (`validation/build_hand_calculation.py:240, 336, 363`); `jp_sg` a case's facts (line 134); the file types in values of `database/param.csv` with their quotes (lines 6, 409); `cn_reloc` restates decision D-cn-11 of `rule/decision.csv` (line 297) |
| names and constants | 17 | see below |

The seventeen, each a place where a name or a value of another file is written out and that file is not read for it:

- `optimize.py` → `fx.py`: `CCY_ALIAS`, "as in fx.py" (`optimize.py:60`, `fx.py:56`).
- `fx.py` → `database/jurisdiction.csv`: `JUR_CCY` (`fx.py:54`); 11 of 11 pairs equal the table. Written although
  `library_currencies` (line 84) reads the same column: the pairs are typed in and used in place of the table (lines
  231, 257), a copy of values, not names beside a read. Cut, L.
- `rule/tools/common.py` → `database/tools/build.py`: `SUBJECTS`, `SLOTS` (`common.py:28-29`; L's `build.py:65`). Cut, L.
- `lever_audit.py` → `optimize.py`: `FAVOURABLE` equals `FAV_EFFECTS` (`lever_audit.py:21`, `optimize.py:51`), and
  `DERIVED_BY_OPTIMIZER` names facts the optimizer sets; the script imports only `common`.
- §3 of `optimization/optimization_mcp_spec.md` → §3 of `rule/rule_mcp_spec.md`: "Conventions (shared by the four
  services)", seven bullets each (lines 41-47 and 38-44). L wrote the same from its MCP spec to both.
- `optimize.py` → `database/param.csv`: four parameter ids and one prefix (lines 65, 66, 1086; line 616 keeps the
  ids of the prefix that end in `_rate`), three id patterns (503, 724, 1167), one ending (1649) and three names of
  deadline parameters (1674-1679). Cut, L.
- `optimize.py`, `relocate.py`, `savings_map.py`, `rule/tools/mcp_server.py` → `rule/variable.csv` (4 edges): fact names
  as literals (`optimize.py:57, 68`; `relocate.py:48`; `savings_map.py:30-40`; `mcp_server.py:47`).
- `savings_map.py` → `database/param.csv`: the id pattern `"%s.final.cit_rate"` (line 29). Cut, L.
- `optimization/examples/fx_case001.json` → `fx.py::fetch`: the stored result of `fetch` (nine keys in the order of
  `fx.py:226-227`, entries as line 203). Four example inputs name the file as their `fx` (`case001.json`,
  `case001_valued.json`, `case_relocate_cn.json`, `case_relocate_group.json`), and the `basis` of one row of
  `optimization/counterfactual_test.csv` (line 23) cites a rate from it.
- `rule/tools/eval.py::treaty_rate` → `database/param.csv`: the id pattern `"%s.outbound_wht.%s"` and four names of a
  treaty's dividend parameters (lines 586-589; 18, 22, 24 and 27 ids); the table's reader is `Library` in
  `common.py`. Cut, L.
- `rule/tools/common.py` → `rule/variable.csv`: `SCHEDULE_INPUTS`, two variable names (line 63). A miss does not stay
  silent: the rule build reports it through every rule with the effect `schedule` (`rule/tools/build.py:222-227`; 21
  such rules).
- `optimization/tools/check.py::Checker.rerun_hops` → `rule/variable.csv`: the fact `overdue_months` (line 113).
- `optimize.py::Optimizer.one_off` → `rule/rule.csv`: four endings of rule ids by which the buyer's and the seller's
  stamp rules are told apart (lines 2063-2065); 5 of the 453 rule ids end so.
- `optimize.py::Optimizer._transfer` → `database/doc.csv`: the citation `cn.sta.2015-07#i6` in two derived facts
  (lines 1937, 1942); the document is line 20 of the table, the clause line 1754 of `database/clause.csv`. Cut, L.

The last five came from a lead. L's convert report (§7) named `treaty_rate`; I opened the lines and found it true.
One miss of a kind means the kind was not searched (R1.1: the lead's condition holds beyond its one line), so I
scanned the 17 scripts by program for every name of a table row written out in code: string literals (docstrings
apart), keyword arguments, the arguments of prefix and suffix tests, ids inside longer strings and comments; against
the 991 parameter ids and their name parts, 94 variable names, 11 predicate keys, 453 rule ids and their endings, the
ids of both decision tables (106, 57), 319 document ids, 55 treaty pairs, 6 move ids. Beside the five edges the scan
completed the note of `optimize.py` → `database/param.csv` (lines 616, 1649, 1674-1679 were not named) and showed
that no rule id, decision id or treaty pair is written out in any script (one rule id stands as a usage example in
the module docstrings of `rule/tools/query.py` and `rule_tool.py`; D-cn-11 in the hand calculation has its edge).

Not mirrored, each condition checked: `SIDES` (`eval.py:25`, `optimize.py:52`, `relocate.py:20`), `SUBJECTS`
(`common.py:28`, `optimize.py:53`, `savings_map.py:25`), `SIX` against `SLOTS`, `KEYWORDS` (`common.py:151`,
`lever_audit.py:27`), `relocate.CONDUCT` against `optimize.CONDUCT_KEYS`: in each pair the copy's file imports the
original's (`optimize.py:39-40`, `relocate.py:45`, `savings_map.py:23`, `lever_audit.py:19`). The five examples that
call themselves fictitious and name no source. Inputs that only use variable names (the examples, the two optimizer
test tables, and the literals of `rule/tools/test_mcp_server.py`: three variable names and one predicate key, a
test's inputs): they are data the program reads, not a second statement. Scripts that read the table themselves:
`rule/tools/eval.py` (10 variable names in `eval_flow`, `eval_transfer`, `schedule_value`,
`parent_treaty_not_worse`; `RuleSet` reads the table at line 44), `lever_audit.py` (the 12 names of
`DERIVED_BY_OPTIMIZER`; it reads the table at line 39, and the set has its edge onto `optimize.py`),
`rule/tools/common.py` against `database/param.csv` (`INTEREST_PERIODS`, line 62: five endings, met by 14 ids;
`Library` reads the table), `fx.py::fx_rule` (the prefix `fx_rate_`, line 104, in the function that reads the
table), the move ids in `optimize.py` (it reads `optimization/move.csv`). Jurisdiction codes in branches (`LOW_TAX`,
the sources of `fx.py`): keys whose rows are permanent, as L decided for its own code. `mirrors` is written once
from the copy's side; on the build no pair stands in both directions (0 of 311 `mirrors` edges).

### 4. What the phase-1 report left open

- **Data candidates dismissed for lack of a truthful end (10 of 13)**: with S31 and the rule "one pattern per kind of
  product file" they are edges now: `check.py::run_tests` reads eight product files of a test directory, the optimizer's
  MCP test six, and its `facts.json` is a stand-in (`mirrors`). Each note says where the file lies. The three that stay
  dismissed were read again: an invalid input the test writes to be refused, and two paths given only to be refused.
- **The input of a run (O9)**: `sec:optimization/optimization_layer_spec.md#8` and `#3 --specifies--> Optimizer.__init__`,
  and §8 `--specifies-->` the two intake patterns that are handed over (4 edges, 2 cut to A).
- **`documents` (S20, S32)**: 6 from `file:optimization/tools/fx.py`. Its docstring (lines 10-20) says for which
  jurisdiction each of the five rate sources is used and is the only text that names the key `bot_api_key` (5 hits of
  the name in the tracked files, all in that file; the spec says only that Thailand's source "needs a key",
  `optimization/optimization_layer_spec.md:121`). The section-level tie of the spec to `fx.py` is the program's
  (`fx.py --implements--> sec:optimization/optimization_layer_spec.md#3`, from the citation in line 2).
- **`rule/library_gaps.md`** (role `doc`): phase 1 had dropped its edge because `refers_to` "already carries the
  relation". Checked now and reversed: on a test build `impact file:database/param.csv` named the memo only under
  `--all` (a mention of a folder above the changed file is hidden by default). Two edges: the file `--documents-->
  dir:database/` (line 3: "For the collectors of `database/`."), its §4 `--documents--> file:rule/rule.csv` (lines 32,
  34). The memo now stands in the default list of that impact.
- **The eleven calls** and the proposal I had dropped ("curated dynamic calls"): reversed by S16, see 1.
- **The format contract of `rule/STATUS.md`** (phase 1, for A): no `mirrors` needed. `path
  sym:rule/tools/build.py::write_status sym:agent/tools/case_server.py::rule_jurisdictions --carry`: 2 steps (`writes`
  @ `rule/tools/build.py:425`, A's `reads` @ `agent/tools/case_server.py:190`).

### 5. The legs of charter §9.1 on my turf

**Path 2: the intake files → the optimizer run → the products of a run.** Stations as the code has them; `--flow`.

| Leg | Printed | In the originals |
|---|---|---|
| `…/intake/facts.json` → `…/intake/run_input.json` | 2 steps: `orchestrate.run_input --reads-->` (`agent/tools/orchestrate.py:551`), `--writes-->` (`:567`); A's edges | lines 551, 567 read |
| `run_input.json` → `State.run` | 1 step: my `reads`, cut (`optimization/tools/mcp_server.py:141`) | `raw = p.read_bytes()`; the path is what `optimizer_run` hands over (`orchestrate.py:573-577`) |
| `State.run` → `Optimizer.run` | 1 step: mechanical `calls` (`mcp_server.py:156`) | `summary = o.run(out)` |
| `Optimizer.run` → the products folder | 1 step: my `writes` (`optimization/tools/optimize.py:2409`) | `res = self.products(out, cands, lab)`; to one file: `Optimizer.run` → `Optimizer.products` → `…/ranking.json`, 2 steps (`:2409`, `:2474`) |

Other stations: `facts.json` → `Optimizer.run`, 2 steps (the front agent's one preview run, `agent/front_agent_spec.md:71`;
by the tool's own description, `optimization/tools/mcp_server.py:79-80`, its input is `facts.json` itself). With `file:optimization/tools/optimize.py`: 2 + 1. With the tool node
`mcptool:optimization/tools/mcp_server.py::run`: `--carry` into it 2 steps (`reads` @141, `exposes` @344), `--flow` out
of it 2 (`exposes` @344, `writes` @148); `--flow` into it prints a 7-step detour, which is right to be one: a tool is
entered from its server, not from the file its code reads. Without stations `run_input.json` → the products prints A's
route of the preview card (`orchestrate.preview` reads @1016, writes `update.json` @1025, a file inside the folder):
two true steps, the same length as the optimizer's. `cmd:optimization/tools/optimize.py run` has no flow walk from a
case's `facts.json`, and that is true: the command reads the file its caller names; a case run goes through the tool.
What was missing and is written: `State.run` and `State.validate_input --reads--> pat:cases/<case>/intake/run_input.json`.

**Path 4: the library tables and the rule tables → `rule/tools/eval.py` → the optimizer → the products.**

| Leg | Asked | Printed | In the originals |
|---|---|---|---|
| each of the six library tables → `eval.py` | `--carry` | 2 steps: `Library --reads-->` the table, cut (`rule/tools/common.py:337, 339, 340, 342, 345, 349`), `RuleSet.__init__ --calls--> Library` (`rule/tools/eval.py:43`) | `self.lib = lib or Library(db)`: the rows return to the caller, a carry leg by §4.1 |
| the same with the remote | `--carry` | `ext:supabase` → `Remote.rows` (`database/tools/dbsource.py:95`) → `Library.__init__` (`common.py:336`) → `RuleSet.__init__` (`eval.py:43`) | lines read |
| `rule.csv`, `variable.csv`, `predicate.csv` → `eval.py` | `--flow` | 1 step: `RuleSet --reads-->` (`eval.py:48, 44, 45`) | lines read |
| `eval.py` → `optimize.py` | `--carry` | 1 step: mechanical `imports` (`optimization/tools/optimize.py:39`); by symbol 3 steps each: `eval_flow` → `Optimizer.eval_hop` (`:479`) → `build_graph` (`:788`) → `Optimizer.run` (`:2406`); `eval_cell` → `Optimizer.exposure` (`:1724`) → `products` (`:2454`) → `run` (`:2409`) | lines read |
| `optimize.py` → the products | either | 1 step: `generates` (`:2409`); `Optimizer.run` → `…/tax.json` 2 steps (`:2409`, `:2473`) | lines read |
| rule tables → the rule build → `rule/rule.sqlite`, `rule/STATUS.md` | `--flow` | file as station: 1 + 1 (`main --reads-->` @ `rule/tools/build.py:441`; `generates` @380, @425). Command as station: 1 + 3 (`cmd --reads-->` @10; `exposes` @432, `calls` @487 / @488, `writes` @380 / @425) | lines read |

Asked the wrong way these legs print true edges that are not the mechanism, as the charter says they must: `--flow` from a
library table to `eval.py` goes through the rule build (3 steps, 2 for `clause.csv`), `--flow` from `eval.py` to
`optimize.py` is a 12-step walk through the remote library. `rule/decision.csv` and `rule_test.csv` reach `eval.py`
only through the rule build (2 steps): the evaluator reads three of the five tables; the other two are read by
`RuleTool`, `Tracer`, `Query.version`, the MCP test and the build, each with its edge.
What was missing and is written: `cmd:rule/tools/build.py --reads-->` the five rule tables (`rule/tools/build.py:10`).
Before, the command read only the six library tables (line 7) while `main` read the rule tables, and `exposes` flows
from the command into `main`: no flow step led from a rule table into the command.

**A limit on path 4, no edge written.** A table is read by the class that loads it (`Library`, `RuleSet`). Its change is
carried to the class and to the callers of the constructor, not to the methods that serve the loaded rows nor to the
functions that are handed the object: `path file:database/param.csv sym:rule/tools/eval.py::eval_cell --carry` prints
"is not carried", the same for `eval_flow`, `RuleSet.pvalue`, `Library.param_effective`, and for `file:rule/rule.csv`
to `eval_cell` and `RuleSet.candidates`. The products are reached from `param.csv` in 2 steps, but through the run id's
hash (`optimization/tools/mcp_server.py:143`), not through the values. The file stations of the charter hold, so G9's
legs hold; what the graph cannot answer is "this column of `param.csv` changes: which functions use the rows".
Size: 72 lines in 8 files of the block match `\.(params|docs|juris|codes|absences|treaties|clause_text)\b`
(`git grep -c`): 16 in `rule/tools/common.py`, the class itself, and 56 in seven others (`optimize.py` 18,
`rule/tools/build.py` 17, `rule_tool.py` 6, `eval.py` 5, `query.py` 4, `savings_map.py` 3, `trace.py` 3). Decision
(R1.1): no curated edges. O3 is met at the loader; accessor-level `reads` would be some dozens of interpretive edges
that only a program can keep complete, and §4.1 says by design that a carrying edge is not passed down. The question
is the supervisor's and T's: should a class reached by a carrying edge stand for its methods?

## Decisions, each with the condition checked

- **No change to my edges on the products folder for A's point** (`convert/A.md` §5, 1). Condition checked: `brief
  pat:cases/<case>/intake/products/<run>/index/records.sqlite` lists two generators, A's `agent/tools/read_index.py` and,
  "through" the folder, my `file:optimization/tools/optimize.py --generates-->` the folder; the optimizer does not write
  that file. Twelve edges of mine end on the folder (`writes` 4, `governs` 3, `checks` 2, `generates` 1, `specifies` 1,
  `reads` 1) and each is true of the directory the optimizer produces. The over-reach comes from the folder rule and
  concerns every type, so taking two edges away would not cure it. I support A's proposal 4 (the folder rule stops at
  a pattern inside the folder that has its own generator); if it is refused I replace the folder-level edges by edges
  on the 28 patterns inside, which exist already for `writes` and `generates`.
- **No `specifies` from L's spec §4.8 to the memo**: the spec says a hand-off item goes into the session record
  (`database/database_spec.en.md:431`: "Each item goes into `Handoff to a person` in the session record"); it does
  not name `rule/library_gaps.md`.
- **No `tests` edge onto `rule/tools/common.py` or `rule/tools/build.py`**: the golden tests run "with the reference
  evaluator" (`rule/tools/build.py:3`); nothing in the repository names the parser or the build as a test's target.
  The status report lists both under "Code without a test or check", truthfully.
- **`listed` is not a variable**: the literal stands in `RESIDENCE_FACTS` (`rule/tools/mcp_server.py:47`) and in
  `optimize.py:446`, `relocate.py:48`; it is an entity fact of the input and a keyword of the condition language
  (`rule/tools/common.py:151`), no row of `rule/variable.csv`. The four edges onto the variable table count only the
  literals that equal a variable's name; the note of the edge from `rule/tools/mcp_server.py` names `listed` as the exception.
- **No change for L's lead 1** (`convert/L.md` §4, §7: asked with `--flow`, a library table reaches the evaluator in 3
  steps through `cmd:rule/tools/build.py --reads-->` the table). Condition checked: the edge is true (the build's
  header, `rule/tools/build.py:7`: "this build reads database/jurisdiction.csv, doc.csv, param.csv, treaty.csv"), and
  it belongs to another leg, the rule build, where the command is the station. The leg "library tables → evaluator"
  is a carry leg by §4.1 (the rows return to the caller) and prints its mechanism in 2 steps; L found the same.
  Taking the edge away would break the rule build's leg and add nothing here.
- **Two notes corrected while writing this report** (R2.2: I re-read my own notes against the code). The edge
  `optimize.py --mirrors--> rule/variable.csv` said the variable table is not used in `optimization/tools`; it is read
  at `optimize.py:1981` and `2134`, for the question and the values of a variable the rule layer reports as missing,
  not to check the names of the facts the optimizer sets. The edge `fx.py --documents--> env:bot_api_key` said the
  docstring is the only text on what the key is for; the spec mentions that a key is needed, without its name. Ends,
  types and evidence are unchanged.

## Scope (S40)

`schema/scope.csv` read in full (two rules, five targets): none of the targets is a node of block R, and no file, node
or edge of mine exists only for the cloud deployment or the accounts. Checked: `git grep -i` for deploy, cloud edition,
sign-in, sign-up, password, login in the code, specs and documents of the three folders: 0 hits. Nothing removed.

## Files read in this phase

- Process: charter (in full, parts again), ledger (rulings; searched again for class, method, loaded), the six schema
  files and `scope.csv` (in full), `blocks/T/NOTES.md`, `construct/T-1b.md` (§2 item 9, §4), `construct/R.md` (in full),
  `convert/A.md` (§5, §8, schema proposals: a lead, its point 1 checked on my build), `convert/L.md` (§2 item 4, §4,
  §5, §7, proposal 7: a lead, both points for R checked in the code).
- Block R, in part, at the lines named in this report and in the notes of the new edges: the eight scripts of
  `rule/tools/`, the eight of `optimization/tools/`, `validation/build_hand_calculation.py`; `rule/library_gaps.md`
  (lines 1-40, 80-118), the four specs at the lines cited, `rule/STATUS.md` (1-40); by program: the five rule tables,
  the two optimizer test tables, the `note` of the 13 examples, the keys of `fx_case001.json`, and for the scan of
  names every string literal, keyword argument and comment of the 17 scripts.
- Other blocks, read-only: `agent/tools/orchestrate.py` (495-516, 545-582, 1005-1027), `agent/tools/mcp_call.py` (in
  full, 70 lines), `agent/tools/case_server.py` (159-165, 184-200, 236-250, 255-259, 1355-1370), `agent/case_mcp_spec.md` (120-123),
  `agent/front_agent_spec.md` (the lines on the preview run), `database/tools/dbsource.py` (line 95 and the lines my
  six `calls` quote), `database/tools/build.py` (56-80, L's local kit file), `database/database_spec.en.md` (§4.8),
  `database/database_mcp_spec.en.md` (30-46), `database/jurisdiction.csv` (11 rows), `database/param.csv`,
  `database/decision.csv`, `database/doc.csv`, `database/treaty.csv` (by program: ids), `database/clause.csv` (one
  `grep` for a cite id: line 1754), `AGENTS.md` and `goals.en.md` at the lines of the house rules.

## Unverified

Nothing in the sources is marked `unverified`. Two things I could not establish, and no edge rests on them: which
command stored `optimization/examples/fx_case001.json` (its content is a result of `fx.py::fetch`; no record of the run),
and which command produced the runs behind `validation/program_results.json`.

## Open, and what I need from others

- **Supervisor and T**: the limit of path 4 above (a class and its methods); A's proposal 4 on the folder rule, which
  touches twelve edges of mine.
- **T**: (1) the ten calls are right. (2) `STATUS.md` of the build lists 27 "Rules without a golden test" under "Defects
  the graph shows". They are the 27 rules no `test_id` names; 21 have the condition `true` and 6 read only a parameter.
  The rule layer asks tests only of a rule that reads a variable or a predicate (`rule/rule_layer_spec.md:244`,
  `rule/tools/build.py:346`), and `rule/STATUS.md:13` counts 0 such rules without tests: the list is true as a list and
  not a list of defects. (3) 77 calls of this block alone go through objects the extractor does not type.
- **L**: countersign 36, new among them 6 `calls` into `Remote`, 7 `mirrors` (`database/param.csv` four times,
  `database/jurisdiction.csv`, `database/tools/build.py`, `database/doc.csv`) and `rule/library_gaps.md --documents-->
  dir:database/`. Your two leads: the second is written (`treaty_rate`, and four more of its kind); the first needs
  no change (see Decisions).
- **A**: countersign 16, new among them 4 `mirrors` onto `pat:cases/<case>/intake/facts.json`, 2 `reads` of
  `run_input.json`, 2 `specifies`. A lead, yours to verify and write: the ten constraint keys of the optimizer's
  constructor (`optimization/tools/optimize.py:257-259`) stand twice in your code as `CONSTRAINT_KEYS`
  (`agent/tools/case_server.py:161-163`, `agent/tools/orchestrate.py:512-514`), beside `CONDUCT`, `FACT_EXTRA` and
  `DIVIDEND_SLOTS` (`case_server.py:160, 164, 165`, the last with the comment "optimize.SIX"); on my last build no
  curated edge joins those two files to `optimize.py`. `case_server.py` imports `optimize` (line 1365), `orchestrate.py`
  does not. For phase 3: your `file:optimization/tools/mcp_server.py --reads--> pat:cases/<case>/intake/run_input.json`
  (evidence in `agent/tools/orchestrate.py:577`, the hand-over) and my two edges from `State.run` and
  `State.validate_input` (evidence in the reading code, `optimization/tools/mcp_server.py:141, 124`) state one relation
  from its two ends; both are true and the build does not count them as a repetition.
- **W**: countersign 12: the 9 `mirrors` onto house rules, 2 onto `case_end2end/facts.json` and
  `case_end2end_jp/facts.json`, and `fx.env_value --reads--> file:.env` from phase 1.
- **Mine, phase 3**: 332 countersignatures (the number moves), the ring review of block A, the mechanical review of my
  turf with the scope rows.

## Seen in the system

Each item was read at the lines named on 2026-12-25. None was changed. Items 1 to 20 are in `construct/R.md`.

21. Two specs say the case service's `intake_check` calls the tool `validate_input` of `tax-opt`
    (`optimization/optimization_mcp_spec.md:35`, `agent/case_mcp_spec.md:122`); the code imports `optimize` and
    constructs `op.Optimizer(facts)` itself (`agent/tools/case_server.py:1364-1367`).
22. `optimization/optimization_mcp_spec.md:19` gives the input of `run` as the "path of facts.json"; the orchestrated
    run and the preview hand over `intake/run_input.json` (`agent/tools/orchestrate.py:573-577, 1012-1019`). The
    module's own texts name only `facts.json` (`optimization/tools/mcp_server.py:79-80, 122, 140`), and no file of
    block R contains `run_input` (0 hits).
23. `optimization/optimization_layer_spec.md:411` ("Input file") lists `constraints {exclude, allow_restructure,
    payback_max}`; the constructor accepts ten keys (`optimization/tools/optimize.py:257-259`). Six of the other seven
    are named elsewhere in the spec (lines 119, 297-301); `allowed_subjects` in none of the four optimization spec
    files (0 hits): outside the constructor it stands only in block A's specs and code.
24. `optimization/tools/optimize.py:1086` reads the parameter `cn.outbound_wht.bo_safe_harbour_holding_months_min` and
    falls back to the number 12 without a message when it is missing or empty. The library has it today (value 12,
    unit months).
25. `rule/tools/common.py:33` defines `NUMBER_UNITS`; the name occurs nowhere else in the tracked files outside
    `sysgraph/`. The library's build has the same five values as `NUMERIC_UNITS` (`database/tools/build.py:72`).
26. `validation/build_hand_calculation.py:297` calls D-cn-11 "the library's decision"; the id is a row of
    `rule/decision.csv` and not of `database/decision.csv` (1 and 0 hits).
27. A fact whose name is no variable is accepted without a message: the evaluator types it as text
    (`rule/tools/eval.py:101-102`), and `optimization/tools/` has no check of fact names (the only such messages are
    the rule build's, `rule/tools/build.py:130, 154, 324`, on the tables). Block A checks the names at intake
    (`agent/tools/case_server.py:195-197, 243, 257-259`): a case run is covered, a command-line run on an example is not.
28. Four code files of the block are reached by no test or check directly, as the build's status report says:
    `optimization/tools/lever_audit.py` (named only in its own usage line) and `savings_map.py` (named there and in
    `case_end2end_jp/README.md:3`), `rule/tools/build.py`, `rule/tools/common.py`.
29. The optimizer tells the buyer's stamp rule from the seller's by the ending of the rule id
    (`optimization/tools/optimize.py:2063-2065`). The convention stands in the optimization spec
    (`optimization/optimization_layer_spec.md:264`) and in no document or script of `rule/` (`git grep` for the
    endings in `rule/*.md` and `rule/tools/*.py`: 0 hits; only the five rule ids and their tests carry them): whoever
    adds a stamp rule from the rule spec alone does not learn it; a rule named otherwise gets the whole stamp and
    the flag `stamp_side_unknown` (lines 2068-2071).

## Schema proposals

None. Two questions that are rules of the walk and not kinds or types stand under "Open": a class and its methods,
and the folder rule (A's proposal 4). One refinement I considered and do not propose: `mirrors` from code onto single
`param:` and `var:` nodes. Checked: `impact param:cn.outbound_wht.bo_safe_harbour_holding_months_min` already lists
`optimize.py` through the table's file, so the present file-level edges answer the question, coarsely but truly. How
coarsely: the impact of any one parameter lists all nine `mirrors` onto `file:database/param.csv` of the last build
(four of them mine), whichever parameter each of them names. L's proposal 7 (a node for a module-level constant)
meets the same coarseness from the code's side; I have no objection and no third example beyond those two reports.

## Cache hygiene

The scratch folder of this phase (the patch script, the copies of the phase-1 files, the scan scripts, the test builds)
is deleted at the end; the JSON Lines files are the only source of block R. Every Python run used
`PYTHONDONTWRITEBYTECODE=1`; no `__pycache__` under `sysgraph/`. The older bytecode folders inside `rule/tools/` and
`optimization/tools/` are git-ignored and were left alone.

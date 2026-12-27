> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder R, round 1, step 2b: block R on amendment 3 and the rulings of set 4". It records the state of the graph
> and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Builder R, round 1, step 2b: block R on amendment 3 and the rulings of set 4

Block R is `rule/`, `optimization/`, `validation/`. Written 2026-12-25 on HEAD `6231c76`, branch `ui-shell`
(`git rev-parse`; `git status --short` shows `?? sysgraph/` only). In this step I changed
`sysgraph/blocks/R/edges.jsonl`, `dismissed.jsonl` and `NOTES.md`, and wrote this file. Nothing is countersigned.

Last check, at 15:31, on T's tools as last changed at 15:12 (`selftest.py`; the files that build and query at 14:59:20
and before) and my sources as last changed at 15:01
(`python sysgraph/tools/build.py --check --block R --candidates --stale`):

```
block   errors warnings open_candidates cut_to_sign unverified
R            0        0               0         334          0
nodes=5439 edges=24776 errors=0 warnings=0 open_candidates=0 uncountersigned=865 unverified=0 hash=a963be1d9ab7d42f
```

## 1. Result in numbers

"Before" is my `edges.jsonl` and `dismissed.jsonl` as they stood when the step began (copies taken before the first
change; I compared the copy with the supervisor's boundary snapshot in `sysgraph/out/`, hash `0eee6698f1e063c4` by the
supervisor's message: the same 821 keys). "After" is the files now. Rows are lines of the JSONL files, counted with a
JSON reader; edges are compared by the key (src, type, dst).

| | before | after | what changed |
|---|---|---|---|
| `edges.jsonl` | 821 | 972 | 23 keys removed, 174 added, 798 kept (39 of them with a changed note, 3 of those also with changed evidence) |
| `reads` | 151 | 231 | −2, +82: 70 loaded content, 2 class, 6 class onto the remote, 1 re-aimed, 1 at a reader that is handed its file, 2 by clause 2 |
| `writes` | 48 | 136 | −4, +92 (clause 3, at the node) |
| `calls` | 77 | 60 | −17 that the program now extracts itself |
| the other eleven types | 545 | 545 | none: `specifies` 171, `exposes` 122, `governs` 67, `tests` 46, `checks` 43, `mirrors` 41, `generates` 34, `documents` 8, `expects` 7, `depends_on` 5, `imports` 1 |
| `dismissed.jsonl` | 3 | 7 | +4 (S71) |
| `nodes.jsonl`, `file_attrs.jsonl` | 123, 51 | 123, 51 | none |
| cut edges written by R | 64 | 117 | +47 onto L's tables, +6 onto `ext:supabase` (§11) |
| cut edges of others for R to sign | 332 | 334 | A 174, W 147, L 8, T 5; nothing signed |

Where the 231 `reads` sit (classified by my script from the kind of the source node and the opening words of the
note): own access 115; clause 2: 2; loaded content 70; class 26; class onto the remote 6; at a `cmd` node 11; at a
`file` node 1. Where the 136 `writes` sit: own access 37; clause 2: 4; clause 3 at a folder 3; clause 3 at the node 92.

The 23 removed keys: 17 `calls` (§8), 4 `writes` and 2 `reads` (§3, §4, §7). The 174 added: 92 `writes` (§7, S79) and 82
`reads` (§3, §4, §5, §7 S82).

## 2. Method

Read to the end before acting: `BRIEF-2b.md`; `RULINGS-2b.md` (twice, the second time today before this report);
`LEDGER.md` rows S52 to S83 and the part "Settled inside phase 2"; `CHARTER.md` §4.1, §4.3, §4.4, §6, §7 (O14 and the
paragraphs after "Both forms of a generator stand"), §8 row 2b, §9.1, §9.2, §11, §12, §13 amendment 3;
`schema/edge_types.csv` and `schema/scope.csv` (no target of the scope table lies in block R); `S52-R.tsv` and
`NOCALLER-R.tsv` in full; the places of `L-2b.md` and `W-2b.md` that speak of block R, and those of `A-2b.md` and
`T-2b.md`, which appeared at 15:25, after my sources were closed (T's §9, points 5 and 6, takes up my §12, points 2
and 8: I kept those numbers).

For every row and every judgement below I opened the body of the symbol in the original file; the line numbers in this
report are those of the files on 2026-12-25. Beside the reading I ran scripts of my own over the sources and over test
builds (`build.py --out` into my scratch folder, fourteen of them; `query.py --snapshot` for the walks): an AST scan of
the seventeen Python files of the block for every attribute access on loaded table content; a second one for every
function whose parameter is used as a path; a re-run of the supervisor's S52 criterion on my own test builds; a check
of every clause-3 edge (evidence inside the source symbol, a writer below it that holds the same artefact, a chain of
`calls` to it); a walk from `ext:supabase` that avoids the folder. Every number of §1 and every walk of §9 was run
again on the final sources and on the test build that holds them (15:01, hash `245688d736f3777a`: "the final test
build" below) before this report was closed. A last test build at 15:28 (hash `a963be1d9ab7d42f`, the hash of the
last check) differs from it by five curated edges of block A and in no node, edge, cut edge or candidate of block R;
the walks of §9 answer the same on it. The "before" walks were asked again today on the test builds of 13:34, 13:52,
14:01 and 14:51, which I had kept; the times and hashes of §10 are from the tool results in the record of my own
session.

No code file was read in full in this step; §14 lists the ranges.

## 3. S52: the 33 rows

24 `reads` and 9 `writes`, 2 of them cut (rows 8 and 29), as the list says. Decision by charter §7 with S79 and S80:
**32 stay** (clause 1: 29; clause 2: 1; clause 3: 2), **1 is removed**, none is re-aimed, no curated `calls` had to
be written (the one removal is carried by a mechanical `calls`, seen with `query.py neighbors … --type calls --out`).
"Names the file and hands the path to a loader that takes any path" is clause 1 here.

| # | source symbol | type | artefact | line | decision |
|---|---|---|---|---|---|
| 1 | `optimization/tools/check.py::run_tests` | reads | `<run>/brief.json` | 349 | stays, clause 1: reads the file of the test run it has just written |
| 2 | `optimization/tools/check.py::run_tests` | reads | `<run>/tax.json` | 324 | stays, clause 1: the same |
| 3 | `optimization/tools/fx.py::fetch` | reads | `env:bot_api_key` | 243 | stays, clause 1: asks for the key itself, to say why the market rate was used |
| 4 | `optimization/tools/mcp_server.py::State.diff` | writes | `<run>/diff.json` | 193 | **removed**: hands two directories to `optimize.py::diff`, which names and writes the file (line 2788); the mechanical `calls` at line 193 carries |
| 5 | `optimization/tools/mcp_server.py::State.evaluate` | reads | `<run>/paths.json` | 179 | stays, clause 1: reads the file after the callee has rewritten it |
| 6 | `optimization/tools/mcp_server.py::State.evaluate` | reads | `<run>/tax.json` | 181 | stays, clause 1: the same |
| 7 | `optimization/tools/mcp_server.py::State.evaluate` | writes | `<run>/` | 176 | stays, clause 3: brings in the input (`input.json`, line 167) and hands it down (line 176) |
| 8 (cut) | `optimization/tools/mcp_server.py::State.run` | reads | `database/param.csv` | 143 | stays, clause 1: bytes hashed into the run id |
| 9 | `optimization/tools/mcp_server.py::State.run` | reads | `optimization/tools/optimize.py` | 143 | stays, clause 1: bytes hashed into the run id |
| 10 | `optimization/tools/mcp_server.py::State.run` | reads | `rule/rule.csv` | 143 | stays, clause 1: bytes hashed into the run id |
| 11 | `optimization/tools/mcp_server.py::State.run` | writes | `<run>/` | 148 | stays, clause 2: builds the path of the run's folder (line 148), which `Optimizer.run` clears and fills |
| 12 | `optimization/tools/mcp_server.py::State.version_of` | reads | `<run>/version.json` | 222 | stays, clause 1: names the file and hands it to its loader |
| 13 | `optimization/tools/optimize.py::Optimizer.evaluate` | writes | `<run>/` | 2741 | stays, clause 3: brings in the graph and the candidates (lines 2723, 2734), adds the requested one, hands them to `products` (line 2741) |
| 14 | `optimization/tools/optimize.py::Optimizer.products` | writes | `<run>/brief.json` | 2502 | stays, clause 1: writes the file itself |
| 15 | `optimization/tools/optimize.py::Optimizer.products` | writes | `<run>/edges/<id>.json` | 2489 | stays, clause 1: writes every entry of the store itself (lines 2486 to 2489) |
| 16 | `optimization/tools/optimize.py::Optimizer.products` | writes | `<run>/penalty/<id>.json` | 2489 | stays, clause 1: the same |
| 17 | `optimization/tools/optimize.py::Optimizer.run` | reads | `<run>/brief.json` | 2413 | stays, clause 1: reads the brief back |
| 18 | `optimization/tools/optimize.py::Optimizer.run` | writes | `<run>/brief.json` | 2416 | stays, clause 1: rewrites the brief itself |
| 19 | `optimization/tools/optimize.py::diff` | reads | `<run>/tax.json` | 2761 | stays, clause 1: reads the file of both directories |
| 20 | `optimization/tools/optimize.py::main` | reads | `<run>/graph.json` | 2817 | stays, clause 1: subcommand `requirements` reads the file |
| 21 | `optimization/tools/optimize.py::main` | reads | `<run>/paths.json` | 2818 | stays, clause 1: the same |
| 22 | `optimization/tools/optimize.py::main` | writes | `<run>/requirements/<id>.json` | 2821 | stays, clause 1: subcommand `requirements` writes the file itself |
| 23 | `optimization/tools/relocate.py::study` | reads | `<run>/brief.json` | 260 | stays, clause 1: reads the brief of the main run |
| 24 | `optimization/tools/test_mcp_server.py::main` | reads | `<run>/deltas.json` | 79 | stays, clause 1: the test reads the file of its own run |
| 25 | `optimization/tools/test_mcp_server.py::main` | reads | `<run>/input.json` | 108 | stays, clause 1: the same |
| 26 | `optimization/tools/test_mcp_server.py::main` | reads | `<run>/paths.json` | 107 | stays, clause 1: the same |
| 27 | `optimization/tools/test_mcp_server.py::main` | reads | `<run>/ranking.json` | 78 | stays, clause 1: the same |
| 28 | `optimization/tools/test_mcp_server.py::main` | reads | `<run>/tax.json` | 80 | stays, clause 1: the same |
| 29 (cut) | `rule/tools/build.py::main` | reads | `database/clause.csv` | 436 | stays, clause 1: tests that the file exists before anything is built; the weakest row (§12) |
| 30 | `rule/tools/build.py::main` | reads | `rule/predicate.csv` | 441 | stays, clause 1: loads the table itself |
| 31 | `rule/tools/build.py::main` | reads | `rule/rule.csv` | 441 | stays, clause 1: the same |
| 32 | `rule/tools/build.py::main` | reads | `rule/variable.csv` | 441 | stays, clause 1: the same |
| 33 | `rule/tools/test_mcp_server.py::main` | reads | `rule/rule_test.csv` | 56 | stays, clause 1: the test reads the golden tests itself |

The same criterion applied to edges that are not on the list:

- **Removed** `optimization/tools/mcp_server.py::State.product_check --reads--> <run>/`: the method hands the products
  directory to `Checker(p)` (line 305), whose constructor names its eleven files itself (`check.py:36-48`): a base
  folder under which the callee names its own files (S80). The mechanical `calls` onto `Checker`, `Checker.__init__`
  and `Checker.run_all` (line 305) carry.
- **Removed** three `writes` of methods that only leave content in `Optimizer.hops_store` (§7, S79).
- **Re-aimed** one class edge to the constructor (§4).
- **Added** three `reads` that the criterion asks for and that I had not written; I found them at 15:00, while checking
  this report's sentences on clause 2 against the code:
  - `optimization/tools/optimize.py::load_moves --reads--> optimization/move.csv` (clause 1): the function is handed
    the path and reads and parses the table itself (lines 216 to 231). Until now only the class `Optimizer` held the
    table (clause 4; its constructor names the file, line 280), and `calls` carries from a callee to its caller only:
    the one function that reads the table's columns was not in the table's impact. Now it is, in 1 step.
  - `optimization/tools/check.py::main --reads--> optimization/optimization_test.csv` and `-->
    optimization/counterfactual_test.csv` (clause 2 as S80 reads it): `main` names each file (lines 417, 419) and hands
    it to `run_tests`, which reads it (line 316) and keeps its own edge.
  - How I looked for more of the kind: the scan of path parameters lists 45 functions of the block. Two are handed the
    path of one file and are no loader for any file: `load_moves` (one call site, line 280) and `run_tests` (two, lines
    417 and 419). The others are loaders for any path (`read_csv`, `read_header`, `write_csv`, `jload`, `jdump`,
    `State.load`, `fx.py::library_rows`, the nested `sha` of `Query.version`), or take a base folder under which they
    name their own files (S80: a switch), or hold their edge already (`fx.py::env_value` with its default path,
    `State.stamp`, `State.subfile`).
- My re-run of the supervisor's criterion on the final sources: 355 curated `reads` and `writes` of block R have a
  `sym` source; for 161 a callee holds the same edge; 32 of these are the rows above; the other 129 are 20 `reads`
  (18 of loaded content, §5: the symbol takes rows itself and also calls a symbol that does; the 2 of `check.py::main`)
  and 109 `writes` (the 92 of clause 3, by definition above a writer, and 17 of `Optimizer.products` itself, which
  writes the files and reaches `Optimizer.run` through the conduct runs).

## 4. S55: `reads` at class nodes

The boundary snapshot has 25 (`Checker` 11, `Library` 6, `RuleSet` 3, `Optimizer` 2, `State` 1, `RuleTool` 1, `Tracer`
1; my count on `sysgraph/out/` agrees with the supervisor's). Read in each constructor:

- **24 confirmed** (clause 4, the constructor loads the artefact into the instance): `Checker` eleven product files
  (`optimization/tools/check.py:36-48`); `Library` six library tables (`rule/tools/common.py:337, 339, 340, 342, 345,
  349`); `RuleSet` `variable.csv`, `predicate.csv`, `rule.csv` (`rule/tools/eval.py:44, 45, 48`); `Optimizer`
  `fx_case001.json` and `move.csv` (`optimization/tools/optimize.py:279, 280`); `RuleTool` and `Tracer`
  `rule/decision.csv` (`rule_tool.py:34`, `trace.py:40`). Each note now begins "The class holds the data".
- **1 re-aimed**: `rule/tools/mcp_server.py::State --reads--> file:database/database.sqlite` now starts at
  `State.__init__`. The constructor opens a sqlite connection for the two libraries (lines 90 to 94) and the `State`
  instance keeps nothing of the file: the access lies in one method.
- **2 added** (clause 4): `Tracer --reads--> rule/rule.csv` (`trace.py:38` puts the rule rows into `self.rules`;
  `recompose` and `trace_item` take them at lines 89 and 116) and `Optimizer --reads--> rule/predicate.csv`
  (`optimize.py:292` puts the column `favourable` into `self.favourable`; lines 351, 1626, 1628 take it). In both the
  constructor obtains the rows from another holder and keeps them in an attribute of its own; without the class edge
  no walk reaches the methods that use them. This is my reading of clause 4.
- **6 added onto the remote** (§7, S82).

Now 32 class edges: `Checker` 11, `Library` 7, `Optimizer` 4, `RuleSet` 4, `Tracer` 3, `RuleTool` 2, `Query` 1.

## 5. Loaded content (clause 1, third alternative): 70 `reads` added

The brief asks to apply the criterion to edges not on the list. The other side of "a caller that only triggers holds
no edge" is the symbol that takes loaded rows from an attribute of an object that holds them, "where no call carries
that". Before this step such symbols were covered by the class edges of `Library` and `RuleSet` only as long as a walk
passed through a call; a method like `RuleSet.pvalue` (`eval.py:83`, `self.lib.params[pid]`) or
`Optimizer.low_tax` (`optimize.py:614-615`) calls nothing of the holder.

- Scan: 186 (symbol, attribute) accesses on loaded table content in 94 symbols; outside the holder's own class these
  are 75 (symbol, artefact) pairs. 74 hold a `reads` of their own now and 1 lies under a class edge
  (`Tracer.__init__`); none is uncovered (scan and coverage run again on the final test build).
- Written: **70 edges at 51 symbols** (39 methods, 12 functions), each from the symbol onto the table, three evidence
  quotes (the taking line, how the symbol comes by the holder, the holder's loading line), the note beginning "Takes
  the loaded rows". Holders: `Library` 47, `RuleSet` 22, `Optimizer.moves` 1. By table: `param.csv` 17,
  `jurisdiction.csv` 16, `rule.csv` 14, `decision.csv` (library) 8, `variable.csv` 4, `predicate.csv` 4, `doc.csv` 4,
  `clause.csv` 2, `move.csv` 1. 47 are cut edges for L (at 37 symbols), 23 lie inside block R.
- 48 sit at symbols with no call into the holder. **22 sit at 15 symbols that also call a holder method**; the note
  says so and names the method. I kept them because the call carries what that method returns, not the rows the symbol
  takes by attribute; W's report records the same decision for `apps/api/atlas.py::country` and `clause` (`W-2b.md`,
  its S52 table: "stays, clause 1 (loaded content)"; I did not open W's sources). This is a reading of "where no call
  carries that" (§12, point 2).
- One of the 70 has four evidence items: for `Optimizer.candidate_hops --reads--> database/jurisdiction.csv` the taking
  line (1174) stands word for word at line 947 in `Optimizer.path_weight`, so a line that stands once (1177, the use of
  the value) is the first quote.

## 6. S71: four methods that no edge reaches

All four are dismissed with a reason that begins `dead:`; each search was run again for this report and finds only
the definition:

| symbol | definition | search |
|---|---|---|
| `Checker.chain` (a static method) | `optimization/tools/check.py:179` | `git grep -n -E '\.chain\(|[^_a-zA-Z]chain\(' -- '*.py'` |
| `Optimizer.inserts` | `optimization/tools/optimize.py:1041` | `git grep -n -w inserts -- '*.py'` |
| `Optimizer.role_label` | `optimization/tools/optimize.py:1503` | `git grep -n -w role_label` |
| `Library.clause_label` | `rule/tools/common.py:372` | `git grep -n -w clause_label` |

The seven `getattr` calls of `optimize.py` read data attributes, none calls a method by name. The four dismissals drew
the warning `dismiss.stale` from 12:49 until T's tools of 13:31 knew the list, as the brief said; since then they are
`dismissed` candidates. Block R has 15 candidates on the list today: these 4 and 11 that a curated `calls` accounts
for. A twelfth accounted one, `Library.treaty`, left the list at 14:32, when the program began to extract its caller
(16 candidates in my test builds up to 14:16, 15 from 14:33 on).

## 7. The rulings of set 4

### S82: the class edge onto the remote. Six edges written

`sym:rule/tools/common.py::Library --reads--> ext:supabase` with `when: tax_db=supabase`, as ruled: the constructor
takes every table from `self.remote.rows` in that mode (`rule/tools/common.py:335-345`, the clause rows at line 349).

"Judge your other classes that keep a loaded library by reading their constructors." My criterion: the constructor
makes a loaded `Library` an attribute of the instance (`self.lib`), having built it itself or through the object it
builds in the same constructor, and methods of the class take library rows from that attribute. Fourteen classes are
defined in the block (`grep -n '^class '`); four have nothing to do with the library (`CondError`, `Unknown`, `Defect`,
`Sheet`). The other ten:

| class | constructor | judgement |
|---|---|---|
| `Library` | `common.py:335-349` loads from the remote | **edge** (ruled) |
| `RuleSet` | `eval.py:43`: `self.lib = lib or Library(db)`; `pvalue` (83) and `schedule` (91, 92) take `self.lib.params` | **edge**. It builds the library only when none is handed over (`eval.py:778`); `RuleTool`, `Tracer` and the rule build hand theirs (`rule_tool.py:32`, `trace.py:37`, `build.py:474`). Either way the instance keeps it |
| `RuleTool` | `rule_tool.py:31`: `self.lib = Library(db)`; `expand` (69), `reference_params` (103) take rows | **edge** |
| `Tracer` | `trace.py:36`: `self.lib = Library(db)`; `check_param` (45), `check_cite` (63), `trace_item` (130) | **edge** |
| `Query` | `query.py:36-37`: builds a `RuleTool`, keeps its library as `self.lib`; `operand` (93), `expand` (83), `gap` (175), `version` (59 to 61) | **edge** |
| `Optimizer` | `optimize.py:248-249`: builds a `Query`, keeps its library as `self.lib`; `gross_up` (503), `low_tax` (614, 615) and fourteen other methods | **edge** |
| `Context` | `eval.py:140-141`: is handed a `RuleSet`, builds nothing | none: `Context.eval` holds its own edge onto `param.csv` (line 212); the remote reaches it in 2 steps through `Library.param_effective`, which it calls (line 213) |
| `State` (rule server) | `rule/tools/mcp_server.py:84-87` builds and keeps a `Query` and a `Tracer` | none: it has no library attribute; `.lib` occurs only at lines 91 and 93, for the sqlite connection; its methods call the keepers' methods |
| `State` (optimizer server) | `optimization/tools/mcp_server.py:39-40` builds a `Query` for the version stamp and drops it | none |
| `Checker` | `check.py:37` keeps an `Optimizer` | none: no `.lib` in `check.py`; its methods call the optimizer's |

So **five more class edges** onto `ext:supabase`, each with `when: tax_db=supabase` and `through:
rule/tools/common.py::Library`, three quotes (the constructor line, one taking line of a method, `common.py:336`), the
note beginning "The class holds the data (charter §7, clause 4; ruling S82, through a loader object it builds and
keeps)". No twin at the consumers: the methods keep their edges onto the tables. The five keepers hold no class edge
onto the csv files in folder mode: there the edges of the methods say which table each takes.

Why I did not stop at `Library`, measured by a walk of my own over each test build (from the remote to its readers,
from a class to its methods, from a callee to its callers, never through a file): 37 symbols of the block take loaded
library rows (§5). Before any edge of mine onto the remote the walk reached 8 of them (62 of the block's 347 symbols;
test build of 13:34); with the `Library` edge alone 17 (115 of 347; test build of 14:01), and `query.py` still carried
the remote to `RuleSet.pvalue` in 4 steps round the folder (`pull.py::get` → `pull.py::update` → `database/param.csv`
→ `RuleSet.pvalue`; asked again today on the test builds of 13:52 and 14:01). With the six it reaches 32 of 37 (194 of
347; final test build) and `RuleSet.pvalue` in 1 step.

**The five keeper edges are my reading of "a loader object it builds and keeps" (the `Library` a class builds and
keeps), not something the ruling names.** Their cost: `impact ext:supabase` shows the six classes with all their 128
methods at distance 1 (`Optimizer` alone 91), while of the 123 methods of the five keepers 27 take library rows
themselves (§5); the others are there because a class is a container (S55). If the supervisor reads the ruling as the
`Remote` only, striking the five edges of `RuleSet`, `RuleTool`, `Tracer`, `Query` and `Optimizer` restores that
reading; nothing else depends on them.

The limit that S82 states is real in this block: five functions are handed the library as a parameter and take rows
from it without calling a method of it, so the remote reaches them only round the folder's tables:
`rule/tools/build.py::check_decisions`, `coverage`, `operand_type`, `write_status` (the rule build does run in remote
mode: line 436 skips its folder test when `dbsource.online(db)`, line 450 builds the `Library`) and
`optimization/tools/savings_map.py::standard_input` (handed the library of a `Query`, lines 75 and 52). For the five
the answer "not carried except through the folder" is the graph's, not the system's (S60).

### S79: clause 3. 92 edges written at the node, 3 removed

Writers of the block that take their content as a parameter, and what I did at each caller:

- `Optimizer.products(out, cands, lab)` (`optimize.py:2419-2507`) writes 24 kinds of product file (19 files and the
  five families `requirements/`, `hops/`, `transfers/`, `edges/`, `penalty/` `<id>.json`); with `lab=None` (the
  `evaluate` way) 16 of them. A caller holds a `writes` at the node, with the attribute `through`, for the kinds whose
  content its own body builds or brings in:
  - `Optimizer.run` 19: it builds the graph, the labels and the candidates (lines 2406 to 2408) and hands them down
    (2409). Not `fx.json`, `version.json`, `input.json`, `past_payments.json`, whose content comes from the instance;
    `brief.json` and `relocation.json` it writes itself.
  - `Optimizer.evaluate` 13: it brings in the graph and the candidates (2723, 2734), adds the requested one (2736 to
    2740). The 16 kinds less `fx.json`, `version.json`, `input.json`.
  - `State.run` 27: it reads the input (line 141) and hands it into the optimizer (154, 156): all 24 kinds,
    `relocation.json` (through `Optimizer.run`), `conduct/<name>/` and `relocation/<id>/` (through
    `Optimizer.conduct_runs` and `relocate.study`, which build the sub-runs from that input).
  - `State.evaluate` 16: it brings in `input.json` (line 167) and hands it into the optimizer (174, 176).
  - `optimize.py::main` 15: subcommand `evaluate`, the input of `--products` (lines 2811, 2812, 2815); the sixteenth
    kind, `requirements/<id>.json`, it already holds as its own write.
- `write_sqlite` and `write_status` (`rule/tools/build.py:379, 403`): `main` loads the five tables (line 441) and
  hands them down (487, 488): 2 edges, onto `rule/rule.sqlite` and `rule/STATUS.md`. The quote is line 441 because the
  text of the two call lines also matches the `def` lines; the notes name 487 and 488.
- No edge at a symbol that hands on unchanged what it was given: the tool functions of both `build_server` functions,
  `State.diff` and `main` for `diff`, `check.py::main` for `--products`. None either at `Optimizer.products` for the
  conduct runs (line 2499) or at `Optimizer.run` for the relocation study (line 2410): `conduct_runs` and `study`
  build the inputs and the paths of the sub-runs themselves (`optimize.py:2649-2653`, `relocate.py:300-307`).

92 = 87 through `Optimizer.products` + 1 each through `Optimizer.run`, `relocate.study`, `Optimizer.conduct_runs`,
`write_sqlite`, `write_status`. Depth of the chain of `calls` from the source to the writer: 1 for 35 edges, 2 for 56, 3
for 1; no edge without such a chain (my check on the final test build).

**Removed, by the last sentence of S79** ("content that a callee returns upwards needs no such edge"): the `writes` of
`Optimizer.build_graph` and `Optimizer.path_weight` onto `<run>/edges/<id>.json` and of `Optimizer.exposure` onto
`<run>/penalty/<id>.json`. They put path and content into `self.hops_store` (`optimize.py:809, 968, 1725`);
`Optimizer.products` writes the store (2486 to 2489). They fit none of the four clauses, and their content goes up to
the caller through the instance. A change of them is carried by `calls`: `build_graph` → `Optimizer.run` (line 2406) →
the file, 2 steps; `path_weight` → `labels` (887) → `run` (2407) → the file, 3 steps; `exposure` → `products` (2454) →
the file, 2 steps. Who fills which entry is kept in the notes of the two edges of `Optimizer.products` and of
`Optimizer.run`.

For the supervisor's boundary list (callers of a writer that hold no edge while another caller holds one): my trial of
it on the final test build gives 83 rows over six pairs in block R, and I judge none due:

| caller → writer | rows | why no edge |
|---|---|---|
| `check.py::run_tests` → `Optimizer.run` | 22 | its runs go to `optimization/products/test-<id>/`, where its edge sits (clause 2); the case-run patterns would show the readers of a case's products for a test table |
| `Optimizer.conduct_runs` → `Optimizer.run` | 22 | the same, `<run>/conduct/<name>/` |
| `relocate.py::study` → `Optimizer.run` | 22 | the same, `<run>/relocation/<id>/` |
| `optimize.py::main` → `Optimizer.run` | 9 | subcommand `run` writes to `--out`, stated on `pat:optimization/products/<case>/` |
| `optimize.py::main` → `Optimizer.evaluate` | 1 | the folder `<run>/`: `main` does not make, clear or delete it |
| `Optimizer.evaluate` → `Optimizer.products` | 7 | the kinds `products` writes only with `lab` (graph, labels, search, sequence, premises, brief, `edges/<id>.json`) |

### S80: clause 2. Two switches gone, two edges that name a file added

I hold six clause-2 edges. Four `writes`, each a path that names a folder which `Optimizer.run` clears
(`optimize.py:2402-2404`) and fills as a whole: `State.run` → `<run>/` (`mcp_server.py:148`), `check.py::run_tests` →
`optimization/products/test-<id>/` (`check.py:320`), `Optimizer.conduct_runs` → `<run>/conduct/<name>/`
(`optimize.py:2652`), `relocate.py::study` → `<run>/relocation/<id>/` (`relocate.py:307`). Two `reads`, new:
`check.py::main` names the two test tables for `run_tests` (§3). The two edges that were switches are gone:
`State.diff` (S52, row 4) and `State.product_check` (§3).

Scan of the 355 `sym`-sourced `reads` and `writes`: 102 are class or loaded-content edges, 223 name the artefact in
their own evidence, 30 I looked at one by one (19 clause-3 edges onto `<id>` families or sub-run folders, 11 own
accesses that name the file through a variable): no base-folder switch among them. No class of mine holds an edge
because it is handed `root` or `db`: `State.optimizer`, `Optimizer.__init__` and the rule server's `State.__init__`
pass the two folders on and hold none. `check.py::main` hands `optimization/products/` to `run_tests`, which names
`test-<id>` under it (line 320): a switch, no edge at `main`.

### S81: nothing of mine

No symbol of block R writes a statement or a request to the remote; `Library.__init__` passes table names to
`Remote.rows` and receives the rows (curated cut `calls`, `common.py:336, 349`), `Query.version` calls
`Remote.digest` and `Remote.version` (`query.py:60, 61`).

### S78: nothing changed; one observation

The five producing edges onto `pat:cases/<case>/intake/products/<run>/` stay as ruled, and the tools show them as
ruled: `brief` of `<run>/tax.json` lists 1 generator and 6 writers of its own (`Optimizer.products`, and by clause 3
`Optimizer.run`, `Optimizer.evaluate`, `State.run`, `State.evaluate`, `optimize.py::main`) and, apart, the producers
of the folders around it (my five; A's and W's on `pat:cases/<case>/`); the 30 nodes inside the folder (R 28, A 2)
each have a `generates` and `writes` of their own; the walk from `State.evaluate` to A's
`<run>/index/records.sqlite` goes through `deltas.json` and `read_index.py::build_products` (3 steps), not through the
folder's edge.

Checked against the code, "each makes, clears or deletes the folder" holds for three of the five: the `generates`,
`State.run` (names the new folder, line 148; an existing one is a conflict, 149 to 151) and `Optimizer.run` (removes
it, 2402 to 2404, and fills it). `State.evaluate` (`mcp_server.py:166-183`) and `Optimizer.evaluate`
(`optimize.py:2721-2741`) work in an existing folder: they rewrite 16 kinds of files in it and add the files of the
requested candidate; they neither make nor clear nor delete it. I kept both as ruled. Their content is stated at the
nodes now (16 and 13 edges), so they can go without loss if the supervisor reads "fills or replaces" more narrowly.

## 8. T's tools during the step

- 13:31: calls inside lambdas, comprehensions and nested functions are extracted. 11 of my curated `calls` from
  `rule/tools/mcp_server.py::build_server` drew `G1 edge.redundant`; removed.
- 14:31:58: a tuple assignment is read piece by piece (`sg_python.py::pieces`, `Resolver.bind_piece`). 6 more drew the
  warning (`Optimizer.deadline`, `past_one`, `requirements` → `RuleTool.reference_params`; `Query.gap` →
  `Library.treaty`; `Query.judgment_points`, `predicates` → `Library.clause`); removed at 14:34.
- All 17 are in the final test build as mechanical edges at the lines I had quoted (resolution `name`). 60 curated
  `calls` remain, all with `dynamic=yes`, none also extracted; 61 edges carry `dynamic=yes` (one `imports`).
- 14:41 (`sg_python.py`, `selftest.py`), 14:59:20 (`query.py`, `sg_base.py`, `sg_universe.py`) and 15:12
  (`selftest.py`): nothing moved for block R. The edges the program extracts from sources in block R are the same
  6,556 in my test builds of 14:34, 14:51, 15:01 and 15:28 (797 `calls` among them: 683 resolved exactly, 114 by name).
- The class rule (S55), the list of S71 and the folder display of S78 are built and behave on block R as ruled (§7,
  §9). One line of `brief` I would word differently is in §12, point 8.

## 9. Walks before and after

Asked with `query.py --snapshot <test build>`. "Before" is the test build of 13:34 (hash `d4a9a6d72f2a0eb5`: T's
tools of 13:31, my loaded-content edges in, nothing of set 4 yet) unless said; "now" is the final test build (15:01).
Both columns were asked today.

| walk (`--carry` unless said) | before | now |
|---|---|---|
| `…/intake/run_input.json` → `<run>/tax.json` | 14 steps, through A's reader of the case folder, the OCR tool and the library build | 2 steps: `State.run` reads (line 141), writes (156) |
| `State.run` → `<run>/tax.json` | 15 steps, through the folder's edge and the same detour | 1 step, also `--flow` |
| `ext:supabase` → `eval.py::eval_cell` | 5 steps round the folder; 3 steps with the `Library` edge (test build of 13:52) | 2 steps: `RuleSet.candidates` (class edge, `eval.py:43`), `eval_cell` (423) |
| `ext:supabase` → `RuleSet.pvalue` | 4 steps round the folder, also with the `Library` edge alone | 1 step |
| `ext:supabase` → `<run>/tax.json` | 5 steps, through the version stamp (`Remote.digest`, `Query.version`, `Optimizer.version`, `Optimizer.products`) | 2 steps, through `Optimizer.evaluate` |
| `ext:supabase` → `build.py::check_decisions` | 5 steps round the folder (the pulled tools, the library build, `clause.csv`) | the same: the limit of S82 |
| `Optimizer.build_graph` → `<run>/edges/<id>.json` | 1 step by its own `writes` | 2 steps; no `--flow` walk (a callee's return is not flow) |
| `optimization/move.csv` → `optimize.py::load_moves` | no carry walk, also on the test build of 14:51 | 1 step |

Charter §9.1 on this turf, each leg asked with stations on the final test build and holding at 1 step unless said:

- Path 2, `--flow`: `…/intake/facts.json` → `orchestrate.py::run_input` (A, line 551) → `…/intake/run_input.json`
  (567) → `State.run` (141) → `Optimizer.run` (156) → `Optimizer.products` (2409) → `<run>/tax.json` (2473).
- Path 4, `--carry`: `database/param.csv` → `eval.py::eval_flow` (3 steps: `Context.eval` 212, `eval_cell` 424,
  `eval_flow` 634) → `Optimizer.eval_hop` (479) → `Optimizer.candidate_hops` (1187) → `Optimizer.products` (2425) →
  `<run>/tax.json` (2473). Beside it: `rule/rule.csv` → `build.py::main` → `rule/rule.sqlite`, 2 steps, and →
  `rule/STATUS.md`, 2 steps with `--flow`.
- Path 7, the leg on this turf: `ext:supabase` → `dbsource.py::Remote.rows` (95) → `Library.__init__`
  (`common.py:336`) → `RuleSet.__init__` (`eval.py:43`); and `ext:supabase` → `RuleSet.pvalue` → `Context.eval` (2
  steps, through `Context.operand`, lines 170 and 217) → `eval_cell` → `eval_flow` → `Optimizer.eval_hop`.

`impact ext:supabase` on that build: layer 1 has 170 nodes, 134 of them the six classes of block R and their 128
methods (`Optimizer` 91, `Query` 13, `RuleSet` 7, `RuleTool` 6, `Tracer` 6, `Library` 5); layer 2 has 134.

## 10. Checks

Every line is a `--check --block R --candidates --stale` of mine, from the record of my session; columns of block R:
errors, warnings, open candidates, cut edges to sign. What my sources held at each is read from the test build I made
beside it.

| time | block R | hash | what had happened |
|---|---|---|---|
| 12:46 | 0, 0, 0, 332 | `170d592bfc62805f` | before any change of mine (the other blocks had moved on from the boundary) |
| 12:49 | 0, 4, 0, 332 | `97080882e07194ad` | first pass: S52 row 4 and `State.product_check` removed, the class edge re-aimed, 48 loaded-content edges, the four dismissals; 4 × `dismiss.stale`, expected |
| 13:03 | 0, 4, 0, 332 | `1f464ac2952560ed` | two notes corrected |
| 13:17 | 0, 4, 0, 331 | `fe430fc34e162726` | 22 more loaded-content edges, 2 class edges; A turned its four `calls` into `uses` and dropped one `reads` |
| 13:25 | 0, 4, 0, 335 | `0fa45b3d404c1cd9` | my sources the same; four new cut edges of A |
| 13:34 | 0, 11, 0, 335 | `d4a9a6d72f2a0eb5` | T's tools of 13:31: 11 × `edge.redundant`; the stale warnings end |
| 13:52 | 0, 0, 0, 335 | `765e01293c5df4a9` | the 11 removed; rulings applied: `Library` onto the remote, 92 clause-3 edges |
| 13:54 | 0, 0, 0, 335 | `7b88d83d19bc29dd` | evidence of the two clause-3 edges of the rule build |
| 14:00 | 0, 0, 0, 333 | `54164eba11c4f69e` | A removed two `reads` onto my products folder |
| 14:11 | 0, 0, 0, 333 | `15ffaccd7ed9496c` | the five keeper edges |
| 14:16 | 0, 0, 0, 333 | `08d64a179be5ce7c` | the three store `writes` removed |
| 14:32 | 0, 6, 0, 333 | `cdd3d32c9ed3de04` | T's tools of 14:31:58: 6 × `edge.redundant` |
| 14:34 | 0, 0, 0, 333 | `c80af73bd1c1854d` | the 6 removed |
| 14:50 | 0, 0, 0, 333 | `2b6b228e4e638661` | three first quotes replaced by lines that stand once (§11) |
| 15:01 | 0, 0, 0, 334 | `245688d736f3777a` | three `reads` added (§3); A re-aimed one `reads` onto `<run>/brief.json` and added one |
| 15:08 | 0, 0, 0, 334 | `245688d736f3777a` | nothing moved |
| 15:27 | 0, 0, 0, 334 | `a963be1d9ab7d42f` | my sources the same; five new edges of A inside its own block |
| 15:31 | 0, 0, 0, 334 | `a963be1d9ab7d42f` | nothing moved |

The last check of the step is at the head of this report. Self-checks on the final test build: 0 violations of block R;
160 candidates of block R, none open (`cli` 27, `data` 84 and 3 dismissed, `mcptool` 31, `nocaller` 11 and 4
dismissed); 333 functions and methods, 4 without an incoming `calls` (the four dismissed); every one of the 92
clause-3 edges and the 70 loaded-content edges passes my shape check but the one with four quotes (§5). The five block
files have LF line ends and a final line end.

## 11. Cut edges

Written by R: 64 at the boundary (L 36, A 16, W 12), **117** now (`cut.csv` of the final test build, all unsigned): for
L 83 (the 47 loaded-content edges onto library tables are new), for A 16, for W 12, and **6 onto `ext:supabase`, which
L, A and W each sign** (the node is declared by all three). By type: `reads` 80, `mirrors` 22, `calls` 6, `specifies`
5, `governs` 2, `documents` 1, `expects` 1.

The six remote edges came after reports of others: W's report (13:18, 68 to sign) predates all six; L's (14:10, 225
to sign, the walk to `eval_cell` at 3 steps) counts the `Library` edge and predates the five keeper edges; A has not
reported. In the block table of my checks the six show as +1 each at 13:52 (L 224 → 225, A 214 → 215, W 88 → 89) and
+5 each at 14:11 (L 230, A 220, W 94); the last check has the same three numbers.

For R to sign in phase 3: 334 (A 174, W 147, L 8, T 5), among them A's four `uses` onto my tool nodes (S53):
`orchestrate.py::optimizer_run` onto `validate_input`, `run` and `diff`, `orchestrate.py::preview` onto `run`.

Evidence: 15 of my quotes stand on two or three lines of their file (7 first quotes, 8 later ones; none on more than
three, the tools' threshold for `evidence.vague`). For three edges the first match lay in a sibling symbol, so the
tools printed the sibling's line; I put a quote that stands once in front (`State.requirements` → `<run>/paths.json`,
line 208; `Library.clause_label` → `Remote.clause`, 375; `Optimizer.candidate_hops` → `jurisdiction.csv`, 1177) and
said so in the notes. On the final test build the printed line lies inside the source symbol for all 465 of my
`sym`-sourced edges other than `exposes` and for 58 of the 122 `exposes`; the other 64 `exposes` quote the place of
registration or dispatch, by their nature.

## 12. What I could not settle

1. **S82, the five keeper classes** (§7): my reading of the ruling; the table of constructors is there to check it,
   and the cost is named there (128 methods at distance 1 of the remote, 27 of which take library rows themselves).
   `RuleSet` builds its library only when none is handed over.
2. **"Where no call carries that"**: 22 of the 70 loaded-content edges sit at symbols that also call a holder method
   (§5). If the supervisor reads the clause so that any call into the holder suffices, these 22 go; 18 `reads` of my
   S52 re-run (§3) have a callee that holds the same table.
3. **The 11 `reads` at `cmd:rule/tools/build.py`** rest on the build's docstring (lines 7 to 10) and are not symbols;
   the ledger accepted them in phase 2. The clause rule does not speak of `cmd` sources.
4. **Row 29** (`build.py::main` → `database/clause.csv`) rests on an existence test (line 436), in folder mode only.
5. **The two `evaluate` edges onto the products folder** (§7, S78).
6. **Flow from a callee that returns content**: there is no `--flow` walk from `Optimizer.build_graph` to the file its
   content ends in, as for every returned value; `--carry` answers. I state it so that an auditor asks the right flag.
7. **Not at any node**: `Optimizer.fx` and `self.inp` (the run's own input, no fixed artefact) and the version stamp
   that both `State` classes keep (it reaches the `version` tools through `Query.version`); no class edge is written
   for them.
8. **`brief` names all five subcommands of `optimize.py` as "command that runs it"** for a product file, because the
   `generates` starts at the file (S34) and each subcommand runs the file; `diff`, `version` and, but for one family,
   `requirements` do not write it. The writers listed below that line are right. Not a matter of my sources, as far as
   I see: O2 allows one generator edge and two subcommands write the file.
9. 114 of the 797 mechanical `calls` that start in block R are resolved by name (683 exactly); I rely on T's
   resolution for them and checked the 17 that replaced curated edges.
10. **Every tool of a server is two steps from any handler.** The 31 tool functions are nested in the two
    `build_server` functions, which therefore hold the `calls` of every tool function and an `exposes` onto every
    tool (31 of my 122). A change of `State.diff` reaches its own tool in 1 step, as it should, and the tool `tax` in 2
    steps through `build_server` (lines 349, 402). So was it at the boundary; step 2b did not change it. True at
    distance 1, wide at distance 2; see `## Schema proposals`.

Unverified: nothing new. Two leads of phase 1 stay unverified and no edge rests on them (which commands stored
`optimization/examples/fx_case001.json` and produced the runs behind `validation/program_results.json`).

## 13. What stayed, and why

- `nodes.jsonl` and `file_attrs.jsonl`: the step concerns where edges sit, no node or role.
- The 545 edges of the eleven other types.
- 114 of the 115 own-access `reads` and the 37 own-access `writes`: the symbol's body opens, reads or writes the
  artefact, or names the file and hands the path to a loader that takes any path.
- The four clause-2 `writes` and the three clause-3 edges at a folder (§7).
- The 11 `cmd` reads and the one `file` read (`validation/build_hand_calculation.py`, a script without functions
  around its reads).
- S54/S78, S53, S56: nothing in my sources, as the brief says.

## 14. Files read in this step

Process: named in §2. Code of block R, in part (lines): `rule/tools/common.py` 93-104, 318-390; `rule/tools/eval.py`
40-93, 139-146, 166-171, 204-218, 420-426, 585-590, 630-636, 775-780; `rule/tools/rule_tool.py` 28-36, 60-105;
`rule/tools/trace.py` 33-64, 84-131; `rule/tools/query.py` 33-64, 80-95, 140-143, 170-193, 230-250;
`rule/tools/mcp_server.py` 78-100, 139-143, 160-295; `rule/tools/build.py` 1-12, 30-42, 165-170, 375-410, 429-452,
470-496; `rule/tools/test_mcp_server.py` 54-57; `optimization/tools/optimize.py` 86-96, 213-236, 245-297, 345-352,
476-506, 608-616, 705-730, 800-812, 853-890, 942-970, 1038-1046, 1119-1190, 1500-1508, 1640-1670, 1720-1727, 2105-2112,
2396-2510, 2633-2662, 2719-2830; `optimization/tools/mcp_server.py` 30-60, 104-225, 296-308, 340-425;
`optimization/tools/check.py` 33-60, 119-145, 172-190, 286-292, 306-383, 404-422; `optimization/tools/relocate.py`
234-262, 296-312; `optimization/tools/savings_map.py` 1-82; `optimization/tools/fx.py` 70-97, 241-245;
`optimization/tools/lever_audit.py` 36-42. Of other blocks, read only: `database/tools/dbsource.py` 20-40, 86-126;
`database/tools/mcp_server.py` 40-75; `sysgraph/tools/sg_python.py` 300-330, 640-790 and `sg_curated.py` 20-112 (to
see what the tools extract and how they place a quote). Never opened: `.env`, `key.md`, `cases/`, `rule/rule.sqlite`,
the workbook.

## Seen in the system

- Four methods that nothing calls (§6): `optimization/tools/check.py:179` `Checker.chain`,
  `optimization/tools/optimize.py:1041` `Optimizer.inserts`, `optimization/tools/optimize.py:1503`
  `Optimizer.role_label`, `rule/tools/common.py:372` `Library.clause_label`.
- `Checker.baseline` (`check.py:139`, through `Optimizer.path_weight`) and `savings_map.py::one` (lines 54, 55, through
  `build_graph` and `labels`) fill entries of `Optimizer.hops_store` that nothing writes, since neither calls
  `Optimizer.products`. Memory only; harmless.
- `rule/tools/common.py:360` and `:374`, `optimization/tools/optimize.py:947` and `:1174`,
  `optimization/tools/mcp_server.py:179` and `:207`: the same line of code twice, in sibling methods. Not a defect; it
  is why three quotes had to move (§11).

The defects of phases 1 and 2 are in the ledger and are not repeated.

## Schema proposals

One, for T and the supervisor to weigh, not needed for this step: a `sym` node for a nested function that is
registered as an entry (the 31 tool functions inside the two `build_server` functions of block R; whether other
blocks build their servers the same way I did not check). Condition checked: `path
sym:optimization/tools/mcp_server.py::State.diff mcptool:optimization/tools/mcp_server.py::tax --carry` answers 2
steps through `build_server` on the final test build and on the boundary snapshot, and the tool `tax` does not use
`State.diff` (`mcp_server.py:402-404` calls `State.tax`). With the tool function as a node, `calls` would start there
and the answer at distance 2 would be as exact as the one at distance 1. Without it nothing is wrong at distance 1,
which is what charter §9.2 asks.

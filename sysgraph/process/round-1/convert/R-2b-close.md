> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder R, round 1, step 2b: closing round". It records the state of the graph and the repository on 2026-12-25,
> the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row
> "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day.
> Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`,
> `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder R, round 1, step 2b: closing round

2026-12-25. Repository `Asia-Tax-AI-Agent`, branch `ui-shell`, HEAD `6231c76` (`git rev-parse`, 16:34); `git status --short`
shows `?? sysgraph/` only. Read first, to the end: `RULINGS-2b-close.md` (set 5, S84 to S103) and the rows of set 5 in
`LEDGER.md`. I wrote in `sysgraph/blocks/R/edges.jsonl`, `sysgraph/blocks/R/NOTES.md` and this file, nowhere else.
Nothing is countersigned.

**Last check** (16:58, `python sysgraph/tools/build.py --check --block R --candidates`; the same line at 16:57):

```
block   errors warnings open_candidates cut_to_sign unverified
R            0        0               0         334          0
nodes=5444 edges=24824 errors=0 warnings=0 open_candidates=0 uncountersigned=867 unverified=0 hash=79dcb9438012001d
```

At 16:54, with my work done, the same check (also with `--stale`) read `nodes=5440 edges=24784 ... uncountersigned=865 ...
hash=f16ae9bc3d6682a4`; block A changed its sources at 16:57:32 (4 nodes and 40 edges more in the whole graph). On a test
build of 16:58 the part of block R is the same as at 16:54 (the counts of §2).

## 1. What changed

Five edges removed, eleven added, one note corrected, eight lines of `NOTES.md` brought to the new numbers.

### S84: the two `evaluate` edges onto the products folder are gone

Removed: `sym:optimization/tools/mcp_server.py::State.evaluate --writes--> pat:cases/<case>/intake/products/<run>/` and
`sym:optimization/tools/optimize.py::Optimizer.evaluate --writes-->` the same folder.

The condition, read in the originals before I acted:

- `optimization/tools/mcp_server.py:166-183`: `State.evaluate` loads `input.json` of the folder it is given (line 167;
  `State.load` answers `not_found` when the file is missing, lines 109 to 110), builds the optimizer (174) and calls
  `o.evaluate` (176). It makes, clears and deletes no folder.
- `optimization/tools/optimize.py:2721-2741`: `Optimizer.evaluate` reads `graph.json` (2723) and `paths.json` (2734) of
  the folder and calls `self.products(out, cands)` (2741).
- Against them `Optimizer.run` removes the folder (2402 to 2404) and fills it (2409), and `State.run` names a new one
  (148) and refuses an existing one (149 to 151). Their two `writes` and the `generates` stay: three producing edges
  on the folder as a whole.
- The content is at the nodes. `Optimizer.products` called without labels writes 16 kinds of files (lines 2470 to
  2489, 2505, 2506): paths, branches, tax, ranking, deltas, variants, scenarios, open_items, gap, fx, version, input,
  and the families requirements, hops, transfers, penalty. `State.evaluate` holds a clause-3 edge at each of the 16,
  `Optimizer.evaluate` at 13 (not at fx, version and input: that content is the instance's, the method does not hand
  it down). graph, labels, search (2463 to 2469), sequence, premises, brief, past_payments and the conduct runs (2490 to
  2504) are written only when labels are handed over, which only `Optimizer.run` does; `edges/<id>.json` comes from
  `build_graph` and `path_weight`, which an `evaluate` does not call (callers by the build: `run`, `labels`,
  `Checker.baseline`, `savings_map.py::one`). This list stood in the note of one of the removed edges; it is kept here.

No dependent is lost: `impact` of each of the two symbols, asked with `--all` on a test build before and after, has the
same number of lines (2,122 and 2,084); the folder node moves from layer 1 to layer 3, and the lines that were shown
"through the folder" (the two `checks`, block A's readers of the case folder) are shown through a file inside it.

### S99: the three class edges of `Optimizer` are re-aimed

`Optimizer` has 91 methods (count of the build). Every line of the tracked Python that takes one of the three
attributes, found with `git grep -n -E` for `\.favourable\b`, `\.moves\b` and `\.fx\b` over `'*.py'` and read:

| attribute, set at | taken at | methods |
|---|---|---|
| `self.favourable`, `optimize.py:292` | 351; 1626 and 1628 | `fav`, `past_one` |
| `self.moves`, 280 | 761; 2641 and 2648; `check.py:59` | `build_graph`, `conduct_runs`; outside the class `Checker.structure` (its edge exists since step 2b) |
| `self.fx`, 279 | 1785; 2392; 2482 and 2483; `mcp_server.py:131` | `fx_rate`, `version`, `products`; outside the class `State.validate_input` |

Two, two and three of 91 methods: none of the three class edges has a reason to stay. Each is replaced:

| removed | written instead |
|---|---|
| `Optimizer --reads--> file:rule/predicate.csv` | loaded content at `Optimizer.fav`, `Optimizer.past_one`; and at `Optimizer.pred_row` (below). Nothing at `__init__`: line 292 receives what `Query.predicates` returns, and the mechanical `calls` edge carries that. |
| `Optimizer --reads--> file:optimization/move.csv` | clause 2 at `Optimizer.__init__` (line 280 names the file and hands the path to `load_moves`, which holds the access since step 2b); loaded content at `Optimizer.build_graph`, `Optimizer.conduct_runs`. |
| `Optimizer --reads--> file:optimization/examples/fx_case001.json` | own access at `Optimizer.__init__` (line 279 opens the file an input names, through `jload`); loaded content at `Optimizer.fx_rate`, `Optimizer.version`, `Optimizer.products`; and at `State.validate_input` (below). |

The nine loaded-content edges follow the form of the 70 of step 2b: the note begins "Takes the loaded rows", the first
quote is the taking line inside the symbol, the others show how the symbol comes by the content and where the file is
read or named.
Every quote of the eleven is a whole line that stands once in its file (checked by script against the originals).
The class edge of `Optimizer` onto `ext:supabase` stays (S86), as do `Tracer`, `RuleTool`, `Checker`, `Library` and
`RuleSet`: by the build these classes have 5 to 11 methods, so the premise of S99 (a large class, a few methods) does
not touch them.

Two of the eleven go beyond the letter of the order. Both follow from removing the class edges:

1. **`Optimizer.pred_row --reads--> file:rule/predicate.csv`**. `optimize.py:2369` reads
   `p = getattr(self.rs, "predicates", {})`: the method takes the loaded rows of the table from the rule set, by the
   name of the attribute. My scan of step 2b looked for attribute syntax and did not see it: the count of `R-2b.md` §5
   (75 pairs outside the holder's class, none uncovered) missed this pair. In the graph it lay under the class edge.
   Searched now: `git grep` for `getattr(` with any loaded attribute of `Library`, `RuleSet`, `Tracer`, `RuleTool` or
   `Optimizer` (names read in the constructors: `rule/tools/common.py:337-350`, `rule/tools/eval.py:44-48`,
   `trace.py:38-39`, `rule_tool.py:33`, `optimize.py:279-292`) over the tracked Python outside `sysgraph/`: this one line.
2. **`State.validate_input --reads--> file:optimization/examples/fx_case001.json`**. `mcp_server.py:131` returns
   `"fx_loaded": bool(o.fx)`: the one taker of the attribute outside the class. The class edge never covered it (a
   class edge is shown for the methods of the class). The body only tests whether a table is there; the note says so.
   I wrote it by the reading S85 gives for a test of a file; see §4, point 1.

One note corrected: `load_moves --reads--> file:optimization/move.csv` said "the class edge says that" of its call
site; it now says that the constructor builds the path and holds its own edge.

`NOTES.md` (60 lines, widest 147): the counts of line 2 and of the first data paragraph, and the paragraph on the
products folder (three producing edges; the two `evaluate` at the nodes; `Optimizer` keeps `moves`, `fx` and
`favourable` for 2 or 3 of 91 methods). The heading of the section is unchanged, so its `sec:` id does not move.

## 2. Counts

Rows of `sysgraph/blocks/R/edges.jsonl`, read with a JSON reader; edges compared by the key (src, type, dst). "Before"
is the copy I took at 16:34 before the first change: the file of the end of step 2b (15:01:15, 537,950 bytes). "After"
is the file now (16:40:14, 545,908 bytes). Where an edge sits is classified as in `R-2b.md` §1: by the kind of the
source node (from a test build) and the opening words of the note; "clause 3" is a note that begins "Hands down the
content", with or without the attribute `through`.

| | before | after | |
|---|---|---|---|
| `edges.jsonl` | 972 | 978 | 5 keys removed, 11 added, 967 kept (1 with a changed note) |
| `reads` | 231 | 239 | −3, +11 |
| own access | 115 | 116 | `Optimizer.__init__` and the fx file |
| clause 2 | 2 | 3 | `Optimizer.__init__` and `move.csv` |
| loaded content | 70 at 51 symbols | 79 at 60 symbols | `predicate.csv` 4 → 7, `move.csv` 1 → 3, the fx file 0 → 4 |
| class | 26 | 23 | |
| class onto the remote | 6 | 6 | |
| at a `cmd` node, at a `file` node | 11, 1 | 11, 1 | |
| `writes` | 136 | 134 | −2 |
| own access; clause 2; clause 3 with `through` | 37; 4; 92 | 37; 4; 92 | |
| clause 3 without `through` | 3 | 1 | left: `optimize.py::main` onto `pat:optimization/products/<case>/` |
| class edges (`reads` at a class) | 32 | 29 | `Optimizer` 4 → 1; `Checker` 11, `Library` 7, `RuleSet` 4, `Tracer` 3, `RuleTool` 2, `Query` 1 |
| the other twelve types | 605 | 605 | `specifies` 171, `exposes` 122, `governs` 67, `calls` 60, `tests` 46, `checks` 43, `mirrors` 41, `generates` 34, `documents` 8, `expects` 7, `depends_on` 5, `imports` 1 |
| `nodes.jsonl`, `file_attrs.jsonl`, `dismissed.jsonl` | 123, 51, 7 | 123, 51, 7 | |

On the test builds (before: 16:34, hash `15030fc5f153b280`; after: 16:49, hash `f16ae9bc3d6682a4`, and again 16:58, hash
`79dcb9438012001d`): curated edges of
block R 972 → 978, the keys equal to the sources both times; edges of the whole graph 24,778 → 24,784; nodes 5,440.
Unchanged: cut edges written by R 117 (L 83, A 16, W 12, and 6 onto `ext:supabase`, which blocks L and W declare now:
signers `L|W`, S101), all unsigned; cut edges of others for R to sign 334 (A 174, W 147, L 8, T 5); candidates of R 160,
none open (`cli` 27, `data` 84 and 3 dismissed, `mcptool` 31, `nocaller` 11 and 4 dismissed); violations of R 0; 593
`sym`-sourced curated edges of R, 64 of them printed outside the source symbol, all `exposes` (as in step 2b).

Between my last check of step 2b (15:31: `nodes=5439 edges=24776`, hash `a963be1d9ab7d42f`) and the first of this round
the graph had moved without me (`nodes=5440 edges=24778`, hash `15030fc5f153b280`); block R showed 0, 0, 0, 334 in both.

## 3. Checks and walks

`--check --block R --candidates --stale` unless said; columns of block R: errors, warnings, open candidates, to sign.

| time | block R | hash | |
|---|---|---|---|
| 16:34 | 0, 0, 0, 334 | `15030fc5f153b280` | before any change |
| 16:40 | 0, 0, 0, 334 | `f16ae9bc3d6682a4` | the five removed, the eleven written, the note corrected |
| 16:48 | 0, 0, 0, 334 | `f16ae9bc3d6682a4` | `NOTES.md` changed |
| 16:51 | 0, 0, 0, 334 | `f16ae9bc3d6682a4` | `--candidates` without `--stale` |
| 16:54 | 0, 0, 0, 334 | `f16ae9bc3d6682a4` | my work done, both forms |
| 16:57, 16:58 | 0, 0, 0, 334 | `79dcb9438012001d` | `--candidates`; block A changed its sources at 16:57:32; block R the same on a test build of 16:58 |

Asked with `query.py --snapshot` on the two test builds (`--carry` unless said):

| | before | after |
|---|---|---|
| `impact file:rule/predicate.csv`, layers 1 and 2 | 306, 101 | 217, 69 |
| `impact file:optimization/move.csv` | 95, 53 | 7, 13 |
| `impact file:optimization/examples/fx_case001.json` | 92, 51 | 5, 43 |
| `rule/predicate.csv` → `Optimizer.fav`; → `Optimizer.pred_row` | 1 step each, through the class | 1 step each, by the method's own edge (351; 2369) |
| `rule/predicate.csv` → `<run>/scenarios.json` | 2 steps through `Optimizer.evaluate`, which does not take the table | 3 steps (printed: `Query.version`, `optimize.py::main`, the file); with the stations `fav` (351), `fork` (1239), `products` (2427), the file (2478): 1 step each |
| `optimization/move.csv` → `<run>/paths.json` | 2 steps through `Optimizer.evaluate` | 3 steps (printed: `Optimizer.__init__`, `optimize.py::main`, the file); with the stations `build_graph` (761), `run` (2406), the file (2409): 1 step each |
| the fx file → `<run>/fx.json`, `--flow` | 2 steps, the class edge and `products` | 2 steps, `products` reads (2483) and writes |
| the fx file → `fx_rate` → `one_off` → `products` → `<run>/deltas.json` | not asked | 1 step each (1785, 2035, 2440, 2475) |
| `State.evaluate` → `<run>/tax.json`, `--flow`; `Optimizer.evaluate` → the same | 1 step each | 1 step each |
| `ext:supabase` → `<run>/tax.json` | 2 steps | 2 steps |
| `brief <run>/tax.json` | 1 generator, 22 readers, 6 writers; 7 producers of the folders around it | the same; 5 producers of the folders around it |

Layer 1 of the three files now names the symbols that take the content and no other: for `move.csv` they are
`load_moves`, `Optimizer.__init__`, `build_graph`, `conduct_runs`, `version`, `Checker.structure` and
`lever_audit.py::audit`; for the fx file `Optimizer.__init__`, `fx_rate`, `version`, `products` and
`State.validate_input`; for `predicate.csv` 306 − 92 + 3 = 217.

## 4. What I could not settle

1. **`bool(o.fx)`** (`mcp_server.py:131`). I read a test of the loaded table as taking loaded content, as S85 reads a
   test of a named file as an access. If it is read as no content, `State.validate_input --reads-->` the fx file goes:
   one row; `calls` reaches the method in 3 steps then (`Optimizer.__init__`, `State.optimizer`, the method).
2. **The fx file as a node.** The only fx file with a node is the example that four example inputs name. In a case
   run the table comes inline: `agent/tools/orchestrate.py:563-566` puts it into `run_input.json` when the facts carry
   none ("inline, so the run id covers the rates"), and then `self.fx` is content of the input (`optimize.py:278-279`).
   The five edges onto the example file do not speak of that case: they describe runs of the example inputs and of the
   MCP test, which copies `case001.json`; the case run is carried by the edges onto `<run>/fx.json` of the symbols that
   hand the input down. What the facts of a real case hold under `fx` I did not read (`cases/` is never opened).
3. **Depth.** Without the class edges the product files stand at distance 3 from `move.csv` and `predicate.csv` (table,
   the method that takes it, the method that gets its result, the file), where they stood at distance 2 through methods
   that do not take the table. `impact` at its default depth of 2 counts them as deeper. The stations are true now; I
   name it because an auditor who compares with the boundary snapshot will see layer 2 shrink.
4. **T's displays** (S94, S97, the heading of the folder list) were not in `sysgraph/tools/` when I finished (files of
   14:31 to 15:12). My eleven first quotes are the taking lines inside the symbols, so S97 will not move their place;
   I could not check that on T's new code.

Not changed, by the rulings: the presence test of row 29 (S85), the five class edges onto the remote (S86), the 22
loaded-content edges at symbols that also call the holder (S87; with `past_one` and `State.validate_input` 24 notes
now say "The symbol also calls"), the 11 edges at the `cmd` node (S88). No schema proposal (S89).

## 5. Originals read in this round

`optimization/tools/optimize.py` 213-234, 244-251, 274-295, 347-359, 757-772, 1619-1630, 1781-1790, 2130-2137,
2355-2393, 2396-2509, 2593-2598, 2633-2650, 2719-2745, and every line with `favourable`, `moves`, `fx`, `hops_store`, `predicate`,
`getattr`; `optimization/tools/mcp_server.py` 108-184 and its lines with `fx`; `rule/tools/query.py` 30-50;
`rule/tools/common.py` 328-352; `rule/tools/eval.py` 38-52; the constructors' lines of `trace.py` and `rule_tool.py`;
`optimization/tools/test_mcp_server.py` lines 41 and 61 to 75 (by `grep`); the spec lines on `fx` in
`optimization/optimization_layer_spec.md` and `optimization_mcp_spec.md`; `CHARTER.md` 95-112 and 296-306;
`agent/tools/orchestrate.py` 548-575 (block A, read only); `RULINGS-2b-close.md` whole; my `R-2b.md` §1, §4, §5, §9, §10;
my own sources.

## Seen in the system

Nothing new.

## Schema proposals

None.

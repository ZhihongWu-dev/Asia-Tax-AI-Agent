> **Historical record.** A working paper of the system graph's construction, round 1, phase 1 (build): "Builder T,
> round 1, step 1b: the tools after amendment 1". It records the state of the graph and the repository on 2026-12-25,
> the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row
> "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day.
> Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`,
> `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder T, round 1, step 1b: the tools after amendment 1

Date 2026-12-25. Scope: `sysgraph/tools/`, `sysgraph/blocks/T/NOTES.md` and this report. Nothing else was written:
of the files under `sysgraph/`, only those twelve tool files and `NOTES.md` are newer than `process/LEDGER.md`
(`find sysgraph -type f -newer sysgraph/process/LEDGER.md`); `sysgraph/out/` and `sysgraph/STATUS.md` still carry the
supervisor's time of 06:41; `git status --short` shows `?? sysgraph/` only. I never ran the plain full build.

Every number below was measured in the last part of this step on the final state of the tools, unless a line says
otherwise. `Q` stands for `python sysgraph/tools/query.py --snapshot <scratch>/o1`, the snapshot of the final test
build; python is `C:/Coding/Anaconda/envs/tax/python.exe -X utf8` with `PYTHONDONTWRITEBYTECODE=1`.

## 1. Result

| What "done" asked for | Result |
|---|---|
| `build.py --check` on the real repository, no error of the tools | "checked, nothing written in 4.1 s", no traceback. Exit code 1, as ruling S8 wants while the graph is not green |
| `build.py --out <scratch>` twice, same hash | `hash=57a9346e4a10f136` both times, the second run with `PYTHONHASHSEED=7`; the six files (`nodes.csv`, `edges.csv`, `candidates.csv`, `cut.csv`, `violations.csv`, `STATUS.md`) are byte-identical (`cmp`); 4.2 s each |
| each changed behaviour shown once on the real graph | section 2 |
| deliberate failures repeated for the new checks | section 3: 21 cases built in memory from a scratch copy of `blocks/` and `schema/`, plus two single tests; nothing left behind |

Summary line of the three builds (and of `Q stats`, which now prints the same line):

```
nodes=5269 edges=22610 errors=49 warnings=0 open_candidates=91 uncountersigned=602 unverified=3 hash=57a9346e4a10f136
block   errors warnings open_candidates cut_to_sign unverified
T           49        0              61           0          0
L            0        0               0         137          3
R            0        0               0         294          0
A            0        0              30         164          0
W            0        0               0           7          0
```

The 49 errors are all `attrs.missing` (G2) of block T's own files, whose sources are phase 2 (S39). No row of L, R,
A or W fails a check, old or new. What is newly open for them is in section 4.

Against the published snapshot (`sysgraph/out`, 5,233 nodes, 21,768 edges, `hash=0ab23136960cced4`), compared by id:
38 nodes are gone (33 under `sysgraph/process/`: 1 directory, 2 files, 30 sections; 1 section of `NOTES.md`; 4 tool
symbols) and 74 are new (11 `pred`; 1 file and 57 symbols of the tools; 5 sections of `NOTES.md`). Outside
`sysgraph/` no node is gone and only the 11 predicates are new. Edges: 293 gone, 1,135 new, none of them curated.
New mechanical edges with both ends outside `sysgraph/`: `calls` 138, `contains` 114 (103 among patterns, 11
predicates under their table), `tests` 426, `uses_pred` 213, `cites` 26, `uses_var` 16; no edge with both ends
outside `sysgraph/` is gone. `refers_to` lost 226 edges: 217 with an end in the working papers, 9 of the earlier
`NOTES.md`.

## 2. The eleven items: what changed, and each behaviour once on the real graph

### Item 1. Universe without `sysgraph/process/` (S35)

`sg_base.OUTSIDE`; `sg_universe.list_universe` drops the prefix from both git listings. A path under it is no node,
cannot be evidence (`evidence.bad`: not a file of the universe), and a `§n` that tool comments write about the
charter is neither an `implements` edge nor an unresolved citation.

- `git ls-files -co --exclude-standard | wc -l` gives 972, 7 of them under `sysgraph/process/` (this report will be
  the eighth); STATUS: `| files of the universe (... without sysgraph/process/ ...) | 965 |`; `grep -c
  'sysgraph/process/'` on `nodes.csv` and `edges.csv` of the test build: 0 and 0.
- `Q brief sysgraph/process/CHARTER.md` prints `sysgraph/process/CHARTER.md is a working paper of the construction:
  sysgraph/process/ stays outside the graph` (exit 1).

### Item 2. Impact as charter §4.1 defines it (S1, S2, S18, S30), and `brief`

New module `sg_walk.py` (201 lines), used by `query.py` and by the build's report. What carries and what notifies
is read from the columns `impact` and `notify` of `schema/edge_types.csv` (`Walk.steps`); `query.py` holds no list
of carrying types any more (its `NOTIFY_ORDER` is only the order in which notifications are printed). Today the
schema gives 22 carrying types, 12 notifying ones and 8 that do neither. Rules: the start stands for itself and
everything inside it; a reached symbol, section or table is not lifted to its file (the file is named); an edge that
ends on `repo:.`, a `dir:`, a `set:` or a folder pattern counts for the directories, files, sets and patterns inside.

`Q impact "sym:rule/tools/eval.py::eval_cell"` (lines 1, 4 to 7, 16, 17, 23, 58, 113 of its output):

```
impact of sym:rule/tools/eval.py::eval_cell: what a change of it is carried to, by distance; beside each layer what is to be run or re-read
start: sym:rule/tools/eval.py::eval_cell [R]
  to run or re-read (9; 41 more only mention a path of this layer or a folder above it: --all lists them):
    tests       file:rule/rule_test.csv [R] role=table  [it --tests--> sym:rule/tools/eval.py::eval_cell]  @ rule/tools/eval.py:730 (+1 more edges: --all lists them)
    tests       cmd:rule/tools/build.py [R]  [it --tests--> file:rule/tools/eval.py, which contains sym:rule/tools/eval.py::eval_cell]  @ rule/tools/build.py:477
layer 1: 19 nodes
  mcptool:rule/tools/mcp_server.py::eval_cell [R]  [sym:rule/tools/eval.py::eval_cell --exposes--> it]  @ rule/tools/mcp_server.py:240
  sym:optimization/tools/relocate.py::company_tax [R] in file:optimization/tools/relocate.py  [it --calls--> sym:rule/tools/eval.py::eval_cell]  @ optimization/tools/relocate.py:56
layer 2: 36 nodes
deeper, counted and not listed (--depth N or --all): 854 nodes; layer 3: 72, layer 4: 121, layer 5: 107, ... layer 20: 4
```

- `--depth 1`: `deeper, counted and not listed (--depth N or --all): 890 nodes; layer 2: 36, layer 3: 72, ...`.
  `--all`: 20 lines `layer N:` (every layer listed, no cap on the lines). `--depth N --all` lists N layers without caps.
- `--up`: `upstream of sym:rule/tools/eval.py::eval_cell: what it depends on, by distance; beside each layer what that
  layer is bound to`, `bound to (22; 7 more only mention a path: --all lists them):`, `layer 1: 11 nodes`, first of
  them `sym:rule/tools/common.py::leaves [R] in file:rule/tools/common.py  [sym:rule/tools/eval.py::eval_cell
  --calls--> it]  @ rule/tools/eval.py:471`, `layer 2: 14 nodes`, `deeper ...: 2 nodes; layer 3: 2`.
- Folder rule, `Q impact "sym:optimization/tools/mcp_server.py::State.run" --depth 1`: `layer 1: 33 nodes`, among them
  `pat:cases/<case>/intake/products/<run>/ranking.json [R]  [sym:optimization/tools/mcp_server.py::State.run
  --writes--> pat:cases/<case>/intake/products/<run>/, which contains it]  @ optimization/tools/mcp_server.py:148`
  (line 148 of the original: `out = self.products_root / case_id / "intake" / "products" / run_id`).
- Independent recount: a second implementation of these rules, written for this check and reading only the two
  tables and the schema (not `sg_walk`), gives the same sizes of layers 1 and 2 for four starts: `eval_cell` 19 and
  36, `file:rule/tools/eval.py` 39 and 98, `lawdoc:cn.sta.2018-09` 34 and 90, `State.run` 33 and 94.

`brief`:

- sizes, last lines of `Q brief rule/tools/eval.py`: `impact of a change: layer 1: 39 nodes, layer 2: 98 nodes,
  deeper: 772 nodes in 16 more layers; to run or re-read at once: 50`.
- a generator written from the file (S34), `Q brief rule/rule.sqlite`: `file:rule/tools/build.py --generates-->
  file:rule/rule.sqlite  @ rule/tools/build.py:380` and under it `command that runs it: cmd:rule/tools/build.py`.
- a generator written from the command, `Q brief case_end2end/expected/eval_cn-hk_as_is.json`: `cmd:rule/tools/eval.py
  --generates--> file:case_end2end/expected/eval_cn-hk_as_is.json CUT  @ case_end2end/README.md:46` and under it
  `code behind the command: sym:rule/tools/eval.py::main`.
- the twin section (L's point), `Q brief "sec:database/database_spec.en.md#4.5"`: `the section of the same number
  there, to follow a change here: sec:database/数据库规范.md#4.5`, and under `implemented by (code that names its
  sections) (7):` the line `file:database/tools/build.py --implements--> sec:database/数据库规范.md#4.5 (mech)  @
  database/tools/build.py:38 ... [names sec:database/数据库规范.md#4.5, the same section of the other language]`.
- other rows `brief` gained: what a requirement is realised by (with `state`), what a house rule governs, what a
  node replaces, what a document describes, what needs the node; attributes are now printed for every edge.

### Item 3. `path --flow` (S38)

`Walk.flow_end`, `flow_steps`, `flow_path`. The direction of a step follows from the schema: a type of D3 or D7
flows the way it carries, a type of D2 or D6 against it; a step from a group node to a member is allowed (the folder
rule). The plain `path` is unchanged.

```
Q path apps/web/src/components/Composer.tsx "api:POST /api/attachments" "sym:apps/api/server.py::attachment" --flow
flow walk of 1 steps from file:apps/web/src/components/Composer.tsx to api:POST /api/attachments:
  ... [file:apps/web/src/components/Composer.tsx --calls_api--> api:POST /api/attachments  @ apps/web/src/components/Composer.tsx:47 ...]
flow walk of 1 steps from api:POST /api/attachments to sym:apps/api/server.py::attachment:
  ... [api:POST /api/attachments --handled_by--> sym:apps/api/server.py::attachment  @ apps/api/server.py:851]

Q path rule/tools/eval.py optimization/tools/optimize.py --flow
no flow walk from file:rule/tools/eval.py to file:optimization/tools/optimize.py                       (exit 1)
Q path rule/tools/eval.py optimization/tools/optimize.py --carry
a change of file:rule/tools/eval.py is carried to file:optimization/tools/optimize.py in 1 steps (file:optimization/tools/optimize.py is in layer 1 of its impact):
  ->  file:optimization/tools/optimize.py  [it --imports--> file:rule/tools/eval.py]  @ optimization/tools/optimize.py:39
Q path rule/tools/eval.py optimization/tools/optimize.py
1 edges from file:rule/tools/eval.py to file:optimization/tools/optimize.py (either direction: how the two are related, not a flow):
```

Two additions of mine, disclosed: more than two nodes are walked leg by leg (the stations of an end-to-end path,
first command above), and `--carry` prints the chain by which a change of the first node reaches the second (how a
node of a deeper layer of `impact` is reached). What the six paths of §9.1 give is in section 5, points 2 to 4.

### Item 4. D7: predicates and mechanical tests (S5, S3)

`sg_law.load` and `golden_tests`. Recounted from the originals by a separate script: `rule/predicate.csv` has 11
rows; `rule/rule.csv` 453 rules, 213 uses of `pred(<key>)` in `condition`, all distinct (rule, key) pairs, in 196
rules, every key in the table; the predicates' `factors_cite` give 26 (predicate, document) pairs and `factor_vars`
16 (predicate, variable) pairs, every token naming a row of `database/doc.csv` or `rule/variable.csv`;
`rule/rule_test.csv` has 1,368 tests, 426 rules have one, 27 have none, no test id names a missing rule. The graph
holds exactly that: 11 `pred` nodes, 213 `uses_pred`, 26 `cites` and 16 `uses_var` from predicates, 426 `tests` from
`table:rule/rule_test.csv` whose `attrs.tests` sum to 1,368.

- `Q neighbors "pred:bo" --out`: `out (6):`, e.g. `pred:bo --cites--> lawdoc:cn.sta.2018-09 (mech)  @
  rule/predicate.csv {"clauses":"i2;i6;i7"}` and `pred:bo --uses_var--> var:passes_on_within_12m (mech)`;
  `--in --type uses_pred`: `in (104):`.
- `Q neighbors "rule:cn.exit.company.liquidation" --type tests`: `table:rule/rule_test.csv --tests-->
  rule:cn.exit.company.liquidation (mech)  @ rule/rule_test.csv {"tests":1}`.
- `Q impact "lawdoc:cn.sta.2018-09" --depth 1`: `layer 1: 34 nodes`, and beside it `tests table:rule/rule_test.csv
  [R] in file:rule/rule_test.csv [it --tests--> rule:cn-ae.outbound_wht.cap_7] @ rule/rule_test.csv (+22 more edges:
  --all lists them; 100 tests in all)`.

### Item 5. `contains` among patterns (S30)

`sg_curated.hang_patterns`: each pattern hangs under the nearest folder pattern (`pat:.../`) whose path prefixes its
own; a pattern outside every folder pattern is a root, without a violation. STATUS: `| patterns / folder patterns
among them / patterns outside every folder pattern (the roots of the pattern forest) | 128 / 17 / 25 |`, so 103 hang
inside one, the supervisor's count in S30. `Q brief "pat:cases/<case>/intake/facts.json"` prints `inside:
pat:cases/<case>/`. `node.isolated` no longer counts the place in the forest as a use of a pattern.

### Item 6. Candidates and validation (S4, S22, S25, L's point)

- **Environment keys the code sets** are candidates of their own, `env:<file>:<NAME>:set`, accounted for by a
  `writes` edge; a read by `reads`. `Q candidates --block A --open --list env`: `30 candidates: env open 30`, e.g.
  `open env:agent/tools/codex_mcp.py:TAX_NODE:set [agent/tools/codex_mcp.py:91] os.environ["TAX_NODE"] = a.node` with
  `to do: writes from a node of agent/tools/codex_mcp.py to env:TAX_NODE (the code sets or removes the key)`.
  Late in the step I found my detector blind to an environment that another function returns
  (`agent/tools/orchestrate_codex.py:24` `env = harness.process_env("claude")`, set at lines 26, 30, 33); A's report
  (§9) names exactly these lines. It now follows functions of the repository that return an environment, by the
  function's name, and the looser rule for a copy ("any expression that mentions `os.environ`") became the forms
  listed in `NOTES.md`. Effect on the real graph: three candidates more, none less, none changed (compared key by
  key before and after).
- **A route that a client calls and no server declares** (`attrs.declared=no`): exempt from `handled_by`, must be
  reached by a `calls_api` edge, accounts for the call candidate, listed in STATUS. No block has such a node yet, so
  this is shown on the scratch copy (section 3, cases 2a to 2e). Today the four auth calls are dismissals of W (its
  two other dismissed calls fetch a bundled file, not a route).
- **`stale:` explanations**: key `stale:<mentioning file>:<path as mentioned>`; a dismissal with that key moves the
  mention to "explained by their block" and closes no gate. `python sysgraph/tools/build.py --check --block W --stale`
  prints five lines, the first `stale   stale:deploy_guide.en.md:apps/api/main.py  [deploy_guide.en.md:11]  not
  explained` (three keys cover the five mentions W reported).
- **`sg_cand.add`**: the line shown and its text now belong to the same site. `Q candidates --block L --list data`:
  `accounted data:database/tools/pull.py:manifest.json [database/tools/pull.py:154] (d /
  "manifest.json").write_bytes(manifest_raw)`; the published snapshot shows line 154 with the text of line 217.

### Item 7. Signatures bound to what was signed (S37)

`sg_curated.sig_of`: `sig` is the first 12 hex digits of the SHA-256 over the edge's two ends, its type and the set
of (path, quote) of its evidence as the writer's row states it; no line numbers, any order. `cut.csv` has the columns
`edge,sig,writer,src_block,dst_block,signers,state,detail` (602 rows, 602 distinct `sig`, all `unsigned`).

- `Q cut --block W`: `7 cut edges touch nodes of block W and lack its countersignature:` then `sig=dd6c3a666aef
  sym:agent/tools/harness.py::process_env --reads--> file:.env CUT  @ agent/tools/harness.py:62`.
- `Q cut --block W --jsonl`: `{"edge": "sym:agent/tools/harness.py::process_env --reads--> file:.env", "sig":
  "dd6c3a666aef", "verdict": "", "reason": ""}`.
- `build.py --check --block W --cut`: `cut     sig=dd6c3a666aef  sym:agent/tools/harness.py::process_env --reads-->
  file:.env  (W: missing; writer A)`.
- A row without `sig` is `sign.form` (error); a row whose `sig` is not the edge's is `sign.stale` (warning) and the
  edge stays unsigned: section 3, cases 1a to 1f. No `countersign.jsonl` exists yet in any block.
- `query.py cut` on a snapshot older than this step (the published one) no longer ends in a traceback: `the snapshot
  in ...\sysgraph\out was written before signatures were bound to a sig (its cut.csv has no such column): it has to
  be built anew` (exit 1). The other commands read the published snapshot as before.

### Item 8. `build.py --out DIR` (S12)

`sg_out.write(texts, status, folder)`: with `--out` all six outputs go into DIR, flat; `query.py --snapshot DIR`
reads them. Two decisions of mine: DIR inside the repository is refused, and so is `--out` together with `--check`
(`build.py: error: --out DIR writes a test build into a folder outside the repository, and not together with
--check`, exit 2), because a folder of outputs inside the repository would enter the universe and move the hash.
`MAP.md` is not an output yet (phase 3); when it becomes one it has to join `sg_base.OWN_OUTPUTS`, the list `write`
and the universe share.

### Item 9. Extractor (W's two points, R's eleven calls)

- **Instantiation reaches `__init__`.** `Q neighbors "sym:apps/api/server.py::Turn" --out --type calls`: four edges,
  to `CodexTurn`, `ClaudeTurn` and, with `"via":"instantiation"`, to `CodexTurn.__init__` and `ClaudeTurn.__init__`,
  all `@ apps/api/server.py:151` (the original line: `return CodexTurn(case_id, prompt, label) if HARNESS == "codex"
  else ClaudeTurn(case_id, prompt, label)`). 99 such edges, 80 of them outside `sysgraph/`.
- **A method contained by its class: not done, the schema forbids it.** `contains` allows the sources `repo dir file
  set table pat`. The extractor reads the schema: on a scratch copy that allows `sym` it writes one edge from each
  class to each of its methods (503) and the tree check stays green (section 3, case 7). Schema proposal 1.
- **R's eleven calls**: ten are mechanical edges now, each checked against its line (section 6); in the published
  snapshot none of the eleven exists. `relocate.py:56, 84, 182` and `check.py:112` to `eval.eval_cell` (`exact`),
  `mcp_server.py:144` to `dbsource.online` and `:146` to `dbsource.remote` (`exact`), `:156` to `Optimizer.run` and
  `:176` to `Optimizer.evaluate` (`name`: the receiver is what `self.optimizer(...)` returns, line 114), `:305` to
  `Checker.run_all`, `savings_map.py:75` to `Query` and `Query.__init__`. The eleventh is R's to curate with
  `dynamic=yes`: `optimize.py:2653` `child.run(sub)` after `child = copy.copy(self)` (line 2649); an object copied
  at run time is beyond what I let the extractor infer.
- Other resolutions added on the way: `module.module.name`, names another module re-exports, `self.x.m()`,
  `f().m()` when every `return` of `f` gives an instance of one class. Mechanical `calls`: 2,968 (`exact` 2,791,
  `name` 177) against 2,732 in the published snapshot; 249 new, 138 of them outside `sysgraph/`; 13 gone, all inside
  `sysgraph/`.

### Item 10. `STATUS.md`: both sections are done (neither moved to phase 2)

"Defects the graph shows" (a report, not a gate), counts of the test build: stale path mentions not explained 17,
explained 0; section citations that do not resolve 7; environment keys without a reader 0; keys of the environment
template without a node 1 (`site_url`); calls without an endpoint 0; rules without a golden test 27; code without a
test or check 49; code without a spec 52. Each list states what it counts; the two "code without" lists name the
files that only an edge on a folder above them covers.

"The carrying relation and its core": `10040 arcs; 3965 of the 5269 nodes have one`, `Components of more than one
node: 8, holding 649 nodes; the largest has 632` (agent 1, api 5, cmd 8, file 86, mcp 5, mcptool 57, pat 107, set 3,
sym 360; blocks A 321, L 135, R 141, W 35), with the twelve best connected nodes of each component.

### Item 11. `blocks/T/NOTES.md`

Rewritten (217 lines): what step 1b changes for the owners (nine rows, each with what to do), how to run, the ids,
the resolution rules with their limits, the candidate keys and what accounts for each, what the build enforces,
countersigning with `sig`, how `impact`, `brief` and `path` read their edges, a first table of one invocation per
question type of §9.2 (S13; all ten were run), the schema proposals. It adds no stale mention.

## 3. Deliberate failures (scratch copy, in memory, removed afterwards)

The driver copies `sysgraph/blocks` (and `sysgraph/schema` where the case needs it) into the scratch folder, points
the build at the copy and builds in memory. Last run on the final tools: 21 cases, exit 0, "scratch folder removed:
True". The edge used for signatures is `sym:agent/tools/harness.py::process_env --reads--> file:.env` (writer A,
owed by W).

| Case | Change in the copy | What the build said |
|---|---|---|
| 1a | W signs with the current `sig` | no violation; cut row `state=confirmed detail=W: confirm`; `uncountersigned=601` |
| 1b | W signs with `sig` 000000000000 | `warning G7 sign.stale W sysgraph/blocks/W/countersign.jsonl:1: ... signed as 000000000000, the edge is now dd6c3a666aef (an end, the type or the evidence changed): the signature counts as missing`; row `state=unsigned detail=W: stale` |
| 1c | a signature without `sig` | `error G7 sign.form ...: a signature is confirm or dispute, with a reason and the sig the cut list prints for the edge` |
| 1d | the writer changes the evidence quote after W signed | the edge's `sig` becomes c93d518e3310; `sign.stale`; unsigned |
| 1e | two broken lines in `countersign.jsonl` | two `error G1 source.json` with file and line; no crash |
| 1f | a signature of an edge that is gone | `warning G7 sign.gone ...: the row can go` |
| 2a | `api:POST /api/auth/callback` with `declared=no`, no call | `error G1 api.uncalled W api:POST /api/auth/callback: declared=no and no calls_api edge reaches it: a route no server declares is a node only for the call that needs it` |
| 2b | the same with its `calls_api`, W's dismissal removed | no violation; `candidate call:apps/web/src/auth.tsx:POST /api/auth/callback: accounted by file:apps/web/src/auth.tsx --calls_api--> api:POST /api/auth/callback`; STATUS: Calls without an endpoint 1, with the caller |
| 2c | the same, dismissal kept | `warning G5 dismiss.redundant ...: the dismissal is not needed` |
| 2d | `declared=no` and a handler | `error G1 api.declared ...: a route with a handler is declared` |
| 2e | a declared endpoint without handler | `error G1 api.handler ...` |
| 3 | two new patterns | `pat:zz_scratch/<name>.json: no container: a root of the pattern forest`; `pat:cases/<case>/zz_new/<name>.json: contained by pat:cases/<case>/`; counts (130, 17, 26) from (128, 17, 25); no tree violation; two `node.isolated` warnings |
| 4a, 4b | a curated `calls` without, then with `dynamic=yes` | `error G1 edge.dynamic R sysgraph/blocks/R/edges.jsonl:668 ...`; then accepted, `source=curated` |
| 5a to 5c | a `stale:` key by its block, by another block, an unknown key | STATUS: not explained 16, explained 1; `error G5 dismiss.block`; `warning G5 dismiss.stale` |
| 6 | `sym:agent/tools/codex_mcp.py::main --writes--> env:TAX_NODE` | `candidate env:agent/tools/codex_mcp.py:TAX_NODE:set: accounted`; open candidates 90 |
| 7 | schema copy allowing `sym` as a source of `contains` | 503 class-to-method edges (0 before); no `tree` or `mech.schema` violation |
| 8 | schema copy where `calls` carries nothing and `tests` notifies nobody | `eval_cell`: layer 1 from 19 nodes to 1, carried to 909 in all becomes 167, the tests among the notified vanish: what carries and notifies is the schema's word |

A working paper as evidence (one more build from a scratch copy: a `documents` edge of W whose evidence path is
`sysgraph/process/CHARTER.md`): `error G3 evidence.bad W sysgraph/blocks/W/edges.jsonl:670: file:README.md
--documents--> file:.gitignore: evidence 1 (sysgraph/process/CHARTER.md) is not a file of the universe or a declared
local-only file`.

Synthetic test of the environment forms (two modules in memory): `dict(os.environ)`, `.copy()`, `{**os.environ}`,
the `|` form, an alias, a nested function, a chain of two returning functions are recognised; a list made of
environment values, a split `PATH`, a plain dictionary, an environment returned inside a tuple are not. Only the
first form, the dict comprehension and the returned environment have an instance in the repository; the others are
verified on the synthetic file alone.

Smoke test: 205 nodes sampled with a seed from all 28 kinds; 2,696 command runs (`brief` in 2 forms, `impact` in 6,
`neighbors`, `path` in 4, `cut`, `candidates`, `sample`, `stats`); no exception; 13.2 s.

## 4. What the block owners meet in phase 2

No row fails. Newly open, and the conversions the rulings ask for:

- **A: 30 open candidates `env:<file>:<NAME>:set`**, at 18 sites in 10 files: `codex_mcp.py:91` (TAX_NODE), `:101`
  (computed `*name`); `doc_parse.py:97`, `law_index.py:289`, `read_core.py:480`, `rerank.py:20` (HF_HUB_OFFLINE);
  `harness.py:58` (4 keys), `:60` (CODEX_HOME), `:65` (computed), `:67` (OPENAI_API_KEY); `orchestrate.py:29`
  (LANGSMITH_TRACING), `:157` (7 keys), `:160` (ANTHROPIC_API_KEY); `orchestrate_codex.py:26` (computed), `:30`
  (ANTHROPIC_MODEL), `:33` (CLAUDE_CONFIG_DIR); `read_server.py:90` (4 keys); `test_case_server.py:266` (TAX_NODE).
  A candidate is one file and one name, shown at its first site (`sg_cand.add`): the literal of
  `orchestrate.py:157-159` has eight keys, and the eighth, LANGSMITH_TRACING, is the candidate of line 29.
  The three computed keys can only be dismissed, with a reason that names the keys. A's eight `reads` edges on the
  `setdefault` lines stay true; by S4 the candidate now asks for `writes`.
- **W**: the auth calls become `declared=no` nodes with `calls_api`; the old dismissals then warn as redundant. The
  template `call:apps/web/src/components/AuthPage.tsx:POST /api/auth/{}` is the exception: line 68 stands for signup
  and recover only (lines 59 and 64 to 66 take resend and login away), and a computed part of a call matches a route
  parameter, never a fixed route; otherwise W's existing edge to `api:POST /api/auth/login` would account for it
  falsely. W writes the two nodes and edges and keeps that dismissal, naming them. Also: declare `env:site_url`;
  three `stale:` keys explain the five mentions of `deploy_guide.en.md`.
- **R**: one curated `calls` with `dynamic=yes` for `optimize.py:2653`.
- **All**: sign with `sig` (`query.py cut --block B --jsonl` prints the rows). A signature goes stale when the writer
  converts the edge; that is the design of S37, and the reason to convert before signing.
- Until the supervisor builds the snapshot anew, `sysgraph/out` is of the old format: `query.py cut` says so.

## 5. For the supervisor to rule

Where a ruling is unclear, or where the originals stand against it, I did not bend it. Each point states what the
tools do today.

1. **`flows_to` is no step of a flow walk.** The schema has `flows_to,D6,none,none`, and §4.1 takes the direction of
   flow from what carries. Measured: `flow:orchestrate.dispatch` to `agent:analysis`: no flow walk; from
   `api:POST /api/cases/{case_id}/run` to `agent:analysis` only a detour of 12 steps. With `flows_to` flowing
   `src>dst` (simulated in memory): 2 steps (`flow:orchestrate.dispatch > flow:orchestrate.analysis >
   agent:analysis`) and 6 from the run endpoint (`resume_run > start_run > cmd:agent/tools/orchestrate.py run >
   flow:orchestrate.dispatch > flow:orchestrate.analysis > agent:analysis`). `sg_walk.flow_end` already reads a
   column `flow` when the schema has one. Schema proposal 2.
2. **A leg on which data returns from a callee to its caller cannot be a flow walk as §4.1 defines one** (control
   flows from caller to callee). Path 4, the evaluator to the optimizer: no flow walk, carried in 1 step (`imports`,
   `optimize.py:39`). Path 5, `mcp:tax-read-front` to `agent:front`: only a 4-step detour (`served_by` codex_mcp.py,
   `imports` make_agents.py, `generates` `.claude/mcp/front.json`, `configures`), carried in 1 step; the other way
   round, agent to server, is 1 flow step. Path 3, the products to `agent:analysis`: a 7-step detour, carried in 4
   steps; A can shorten it to one step with `reads` from the agent (S33). `path --carry` prints these legs. How G9
   judges them needs a sentence.
3. **"A flow walk exists" is a weak test inside the cores.** The flow relation has 10,671 arcs; 4,102 of the 5,269
   nodes have one; it has 15 strongly connected components of more than one node, the largest of 222 nodes (agent 3,
   cmd 3, file 25, mcp 10, mcptool 33, pat 63, sym 85), holding `agent:front`, `agent:analysis`, the facts file, the
   products folder, `mcp:tax-read-front` and `optimize.py`. Between two nodes of it a walk always exists, true in
   every step and meaningless as a path: the products reach `agent:analysis` through `pack.build`, `panel.json`,
   `server.relay`, `agent:front`, `make_agents.py` and `.claude/mcp/analysis.json`; `database/param.csv` reaches
   `eval.py` through `apps/api/atlas.py` (lines 176 and 53). I suggest that G9 be judged on the stations form
   (`path A B C ... --flow`, each leg printed) and on the truth and sense of each step, not on existence.
4. **Path 1 names a station the chat does not pass.** `apps/api/server.py:762-773`: the handler of `POST
   /api/cases/{case_id}/messages` starts the front agent itself (`Turn(case_id, prompt, "front")`); the orchestrator
   is started by the run endpoint (lines 489 to 491). In the graph the chat endpoint reaches `agent:front` in 2 flow
   steps, and `flow:orchestrate_codex.front` neither by flow nor by carry. Verified at these lines only; whether the
   Codex flow has a front node on another way in is A's to say. The legs, flow and carry, in steps:

   | Leg | flow | carry |
   |---|---|---|
   | 1: messages endpoint to `agent:front` | 2 | none |
   | 1: `agent:front` to `pat:cases/<case>/intake/facts.json` | 4 | 7 |
   | 1: run endpoint to `flow:orchestrate.dispatch`; `flow:orchestrate.dispatch` to `agent:analysis` | 4; none | none; 4 |
   | 2: facts to the products folder (through `State.run`, lines 141 and 148) | 2 | 2 |
   | 2: facts to `flow:orchestrate.run`; `flow:orchestrate.run` to the products folder | none; 4 | 4; none |
   | 3: products to `agent:analysis`; to `frame/blocks/<name>.md`; to `render_pdf.py`; to `briefing.pdf` | 7; 3; 5; 1 | 4; none; 5; 1 |
   | 4: `database/param.csv` to `eval.py`; `rule/rule.csv` to `eval.py`; `eval.py` to `optimize.py`; to the products | 2; 1; none; 1 | 2; 1; 1; 1 |
   | 4: `rule/rule.csv` to `rule/tools/build.py`; to `rule/rule.sqlite`; to `rule/STATUS.md` | 1; 1; 1 | 1; 1; 1 |
   | 5: library build to `clause.csv`; to `law_index.py`; to `pat:database/index/law.sqlite`; to `mcp:tax-read-front`; to `agent:front` | 1; 1; 1; 5; 4 | 1; 1; 1; 3; 1 |
   | 6: `Composer.tsx` to `api:POST /api/attachments`; to `sym:apps/api/server.py::attachment` | 1; 1 | none; none |

5. **Notifications through the file.** By the letter of §4.1 a test or a spec bound to a file would not be listed
   for a symbol inside it. I list it (`sg_walk.CONTAINER_NOTIFIES = True`, one constant), for notifying edges only,
   never for carrying ones, because the owners wrote most of them on files: `tests` end on files 69 times and on
   symbols 35; `specifies` on files 202 and on symbols 66; `governs` on files 247 and on symbols 10; `implements`
   starts at files 98 times and at symbols 82. Without it "which tests to run after changing this symbol" would
   miss true ones. The line shows the binding: `[it --tests--> file:X, which contains sym:Y]`.
6. **A class contains its methods**: item 9. The step asked for it and the schema forbids it; proposal 1.
7. **The 412 of charter §4.1 cannot be re-measured.** It was counted on the snapshot of 5,027 nodes
   (`hash=4838ac50e0bc9b23`), which the boundary build replaced. The same measure on the published snapshot with
   the amended schema gives 3,881 nodes with an arc, 8,170 arcs and a largest component of 555; on the present graph
   3,965 and 8,664 arcs with 591 on plain edges, 10,040 arcs with 632 once the folder rule counts. The number in the
   charter needs its snapshot named, or the present one.
8. **Root patterns under a directory.** S30 puts the forest beside the directory tree, so a pattern hangs under
   patterns only. 18 of the 25 roots lie by path under a directory that an edge is bound to (for instance
   `pat:database/index/law.sqlite` under `dir:database/`, which two `governs` edges end on); `brief` and `impact` do
   not show those edges for them. No carrying edge ends on a directory today (14 `governs`, 14 `specifies`, 26
   `documents`, 9 `realised_by`, 295 `refers_to`). Hanging a root under the nearest directory node is one line.
9. **`sig` covers the paths of the evidence too**, not the quotes alone: a quote moved to another file changes it.
10. **`--out` refuses a folder inside the repository**, and `MAP.md` is not written yet: item 8.
11. **`setdefault`** reads the key and sets it when absent; S4 asks for `writes` and the candidate asks for nothing
    more. A `reads` beside it is true and welcome.
12. **The tools have no test in the universe.** The failure driver, the smoke test and the measuring scripts are
    scratch files and are deleted with this step, as §10 demands; I have now written the driver in each step anew.
    With block T's sources in phase 2 (S39) a self-test could become a file of `sysgraph/tools/` with role `test`
    and `tests` edges onto the tool files, building from a scratch copy as now. It needs your word, since it adds
    a file to the universe.
13. **S35 and block T's own sources.** The charter is the only text that specifies the tools, and it is outside
    the universe: in phase 2 it can be neither evidence nor the source of a `specifies` edge, so the tool files
    will stand in "Code without a spec" until the spec of phase 3 exists. No gate depends on it (G6 asks the
    targets of spec files, not a spec for every code file).

## 6. Numbers, with definition and source

| Number | Definition | Source |
|---|---|---|
| 5,269 nodes, 22,610 edges, hash 57a9346e4a10f136 | rows of `nodes.csv` and `edges.csv`; the hash is the first 16 hex digits of the SHA-256 over those two files | `build.py --check`, `--out` twice, `Q stats` |
| 965 files of the universe | `git ls-files -co --exclude-standard` (972) without `sysgraph/process/` (7) | the two commands; STATUS |
| 91 open candidates | 897 candidates: 676 accounted, 130 dismissed, 91 open (A env 30; T cli 9, data 50, proc 2) | `candidates.csv` of the test build |
| 602 unsigned cut edges | curated edges whose ends share no block; owed by L 137, R 294, A 164, W 7 | `cut.csv`; the build's table |
| 3 unverified | L's three edges (S14) | the build's table |
| 22 carrying, 12 notifying, 8 other types; 28 kinds | columns `impact` and `notify` of `edge_types.csv`; rows of `node_kinds.csv` | counted by script from the two files |
| 632 nodes in the core | largest strongly connected component of the carrying relation, folder rule applied (Tarjan in `Walk.components`) | STATUS of the test build; the measuring script gives the same |
| 222 nodes | largest strongly connected component of the flow relation | measuring script over the test build |
| 2,968 mechanical `calls` (2,791 exact, 177 name; 99 by instantiation) | edges of type `calls` with source `mech`, by `attrs.resolution` and `attrs.via` | `edges.csv` of the test build |
| 128 / 17 / 25 patterns | all, folder patterns, roots; 103 inside a folder pattern | STATUS; recount from `nodes.csv` and `edges.csv` |

Checked against the originals in the last part of this step (all true): the ten calls of R at their lines; fourteen
further new call edges at `agent/tools/test_orchestrate.py:113` (`import orchestrate as orch`, line 22),
`database/tools/merge.py:52` and `upload.py:429` (sibling `build` and `fetch`), `optimization/tools/fx.py:76` and
`agent/tools/law_index.py:62, 191` (`dbsource.remote()` returns `Remote`, `dbsource.py:222-226`),
`optimization/tools/mcp_server.py:39, 214, 215`, `optimization/tools/optimize.py:832` and `rule/tools/rule_tool.py:90`
(names `eval.py` re-exports from `common`, `eval.py:19-21`), `optimize.py:2804`, `agent/tools/case_server.py:1620`,
`agent/tools/codex_hook.py:41`, `agent/tools/orchestrate.py:966, 968`, `agent/tools/orchestrate_codex.py:51`; the
instantiation at `apps/api/server.py:151` and `savings_map.py:75`; the folder-rule line `mcp_server.py:148`; the
three lines of block A's flow edges that proposal 2 quotes (`orchestrate.py:733, 735, 737`); the environment sites
of `orchestrate_codex.py:24-33`, `orchestrate.py:155-161`, `harness.py:54-68`; the auth lines of `AuthPage.tsx:59-69`
with the three auth routes of `apps/api/server.py:631, 636, 643`; `pull.py:154, 217`.

## 7. Files read

In full: `process/CHARTER.md` (amended), the rulings S1 to S39 and the table "Seen in the system" of
`process/LEDGER.md`, `schema/edge_types.csv`, `schema/node_kinds.csv`, the sections for the toolsmith of `L.md` and
`W.md`, the open items of `R.md` (lines 140 to 165), §9 and the schema proposals of `A.md`, my own twelve tool files
and `NOTES.md`. By script, whole tables: `rule/predicate.csv`, `rule/rule.csv`, `rule/rule_test.csv`,
`rule/variable.csv`, the id column of `database/doc.csv`. In part, the lines named in section 6. Earlier in this
step, before my context was compacted, I read more lines of the same code files; I vouch line by line only for what
section 6 lists. Never opened: `.env`, `key.md`, `database/clause.csv`, the rows of `database/database.sqlite`, the
closed folders. My `git grep` runs were bound to `'*.py'`, and no tracked Python file lies in a closed folder
(`git ls-files '*.py'`: 58 files, all under code folders).

## 8. Unverified, and limits

- The 412 of §4.1 (point 7 of section 5): its snapshot no longer exists.
- Whether `flow:orchestrate_codex.front` belongs to the chat path (point 4): not read beyond the lines named.
- The environment forms without an instance in the repository are tested on a synthetic file only (section 3).
- Limits that stay: a call through a parameter, a container or a copied object; an environment handed over as a
  parameter, inside a tuple or a container, the keys of `dict(os.environ, KEY=...)`; a returning function is matched
  by its name alone, across files; a module attribute that code rebinds at run time still stands for the module's
  own definition (A's `orchestrate_codex.py:63`); TypeScript by regular expression. All in `NOTES.md`.
- `impact` of a master's section does not list the code that names the translation's section; `brief` does.
- The first table of invocations per question type (S13) is in `NOTES.md`; the spec and `MAP.md` are phase 3.

## 9. Beyond the contract (disclosed)

`query.py`: `--snapshot DIR`, `--kinds`, `--dims` for `impact`, `--carry` and stations for `path`, `cut --jsonl`,
attributes printed for every edge, six more rows in `brief`, `stats` with `unverified=`. `build.py`: `--stale`,
`--cut` with `sig`, the two refusals of `--out`. Checks: `api.declared`, `api.uncalled`, `dismiss.redundant`,
`sign.gone`. Nothing of this changes a gate of §9.

## Seen in the system

Nothing new beyond what phase 1 reported, except leads that the rulings already hold. For the record, from this
step's reading: the chat endpoint starts the front agent without the orchestrator (section 5, point 4, a matter of
the charter's wording, not a defect of the system); `agent/tools/orchestrate_codex.py:24-33` builds the environment
of the Claude path from `harness.process_env("claude")` and copies seven keys from `orchestrate.claude_env`, a
second place where the list of gateway keys is written by hand (line 27 to 28 against `orchestrate.py:157-159`).

## Schema proposals

1. **`sym` as a source kind of `contains`**: a class contains its methods. Why: `impact` of a class then stands for
   its methods and a walk that enters a class reaches them (W's point). Examples: `apps/api/server.py` line 154
   `class CodexTurn:` with `__init__` (158) and `start` (168); `agent/tools/case_server.py` line 371 `class Case:` with
   `write_intake` (600); `optimization/tools/optimize.py` line 245 `class Optimizer:` with `run` (2400). The extractor
   already reads the schema for it (503 edges on the scratch copy, tree check green).
2. **A column `flow` in `edge_types.csv`** (`src>dst` for `flows_to`), or a sentence in §4.1: a transition of a flow
   is a step of a flow walk though it carries nothing. Examples (block A's edges, `agent/tools/orchestrate.py`):
   line 733 `elif st == "intake_ok":` to `run`, 735 `elif st == "ran":` to `analysis`, 737 `elif st == "reviewed":`
   to `render`. Measured in section 5, point 1.

## Cache hygiene

My scratch folder (`...\scratchpad\sysgraph\T\`: the measuring scripts, the failure driver and its logs, the two
test builds) is empty at the end of this step. Python ran with `PYTHONDONTWRITEBYTECODE=1`; there is no
`__pycache__` under `sysgraph/`; `git status --short` shows `?? sysgraph/` only.

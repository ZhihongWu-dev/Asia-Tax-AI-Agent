> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder T: round 1, phase 2 (CONVERT)". It records the state of the graph and the repository on 2026-12-25, the day
> it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 |
> MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current
> instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder T: round 1, phase 2 (CONVERT)

2026-12-25. Block T is `sysgraph/`. Working tree at HEAD `6231c76`, branch `ui-shell` (line 4 of the STATUS.md of my
test build). State at the end of the phase, by `python sysgraph/tools/build.py --check --block T` and by two
`build.py --out <scratch>` runs:

```
nodes=5391 edges=24070 errors=0 warnings=0 open_candidates=0 uncountersigned=785 unverified=0 hash=ba4709fbb9084011
block   errors warnings open_candidates cut_to_sign unverified
T            0        0               0           0          0
L            0        0               0         175          0
R            0        0               0         332          0
A            0        0               0         211          0
W            0        0               0          68          0
```

The plain `build.py` was never run: `sysgraph/out/` and `sysgraph/STATUS.md` are the supervisor's snapshot of the
phase start. The other builders wrote while I worked, so every count below names the build it was taken from; "final"
means the hash above. The 175 + 332 + 211 + 68 = 786 signatures owed stand for 785 cut edges (one edge of L has two
signers, `L -> A|W`, table "Cut edges" of the STATUS.md).

## 1. Done criteria

| asked | how checked | result |
|---|---|---|
| `build.py --check --block T`: T errors 0, open candidates 0 | live tools on the live sources | T: errors 0, warnings 0, open candidates 0, cut to sign 0, unverified 0. The exit code is 1 by design: 785 cut edges of the graph are unsigned (phase 3) |
| `selftest.py` exits 0 | `python sysgraph/tools/selftest.py` from its live path | `selftest: 353 cases, 0 failed, 23.0 s`, exit 0. Its first case builds the copy of the sources twice: both `ba4709fbb9084011` |
| `--out <scratch>` twice, one hash | two runs back to back | `ba4709fbb9084011` both times; `nodes.csv`, `edges.csv`, `candidates.csv`, `cut.csv`, `violations.csv`, `STATUS.md` byte-identical (`cmp`) |
| no row of L, R, A, W fails because of a tool change | the tools as the phase began and the live tools on one frozen copy of `blocks/` and `schema/` (section 6) | L, R, A, W: 0 errors, 0 warnings, 0 open candidates under both; candidates, cut rows and every field of every common node and edge identical |
| never the plain build; nothing outside `sysgraph/` | `git status --short`; a listing (name, size, time) of `tools/`, `out/`, `schema/`, `STATUS.md`, `blocks/T/` before and after the self-test | `?? sysgraph/` only; the listings are identical; no `__pycache__` under `sysgraph/` |

## 2. What changed in the tools

Lines now, and lines added and removed against my copy of the tools as the phase began (`diff`). 14 files, 5,696 lines.

| file | lines | + / - | what |
|---|---|---|---|
| `sg_scope.py` | 57 | new | S40: each row of `schema/scope.csv` without `target` becomes the node `conv:<rule>` (mech, attrs `state`, `since`, label = `text`), each row with a `target` a `governs` edge from the rule (mech, placed at `sysgraph/schema/scope.csv:<line>`, `attrs.text`). Errors, all G1 and of no block: `scope.target` (the target is no node, or the rule itself), `scope.rule` (a binding without its rule row), `scope.duplicate` (a rule or a binding twice), `scope.form` |
| `selftest.py` | 1,072 | new | S49 (section 4) |
| `sg_base.py` | 386 | +64 -10 | The schema reader takes the column `flow` and the table `scope.csv`; `COLUMNS` and `VALUES` say which columns the tools read and which values they branch on; a value they do not know is reported (`schema.value`), a table that cannot be read or lacks a column ends the run with its name |
| `sg_walk.py` | 205 | +26 -22 | S41: `flow_end` is `FLOW_END.get(t["flow"])`; the rule by dimension and `DATA_DIMS` are gone. `bound`: the bindings of given rules on a node or a container of it. The walks over containers (`up`, `inner`, `members`) end on a cycle of `contains` (section 4, last paragraph) |
| `sg_curated.py` | 543 | +30 -10 | The scope rules are loaded before the blocks' nodes and bound after them; `conv:scope.*` is reserved (`node.id` for a block that declares one, `edge.scope` for a curated `governs` from one); S47: `nearest_dir` |
| `sg_out.py` | 410 | +89 -25 | STATUS.md: section "Scope: what the owner no longer maintains"; in "Defects the graph shows" the items in such a part are counted and listed apart; the patterns row has four numbers; the roles stated ahead are counted |
| `query.py` | 603 | +54 -4 | `brief`: the scope mark in the first lines, a house rule out of force; `stats`: the scope rules |
| `sg_universe.py` | 211 | +10 -1 | `later_source`: the role of one of the seven source files of a block may be stated before the file exists |
| `sg_text.py` | 541 | +3 -2 | A section hangs under the section above it when the schema lets `sec` contain: dormant under the present table (proposal A) |
| `build.py` | 112 | +4 -1 | A violation of no block is printed under every `--block`; the tools write no bytecode |
| `sg_cand.py`, `sg_python.py`, `sg_law.py`, `sg_history.py` | 647, 718, 158, 33 | none | |

S44, S45 and S48 were built in step 1b; the manual now states them (`blocks/T/NOTES.md`, table "What amendment 2
changed for you").

## 3. Each behaviour once, on the real graph

All from `query.py --snapshot <my scratch build>` and the STATUS.md of that build, final hash.

**S40, a bound node.** `brief file:apps/web/src/components/AuthPage.tsx` begins:

```
file:apps/web/src/components/AuthPage.tsx [W] role=code NOT MAINTAINED (scope.accounts)
  NOT MAINTAINED since 2026-12-25, rule conv:scope.accounts: Accounts are not maintained: the sign-in page, ...
      bound on this node  @ sysgraph/schema/scope.csv:8: The page for sign-in, sign-up, recovery and resend; ...
```

**S40, a house rule out of force.** `conv:deploy-guide-first` governs `repo:.` (W's edge, `AGENTS.md:5`) and is bound
by `scope.csv:5`. `brief file:rule/rule.csv`, among "house rules that govern it":

```
  NO LONGER IN FORCE (conv:scope.cloud-deployment): conv:deploy-guide-first --governs--> repo:.  @ AGENTS.md:5  [through repo:.]
```

**S40, STATUS.md.** Section "Scope": `conv:scope.accounts` 1 binding, 2 nodes inside; `conv:scope.cloud-deployment`
4 bindings, 15 nodes inside ("inside" = the targets and everything they contain). Table of the defects:

```
| defect | to act on | in parts no longer maintained |
| Stale path mentions, not explained | 0 | 5 |
| Environment keys without a reader | 13 | 0 |
| Calls without an endpoint | 5 | 0 |
| Code without a spec | 63 | 1 |
### In parts the owner no longer maintains: not to be fixed (6)
```

The six: five stale mentions in `deploy_guide.en.md` (lines 11, 12, 45, 81, 102) and `AuthPage.tsx` without a spec.
`stats` ends with `scope rules (schema/scope.csv): conv:scope.accounts not_maintained since 2026-12-25 binds 1,
conv:scope.cloud-deployment not_maintained since 2026-12-25 binds 4`.

**S40, the six rows announced for the boundary.** W has declared `env:site_url` and `api:POST /api/auth/callback`,
`/password`, `/recover`, `/resend`, `/signup` (`declared=no`). I appended six trial rows binding them to a scratch
copy of the schema and built with the live tools, no change: `nodes=5391 edges=24076 errors=0 ...
hash=31cbf7802e130be6` (6 edges more); `brief env:site_url` and `brief "api:POST /api/auth/signup"` begin with
`NOT MAINTAINED`; the defects move: "Environment keys without a reader" 12 to act on and 1 apart, "Calls without an
endpoint" 0 and 5, the list apart holds 12. A row onto nothing and a binding of a rule that is not stated, on another
scratch copy, are printed under `--block A` as `error G1 scope.target - sysgraph/schema/scope.csv:9` and `scope.rule
- ...:10`, and counted on a line `-` of the summary.

**S41.** `path flow:orchestrate.dispatch agent:analysis --flow`:

```
flow walk of 2 steps from flow:orchestrate.dispatch to agent:analysis:
  flow:orchestrate.dispatch  ->  flow:orchestrate.analysis   [... --flows_to--> ...  @ agent/tools/orchestrate.py:735 ...]
  flow:orchestrate.analysis  ->  agent:analysis   [flow:orchestrate.analysis --runs--> agent:analysis  @ agent/tools/orchestrate.py:55]
```

`path "sec:agent/analysis_agent_spec.md#8" agent:analysis --flow` is one step along `prompted_by` (`dst>src`, evidence
`agent/tools/make_agents.py:19`); the other way round the answer is `no flow walk from agent:analysis to
sec:agent/analysis_agent_spec.md#8`.

**S47.** `brief pat:database/index/law.sqlite`: `inside: dir:database/ < repo:.`. STATUS.md: patterns 128, folder
patterns 17, outside every folder pattern and under a directory node 18, roots 7.

**S45, S44.** `brief "sym:apps/api/server.py::CodexTurn.start"`: `inside: sym:apps/api/server.py::CodexTurn <
file:apps/api/server.py < dir:apps/api/ < dir:apps/ < repo:.`. `brief "sym:sysgraph/tools/sg_law.py::load"`:
`tested and checked by (1): file:sysgraph/tools/selftest.py --tests--> file:sysgraph/tools/sg_law.py ... [through
file:sysgraph/tools/sg_law.py]`.

**Block T's sources.** `brief file:sysgraph/schema/edge_types.csv`: role `schema`; "kept consistent by hand with (1)"
(`query.py:49`, the table `BRIEF`); "read by (15)"; "tested and checked by (2)" (the build command and
`Schema.check`). `brief file:sysgraph/out/nodes.csv`: `role=table generated`, "generated by ...
cmd:sysgraph/tools/build.py ... code behind the command: sym:sysgraph/tools/build.py::main". `impact
file:rule/rule.csv`: layer 1 holds `sym:sysgraph/tools/sg_law.py::load [it --reads--> file:rule/rule.csv] @
sysgraph/tools/sg_law.py:113`, and beside that layer `tests file:sysgraph/tools/selftest.py`. `cut --block T`: `0 cut
edges touch nodes of block T and lack its countersignature`.

## 4. The self-test (S49)

`python sysgraph/tools/selftest.py [--scratch DIR] [--quiet]`, standard library only, role `test`, a `tests` edge
onto each of the 13 other tool files. It copies `blocks/` and `schema/` into a folder it makes under the system's
temporary folder (or under `--scratch`; a folder inside the repository or one that does not exist is a usage error),
points the build at the copy and builds in memory. It adds rows to the copy and files to the universe; the files
exist only in the build's file cache, so no case depends on what a block wrote. One snapshot, for the query cases,
goes into the scratch folder, which is removed at the end. One line per case; exit 0 only when every case behaved as
designed.

353 cases on the final sources (the number depends on them: a case that states a role ahead is left out where a real
row of T already states it). Groups, counted in the test's output by the first words of a line: 116 rows the build
must accept; 111 cases that make the build raise a violation, covering every code the tools can raise (78 by the
test's own reading of the tool sources; the last but one case fails when a code has no case); G5, 27 (accounted,
open, dismissed candidates of every list; open candidates keep the build from green); G7, 10 (unsigned, confirmed,
disputed signatures); S40, 19 (rule node, binding, brief, STATUS, a section beside the bound one is not marked);
S41, 7 (the same edge under the real table, under `flow=none`, under `dst>src`, with another dimension); S44, S45,
S47, S48, 10 together; the extractors D1, D2, D4, D7, D8 on texts the test writes, 25; the rest: impact and notify
under a changed table, the exit code, the `--out` refusals, a schema table without a column, the tree.

**Test of the test.** 21 mutations, each on a scratch copy of the final tools, each breaking one behaviour; the
self-test of the copy must fail. All 21: exit 1, with the cases expected.

| # | mutation | cases failed | first of them |
|---|---|---|---|
| 0 | the direction of flow by dimension again (S41 undone) | 5 | S41 the prompt flows into the agent |
| 1 | a quote spread over lines counts as found | 1 | `evidence.bad`: a quote spread over two lines |
| 2 | a scope binding onto nothing is not reported | 3 | `scope.target`: a target that is no node |
| 3 | every candidate counts as accounted for | 6 | accepted: a dismissal with a reason |
| 4 | the sig of an edge forgets the quotes | 3 | `sign.stale`: a signature given before the evidence changed |
| 5 | green although items are unverified | 1 | exit: green only when all four counts are zero |
| 6 | a pattern outside every folder pattern is a root again (S47 undone) | 3 | S47 patterns: 2 under a directory node, 1 root |
| 7 | a generation cycle is not reported | 2 | `gen.cycle`: two files that generate each other |
| 8 | brief does not say that a part is not maintained | 3 | S40 brief says first that it is not maintained |
| 9 | a signature of the writer's own block counts | 3 | `sign.block` |
| 10 | a class does not contain its methods (S45 undone) | 1 | S45 a method hangs under its class |
| 11 | a role stated ahead twice is accepted | 1 | `attrs.duplicate` |
| 12 | the document of a citation is cut at another sign | 3 | D7 a parameter cites the clause of its document |
| 13 | one small commit makes a pair | 1 | D8 two small commits make one `cochanges` edge |
| 14 | the naming convention pairs nothing | 1 | D4 master and translation by the naming convention |
| 15 | a cited section that is not there is bent to another | 1 | D4 a citation of a missing section is no edge |
| 16 | a method is not a symbol of its class | 1 | S45 a method hangs under its class |
| 17 | sections never nest, whatever the schema says | 1 | D1 with `sec` among the source kinds |
| 18 | sections always nest, whatever the schema says | 1 | D1 without `sec` among them |
| 19 | the walk up the containers does not end on a cycle | 1 | tree: a cycle of contains ends the walks |
| 20 | the walk down the containers does not end on a cycle | 1 | the same |

**A defect this found, fixed at the end of the phase.** On the first run of the mutations against the tools as they
stood at hash `a4bccc7becc8981e`, mutation 16 did not end: it makes every method its own container, and
`Walk.up` (`sg_walk.py`) followed `contains` upward without a guard. `build.py --check` with that copy ended and
reported 524 `G4 tree` errors; the writing of STATUS.md (`sg_out.scope`, through `Walk.bound`) and every query on
such a snapshot would have run for ever (traceback under a watchdog: `sg_walk.py:42 in up`, from `places`, `bound`,
`sg_out.py:295`, `:310`). I stopped my own process by its id. A cycle of `contains` can only come from a fault of an
extractor (`contains` is mechanical), and the build reports it; still the tools must end. `up`, `inner` and `members`
now stop at a node they have seen; the case "tree: a cycle of contains ends the walks up, down and over the members"
runs the walks in a thread with a time limit, so a walk without end fails the case and does not hold the test
(mutations 19 and 20). On one frozen copy of the sources the six outputs are byte-identical with and without the
guard. The numbers of sections 1 and 6 were taken after it.

## 5. Block T's sources (S39)

Five files in `sysgraph/blocks/T/`, written from the opened lines by a script in my scratch folder that puts a row
out only when its quote stands on exactly one line of its file and both ends exist; the script is deleted with the
scratch, the files are curated sources like any block's.

| file | rows | what |
|---|---|---|
| `file_attrs.jsonl` | 67 | `code` 13 (the tool files), `test` 1 (`selftest.py`), `schema` 5 (`dims`, `node_kinds`, `edge_types`, `roles`, `blocks`), `table` 37 (`scope.csv`, `waivers.csv`, and the 7 source names of each of the 5 blocks: 25 exist, 10 are stated ahead), `table` generated 5 (`out/*.csv`), `doc` 5 (the five `NOTES.md`), `doc` generated 1 (`STATUS.md`) |
| `nodes.jsonl` | 11 | 10 `cmd` (`build.py`; `query.py` with each of its eight subcommands; `selftest.py`), `ext:git` (also declared by L: one node, block `T+L`) |
| `edges.jsonl` | 226 | `reads` 85, `checks` 37, `calls` 36 (`dynamic=yes`), `exposes` 18, `tests` 13, `documents` 10, `mirrors` 9, `generates` 6, `writes` 6, `configures` 2, `depends_on` 2, `invokes` 2 |
| `dismissed.jsonl` | 18 | 15 names in `sg_base.py` (the seven of the tuple `SOURCES`, the six outputs of `OWN_TABLES` and `OWN_OUTPUTS`, a violation code `source.json`, `package.json` in `path_of_id`), 3 in `sg_text.py` (`.zh.md`, `_spec.zh.md`, `package-lock.json`): no file is opened at those places |
| `countersign.jsonl` | 0 | empty: no cut edge of another block touches block T |

Candidates of block T (rows of `candidates.csv` with block T, final build): 66 = `cli` 10 accounted, `data` 36
accounted and 18 dismissed, `proc` 2 accounted; open 0. The supervisor's brief names 61 open candidates of block T on
the snapshot of the phase start; the tool code written in this phase added the rest (4 of the 66 lie in
`selftest.py`).

In the final build block T has 511 nodes (file 57, sym 378, sec 41, table 12, dir 10, cmd 10, conv 2, block 1) and
1,753 edges (226 curated, 1,527 mechanical); nothing is unverified.

**Cut edges written by T: 19**, for the owners to sign in phase 3 (`cut.csv`, writer T):

| signer | edges | what |
|---|---|---|
| L | 4 | `sg_law.py::load` reads `database/jurisdiction.csv`, `doc.csv`, `param.csv`; `Law.__init__` reads `jurisdiction.csv` |
| R | 5 | `sg_law.py::load` reads `rule/rule.csv`, `decision.csv`, `variable.csv`, `predicate.csv`; `golden_tests` reads `rule_test.csv` |
| A | 4 | `sg_cand.py::mcp_servers` reads `.mcp.json` and the three files under `.claude/mcp/` |
| W | 6 | `sg_cand.py` reads `.env.example` and `apps/web/package.json`; `.gitignore` `configures` `list_universe` and `drop_existing`; `sg_base.py` `mirrors` `.gitignore` (the credential names); `sg_text.py::translations` `mirrors` `sec:AGENTS.md#conventions` |

Each `reads` edge onto a law table carries the table's header line as second evidence: a renamed column makes T's row
fail, which tells T to follow the reader. `Schema.__init__ --reads-->` each schema table does the same.

Checked against the originals: a seeded sample of 14 curated edges spread over the 12 types
(`query.py sample --what edges --block T --source curated --spread --n 14 --seed 20261225`) and 4 dismissals; I opened
the evidence lines of each (`selftest.py:529-533` and `:933`, `sg_base.py:68`, `:74`, `:156-170`,
`sg_curated.py:31-33`, `sg_universe.py:37-42`, and the line the sample prints for the others); all 18 hold.

`NOTES.md` is rewritten for amendment 2 (two tables of changes, run lines, ids, resolution rules and limits,
candidate keys, what the build enforces, countersigning, how the queries read edges, one invocation per question
type, "Block T itself", proposal A). Its ten lines of the section "Run" are the evidence of the ten `documents`
edges.

## 6. No row of another block fails because of a tool change

One frozen copy of `blocks/` and `schema/` (taken at the end; the live state then equalled it: same `nodes.csv` and
`edges.csv`), built with `--out` by my copy of the tools as the phase began and by the live tools.

| block | errors | warnings | open | cut to sign | candidates accounted + dismissed | nodes | edges |
|---|---|---|---|---|---|---|---|
| T | 10 -> 0 | 0 -> 0 | 0 -> 0 | 0 -> 0 | 48 + 18 both | 509 -> 511 | 1,748 -> 1,753 |
| L | 0 -> 0 | 0 -> 0 | 0 -> 0 | 175 -> 175 | 131 + 32 both | 1,939 both | 8,519 -> 8,529 |
| R | 0 -> 0 | 0 -> 0 | 0 -> 0 | 332 -> 332 | 142 + 3 both | 1,357 both | 7,358 -> 7,360 |
| A | 0 -> 0 | 0 -> 0 | 0 -> 0 | 211 -> 211 | 379 + 71 both | 1,071 both | 4,429 -> 4,432 |
| W | 0 -> 0 | 0 -> 0 | 0 -> 0 | 68 -> 68 | 75 + 3 both | 491 both | 1,966 -> 1,969 |
| shared or none | | | | | | 22 both | 27 both |
| all | 10 -> 0 | 0 | 0 | 785 cut rows both | | 5,389 -> 5,391 | 24,047 -> 24,070 |

Old `hash=49bd622d452b5f44`, live `hash=ba4709fbb9084011`. Only new: the two nodes `conv:scope.accounts` and
`conv:scope.cloud-deployment`; 5 `governs` from them (block T, by their place in `scope.csv`); 18 `contains` from a
directory to a pattern (S47: L 10, A 3, W 3, R 2). Nothing only old. No field of a node or an edge present in both
differs. The ten errors of the old tools are `attrs.nofile` on T's own rows: the roles stated ahead, which the old
tools did not know. The same comparison at the start of the phase, on the sources frozen then: old
`hash=20e5dbe99d7be7b6` (5,344 nodes, 22,885 edges), new `hash=343a88c0e869669a` (5,346 and 22,908): the same two
nodes and 23 edges.

T's sources add 19 signatures to the others' work of phase 3 (L 4, R 5, A 4, W 6) and no violation.

## 7. Open

- G7: the 19 cut edges of T wait for L, R, A and W (phase 3). T owes none.
- The spec and `MAP.md` are phase 4: until then 12 of the 13 tool files with role `code` stand under "Code without a
  spec" (S51); `sg_law.py` is not listed because its docstring cites `rule/rule_layer_spec.md §2.6`.
- Calls on an object handed over are not resolved: 35 of the 360 functions and methods of the tools have no `calls`
  edge into them (the `main` of `query.py` and of `selftest.py`, and 33 methods such as `Graph.edge`,
  `Schema.block_of`, `Walk.components`); over all blocks 85 of 1,572 Python functions and methods (A 20 of 500, L 4
  of 285, R 4 of 333, W 22 of 94: W's are route handlers and other entry points). Counted over `nodes.csv` and
  `edges.csv` of the final build. `impact` of such a method under-reports. I curated the 36 calls of the tools that
  pass through a function handed over, a table or a name.
- Standing duty: when a block writes one of the ten source files stated ahead (four `countersign.jsonl` in phase 3),
  T adds the `reads` and `checks` rows for it. No gate fails meanwhile.
- The draft of set 3 in the ledger (S52 to S63, "nothing below is in force until the supervisor's brief of step 2b
  names it") is read and not built. See point 9 below.

## 8. For the supervisor to rule

1. **Role of the curated sources.** `roles.csv` has a fitting role, `table` ("mappings, coverage lists"); I used it
   for the 35 source paths and for `scope.csv` and `waivers.csv`, and `schema` for the five tables that define kinds,
   types, roles, blocks and dimensions. I propose no new role: no gate would treat it differently.
2. **Roles stated ahead** (`sg_universe.later_source`): a path `sysgraph/blocks/<B>/<one of the seven names>` may
   carry its role before the file exists; stated twice is `attrs.duplicate`; STATUS.md counts them (10). Without it
   the first `countersign.jsonl` of a block is `attrs.missing` on block T while T is not running. Not in a ruling.
3. **Violations of no block** (`schema.value`, `scope.*`): printed under every `--block`, counted on a line `-`.
4. **Reserved by S40**: a block that declares `conv:scope.*` gets `node.id`; a curated `governs` from a scope rule
   `edge.scope`; a rule row whose state is not `not_maintained` is `scope.form`, because the tools act on no other
   state. A new state needs a line in `sg_scope.STATES` and a meaning in `brief`.
5. **A schema table that cannot be read or lacks a column the tools read ends the run** with the table's name
   (`sg_base.Schema.rows`): nothing true is built on it. Every other fault of a table is a violation row.
6. **What is no edge.** The extractors read every `.py`, `.ts`, `.tsx`, `.md` file, every CSV header and every sqlite
   schema of the universe. I wrote no edge for that: it would put the tools into the impact of every file. That the
   graph is rebuilt after every change is a house rule for the spec to state (`conv`, phase 4).
7. **T's `reads` and `checks` rows per source file** (25 + 25) are kept by hand and grow with the blocks' files. The
   program knows its own sources: they could be mechanical, which needs `reads` and `checks` as `mech+curated`.
8. **Calls through objects** (section 7): an extractor that follows the class of a parameter would resolve most of
   the 33 methods. I did not build it now: it changes `calls` in every block in the middle of a phase.
9. **Draft S52 and T's edges.** 21 of T's `reads` start at a symbol that takes a column of a schema table out of the
   loaded `Schema` object by name (`Walk.flow_end` reads `t["flow"]`, `Graph.edge` the column `dim`, `sg_scope.rules`
   the rows of `scope.csv`); the table is opened by `Schema.__init__`. They are none of the four clauses of the
   draft. Without them a renamed or re-valued column reaches only the constructor and its callers: 18 of the 21
   symbols are no methods of `Schema`, so S55 does not cover them. Options: a fifth clause (a symbol that names a
   column or key of the loaded content reads the artefact), or `mirrors` from those symbols to the table.
10. **`SECRET` and `.gitignore`.** The section "Environment and secrets" of `.gitignore` (lines 1 to 10) also lists
    `.codex/runtime/` and `.codex/claude-runtime/` (lines 5, 6); `sg_base.SECRET` covers the other names only. Both
    folders are ignored, so the build opens nothing there unless a block declares a local file inside; A has pattern
    nodes there (no file is opened for a pattern). Should the pattern cover the two folders?
11. **A waiver that names nothing** is not reported: `waivers.csv` is looked up by item name only
    (`sg_curated.count_unverified`). The table is empty today.
12. **Lists kept by hand in the tools** (7 `mirrors` edges inside block T): `sg_curated.CURATED_KINDS` could be read
    from the column `source` of `node_kinds.csv`; `query.BRIEF` names 38 of the 42 types by hand and has no list for
    `calls`, `refers_to` and `cochanges` (`contains` is the lines `inside:` and `contains:`). For the spec.
13. **The charter**, line 216: the spec is "(toolsmith, phase 3)"; line 294 and line 455 say phase 4.
14. **Path mentions.** A piece of a regular expression that spells an existing path is taken for a mention
    (`refers_to`); a short form such as `tools/selftest.py` in a file under `sysgraph/blocks/` is neither an edge nor
    stale (it is tried from the root and from the mentioning folder, and `tools` is no top-level entry).

## 9. Method, and the files read

Tools changed in a scratch copy, tested there (the self-test of the copy, a build of a frozen copy of the sources
compared byte by byte with the live tools' build), then copied over file by file; the live tools never failed
between two steps. Every number above is printed by a build or a query of the final state, or counted by a short
script over the `nodes.csv`, `edges.csv`, `candidates.csv`, `cut.csv` of my scratch builds; the line counts are
`wc -l` and `diff`.

Read in full: the seven tables of `sysgraph/schema/`; `sysgraph/tools/sg_scope.py`, `sg_law.py`; `blocks/T/NOTES.md`;
the ledger's sections "Scope", "Set 2" and the draft "Set 3". In part: the other tool files (the parts changed and
the lines quoted as evidence); `CHARTER.md` §6, §7, §10, §12, §13; the header lines of `database/jurisdiction.csv`,
`doc.csv`, `param.csv` and of `rule/rule.csv`, `decision.csv`, `variable.csv`, `predicate.csv`, `rule_test.csv`
(first 400 bytes each, never the rows); `AGENTS.md:56-62`; `.gitignore:1-12`; the `mcpServers` line of `.mcp.json`
and of the three `.claude/mcp/*.json`; the `scripts` line of `apps/web/package.json`; `optimization/tools/check.py:348`,
`rule/tools/build.py:337`, `rule/tools/common.py:37`; the headings `optimization/optimization_layer_spec.md:131`,
`database/database_spec.en.md:217`, `rule/rule_layer_spec.md:40`; the first bytes of the other blocks' source files
(the row forms). Not opened: `.env`, `key.md`, `database/clause.csv`, the rows of `database/database.sqlite`,
anything under `.codex/runtime/`, `.codex/claude-runtime/`, `database/raw/`, `database/text/`, `database/ocr/`.
Nothing was run but the sysgraph tools, read-only `git` through them, and scripts that only read.

## Unverified

Nothing in block T's sources (`unverified=0`). Two statements of this report rest on my working record of the phase
and were not measured again at the end: the self-test's case counts before T's sources existed, and which lines of
which file I read in part (the list above).

## Seen in the system

Nothing new outside `sysgraph/` in this phase. Inside it, for the supervisor: point 13 above (the charter names two
phases for the spec).

## Schema proposals

In `blocks/T/NOTES.md`, section "Schema proposals":

**A. A section contains its subsections** (`sec` as a source kind of `contains`). Today every section hangs under its
file, so `brief` and `impact` of a section miss what is bound to its subsections. Three examples, counted on a build
of the final sources with a scratch copy of the schema: `sec:optimization/optimization_layer_spec.md#4` (12
subsections; 60 `implements` and 9 `realised_by` end below it, 1 `realised_by` on it);
`sec:database/database_spec.en.md#4` (10 subsections; 17 `implements` and 9 `mirrors` below, none on it);
`sec:rule/rule_layer_spec.md#2` (6 subsections; 7 `implements` and 1 `realised_by` below, 1 `implements` on it). With
`sec` added to the row `contains`, the same build has 5,391 nodes and 24,070 edges as before, errors 0, no node with
two containers; of 649 sections 592 hang under a section and 57 under their file; 79 sections contain subsections;
`brief` of the first example lists 11 requirements and decisions where it lists 2 today. The extractor already reads
the schema for this (as for S45): with the table as it stands the outputs are byte-identical, and the self-test
holds both forms (two cases, mutations 17 and 18).

An option, not a proposal yet (point 7): `reads` and `checks` as `mech+curated`, so that the tools write the edges
onto their own source and schema files.

## Cache hygiene

Scratch folder `...\scratchpad\sysgraph\T\`: emptied at the end of the phase (the test builds, the frozen copies,
the copies of the tools, the generator and the mutation runner). Python ran with `PYTHONDONTWRITEBYTECODE=1`, and
`build.py`, `query.py` and `selftest.py` set `sys.dont_write_bytecode`; no `__pycache__` under `sysgraph/`. One
process of mine that did not end (section 4) was stopped by its process id; no other process was touched.

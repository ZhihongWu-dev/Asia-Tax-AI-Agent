> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "T, step 2b of round 1: the tools and block T at amendment 3". It records the state of the graph and the repository
> on 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# T, step 2b of round 1: the tools and block T at amendment 3

Builder T (toolsmith, block T = `sysgraph/`), 2026-12-25, 12:25 to 15:50 local time. Read before the work:
`process/round-1/convert/BRIEF-2b.md` ("For everyone", "T"), `RULINGS-2b.md` (S78 and S83 for the tools, S79 and S80
for my S52 rows), the charter as amended a third time (§4.1, §4.3, §6, §7, §8, §9.1, §11, §13), the ledger S52 to S83.
Every number names the command or the file it comes from. A "test build" is `build.py --out <my scratch folder>`; the
plain build was never run. Times are local; nothing was countersigned.

## 0. In short

- The tools hold amendment 3, with S78 in the place of S54, and S83. They went live in six copies, each tested on a
  scratch copy and compared on a frozen copy of the sources first (§7).
- Last check, 15:43 on the live tools and the live sources (`build.py --check --block T --stale --candidates --cut`):
  block T 0 errors, 0 warnings, 0 open candidates, 0 cut edges to sign, and for every other block 0 errors, 0 warnings,
  0 open candidates.
  `nodes=5439 edges=24777 errors=0 warnings=0 open_candidates=0 uncountersigned=865 unverified=0 hash=d2bbe7be15c3234e`
  The line moved three times after the last copy of the tools (15:12, `edges=24773 ... hash=af543747017fd3de`), and I
  compared the test builds row by row each time: at 15:21 (`edges=24776 ... hash=a963be1d9ab7d42f`) by three `writes`
  edges of A and one changed row of A; at 15:37 (`edges=24777 ... hash=516728ae45f9e749`) by one sentence I added to
  my notes (one `refers_to` edge, line numbers of the notes); at 15:43 by A's `nodes.jsonl` (written 15:42:49):
  `ext:supabase` is no longer declared by A, so the six cut rows of R onto it name L and W as signers. No row of
  block T and no tool is in the last difference. A's files were still changing when I ended, so the line will move
  again with them: a check at 15:45:07 read `hash=b092ea7a4a4fb6f5` with the same counts while A's notes were being
  written (15:45:17), and the check of 15:45:30 read the line above again. That one movement I did not compare row by
  row (my scratch folder was empty by then); block T stood at 0, 0, 0 in each.
- `selftest.py`: `470 cases, 0 failed, 26.6 s`, exit 0, no case passed over (15:46, after A's last rows; 353 cases
  at the boundary).
- For an hour, 13:31 to 14:32, block T stood with 37 and then 39 open candidates of its own on the live tree (§7).
- S52: T's 6 rows stay, all by clause 1; removed 0, re-aimed 0, `calls` written 0.
- S71: of T's 33 symbols, 29 are now entered by a call the program finds, because the tools' code states the classes
  (265 annotated parameters); 4 are accounted for by curated `calls`. Nothing is dismissed, nothing is dead.
- The extractor finds 236 `calls` that the boundary extractor did not: T 219, R 17, L 0, A 0, W 0; it loses none (§7).
- Open for the supervisor: nine points in §9, the first the reading of S76.

## 1. Done criteria (brief, part T, point 4)

| criterion | result | where it comes from |
|---|---|---|
| `build.py --check --block T`: 0 errors, 0 open candidates | T: 0 errors, 0 warnings, 0 open candidates | the live check of 15:43 (line above) |
| `selftest.py` exits 0 | 470 cases, 0 failed, exit 0 | live runs of 15:39 and 15:46, `--scratch` in my scratch folder |
| two `--out` builds give one hash | `d2bbe7be15c3234e` twice, the six output files the same byte for byte, and the hash of the live check | two test builds of 15:43, the live tools on the live sources (the same at 15:21 with `a963be1d9ab7d42f` and at 15:37 with `516728ae45f9e749`) |
| no row of L, R, A or W fails because of a tool change | no row of any block fails at all: 0 errors and 0 warnings in every block; the `nocaller` candidates are all accounted for or dismissed by their blocks (83 and 19) | the live check; `candidates.csv` of the test build of 15:21, no row of which differs at 15:37 or 15:43 |

The comparison "as in phase 2" was made before each of the six copies (§7), and once over the whole step: the tools of
the boundary against the final tools on one frozen copy of the sources.

## 2. The tools, ruling by ruling

| ruling | what the tools do now | where | self-test cases (names begin so) |
|---|---|---|---|
| S53 | `brief` of a tool lists the code that calls it by its name ("used by (the agents given the server, the code that calls the tool by its name)"), `brief` of the caller the tool; the walks needed nothing: `uses` and `exposes` carry and flow as the schema says | `query.py` `BRIEF` | 4: "S53 brief of a tool ...", "S53 a flow walk passes from the caller to the tool and on to the code behind it", "S53 uses is a flow step ...", "S53 a change of the code behind a tool is carried to the code that calls the tool" |
| S78 (for S54) | For `generates` and `writes` only, a folder's edge stands for a node inside only when the node has no producing edge of its own, of either type, and no folder between has one. `brief` of every other node lists the folder's producers apart ("producers of the folders around it, nearest folder first ..."), marks the generator by O2 when the node has no `generates` of its own, and never puts them among the node's own. `impact` names the folder with the count ("it stands for 0 of the 93 nodes inside; the other 93 have producers of their own or lie in a folder that has"). No walk enters such a node from the folder's edge. The core of STATUS.md follows | `sg_walk.py` (`made`, `makers`, `places`, `applies`, `within`, `unreached`), `query.py` (`Snapshot.stands`, `.scope`, `by_o2`, `whole`), `sg_out.py` `relation` | 17 "S78 ...", among them the four the ruling names, on the blocks' own rows |
| S55 | A `reads` or `writes` edge at a class applies to its methods: `brief` of a method shows it, `brief` of the artefact says for how many methods it stands, a carry or flow walk passes from the class into the method with the step printed as such, `impact` names the class once with the number of its methods | `sg_walk.py` (`HELD`, `methods`, `places`, `within`), `query.py` `held` | 7 "S55 ..." |
| S56 | "Rules without a golden test" lists only rules that read a variable or a predicate; the others are counted under "Law content (D7)". Environment keys stand in two lists: nothing reads or sets; the code sets and nothing in the repository reads | `sg_out.py` (`defects`, `env_keys`) | 2 "S56 ..." |
| S58 | A `mirrors` line prints `what: ...`: the attribute `what`, else the note (the first 300 characters of a longer one, and the line says so), and says so when neither is there | `query.py` `mirrored` | 3 "S58 ..." |
| S59 | A file reached as code keeps its bytes (my reading: §9, point 2) | `sg_walk.py` (`keeps`, `passes`, `arcs`, `spread`, `components`) | 6 "S59 ..." |
| S60 | "the graph has no carry walk from A to B", "no flow walk", "no path", "no edge that carries a change of X" | `query.py` | 1 "S60 a negative answer is the graph's" |
| S65 | `brief` marks an edge whose other end is out of maintenance (`OTHER END NOT MAINTAINED (scope.<name>):`); a citation the program cannot resolve is explained by a `specifies` edge from the section meant with the citing line as evidence, and STATUS.md lists it apart | `query.py` `far_off`, `sg_out.py` `cites_explained` | 3 "S65 ..." |
| S71 (b) | The tenth list `nocaller`, key `nocaller:<path>::<qualname>` (§4) | `sg_cand.py` (`nocallers`, `settle`), `sg_out.py` | 4 "G5 candidate ...: nocaller:...", 4 "S71 no candidate: ...", "G5 every list ...", "S71 STATUS lists among the defects ..." |
| S71 (a) | A call is resolved from what the code states (§3) | `sg_python.py` | 30 "S71 calls: ..." |
| S72 | No file under `.codex/runtime/` or `.codex/claude-runtime/` is opened: the reader refuses by the path alone; a local-only file there is `local.closed` (error), a quote from one `evidence.bad`, a mention of a path there never stale; a pattern node may name a place there | `sg_base.py` (`CLOSED`, `Files.sealed`), `sg_universe.py`, `sg_text.py` | 3 "S72 ...", "error G2 local.closed", "error G3 evidence.bad: a file of a closed folder as evidence" |
| S74 | The kinds a block declares are read from `node_kinds.csv`, column `source` (`curated`, without `file` and `set`) | `sg_base.py` `Schema.curated` | 4 "... S74 ..." |
| S76 | Counted; the extractor is unchanged (§6) | none | none: no code |
| S83 | A `realised_by` line prints `state of this part: <the edge's>; of the requirement itself: <the node's>`, in the brief of either end | `query.py` `realised` | 1 "S83 ..." |

S74, the condition seen first: the twelve kinds of the list the boundary tools kept by hand (`CURATED_KINDS`) are the
kinds whose `source` in `schema/node_kinds.csv` holds `curated`, without `file` and `set`, in the same order
(`pat cmd mcp mcptool agent flow api env ext req conv dec`; read from the table and from the boundary copy of
`sg_curated.py`, line 20).

S83 on W's rows: 143 `realised_by` edges; the edge's `state` differs from the requirement's own for 23 (my count over
`edges.csv` and `nodes.csv` of the test build of 15:21; it is W's number). Example line:
`req:goals.en.md#1.1-1 --realised_by--> dir:database/ CUT  @ goals.en.md:11  state of this part: partial; of the requirement itself: partial`
(`brief "req:goals.en.md#1.1-1"` on the test build of 15:37).

S78 on the real rows. The supervisor's numbers hold on the snapshot `sysgraph/out/` of 12:20: 51 producing edges end
on a folder (12 `generates`, 39 `writes`) and make 692 pairs of an edge and a node inside: 445 where the node has a
`generates` of its own, 218 a `writes` only, 29 neither (my count with the walk's own functions). On the sources of
14:53 and of 15:21 the same 51 edges make 413 pairs (289, 95, 29): the blocks have moved rows. What the four named
queries print on the test build of 14:58, and the same again on the one of 15:21:

- `brief "pat:cases/<case>/chat.json"`: 11 writers of its own; under "producers of the folders around it" the two
  edges onto `pat:cases/<case>/`, `Case.case_new` (`agent/tools/case_server.py:509`) and `delete_case`
  (`apps/api/server.py:681`); `delete_case` is not among its writers.
- `impact "sym:apps/api/server.py::delete_case"`: layer 1 has the route and `pat:cases/<case>/` with "it stands for 0
  of the 93 nodes inside"; no node inside is in a layer through that edge.
- A file of `dir:database/tools/` is reached from `pull.py::update` at distance 1 through the folder (the self-test
  case on L's rows passes; none of the four was passed over: the summary line would say so).
- `path "sym:optimization/tools/mcp_server.py::State.evaluate" ".../<run>/index/records.sqlite" --carry` and `--flow`:
  3 steps, `State.evaluate` writes `deltas.json` (`optimization/tools/mcp_server.py:176`), `read_index.py::build_products`
  reads it (`:390`) and writes the index (`:199`). No step rests on the edge onto the products folder.

Five faults that forget the nearest producer on one side only were tried against the final self-test (a mutated
scratch copy of `sg_walk.py` each; run again at 15:27 on the tools as they are live): every one fails it (7, 2, 1, 5
and 3 of the 470 cases). The random mirror case ("the walk up is the mirror of the walk down") fails on three of the
five, the fixed cases of `container_cases` on all five; the docstring of the mirror case says that now.

The core of STATUS.md, tools of the boundary against the final tools on the sources of 14:53 (two test builds, the
section "The carrying relation and its core"): 10,831 arcs become 11,458; nodes with an arc 4,213 become 4,227 of
5,439; components of more than one node stay 11, holding 847 and then 886 nodes, the largest 821 and then 862. The
236 new `calls` and the class rule add arcs, S78 and S59 take arcs away; I did not separate the four effects.

## 3. S71 (a): a call is resolved from what the code states

Beside the forms of before, the receiver's class is taken from: a parameter whose annotation names a class of the
repository (also as a string, `Optional[C]`, `C | None`); the return annotation of a function; an annotated variable or
field; an attribute that the instances of a known class hold (`self.x = C(...)` in a method), through several steps;
a tuple assignment piece by piece. A parameter without an annotation has no class. The rules, the forms not resolved
and the known limits are in `blocks/T/NOTES.md` ("Mechanical edges", bullet "calls").

Three places where the program followed a name further than the code states were found by probes on small files and
closed; each has self-test cases that fail on the code before the fix (5, 3 and 3 cases):

1. **Unpacking.** `self.x, self.y = b, 1` in one method was not seen, so `self.x = A()` in another still gave
   `self.x.m()` the class `A`. Now a tuple of targets takes a tuple of as many values piece by piece, the values read
   before any target is bound; any other unpacking gives every piece no class. This made six curated `calls` of R
   redundant (true calls the program now finds): R has removed them.
2. **An imported name bound again.** After `from a import f` and `f = other`, the call `f()` still went to `a.f`. Now
   a name that its own scope binds again (an assignment of anything but `None`, a loop, a `with`, a walrus,
   `except ... as`) no longer stands for the import.
3. **Scopes inside one symbol.** A name that a nested function binds as its own was seen outside it; the first
   parameter of a method of a class defined inside a method was taken for the outer method's `self`. Now such a name is
   not seen outside, a name that two scopes of one symbol bind is not followed, and `self` is the method's own.

Places 2 and 3 took no `calls` edge from any block and gave none (frozen comparisons of 14:31 and 14:41: every
difference lies in the new functions of `sg_python.py`).

**The tools' own code states its classes.** 265 parameters of the tools are annotated (`g: Graph`, `run: Run`,
`walk: Walk`, ...). Two cannot be: the lambda in `selftest.py::run_all`, and `near` of `sg_scope.py::bind`, whose
class `Nearest` lives in `sg_curated.py`, which imports `sg_scope.py`; the call on `near` is a curated edge.

**Checked at run time**, on the tools of the fourth copy (the two later copies changed six comment lines): a profile
hook in my scratch runner looked at every call of a function of the tools over the self-test, two builds and 23
query commands.

- Annotations: 265 annotated parameters, every one exercised and of the class named every time (8,801,966 arguments
  looked at); none false, none a subclass, none never exercised. Parameters without an annotation that received an
  object of a class of the tools: the two named above.
- Calls: 939 pairs where code of the tools called a symbol of the tools: 934 from a symbol, 5 from the module-level
  code of a script file. 912 have a `calls` edge
  (875 found by the program, 37 curated). The 27 without one: 14 are calls of a nested function, which is no symbol
  (for 12 the graph has the edge the other way, the two others are test scaffolding: `schema_with` calling the
  function `retype` returns, and `sg_universe.py::load` calling the stand-in that `World.pointed` installs); 12 run
  through a function handed over, where the graph holds the edge at the function that hands it over (8 from `guard`,
  3 from `run_main`, 1 from `loop_names`); 1 is my scratch runner calling `Files.sealed`.
- The other way: 976 `calls` edges leave the tools' code (927 found by the program, 49 curated; 8 of the 976 start at
  a file, 968 at a symbol); 912 ran, 64 did not run in these runs. Earlier in the step 14 of the new mechanical calls
  and six of the idle ones were read at their call sites: all true. (The counts of this paragraph were derived again
  at 15:26 from the record of the hook and the test build of 15:21.)

## 4. S71 (b): the list `nocaller`

A candidate is every Python function or method that no `calls` edge found by the program enters, that is not the
source of an `exposes` edge nor the end of a `handled_by` edge, and whose name is not `__x__`. A curated `calls` into
it accounts for it; a dismissal names the caller; a dismissal whose reason begins `dead:` puts the symbol on the list
"Functions and methods that nothing calls" of STATUS.md.

- On the boundary snapshot (`sysgraph/out/` of 12:20): 1,572 Python functions and methods, 132 candidates by the
  definition (A 32, L 22, R 16, T 52, W 10), 53 of them entered by no curated call either: block by block and symbol
  by symbol the supervisor's lists (T 33, A 13, R 4, L 3, W 0; no symbol only in mine, none only in the supervisor's;
  my count over the snapshot's tables against the four `NOCALLER-<B>.tsv`, taken again at 15:33). The list of the
  first copy's tools gave the same 33 for T on the sources of 13:24, the other blocks having settled theirs by then.
- Now (test build of 15:21): 1,619 Python functions and methods (A 500, L 285, R 333, T 407, W 94); a call the program
  finds enters 1,477; the list has 102 rows, 83 accounted for by a curated `calls` (A 20, L 19, R 11, T 23, W 10) and
  19 dismissed (A 12, L 3, R 4), none open. STATUS.md lists 8 as dead (A 2, L 2, R 4). The other 40 of the 142 that
  no program-found call enters are left out by the definition: 15 sources of an `exposes` edge, 23 ends of a
  `handled_by` edge, 2 `__x__` methods (my count over the same build; none unexplained).
- The 19 dismissals drew `dismiss.stale` from the tools of the boundary, as the brief said; that warning is gone.

## 5. Block T's own sources

Counts from the live files, 15:23: `nodes.jsonl` 11 (10 `cmd`, `ext:git`), `edges.jsonl` 239, `file_attrs.jsonl` 67,
`dismissed.jsonl` 19 (all of the list `data`), `countersign.jsonl` empty (0 bytes). At the boundary: 226 edges and 18
dismissals (the snapshot).

**S52, the six rows of `S52-T.tsv`.** Each body opened; all six stay by clause 1.

| source, artefact | what the body does itself |
|---|---|
| `selftest.py::contract_cases`, `schema/edge_types.csv` | copies the real schema folder and renames a column in the copy of this table, or deletes it (`shutil.copytree(REAL_SCHEMA, folder)`, `change(folder / "edge_types.csv")`) |
| `selftest.py::schema_with`, `schema/edge_types.csv` | copies the real schema folder, reads the copy of this table and writes it back with one cell changed |
| `sg_base.py::Schema.__init__`, `schema/dims.csv` | names the table and hands the name to the helper that opens it (`self.table("dims.csv", "dim")`) |
| `sg_law.py::load`, `database/jurisdiction.csv` (cut) | hands the path to the helper `rows` |
| `sg_curated.py::one_node`, `schema/node_kinds.csv` | takes the loaded table from the schema object (`g.schema.kinds`, `g.schema.curated`): S67 |
| `sg_walk.py::Walk.flow_steps`, `schema/edge_types.csv` | takes the loaded table from `self.types`: S67 |

For the two rows of `selftest.py` the evidence now shows the access itself, and the note says it. The other `reads`
and `writes` rows of T were gone through: none is a caller that only triggers its callee. With the calls the extractor
now finds, the supervisor's criterion gives 11 rows for T instead of 6 (my re-run of the criterion, which gives the
same 6 on the snapshot): the five new ones are `sg_curated.py::check_mechanical` and `::edge_problem`,
`sg_out.py::relation`, `sg_python.py::extract` (all `schema/edge_types.csv`) and `sg_universe.py::make_tree`
(`schema/blocks.csv`). Each takes the loaded table from an attribute in its own lines (`g.schema.types`,
`g.schema.blocks`; the evidence quotes show it) and stays by clause 1 and S67 (§9, point 5).

**S71, the 33 symbols of `NOCALLER-T.tsv`.** 29 are entered by a call the program finds, since the code states the
class of the object the method is called on; 4 are accounted for by curated `calls` (`PyFile.run`,
`PyFile.returns_env`, `Paths.copy`, `PyMod.comments`: a loop variable, a value inside a returned tuple). No dismissal,
nothing dead. Every one of the 407 functions and methods of the tools is entered by a `calls` edge: 374 by one the
program finds, 33 only by a curated one.

**Rows changed.** 13 curated `calls` added (36 become 49, all `dynamic=yes`, the call site as evidence): the four
above; `sg_cand.py::PyFile.run` to `PyFile.strings` (a method handed down and called for the values of a loop);
`sg_python.py::Resolver.member` to `Bind.get` (the values of a dictionary); `sg_scope.py::bind` to `Nearest.of`;
`sg_text.py::code_units` to `PyMod.sym_at`; `selftest.py::World.pointed` to `sg_universe.py::list_universe` and
`selftest.py::contract_cases` to `sg_curated.py::sig_of` (a function kept under another name); and from each of the
three script files to its `main`, which the file hands to `run_main`. 9 `mirrors` edges got the attribute `what`
(S58); three of them and two `reads` rows got new evidence where the tools' lines changed (S72, S74); 20 quotes of
`def` lines follow the annotations. One dismissal added: `data:sysgraph/tools/selftest.py:records.sqlite`, the end of
a node id the fourth named case of S78 asks the graph about; the test opens no such file.

One cut edge has new evidence, so its `sig` is new: `file:sysgraph/tools/sg_base.py --mirrors--> file:.gitignore`
(it now also quotes the two runtime folders). W has not signed yet.

**S70.** No block wrote one of the source files stated ahead (listings of 14:04, 14:41, 15:05, 15:22, 15:43: A without `sets`,
`local_files`, `countersign`; R without the three; L and W without `countersign`): no row to add.

**`blocks/T/NOTES.md`** opens with "What amendment 3 and the rulings of step 2b changed for you" (14 rows), states the
resolution rules and their limits under "Mechanical edges", the list `nocaller` under "Candidate lists", the folder,
class and code-file rules under "How `impact`, `brief` and `path` read your edges", and the block in short with
today's counts under "Block T itself". The ten lines of `## Run` are unchanged: ten `documents` edges quote them.
Last edit 15:37:00: one sentence under "Test." on the names the self-test composes (§8).

## 6. S76: `refers_to` edges that rest on a piece of a regular expression or of a glob

Counted with the extractor's own functions on the sources of 14:53 (a scratch script that records every site), and
again on the live sources at 15:20 with the same output line for line: 3,228 sites give 2,308 `refers_to` edges. At
15:37, after the sentence added to my notes, 3,229 sites and 2,309 edges; the two lists below are the same.

- Every site a piece of a regular expression: **1 edge**. `file:sysgraph/tools/sg_base.py --refers_to--> file:.env`,
  from the expression `SECRET` at `sysgraph/tools/sg_base.py:52` (the name stands in the pattern; `.env` is not opened).
- Every site beside `*` or `?`: 21 edges. For 10 the `*` is Markdown's bold around a file name on a line of its own
  (`**param.csv**`, `**decision.csv**`, `**treaty.csv**`, `**treaty_list.csv**`, `**superseded.csv**`, the five in
  `database/collection_task_sheet.en.md` and the five in `database/采集任务单.md`): mentions. **11 rest on a glob**:

| mentioning line | text | edge ends on |
|---|---|---|
| `.codex/README.md:142` | `agent/schemas/*.json` | `dir:agent/schemas/` |
| `agent/orchestration_cli_spec.md:131`, `agent/orchestration_cli_spec.zh.md:129` | `.claude/agents/*.md` | `dir:.claude/agents/` |
| `deploy_guide.en.md:60` | `.claude/mcp/*.json` | `dir:.claude/mcp/` |
| `optimization/optimization_mcp_spec.md:57`, `optimization/optimization_mcp_spec.zh.md:55` | `Bash(*optimize.py run*)` | `file:optimization/tools/optimize.py` |
| `sysgraph/blocks/A/NOTES.md:10`, `:10`, `:11` | `.claude/agents/*.md`, `.claude/mcp/*.json`, `.codex/agents/*.md` | the three folders |
| `sysgraph/blocks/L/NOTES.md:26`, `:15` | `set:database/raw/**`, `set:database/text/**` | `dir:database/raw/`, `dir:database/text/` |

The extractor is unchanged. My reading of the ruling is in §9, point 1: in each of the 11 the text names the folder,
or the script, that the edge ends on, and the wildcard stands for the files inside, so by the schema's meaning of
`refers_to` each is a mention; the one edge from the expression is alone.

## 7. The six live copies, and what the comparisons showed

Each change was made in a scratch copy of the tools, the self-test run there, a frozen copy of `blocks/` and
`schema/` built with the live tools and with the new ones (twice: one hash), the two snapshots compared row by row,
and only then the files copied over the live ones.

| copy | files | what | comparison on the frozen sources |
|---|---|---|---|
| 13:31:30 | 11 tool files, T's `edges.jsonl` | amendment 3 (with S54 as first ruled), the list `nocaller`, the first resolver forms | sources of 13:24, both sides with the live tool files as files of the universe: nodes and edges the same rows; 11 curated `calls` of R become `mech+curated` (`edge.redundant`, 11); the 19 `dismiss.stale` end; +132 `nocaller` candidates, 33 open, all T's. Self-test 422 cases |
| 13:51:30 | `query.py`, `selftest.py`, `sg_walk.py`, `sg_out.py` | S78 for S54, S83 | sources of 13:49, both sides with the live tool files as files of the universe: the five tables identical (hash `5d360477f6922dd0` both); the core 11,049 arcs become 10,916. Self-test 440 |
| 14:31:58 | all 14 tool files, T's `edges.jsonl`, `dismissed.jsonl` | annotations; tuple assignment piece by piece | sources of 14:31, each side with its own tool files as files of the universe: outside T only R differs: 6 curated `calls` become `mech+curated` (6 warnings), one `nocaller` candidate of R is none any more; T's 39 open candidates (below) become 0. Hash `cdd3d32c9ed3de04` twice. Self-test 459 |
| 14:41:33 | `sg_python.py`, `selftest.py` | an imported name bound again; scopes inside one symbol | sources of 14:41 (R had removed its six rows): every difference lies in block T: 4 nodes, 12 `calls` and 4 `contains` are new, rows of the changed files carry other line numbers, 5 `calls` another count; no violation or cut row differs, no candidate changes its state. Hash `59c734289ac8d5cd` twice. Self-test 470 |
| 14:59:20 | `query.py`, `sg_base.py`, `sg_universe.py` | four comments cited the charter by the word alone and stood in STATUS.md as citations that do not resolve: the section sign first now | sources of 14:58: the five tables identical (hash `69aaabeb9cc9eadb` three times); STATUS.md: "Section citations that do not resolve" 9 become 5 |
| 15:12:02 | `selftest.py` | two docstring lines (the mirror case, §2) | sources of 15:11: the five tables and STATUS.md identical (hash `af543747017fd3de` three times) |

**Block T stood with open candidates on the live tree from 13:31 to 14:32.** The first two comparisons read the tool
files as they were live on both sides, so they could not show the candidates that the changed tool files bring as
files of the universe; the build "as live" before each copy and the live check after it did, and I copied knowing it.
After the first copy the live check showed 37 open candidates, all of block T (13:31:57,
`nodes=5422 edges=24275 errors=0 warnings=11 open_candidates=37 ... hash=d4a9a6d72f2a0eb5`): 32 of the list `nocaller`
in the tool files as changed, and 5 of the list `data`, names of made-up files that the new S72 cases of the
self-test spelt in plain strings. After the second copy 39 (13:51:28, `hash=9665e975d697362d`): 33 and 6, the sixth
`records.sqlite`. From the third copy on 0: the code states its classes, four calls are curated, the five names are
composed as the self-test composes every other made-up name (§8), `records.sqlite` is dismissed. In that hour the
summary line of every block's check carried T's open candidates (at each of my own checks all the open ones were
T's). The four later comparisons were made as live, each side with its own tool files.

**Over the whole step**, tools of the boundary against the final tools, sources frozen at 14:53:09, the same files of
the universe for both:

- boundary tools: `nodes=5439 edges=24507 errors=0 warnings=19 open_candidates=0 uncountersigned=865 unverified=0 hash=868d3a3eace921ef`
- final tools: `nodes=5439 edges=24743 errors=0 warnings=0 open_candidates=0 uncountersigned=865 unverified=0 hash=9234b6e822f0726b`
- Nodes: the same 5,439 rows, no field differs. Edges: 236 only in the new build, all mechanical `calls` (T 219, R 17);
  none only in the old one; one edge of both has other fields: `selftest.py::container_cases` calls `Walk.layers` at
  two places now (count 1 becomes 2, the first at line 1209). Violations: the 19 `dismiss.stale` (A 12, L 3, R 4) are
  gone, nothing new. Candidates: 903 become 1,005, the 102 of the list `nocaller` (83 accounted, 19 dismissed). Cut
  rows: no difference. (Re-derived at 15:25 from the two builds, before the scratch folder was emptied.)
- `calls` found by the program, by block: T 708 become 927, R 780 become 797, L 456, A 1,084 and W 212 stay; by
  resolution `exact` 3,042 stays, `name` 198 becomes 434.

**For the S52 lists at the boundary**: the 17 calls of R that the program now finds, each at the line R had quoted.
11 from `rule/tools/mcp_server.py::build_server` (through `st = State(...)`, line 160, and the attributes `State.q`,
`.tool`, `.tracer`, lines 84 to 87): `Query._run` (273), `.judgment_points` (191), `.options` (217), `.predicates`
(172), `.variables` (167), `RuleTool.expand` (286), `.predicate_row` (292), `.reference_params` (288), `.rule_rows`
(285), `.variable_row` (290), `Tracer.trace_item` (276). 6 through a tuple assignment:
`Optimizer.deadline`, `.past_one`, `.requirements` to `RuleTool.reference_params` (`optimization/tools/optimize.py:1666,
1648, 2111`, through line 249), `Query.gap` to `Library.treaty` (`rule/tools/query.py:192`), `Query.judgment_points`
and `Query.predicates` to `Library.clause` (`:142`, `:47`, through line 37). I read the six at the originals: true.
In T the 219 are calls on the graph, the schema, the walk and the test's objects.

## 8. What stayed, and why

- **The extractor of path mentions** (S76): no cause gives five wrong edges (§6).
- **The lists kept by hand** in the tools (7 `mirrors` edges inside the block): a `mirrors` edge stands where a list
  in code must follow a schema table. The four lists of types in `sg_walk.py` (`PRODUCING`, `HELD`, `BYTES_OUT`,
  `BYTES_IN`) have none: charter §4.1 names those types for the three rules, no table lists them.
- **A call through a function handed over** is drawn at the function that hands it over (`load_nodes` to `one_node`,
  not `guard` to `one_node`): `guard` and `run_main` call whatever they are given (§9, point 4).
- **`brief` of a generated artefact whose generator is a file** names every command the file exposes as "command
  that runs it" (S34). R remarks on it (`R-2b.md` §12, point 8): §9, point 6.
- **T's `reads` through the loaded schema** (S67), also where the program now finds a call into a method of the
  holder beside them.
- **The self-test composes the names of the files it makes up** (`ghost(stem, ext)`, `selftest.py:401`; on 57 lines
  of the boundary copy already; the comment at line 517 states the reason where the name is a credential file's): a
  line that spelt one would be read as a mention of a real path and as a data-file name. The five names of the new
  S72 cases follow that since the third copy and raise no candidate; they are composed, not dismissed. Of the file's
  four `data` candidates three are files it reads or imports and one is dismissed (`records.sqlite`, the end of a real
  node id). The notes say it now ("Test."). If the supervisor wants such names spelt and dismissed, it is five rows.
- **`file_attrs.jsonl`, `nodes.jsonl`**: nothing in amendment 3 touches them.

## 9. What I could not settle (for the supervisor)

1. **S76, what counts.** The ledger counts edges that rest on a piece "and not on a mention", five wrong items of one
   cause making a systematic error; the brief says "rest on a piece of a regular expression or of a glob". By the
   first, none of the 12 is wrong, as I read them. By the second, "a glob" is one cause with 11. If the supervisor
   takes the second, the change is one condition in `sg_text.py::mentions` and costs these 11 edges, which tell a
   reader of the section that it speaks of that folder.
2. **S59, my reading.** At a file that is not the start and was not reached through a `writes` or `generates` edge
   into it, only the `reads` and `serves` edges that end on it, or on a folder around it, are not followed; every other
   edge passes. A flow walk (`path --flow`) does not apply the rule: it is about what a change is carried to.
3. **A rule of `path` that no ruling states**: among walks of one length the one that ends on the node asked for is
   printed before one that ends on a node inside it (`--flow` and `--carry`). Without it the walk from
   `flow:orchestrate.run` to the products folder ended on a file inside. Row 14 of the first table of the notes.
4. **The hander rule** (§8): where a function is handed to a helper that calls it, the curated `calls` runs from the
   function that hands it over. The run-time check shows the real pairs (`guard` to `one_node`, ...): both are
   defensible, one had to be chosen.
5. **"Where no call carries that"** (clause 1). For 7 of T's 11 rows of the re-run criterion the body takes the
   loaded table from an attribute and a call into a method of the holder now exists as well (for the five new rows
   since the annotations). I kept them by S67. R raises the same for 22 rows (`R-2b.md` §12, point 2): one ruling for
   both.
6. **R's remark on `brief`** (`R-2b.md` §12, point 8), seen on the test build:
   `brief ".../<run>/tax.json"` prints "command that runs it:" with all five subcommands of `optimize.py`, because the
   `generates` starts at the file and the line names every command the file exposes; `diff` and `version` do not
   write the artefact. The line says more than the edge knows. Proposal: with more than one command, "commands of the
   generating file (the edge does not say which of them write it; the writers are below)". Not changed: the line is
   S34 as ruled, and it has no self-test case yet; both with the ruling.
7. **The four named cases of S78 run on the blocks' own rows.** When a block changes those rows the case is passed
   over with a line that says so; the same is tried on rows the test controls. An auditor who reads "470 cases"
   should know that four of them depend on other blocks' sources.
8. **A walk can still pass a folder as a whole**: writer of the folder, the folder, a reader of the folder. That is
   the edge S78 keeps ("speaks of the folder as a whole"); it enters no node that has producers of its own. On the
   sources of 13:40 the walk from `State.evaluate` to the products index was of this kind (8 steps through
   `orchestrate.py::preview`, a reader of the folder); on today's rows it is the 3 steps of §2.
9. **Limits of the resolver that stay** (in the notes): the class of an attribute is taken only from `self.<attr> = ...`
   in methods of the class and its bases; a module attribute rebound at run time stands for the module's own
   definition; of two imports of one name in one scope the lower stands from its line on. The 72 Python files of the
   universe have three such places and none gives a wrong edge (`agent/tools/mcp_call.py:25-39` uses each import in
   the lines below it; `agent/tools/doc_parse.py:51-53` and `optimization/tools/fx.py:35-36` import packages from
   outside the repository): my scan by `ast`, 15:00.

## 10. Method, and the files read

Originals opened in this step, beside the tools and block T's sources: `process/CHARTER.md` (the sections named
above; lines 292 to 312 for the four clauses), `process/LEDGER.md` (S52 to S83, and the last entries again at 14:50),
`BRIEF-2b.md`, `RULINGS-2b.md`, `S52-T.tsv`, `NOCALLER-<B>.tsv`, the seven schema tables; `apps/api/server.py`
120 to 130, 672 to 684; `database/tools/pull.py` 262 to 284; `rule/tools/query.py` 33 to 48, 142, 192;
`rule/tools/rule_tool.py` 28 to 31, 93; `rule/tools/common.py` 330, 352, 381; `optimization/tools/optimize.py` 245 to
249, 1648, 1666, 2111; `rule/tools/mcp_server.py` 81 to 87, 158 to 292 (the lines of the 11 calls);
`agent/tools/mcp_call.py`; `agent/tools/doc_parse.py` 44 to 58; `optimization/tools/fx.py` 28 to 40;
`R-2b.md` §8 to §12, `W-2b.md` §6, the lines of `L-2b.md` that name the tools.

Checks, each on the code as it then was: the self-test after every change and against mutated copies (the cases of
S78, S83, the tie-break and the three resolver fixes fail on the code without the change; five one-sided faults of the
nearest producer, §2); the run-time check of §3; the frozen comparisons of §7; my re-run of the supervisor's S52
criterion (the same 6 rows on the snapshot); the count of S76; a probe of the resolver for each limit the notes state.
The times of the first two copies and the lines of their comparisons are taken from the record of my own session.
Before the end (15:19 to 15:40) the lines this report quotes in §6, §7 and "Seen in the system" were opened again at
the originals (three quotes corrected), and the counts of §2 (S78, the five faults, the core), §3 (the run-time
check), §4, §5, §6 and of the whole-step comparison were taken again from the live files, from the boundary snapshot
and from the test builds still in my scratch folder. That pass also showed, in the record of my session, what the
live checks had printed after the first two copies: the paragraph on T's open candidates in §7 comes from it.

## Unverified

Nothing in block T. Not separated: which of the four rule changes moves the core's numbers by how much (§2).

## Seen in the system

- Nothing dead in block T: every function and method of the tools is entered by a call.
- R's six calls through `self.rs, self.lib, self.tool = self.q.rs, self.q.lib, self.q.tool`
  (`optimization/tools/optimize.py:249`) and `self.rs, self.lib = self.tool.rs, self.tool.lib`
  (`rule/tools/query.py:37`) are true at the originals; no defect.
- No defect of the system outside `sysgraph/` came up in this step.

## Cache hygiene

My scratch folder is empty at the end. A folder `sysgraph/tools/__pycache__/` with one file
(`sg_base.cpython-311.pyc`, written 13:27:05) stood in the tools folder from 13:27 to about 14:11: at that second my
session ran a `grep`, and every Python run of mine sets `PYTHONDONTWRITEBYTECODE=1` or `sys.dont_write_bytecode`; a
script of another session imported the live `sg_base` without it. I did not touch the folder; it is gone, and
`.gitignore` covers the name. The tools folder holds its 14 files.

> **Historical record.** A working paper of the system graph's construction, round 1, phase 3 (cross-review and
> countersigning): "Builder T, phase 3 of round 1 (CROSS): the report". It records the state of the graph and the
> repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Builder T, phase 3 of round 1 (CROSS): the report

Written 2026-12-25, evening, by the builder that took block T over (`review/TAKEOVER-3.md`). Counts carry their source;
"snapshot" is the supervisor's `sysgraph/out` (`query.py stats`: `nodes=5448 edges=24884 ... hash=ca8d9b42f0667023`),
"test build" a `build.py --out` into my scratch folder.

## 1. Takeover: from which state, what I checked of the predecessor's work

State found (files read 21:20 onward): `T_on_A.jsonl` (T-R1-01) and `T_on_L.jsonl` (T-R1-02) filed, both pointing to
sections 3 and 4 of this report, which did not exist; no `review/T.md`; S70 rows in `blocks/T/edges.jsonl`; `NOTES.md`
of 19:23; the scratch folder with `findings.py`, `fixL.py`, `exposes.py`, `metrics.py`, `g.py`, `p1.py` to `p4.py`,
`imp.txt` (an `impact agent:analysis --up` print) and a test build `now2/`. No progress note: the trace of items 2 to 6
is the scripts only, so I did each item again and used the scripts as leads.

- **T-R1-01** (A, `exposes` from the two `build_server` of `agent/tools/case_server.py` and `read_server.py`): condition
  re-verified. `agent/tools/case_server.py:1686-1690` (`def build_server`, `s = MCPServer(...)`), `:1804-1809` (the
  nested `bug_append` under `@s.tool()`, `return case.bug_append(...)`); `agent/tools/read_server.py:23-41`; A's rows
  for `bug_append` and `search` come from `Case.bug_append` and `Reader.search` only; L's two rows onto
  `mcptool:database/tools/mcp_server.py::absent` from `build_server` and `Library.absent`. `query.py impact
  sym:agent/tools/read_server.py::build_server --all --kinds mcptool` on the snapshot: its own tools first at layers 6
  to 8; for `database/tools/mcp_server.py::build_server` 12 tools at layer 1. Ledger S89 (line 247) words the limit on
  the registering function. It stands as filed; the question of meaning is section 3.
- **T-R1-02** (L, `specifies` twice): condition re-verified. `blocks/L/edges.jsonl:483-484` (the same quote from the
  file with `attrs.section` "3" and from `sec:...#3`), `:617` (the one file row of its own); counts recomputed on the
  snapshot (`p1.py`, section C): L 156 rows, 75 from a file, 81 from a section, 80 section rows with a file row onto
  the same target, 78 of them with a shared quote, 74 file rows with `attrs.section`; A 260 section rows, 1 with a
  file twin, 0 sharing a quote; R 144, 16, 3. `query.py brief mcptool:database/tools/mcp_server.py::absent` prints
  "specified by (2)", both at `database/database_mcp_spec.en.md:24`. It stands; the reading of O9 is section 4.
- **S70**: section 6.

## 2. What changed in the tools, and STATUS.md (item 3)

**What changes and why, first.** One file: `sysgraph/tools/sg_out.py`. STATUS.md gets a last section "Graph metrics"
(charter §8, phase 3 for T: "Graph metrics and the defects the graph shows in `STATUS.md`"). The defect lists of §4.3
and the rulings S25, S56, S65, S71 were complete before (stale mentions with the explained apart; citations that do not
resolve and those explained by a `specifies` edge; keys nothing reads or sets and keys set for a child apart; calls
without an endpoint; conditioned rules without a test; code without a test or spec; functions nothing calls; the parts
out of maintenance apart), and so was the core of the carrying relation (§4.1 as amended: nearest producer, class
rule, code file reached as code). What was missing for the phase was metrics. Added, five pieces, computed with the
tools' own walk (`sg_walk.Walk`):

1. curated edges by type and by the writing block (rows of `out/edges.csv` with source `curated` or `mech+curated`);
2. where the curated `reads` and `writes` sit, by the kind of their source (agent, class, cmd, file, function, method);
3. the producing edges that end on a folder (§4.1, S78, S84, S112): per folder the nodes inside and how many the edges
   stand for; by what they stand for. On the test build: 56 edges on 24 folders; 33 on a folder with no node inside, 3
   that stand for every node inside (`pull.py::update` on `dir:database/samples/`, `tools/`, `viewer/`), 20 that stand
   for none. It equals the supervisor's `review/FOLDER-PRODUCERS.txt` (56 rows, the same counts per folder);
4. the ten widest first layers of impact, down (the nodes a change reaches in one step) and up (the nodes the most
   nodes carry a change to); `var:payee_resident` 221 and `sym:agent/tools/read_core.py::Reader.get` 109 head them;
5. the nodes that no edge but `contains` touches, by kind (341: `sec` 204, `sym` 60, `table` 50, `dir` 11, `file` 8,
   `block` 5, `var` 3).

What does **not** change: `query.py` is untouched, so `cut`, `sample` and every query print what they printed;
`out/*.csv` keep their columns and meaning; no check, gate or exit code changes. What changes as a consequence: the four
new functions (`metrics`, `held`, `folder_producers`, `widest`) are nodes of the graph, so the graph grows by 4 `sym`
nodes, 4 `contains` and 13 mechanical `calls` (test build before the change `nodes=5452 edges=24893
hash=35f300dc49f8154f`, after it `nodes=5456 edges=24910 hash=9edac70ca31344ac`, twice the same; errors 0, open
candidates 0, `uncountersigned=6`). No curated edge changes, so no signature goes stale; a mechanical sample of block
T drawn on a new snapshot would differ. The docstrings cite the charter by its path, so the citations count as working
papers and the list "Section citations that do not resolve" stays at 5 (a first version cited "charter §8" and raised
it to 8; corrected before this report).

`selftest.py --quiet` after the change: `493 cases, 0 failed, 26.9 s`; again at the end (section 10). No case was
added: the metrics are no check of the build, and the self-test makes the checks fail.

Not done here, for phase 4 (findings on T): L-R1-02 (statute citations in the defects list without a remedy),
L-R1-03 (two receiver forms the notes do not name). I read both against the code they cite; neither is fixed in this
phase.

## 3. The meaning of `exposes`: a question for the supervisor (the third lead of item 2)

`schema/edge_types.csv`, `exposes`: "src is the code behind dst: an entry point (command, MCP tool, endpoint) or a
node of a flow". On the snapshot (`p1.py`, section B; `exposes.py`): 261 curated `exposes` (A 75, L 42, R 122, T 18,
W 4) onto 176 targets; 108 targets have one source, 54 two, 13 three, 1 six. The blocks mean three things:

- **L and T: the function that registers or dispatches, and the function the entry's wrapper calls.** L: each of the
  12 tools of `tax-db` from `build_server` (the `def` of the nested wrapper; L's note "a tool's name and signature are
  set here") and from the `Library` method it returns. T: each `query.py` subcommand from `main` and from the command
  function (`query.py:680-681`, the command table).
- **R: the same, and on 13 targets a third source**, either a second function the wrapper calls itself
  (`mcptool:rule/tools/mcp_server.py::eval_cell` from `build_server`, `eval_cell` and `cell_facts`: both called at
  `rule/tools/mcp_server.py:240`) or a function one step further, where the wrapper's callee forwards:
  `mcptool:optimization/tools/mcp_server.py::run` from `build_server`, `State.run` and `Optimizer.run`;
  `::validate_input` from `Optimizer` (the class: `State.optimizer` only constructs it, `optimization/tools/mcp_server.py:113-114`,
  and the MCP spec says so); `::version` of both servers from `Query.version` (the stamp taken once in `State.__init__`,
  `rule/tools/mcp_server.py:95`); `cmd:optimization/tools/check.py` from `main`, `run_tests` and `Checker.run_all`;
  `mcptool:rule/tools/mcp_server.py::rule_tool` from `build_server` and five `RuleTool` methods.
- **A: the function that does the work only** for its 37 tools and 8 flow nodes. For the flow nodes that is the
  meaning of L and T as well: `build_graph` registers existing functions by name (`agent/tools/orchestrate.py:927-931`,
  `g.add_node("dispatch", dispatch_node)`), as `agent/tools/codex_files.py:95` registers the methods themselves; it
  declares no wrapper. For the 33 tools of T-R1-01 the wrapper, with its name, parameters and docstring, is code in the
  lines of `build_server`.

My reading: the code behind an entry is the code that declares the entry (where the declaration lies in a function's
own lines, as a nested wrapper or the argument parser of `main`) and the function that does its work; a forwarder
between them does not make the next callee "behind" any more than the `calls` edge already says. Under it L and T
stand, A lacks the 33 edges of T-R1-01, R's third sources that the wrapper calls itself fit, and those one step
further (behind a forwarder such as `State.run`) are more than the type asks: true by the code, they carry a change to
the entry at distance 1 where `calls` would take two or three steps. I did not sort R's 13 one by one and filed no
finding on R: no edge of it is false by the code, and only a ruling makes some surplus. Please rule one meaning
for the five blocks; the fix of T-R1-01 follows it either way.

## 4. Obligation O9 and the twin `specifies` rows: a question for the supervisor

O9: "Every spec has `specifies` edges to what it governs, at file level at least and at section level where a section
governs one identifiable thing". L reads "at file level at least" as "from the spec file" and writes a file row beside
every section row (78 pairs, T-R1-02); A and R read it as "onto targets at least at file granularity" and write the
section level alone, which G6 accepts (`sysgraph/tools/sg_curated.py:545`: "no ... edge leaves it or a node inside it").
No tool reads `attrs.section`. If O9 asks for both levels, L stands and A (259 section rows) and R (128) lack the file
rows; if not, L's 74 file rows go. I take the second reading: a section is inside its file (`contains`), `brief`
shows the file beside the section and every notifying edge bound to a container is listed for what it contains (§4.1).

## 5. The systematic review of every block's sources (item 2)

Method: patterns found by program over the snapshot (`out/edges.csv`, `out/nodes.csv`) and the blocks' `*.jsonl`,
instances read in the originals. Scripts: the predecessor's `p1.py` to `p4.py` and `exposes.py` re-run, and five of
mine. What I read per pattern, and what I found:

| pattern | how found | read | wrong | outcome |
|---|---|---|---|---|
| The same relation at two levels | pairs of curated edges of one type and block, one end equal, the other end inside the other's, a shared quote | all 20 kinds; the 19 pairs outside L's twins and the large groups (R 46, A 7, L 11, W 16) one by one or by group | 0 false; L's 78 twins | T-R1-02 (L). The others say different things: a folder made as a whole beside a file written by clause 3 (`Optimizer.run`, `optimize.py:2403-2409`: `shutil.rmtree(out)`, then `self.products(...)`), a class and its `__init__` (the extractor's own form), a test on a file and on a symbol with quotes of their own |
| Evidence that does not bear on its edge | `reads`, `writes`, `generates`, `configures`, `checks`, `expects` whose quotes do not contain the target's name: 383 | 30, seed 3121 | 0 | the quotes are statements that name the table (S81), paths built from variables, loaded content by attribute; e.g. `Reader.rec_search --reads--> file:agent/retrieval_settings.json` (`self.cfg = settings()`), `build.py::check_rules --reads--> file:database/jurisdiction.csv` (`self.codes = {j["code"] for j in self.juris}`, a column, not an aggregate in the sense of S113) |
| A note that states what was not verified | notes of curated nodes and edges with a word of doubt | all 26 hits | 0 | the secrets not opened (said so, by the reading code), "not read" of what code does not read, "unknown" of the schema check |
| A type against its meaning | `documents` from files that are no doc or spec (77); `exposes` (section 3); `generates` against `writes` (120) | 9 of the 77; all `generates` without a writer inside the generating file (22) | 0 | descriptions held in code, the template, `requirements.txt` comments (the type allows "a description held in code"); the 22 `generates` without a writer inside the generating file (19 from a `cmd`: npm, `eval.py`, `query.py`, `trace.py`, `build.py`; 3 from a file) have notes that say why |
| Ids against charter §4.2 | ids that differ only by case; placeholders of the patterns; backslashes, doubled slashes | all | 0 | one pair, `sym:database/tools/dbsource.py::Remote` and `::remote`, a class and a function (`dbsource.py`); every placeholder is one of the eight of §4.3 |
| `reads` or `writes` that §7 does not give the holder: lead `CLAUSE3.tsv` | 147 rows, 54 groups (writer, artefact); I listed for each group the callers that do hold the edge (29 pairs) | the 29 notes against the code they cite; 9 callers without the edge read in code | 0 | the 29 say clause 3 with the content named (a row built here, the tool's answer, the facts read through a reading callee, a selection); the 9 hand identifiers, a fixed switch or unchanged content, or write the same kind of artefact into another pattern (`optimize.py::main` writes `--out`, R's `pat:optimization/products/<case>/`; `relocate.study` writes `relocation/<id>/`; `check.py::run_tests` writes `test-<id>/`). The log rows of `Reader.tick` sit at the eight tool methods by S95 ("the row a log keeps about a call is built by the method that logs", A-2b §8, 2) |
| Producing edges on folders: lead `FOLDER-PRODUCERS.txt` | 56 edges, 24 folders | the 20 that stand for none of the nodes inside and the 3 that stand for all | 0 | each says (a) or (b) of S84 and the code does it: `Optimizer.run` removes the folder (`optimize.py:2403-2404`), `sections.build_frame` deletes and makes `frame/` (`sections.py:337-338`), `Case.round_set_run` makes `report/<run>/` (`case_server.py:564`), `delete_case` removes the case folder, `export.py::main` and the two `write_snapshot` fill their folder entirely, the five writers of `sections/` and of `.pulled/` write files without nodes there (clause 3 for `pull.update`, `upload_jur`, `upload.main`), `pull.update` writes every kit file of `database/tools/` (none has a producer of its own). Not opened: `Case.case_new` (A's note: it makes the folder) |
| `exposes`: lead | 68 targets with more than one source | all 176 targets classified | see section 3 | T-R1-01 (A); the meaning put to the supervisor |

Two smaller observations, no finding: five patterns have a first evidence in a file that holds no producing edge
onto them (`pat:.env.codex` read only; `pat:apps/web/dist/`, `node_modules/`, `tsconfig.tsbuildinfo` first quoted in
`package.json` or `.gitignore` while the producer is an npm command; `pat:database/samples/<name>/<id>.<ext>` in the
spec): the block is the producer's in each, so nothing moves. And A's ten curated `calls` whose quote does not name the
callee all go to `install` or `codex_mcp.main`, the functions around nested replacements that have no node (S89).

## 6. The standing duty S70

Found done by the predecessor: `blocks/T/edges.jsonl:240-247`, one `reads` from `sym:sysgraph/tools/sg_curated.py::load_signatures`
and one `checks` from `cmd:sysgraph/tools/build.py` onto each of `blocks/L`, `A`, `W`, `R/countersign.jsonl`, with the
evidence of the rows for T's own file (lines 131-132). Checked: the four files exist (230, 215, 96, 334 rows; `wc -l`);
the roles stood ahead in `file_attrs.jsonl:36, 44, 52, 60`; the test build accepts the evidence (errors 0). The snapshot
against the test build of the sources (before my tool change): +4 file nodes, +4 `contains`, +4 `reads`, +4 `checks`,
and -3 `refers_to` (`query.py`, `sg_base.py`, `sg_curated.py` named `countersign.jsonl`, which resolved by its base
name to T's file while it was the only one; with five such files the name is no longer unique): 5448 to 5452 nodes,
24884 to 24893 edges. Nothing else of T's sources changed. The six edges `uncountersigned` are A's, disputed by W (2)
and R (4) (`build.py --check --block A --cut`): they wait for A in phase 4.

## 7. The notes (item 4)

`blocks/T/NOTES.md` read to the end against the charter as amended (§4.1, §4.3, §7, §8, §13 amendment 4). Rows 4, 6,
14, 15, 16 of the first table say what S78/S84/S112, S91, S92, S94 and S97 do and use their words (the wording `brief`
prints, `query.py:57`, and its self-test case at `selftest.py:1111`); the sentence that the other rulings change
nothing a tool prints is true of my reading of S85 to S114. Added: a paragraph "STATUS.md" in "Block T itself"
(section 2's sections, none a gate, none in the hash) and one sentence on the four new functions (annotated, entered
by calls the program finds). Open for phase 4: the two receiver forms of L-R1-03 in the list "Not resolved".

## Limits for the spec

Each with its ruling and one example read in the original.

1. **The class edge onto the remote (S86).** It sits at a class whose constructor builds the holder of the library
   and keeps it; methods that take rows are reached from the remote through the class, not by an edge of their own,
   and a function handed the library is reached only through the folder's tables. Example: `rule/tools/eval.py:140-141`,
   `Context.__init__(self, rs, ...)`: the rule set is handed in, so `Context` holds no edge onto `ext:supabase`.
2. **A nested function registered as an entry has no node (S89).** Every tool of such a server is two steps from any
   handler, through the function that registers them. Example: `agent/tools/case_server.py:1806-1809`, `bug_append`
   under `@s.tool()` inside `build_server`.
3. **No carry walk from a file to its `.prev` copy (S106).** The access that only serves the write is covered by the
   `writes`; the copy's `writes` sits at the helper. Example: `agent/tools/case_server.py:484-488`,
   `Case.write_with_prev` (`shutil.copyfile(path, path.with_name(path.name + ".prev"))`).
4. **A walk through a helper that several callers share knows no call site (S107).** Example: the same
   `Case.write_with_prev` holds the `writes` onto the copies of three folders, so `path --flow` from the tool
   `write_intake` reaches the copy of the report, which that tool never writes.
5. **Calls resolved by name (S71; `NOTES.md`, "calls").** The receiver's class is taken from what the code states some
   lines away; what it does not state is not resolved, and the list "Not resolved" is a lower bound: a conditional
   expression (`database/tools/mcp_server.py:50`, `self.remote = dbsource.remote() if dbsource.online(root) else None`)
   and `module.module.Class(...).m()` (`agent/tools/orchestrate.py:968`) are not followed (L-R1-03, phase 4).
6. **A caller that only passes options is not carried to what its callee writes (S95, charter §7 clause 3).** Example:
   `agent/tools/orchestrate.py:859`, `imp().impact(case_id, cur.get("run_id"), review_says_full=True)`: a fixed switch;
   `agent_node` holds no `writes` onto what `impact` writes, and `impact` of `agent_node` reaches those files only
   through the `calls` edge, never as a writer.
7. **The place of an edge from a symbol (S97, S109), two limits.** (a) A quote on a decorator line counts as outside the
   symbol, whose node starts at the `def` line; no edge has one today (T-2b-close §9, 3). (b) A TypeScript symbol has
   its first line only, so an edge from it is shown at the first hit of its quote in the file: `sym:apps/web/src/App.tsx::App`
   is the line 22 (`export default function App()`), its curated `calls` onto `Composer` is shown at line 214 (`onSend={sendMessage}`).

## 8. In my own block

- `sym:sysgraph/tools/selftest.py::contract_cases` holds `reads` onto `dir:sysgraph/schema/` and onto
  `file:sysgraph/schema/edge_types.csv` with a shared quote; each has quotes of its own (`shutil.copytree(REAL_SCHEMA, folder)`
  for the folder, the `replace` on the file's text for the file): both true, no change.
- L-R1-02 and L-R1-03 are addressed to T; phase 4.
- My first version of the metrics cited "charter §8" in docstrings, which the extractor counted as citations that do not
  resolve; corrected (section 2).

## 9. Rulings unclear

Sections 3 and 4. And for L-R1-02: the charter gives a citation that names no spec (a statute) no remedy; whether the
owning block dismisses it like a stale mention or the program lists such citations apart is for the supervisor, then
phase 4.

## 10. The last lines

After the edits of `NOTES.md` (section 7), `build.py --check` and twice `build.py --out` into my scratch folder:
`nodes=5456 edges=24910 errors=0 warnings=0 open_candidates=0 uncountersigned=6 unverified=0 hash=7c5575fcf3e8c74d`
(the hash of section 2 moved because the lines of the sections of `NOTES.md` below the new paragraph moved; the
counts are the same). `selftest.py --quiet`, last run: `493 cases, 0 failed, 26.8 s`. No `__pycache__` under
`sysgraph/`; `git status --porcelain` shows no line outside `sysgraph/`.

Files read in full: `process/CHARTER.md`, `review/BRIEF-3.md`, `review/TAKEOVER-3.md`, `blocks/T/NOTES.md`,
`review/T_on_A.jsonl`, `review/T_on_L.jsonl`, `review/L_on_T.jsonl`, `review/FOLDER-PRODUCERS.txt`, the predecessor's
scripts. In part: `review/CLAUSE3.tsv` (by program, 38 rows by eye), `convert/T-2b-close.md` §7 to §10,
`convert/RULINGS-2b-close.md` (S87 to S99), `convert/A-2b.md` (the log rule), `LEDGER.md` (S86 to S114, the STATUS
rulings), `schema/edge_types.csv` (13 types), `sysgraph/tools/sg_out.py`, `sg_walk.py` (the walk), and the code at
every line cited above.

Unverified: `Case.case_new` making the case folder (A's note; not opened). Nothing else stated here rests on a
report.

## Seen in the system

Nothing new.

## Schema proposals

None.

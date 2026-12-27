> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Step 2b of round 1: the supervisor's brief (2026-12-25)". It records the state of the graph and the repository on
> 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Step 2b of round 1: the supervisor's brief (2026-12-25)

Phase 2 is closed: all five reports are read, and every point they raised is ruled (ledger, set 3: S52 to S76).
Before any signature every block brings its sources, and T the tools, to amendment 3 of the charter: a signature is
bound to the evidence, and these rulings change edges. Read the part for everyone and your own part; the other parts
tell you what your neighbours were asked.

## For everyone

Read first, from the files and not from memory:

- `sysgraph/process/CHARTER.md`: §4.1 (the paragraph on impact: folders, the nearest generator, classes, sections, a
  code file reached as code; the last sentence on flow), §4.3 (dangling dependencies, scope), §7 (the candidate lists,
  O14, and the four paragraphs after "Both forms of a generator stand"), §8 row 2b, §9.1 (stations, path 7), §11 (the
  two runtime folders), §13 amendment 3.
- `sysgraph/process/LEDGER.md`: rulings S52 to S76, each with the condition the supervisor verified.
- `sysgraph/schema/edge_types.csv` (rows `uses` and `contains`) and `sysgraph/schema/scope.csv` (eight new targets).

The snapshot in `sysgraph/out/` is the supervisor's full build at this boundary, on the amended schema, twice the same
and `selftest.py` green:

```
nodes=5391 edges=24078 errors=0 warnings=0 open_candidates=0 uncountersigned=785 unverified=0 hash=0eee6698f1e063c4
```

Unchanged: the two supreme rules; charter §11 (the repository outside `sysgraph/` is read-only; no secret is opened;
nothing is run but the sysgraph tools and read-only commands; no git writes; the opening section of `AGENTS.md` is not
your job and is out of maintenance); you write only in `sysgraph/blocks/<you>/` (T also `sysgraph/tools/`) and your
report; `build.py --check --block <you>` or `--out` into your scratch folder, never the plain build; your scratch
folder is empty when you end. **Do not countersign anything yet.**

Deliver `sysgraph/process/round-1/convert/<you>-2b.md`: what you changed, with counts and where each count comes from;
what stayed and why; what you could not settle; `## Seen in the system`. Your final message: at most 150 words.

### S52: where a `reads` or `writes` edge sits

`process/round-1/convert/S52-<you>.tsv` lists your curated `reads` and `writes` edges whose source symbol reaches,
through `calls` edges at the depth given, a callee that holds an edge of the same type onto the same artefact (A 125
rows, R 33, L 20, W 20, T 6; 39 of the 204 are cut edges). The list is an upper bound: the symbol may access the
artefact itself. For each row open the body of the source symbol and decide by charter §7:

- the edge stays when one of the four clauses holds; when the clause is not the first, its note says which ("builds
  the path", "hands down the content", "the class holds the data");
- else it goes: a caller that only triggers its callee holds no such edge. Before you remove it, see that a `calls`
  edge carries the walk to the callee that holds the edge (`query.py neighbors <src> --type calls --out`); where the
  extractor cannot see the call, write the curated `calls` with `dynamic=yes`.

Apply the same criterion to edges that are not on the list when you know they are of this kind. Report: stayed by
clause, removed, re-aimed, `calls` written.

### S71: functions and methods that no edge reaches (the tenth candidate list, O14)

`process/round-1/convert/NOCALLER-<you>.tsv` lists your Python functions and methods that no `calls` edge enters and
that are neither the code behind an entry (`exposes`), nor a route's handler (`handled_by`), nor a method the language
calls (T 33, A 13, R 4, L 3; W none). For each, find in the code what calls it:

- a call the extractor cannot see (through an object or a module handed over, a table of functions, a name): write the
  curated `calls` with `dynamic=yes` from each caller, the call site as evidence;
- a framework calls it (the test runner a test method, a library an overridden handler): dismiss it in
  `dismissed.jsonl` with the candidate key `nocaller:<path>::<qualname>` (the `sym:` id with `nocaller:` for `sym:`)
  and a reason that names the caller;
- nothing calls it: dismiss it with a reason that begins `dead:` and says how you looked (`git grep` of the name);
  list it under `## Seen in the system`.

T builds the list into the tools during this step. Until then such a dismissal draws the warning `dismiss.stale` ("no
candidate has the key"): expected, say so in your report.

## A

1. S52: 125 rows, 20 of them cut. Among them the four `reads` of `ext:supabase` at your consumers
   (`law_index.py::fingerprint`, `law_index.py::read_csv`, `orchestrate.py::library_stamp`, `read_core.py::Reader.lib`):
   L holds the reading edges at `database/tools/dbsource.py::Remote.*`.
2. S53: code that calls an MCP tool by its name `uses` the tool. Turn your four `calls` that carry
   `via: agent/tools/mcp_call.py tax-opt-front …` (`orchestrate.py::optimizer_run` to `State.validate_input`,
   `State.run` and `State.diff`; `orchestrate.py::preview` to `State.run`) into `uses` onto R's tool nodes
   `mcptool:optimization/tools/mcp_server.py::validate_input`, `::run`, `::diff`, with the call sites as evidence
   (`agent/tools/orchestrate.py:574, 577, 594, 1019`). Remove `flow:orchestrate.run --uses--> mcp:tax-opt-front`: the
   schema still admits `flow` as a source kind of `uses` so that the snapshot stays green, and loses it at the next
   boundary. Then ask the graph: `query.py path flow:orchestrate.run "pat:cases/<case>/intake/products/<run>/" --flow`
   on a test build of yours must pass the tool `run` and not `evaluate`; print the walk in your report.
3. A lead from R, yours to verify: your `file:optimization/tools/mcp_server.py --reads--> pat:cases/<case>/intake/run_input.json`
   rests on the hand-over at `agent/tools/orchestrate.py:577`, while R's edges from `State.run` and
   `State.validate_input` rest on the reading code (`optimization/tools/mcp_server.py:141, 124`). By S52 the edge sits
   where the read is; the hand-over is the `uses` of item 2.
4. Leads for `mirrors` (O13), yours to verify: from R, the optimizer's ten constraint keys stand twice in your code
   (`agent/tools/case_server.py:161-163`, `agent/tools/orchestrate.py:512-514`) beside
   `optimization/tools/optimize.py:257-259`; from L, `agent/tools/textutil.py:11, 120` against
   `database/tools/build.py:82, 85`.
5. A lead from W, yours to verify: twelve sections of `agent/orchestration_cli_spec.md` state what the host does (9.3,
   9.4, 9.7, 9.9, 9.10, 9.12, 9.12a, 13, 14, 15, 16, 17; W's lines are in `process/round-1/convert/W.md` §7) and no
   `specifies` edge joins them to the code under `apps/api/`. The spec is your file, so the edges are yours to write;
   W countersigns them in phase 3.
6. S71: 13 symbols (ten test methods of `agent/tools/test_codex.py`, `test_orchestrate.py::fake_optimizer`,
   `reasons.py::unchanged_from`, `sections.py::scenario_words`).
7. Declined, with the reasons in the ledger: your proposal 1 (S56) and proposal 2 (S57). Your proposal 4 is S54 and is
   T's to build; nothing changes in your sources for it. S72: the tools will refuse any file under `.codex/runtime/`
   and `.codex/claude-runtime/`; your five patterns there stay.

## L

1. S52: 20 rows.
2. One edge is missing by clause (3): `sym:database/tools/upload.py::main --writes--> ext:supabase`. `main` takes the
   tables from `local_tables` and hands them down to the writers (`database/tools/upload.py:408` and what follows): it
   is the point where the folder's rows turn towards the remote, and without it no carry walk joins a filled table to
   the remote. Verify in the code, then write it with the hand-over line as evidence.
3. Path 7 is now a path of charter §9.1 (S61). When your sources are done, ask the graph for its legs on a test build
   of yours (`query.py path … --carry`, with stations where the shortest walk is not the mechanism, S62) and print each
   walk in your report. The false chain through `file:database/tools/build.py` that you found goes away with T's change
   for S59: judge that leg again if T's tools have it when you get there, else say that it waits.
4. S71: 3 symbols (`owner.py::Owners.groups`, `slicers/_template.py::slice_doc`, `viewer/server.py::Handler.log_message`).
5. Declined, with the reason in the ledger: your proposal 7 (S58). A `mirrors` edge says what is mirrored in its
   attribute `what` or its note: see that each of yours does.

## R

1. S52: 33 rows, 2 of them cut.
2. S55: a class is a container. Your 25 `reads` edges at class nodes stand when the constructor of the class loads the
   artefact into the instance (clause 4): confirm each from the constructor; an edge whose access lies in one method
   only belongs at that method.
3. S71: 4 symbols (`check.py::Checker.chain`, `optimize.py::Optimizer.inserts`, `Optimizer.role_label`,
   `rule/tools/common.py::Library.clause_label`).
4. S54 is T's to build (the folder rule stops for `generates` and `writes` at the nearest generator); nothing changes
   in your sources for it. If an edge of yours on the products folder is then shown wrongly on T's tools, say so.
5. A turns its four cross-process `calls` into `uses` onto your tool nodes `mcptool:optimization/tools/mcp_server.py::validate_input`,
   `::run`, `::diff` (S53): cut edges you countersign in phase 3, nothing to do now.
6. S56 changes STATUS only: "rules without a golden test" will count only rules that read a variable or a predicate.

## W

1. S52: 20 rows, 16 of them cut. Your own reading against the draft (`convert/W.md` §8) is the starting point: the
   clause on loaded content that you asked for is in the ruling (charter §7, clause 1), so the three edges at
   `apps/api/atlas.py` that read `.docs` and `.params` of a loaded library stay.
2. S64: your check of the scope table is accepted in full, the sign-in and sign-out stubs included;
   `schema/scope.csv` has the eight rows and the snapshot the eight bindings. Nothing to change in your sources.
3. S65 is T's to build: an edge to a part out of maintenance is marked; your two `specifies` edges explain the two
   citations of `SearchView.tsx`.
4. A writes the `specifies` edges from the twelve sections of `agent/orchestration_cli_spec.md` to the code under
   `apps/api/` (your lead); you countersign them in phase 3.
5. S66: a section now contains its subsections. Your `realised_by` edges onto sections are then shown for the
   sections above them as well: look at `query.py brief` of two of your requirements' sections and say if a line reads
   wrongly.

## T

Your report's 14 points and proposal A are ruled: S66 (proposal A accepted, in the schema since this boundary; your
extractor took it without a change: 592 of 649 sections hang under a section, no node has two containers), S67 (your
21 `reads` through the loaded schema stay: the clause on loaded content of S52 covers them), S68 (points 1 to 5
confirmed as built), S69 (point 6: no edge for the extractors' reading of the universe; the house rule comes with the
spec), S70 (point 7 declined; your standing duty stands), S71 (point 8), S72 (point 10), S73 (point 11 declined), S74
(point 12), S75 (point 13: my slip, corrected), S76 (point 14).

1. The tools for amendment 3, each with a self-test case where a check or a query can get it wrong:
   - S53: `uses` from a `sym` onto an `mcptool`. `brief` of a tool lists the code that calls it by name; a flow walk
     passes caller → tool → the code behind it (`exposes` against its direction).
   - S54: for `generates` and `writes` the folder rule stops at the nearest generator: a node inside with a `generates`
     of its own, or a folder inside that has one. In `brief`, `impact` and the walks.
   - S55: a class is a container for `reads` and `writes`: the edge is shown for its methods, a walk passes from the
     class into them with the step printed as such, `impact` names the class with the number of its methods.
   - S56: STATUS "Defects": rules without a golden test = only rules with a `uses_var` or `uses_pred` edge and no
     `tests` edge; environment keys the code sets for a child process and nothing reads, apart from keys that nothing
     reads or sets.
   - S58: a `mirrors` line prints the attribute `what`, or else the note.
   - S59: a code file that a change reaches through `calls`, `imports` or `invokes` passes it on through such edges
     only.
   - S60: a negative answer is the graph's: "the graph has no carry walk from A to B".
   - S65: `brief` marks an edge whose other end is not maintained; a citation that a curated `specifies` edge from the
     section meant explains (the citing line is its evidence) is listed as explained. W reported both
     (`convert/W.md` §5 and §7) and the supervisor did not re-run them: verify each on the snapshot before you build.
   - S71: the tenth candidate list `nocaller`, exactly as charter §7 and the ruling define it (Python `function` and
     `method` symbols; no incoming `calls`; not the source of an `exposes`, not the destination of a `handled_by`; not
     `__name__`; key `nocaller:<path>::<qualname>`; accounted for by a curated `calls` into it; dismissed like any
     candidate). STATUS lists under the defects what was dismissed with a reason that begins `dead:`.
     `NOCALLER-<B>.tsv` are the supervisor's lists from the snapshot: your list must give the same 53 on it.
   - S72: no file under `.codex/runtime/` or `.codex/claude-runtime/` is opened or can be declared local; the pattern
     nodes there stay.
   - S74: `CURATED_KINDS` read from the column `source` of `node_kinds.csv`, once you have seen that the two agree.
   - S76: count the `refers_to` edges that rest on a piece of a regular expression or of a glob; if one cause gives five
     or more, the extractor skips such places; else list them in your report.
2. Your own block: S52 (6 rows) and S71 (33 symbols). For the 33, resolve what the code states (an annotation, an
   assignment from a constructor: the tools are your code, so you may state the class of a parameter there) and curate
   the rest; never a guess at a class. An extractor that resolves more adds `calls` in every block: say in your report
   how many per block, so that the supervisor can redo the S52 lists at the next boundary.
3. The other blocks check with the live tools while you work: change them as in phase 2 (a scratch copy, tested, then
   copied over file by file), and say in `blocks/T/NOTES.md` what amendment 3 changed for them.
4. Done when: `build.py --check --block T` shows T with 0 errors and 0 open candidates; `selftest.py` exits 0; two
   `--out` builds give one hash; no row of L, R, A or W fails because of a tool change (your comparison on a frozen
   copy, as in phase 2), the new `nocaller` candidates aside.

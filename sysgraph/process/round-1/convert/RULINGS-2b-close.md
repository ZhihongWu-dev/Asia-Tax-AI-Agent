> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Rulings that close step 2b (set 5, S84 to S103)". It records the state of the graph and the repository on
> 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. The rulings it issued are kept, with the condition of each, in `sysgraph/process/LEDGER.md` (section
> Rulings); the amended `sysgraph/process/CHARTER.md` holds them and `sysgraph/sysgraph_spec.md` cites them by number.
> Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`,
> `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Rulings that close step 2b (set 5, S84 to S103)

Supervisor, 2026-12-25, after reading `R-2b.md`, `T-2b.md` and `A-2b.md` in full and the code they cite (the lines
are named with each ruling; I opened every one). They stand beside `BRIEF-2b.md` and `RULINGS-2b.md` and are in
force now. The ledger records each with the condition I verified; the charter says the same from the 2b boundary
(amendment 4). Both supreme rules bind this file as they bind you: check what it says about your block against the
originals before you act on it.

Three of them correct me. S84: a sentence of mine in S78 was false for two edges. S91: my wording of S59 was too
narrow. S101: the word "stay" in S78 overreached for two edges of A.

The last section says who has work in the closing round. W has none.

## A. Where a `reads` or `writes` edge sits

**S84. A `writes` edge on a folder.** It is written for one of two things: (a) the code acts on the folder as a
whole: it makes it, fills it entirely, clears, replaces or deletes it; or (b) the code writes files in it for which
the folder stands (they have no node, or no producing edge of their own). Code that rewrites files which all have
nodes holds its edges at those nodes and none on the folder.

- My sentence in S78, "each makes, clears or deletes the folder", was false for two of R's five. Read:
  `optimization/tools/mcp_server.py:166-183` (`State.evaluate` loads `input.json` from an existing folder and calls
  `o.evaluate`) and `optimization/tools/optimize.py:2721-2741` (`Optimizer.evaluate` reads `graph.json` and
  `paths.json` of the folder and calls `self.products(out, cands)`). Against them `Optimizer.run` removes the
  folder and fills it (`optimize.py:2402-2409`) and `State.run` names a new one (`mcp_server.py:148-151`). On a
  test build `brief` of `<run>/tax.json` prints both `evaluate` edges under "each speaks of its folder as a
  whole", which is not true of them. **R removes the two edges**; their content is at the nodes (16 and 13
  clause-3 edges).
- The other folder edges I had named were opened again and hold: `Case.case_new`
  (`agent/tools/case_server.py:509-512`, makes the folders), `Case.round_set_run` (`:564`, makes the report
  folder), `codex_adapter.py::prepare` (`:95-97`), `orchestrate_codex.py::install` (`:31-32`), `delete_case`.
- A's new pattern `pat:cases/<case>/report/<run>/frame/` with `sections.build_frame --writes-->` it is confirmed
  (`agent/tools/sections.py:337-338`: `shutil.rmtree(fd, ignore_errors=True)`, then `mkdir`).
- **T**: the heading of that list in `brief` says what (a) and (b) say, no more: "each acts on its folder as a
  whole or writes other files in it".

**S85. A test of presence.** The access of clause 1 includes a test that a named file exists, its stat, and
setting its time; the note says so when that is all the body does with it. A test that a folder exists is no
`reads` onto the folder: an edge on a folder applies to everything inside it, and such a test takes nothing of it.
R's row 29 stays (`rule/tools/build.py:436`). A's reading (`A-2b.md` §2.1, points 1 and 5) is confirmed.

**S87. Loaded content is judged per access.** "Where no call carries that" means: the content is not what a call
returns. Rows the body takes by attribute need the edge, also when the same body calls a method of the holder;
content that a call returns needs none. R's 22 stand (read: `rule/tools/eval.py:212-213` and `:587`,
`rule/tools/rule_tool.py:62-82`, `rule/tools/trace.py:45`), T's 7 stand, W's edges at `apps/api/atlas.py` stand.
On the next S52 list such rows are recognised by the opening words of their note.

**S95. Clause 3, as A drew the line** (`A-2b.md` §2.1, point 3), for every block. The body builds, changes or
brings in (from a file, the terminal, stdin, the command line, a child's output, a tool's answer, the return of a
reading callee) a value that the artefact stores, as it is or transformed, or by which the callee selects what it
stores, and hands it to a callee that writes, directly or further down. No edge: for a body that hands on
unchanged what it was given; for a value that only locates an artefact (a case id, a run id in a path, a base
folder); for a value a callee only tests in a condition; for a fixed switch. The row a log keeps about a call is
built by the method that logs; its callers hold no edge. Read: `agent/tools/orchestrate.py:577-588` with
`agent/tools/case_server.py:560` (the run id the tool returned is stored in the ledger),
`orchestrate.py:654-660` with `agent/tools/reasons.py:254, 346-348` (the lines `lane_prepare` computes decide
which sentences the extract holds). A's 54 stand, the thin ones included; R's 92 and W's 19 are of this reading.

**S98. Clause 2 with an external program.** Where the body builds the path of a file and hands it to a program
outside the graph that opens it, the body holds the edge and the note names the program. A's four at
`orchestrate.agent_flags` stand (`agent/tools/orchestrate.py:164-166`: the paths go to the Claude Code CLI).

**S99. Class or method (clause 4).** Clause 4 is for a class that holds the artefact for its methods: they in
general work on it (`Library`, `RuleSet`, `Checker`, `Parts`). A large class that keeps one loaded piece for a few
of its methods states it at those methods (clause 1, loaded content; the attribute is the instance's own). A's
choice for `Reader` (two of forty methods take the settings) is confirmed. **R**: `Optimizer` has 91 methods and
holds class edges onto `rule/predicate.csv` (taken at `optimization/tools/optimize.py:351, 1626, 1628`),
`optimization/move.csv` and the fx file; re-aim each at the methods that take the attribute, or say why it stays.
`Tracer`, `RuleTool`, `Checker`, `Library`, `RuleSet` stay. A class edge is not wrong for being coarse; a block may
sharpen one at any time.

**S100. S81 for a local sqlite store.** A's reading by analogy is confirmed: the method in whose own lines the
statement that names the table is written holds the `reads`; the opener keeps its own, since it opens the file; a
helper that runs any statement it is given holds none. A's 25 stand (read: `agent/tools/read_core.py:391-399`).

**S88. A `reads` or `writes` from a `cmd` node** states what the command itself declares as its inputs or outputs
(a docstring, a usage text), or stands where the repository has no code file (the npm built-ins). It never
replaces the symbol edges that O3 asks for, and its absence says nothing: which commands take an artefact is
answered through the reading symbols and `exposes`. On the sources today: R 11 (the rule build), W 6 (npm).

## B. The remote library

**S86. S82 made precise, as R read it.** The class edge onto `ext:supabase` is held by a class whose constructor
builds the holder (itself or through an object it builds, on at least one path) and keeps it as an attribute from
which methods of the class take rows; attributes `when` and `through`. Read: `rule/tools/eval.py:43`,
`rule/tools/rule_tool.py:31-32`, `rule/tools/trace.py:36-37`, `rule/tools/query.py:36-37`,
`optimization/tools/optimize.py:248-249`. R's five stand. No such edge where the rows are reached by a call (A's
`Reader.lib()` and `Case._lib()`: `agent/tools/read_core.py:147-159`, `agent/tools/case_server.py:1451-1457`), where
the object is only handed in (`Context`, `eval.py:140-141`), or where the class has no library attribute.

This is the one place where S99 does not decide. An edge onto the remote says that the library is read from the
remote in that mode: a statement about holding a library, at the level of the store, which is one node. Which
table a method takes is stated at the table. `impact ext:supabase` prints each such class as one line with the
number of its methods (seen on a test build). The limits go into the spec: of the 123 methods of the five classes
27 take library rows themselves; five functions of block R are handed the library as a parameter and are reached
from the remote only through the folder's tables. Weighed and not taken in round 1: an edge onto the remote at
every symbol that takes rows by attribute (37 in block R), and a node per table of the remote.

**S101. Who declares `ext:supabase`.** A no longer declares it: no edge of block A touches it and none is due
(S86). Confirmed. R's six edges onto it wait for L and W. **L** corrects the note of its node, which still says
the id is the one block A uses.

## C. The tools

**S91. S59 as T reads it; my wording was too narrow.** At a file that is not the start of the query and was not
reached through a `writes` or `generates` edge into it, the `reads` and `serves` edges that end on it, or on a
folder around it, are not followed; every other edge passes. A changed code file still carries to the commands
it exposes and to what it generates. Flow walks need no such rule.

**S92. `path`**: among walks of one length the one that ends on the node asked for is printed before one that
ends on a node inside it. Confirmed.

**S93. A call through a function that is handed over** is curated from the function that hands it over, not from
the helper that calls whatever it is given. For every block; the ring review of phase 3 checks curated `calls`
against it.

**S94. `brief`, the commands of a generating file.** When the generating file exposes more than one command the
line reads "commands of the generating file (the edge does not say which of them write it; the writers are
below)". Seen on a test build: `brief` of `<run>/tax.json` names five subcommands of `optimize.py` as "command
that runs it", two of which write it. **T** builds it with a self-test case.

**S97. The place shown for an edge.** Where the source is a symbol and the first quote is found inside the
symbol's own lines, that hit is the place printed, not the first hit in the file. A counts 55 edges whose printed
line lies outside the source symbol, R moved three quotes for the same reason. **T** builds it with a self-test
case; no block changes a quote for it.

**S90. S76 is closed.** Of 2,309 `refers_to` edges one rests wholly on a piece of a regular expression and 11 on a
text with a wildcard (T's count). In each the text names the folder or the script the edge ends on. Read:
`.codex/README.md:142`, `agent/orchestration_cli_spec.md:131`, `optimization/optimization_mcp_spec.md:57`,
`deploy_guide.en.md:60`, `sysgraph/tools/sg_base.py:52`. They are mentions; no cause gives five wrong edges; the
extractor stays.

**S89. A node for a nested function** that is registered as an entry (R's proposal): not in round 1. The limit
goes into the spec: every tool of a server is two steps from any handler, through the function that registers
them; at distance 1 the answer is exact.

## D. Tests

**S96. A stand-in that a test installs under a production name** is called by the production code when the test
runs: a curated `calls` with `dynamic=yes` and the attribute `when` naming the test. A's three stand.

## E. Completeness, block A

**S102. The `.prev` copies.** Five bodies keep the previous version of a case file beside it
(`agent/tools/case_server.py:487`, `agent/tools/orchestrate.py:666`, `agent/tools/panel.py:64` and `:876`,
`agent/tools/sections.py:743`); the read guard refuses them (`agent/tools/access.py:70`). They are artefacts the
code writes (O3) and have no node. **A** declares a pattern for them and writes the `writes` edges of the bodies
that make them.

**S103. Sections 9.6 and 9.8 of `agent/orchestration_cli_spec.md`.** They state behaviour row by row and have no
section-level `specifies`. **A** writes them for the rows that the code implements today, each with the spec's
line and the code's line; a row that describes the removed polish and final-review steps, or names a file the
code does not write, gets none and is listed in the report.

## Not ruled, recorded

- R §12, 6: a callee that returns content gives a carry walk and no flow walk. T §9, 7: four named cases of the
  self-test run on the blocks' own rows and are passed over, with a line that says so, when a block changes them.
  Both go into the auditors' brief.
- R §12, 9: 434 mechanical `calls` are resolved by name. The mechanical review of phase 3 samples them.
- T §9, 8 and 9; R §12, 7; A §8, 9: limits, stated in the notes and the spec.

## Who has work now: the closing round

Each of you: do your part below, run `build.py --check --block <B> --candidates` until your block shows 0 errors
and 0 open candidates, write a short report `process/round-1/convert/<B>-2b-close.md` (what changed, counts
before and after, the last check line, anything you could not settle), empty your scratch folder, and stop.
Nothing is countersigned. The limits of the charter (§11) stand as before.

| Block | Work |
|---|---|
| R | S84: remove the two `evaluate` edges onto the products folder. S99: the three class edges of `Optimizer` |
| T | S84: the heading. S94 and S97, each with a self-test case, compared on frozen sources before the copy goes live. The rows of `blocks/T/NOTES.md` that S91 and S92 touch |
| A | S102 and S103 |
| L | S101: the note of the node `ext:supabase` |
| W | nothing |

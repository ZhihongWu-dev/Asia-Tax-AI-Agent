> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Rulings on the close reports of step 2b (set 6, S104 to S113)". It records the state of the graph and the
> repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. The rulings it issued are kept, with the condition of each,
> in `sysgraph/process/LEDGER.md` (section Rulings); the amended `sysgraph/process/CHARTER.md` holds them and
> `sysgraph/sysgraph_spec.md` cites them by number. Current instead: the graph as the build makes it from the working
> tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Rulings on the close reports of step 2b (set 6, S104 to S113)

Supervisor, 2026-12-25, after reading `R-2b-close.md`, `A-2b-close.md`, `T-2b-close.md` and `L-2b-close.md` in full and
the code they cite (the lines are named with each ruling; I opened every one). They stand beside `RULINGS-2b.md` and
`RULINGS-2b-close.md`, are in force now, and go into the ledger and into the charter with amendment 4 at the 2b
boundary. Both supreme rules bind this file as they bind you: check what it says about your block against the
originals before you act on it. The section "L" (S110 to S113) was added when `L-2b-close.md` came in.

Two of them correct me. S108: the exclusion I wrote into S103 was too wide for one row. S112: the last sentence of
S84 lacked five words.

Work follows for **A** (S108, two edges: done at 18:07) and for **L** (S110, 27 edges to remove). R, T and W have
none.

## R

**S104. Taking loaded content by attribute (clause 1): two cases, both confirmed.**

- `getattr(obj, "name", default)` with a literal name is the attribute. Read: `optimization/tools/optimize.py:2367-2372`
  (`pred_row`: `p = getattr(self.rs, "predicates", {})`), `optimize.py:249` (`self.rs, self.lib, self.tool = self.q.rs,
  ...`), `rule/tools/eval.py:45` (`self.predicates = {p["key"]: p for p in read_csv(self.root / "predicate.csv")}`).
  `Optimizer.pred_row --reads--> file:rule/predicate.csv` stands.
- A test of whether the loaded content is there (its truth value, its length) is a taking; the note says so when the
  test is all the body does with it. It is the ground of S85: what the body answers depends on it. Read:
  `optimization/tools/mcp_server.py:124-131` (`"fx_loaded": bool(o.fx)`), `optimize.py:278-279` (`self.fx = jload(fx) if
  isinstance(fx, str) and fx else (fx or {})`). `State.validate_input --reads-->` the fx file stands.

Recorded, not ruled. The fx file that has a node is the example four example inputs name
(`optimization/examples/case001.json:113` and three more); in a case run the table is inline in the run input. R's
notes say for which runs the edges speak. The product files now stand at distance 3 from `move.csv` and
`predicate.csv` (R §4, 3): every step is true now; it goes into the auditors' brief.

## A

**S105. S102 as A built it is confirmed.**

- Four patterns, one per folder the copies lie in (`intake/`, `report/<run>/`, `report/<run>/blocks/`,
  `report/<run>/sections/`): a pattern id is a path, and the program hangs it under the nearest folder pattern
  (charter §4.3). My "a pattern" was loose.
- The `writes` sit at the body that names the copy, which is clause 1: the path a caller hands over names the file,
  not its copy. Read: `agent/tools/case_server.py:484-488`, `agent/tools/panel.py:58-66` and `:871-878`,
  `agent/tools/sections.py:740-744`, `agent/tools/orchestrate.py:665-667`.
- The three presence `reads` (`case_server.py:629` and the two like it) are S85.
- The four `governs` from `conv:case-read-allowlist` stand: the rule names the copies itself
  (`agent/case_mcp_spec.md:191`, `agent/tools/access.py:70-71`), which says more than the edge on the case folder.

**S106. An access that only serves the write of the same file is covered by the `writes` edge.** No `reads` is owed
for it: a test that the file is there or absent before it is written, the comparison of its present text with the
text about to be written (`panel.py:61`), the copy of the previous version that is kept beside it
(`case_server.py:487`, `panel.py:64` and `:876`, `sections.py:743`, `orchestrate.py:666`), the stat of the file just
written. None of them takes anything of the content for another purpose: the body would do the same with any bytes.
A `reads` that a block wrote for such an access stays true when its note says what the access is.

So the 17 pairs get no `reads` (A §5, 1). The copy is an artefact of its own and has its `writes` (S102). The limit,
for the spec: the graph has no carry walk from a file to its `.prev` copy; no placement of a `reads` gives one
without an edge at a helper for every file its callers hand it. That a copy is kept is said by the attribute
`prev_copy` of the file's pattern and by the label of the copy's pattern.

**S107. An edge at a helper that several callers share** (A §5, 2). `Case.write_with_prev` holds the `writes` onto
the copies of three folders, so `path --flow` finds a walk from the tool `write_intake` to the report copy, which
that tool never writes. Each edge of the walk is true; the walk is the graph's and knows no call site. The placement
stays (S105). The limit goes into the spec in general: a walk through a symbol that several callers use does not say
that each caller reaches each of its targets; the note of such an edge names the callers and their files, as A's do.

**S108. Row 294 of `agent/orchestration_cli_spec.md` (§9.6): my exclusion in S103 was too wide.** It was meant for a
row whose subject the code no longer has (the removed steps) and for a row that another row of the spec has replaced.
Row 294 describes the light intake review, and the code does it: `agent/tools/orchestrate.py:461-473` (`light_intake`:
"The change file for a light intake review ..."), `agent/tools/impact.py:360-377` (`intake_light`: the snapshot, the
same documents, the bound), the task text at `orchestrate.py:794-797`. Only the file name
(`log/review_changes-review_intake.md`, line 471, against the row's `log/intake_changes.md`) and the bound
(`LIGHT_LINES_MAX = 40`, `impact.py:13, 375`, against "at most 10 changed leaves") differ, and no other section
describes the two functions (A's sources hold no `specifies` onto either: checked). A stale detail is a defect of the
spec, not a reason to leave the code without its section.

- **A writes** `sec:agent/orchestration_cli_spec.md#9.6 --specifies--> sym:agent/tools/orchestrate.py::light_intake`
  and `--> sym:agent/tools/impact.py::intake_light`, each with the row's line first and the code's line after it; the
  note says where the code differs from the row. If the edge `#9.6 --> orchestrate.py::agent_node` does not name the
  task text of lines 794 to 797 yet, its note gains that line.
- Rows 311, 312 and 313 stay without an edge from `#9.8`: §9.12a replaces each (`agent/orchestration_cli_spec.md:361,
  362, 359`) and carries the edges. Rows 297 and 298 stay without one (§13 removed the steps).

Recorded, not ruled. A §5, 5: the 19 edges of S103 say what the code does, not that a case gets there (the baseline
is found by `review_final.md`, which no node writes: in the ledger since phase 1). A §5, 6 and the three edges met on
the way: as A wrote them.

## T

**S109. T's three changes beyond the letter are confirmed; S97 stays with the first quote.**

- The line `impact` prints beside a folder, and the docstring, in the words of S84 (a) and (b): S84 is about what is
  true of such an edge, wherever a tool prints it.
- The tail "the graph names no writer of it" where `brief` prints no list of writers: the ruled words would point at
  a list that is not there.
- The fourth named case of S78 rewritten for every producer of the products folder (it runs with 3 and fault M6
  fails it): a case that can never run again checks nothing.
- S97 chooses among the hits of the first quote and no more. The first quote is the edge's main evidence; for the
  35 edges whose first quote stands outside the symbol (an `exposes` at the command's entry, a `depends_on` at the
  line of `requirements.txt`) that place is the true one. Not built, not owed.

T's point 5 is taken up at the boundary: the charter is amended there (amendment 4), and T reads its notes against it
in phase 3.

## L

Added 2026-12-25 after `L-2b-close.md` (read in full, with `database/tools/pull.py:1-27, 226-337` and
`export/export.py:93-162`). L read sets 5 and 6 against its whole block and changed 60 edges more than the one note
it was asked for; all of it is listed in its report, and that is the right way to do it.

**S110. An option of a command is a switch, also when it carries names: the 27 `writes` at `pull.py::main` go.**
A value "by which the callee selects what it stores" (clause 3, S95) is data: it names the pieces of the material
that the artefact then holds, and the body computes it from that material or brings it in as part of it (the lines
`lane_prepare` computes from the draft, `agent/tools/reasons.py:254`; the rows of `doc.csv` that `build.py::main`
hands to `slice_all`). `--keep` and `--take` are not that. Read: `pull.py:333` (`main` splits the two options into
sets and hands them to `update`), `:229-243` (`update` finds by its own comparison which jurisdictions changed where,
and asks the sets only for one changed on both sides), `:255, 258` (the kit files, with the word
`tools`). They settle which version the callee keeps where it finds a difference itself: a value the callee only tests
in a condition (four conditions, lines 236, 239, 255 and 258), which S95 excludes.

Corrected at 18:31 after L's check (`L-2b-close.md`, section "After S110"): this paragraph first said that the options
are asked only for a conflict and that nothing depends on them in a run without one. That is inexact for
`--take tools`: line 255 tests it for every kit file whose copy here differs, changed on the remote or not (the
first item L reports under "Seen in the system"). The ruling does not rest on it.

- **L removes** the 27 `writes` whose source is `sym:database/tools/pull.py::main`. That the command runs `update`,
  which holds the writes, is said by `exposes` and `calls`.
- The 14 other clause-3 `writes` of block L stand as written, the two L calls thin included: in each the body brings
  in or builds material that the artefact stores, as it is or transformed (`upload.py::main` onto the snapshot's
  manifest: the kit files whose path, size and hash it lists; `build.py::main` onto the texts: the document rows).
  The ring review of phase 3 reads them like any other edge.

**S111. Where S106 ends: L's 13 `reads` of `update` onto the kit's files stand.** S106 covers an access whose result
only decides whether or how that same file is written. `pull.py:251` hashes the copy here of every kit path; for a
file changed here and on the remote the body stops before its first write (`:255-263, 271-274`, before `:279`), so the
bytes of one kit file decide whether the tables and every other file are written at all. That is an access of
clause 1 and the `reads` is owed. The 10 that L withdrew are rightly out: for a generated file and for the originals
and texts the hash only spares a write of the same bytes (`:255` `is_generated`, `:291` `same`).

**S112. The last sentence of S84 lacked five words** (L §3, 4). It reads: code that rewrites files which all have
nodes *and producing edges of their own* holds its edges at those nodes and none on the folder. Case (b) of the same
ruling says it already: the folder stands for files that have no node, or no producing edge of their own. The kit
files under `database/tools/`, `samples/` and `viewer/` have nodes and no other producer, and the code names none of
them: it writes whatever the manifest lists (`pull.py:279-280`). L's three folder edges of `update` stand; the edge
onto `dir:database/coverage/` is rightly gone (all six files there hold `update`'s own edges).

**S113. Confirmed as L drew them.**

- `Library.stamp` and `self.version` (L §3, 3): counts, digests and a time that the constructor computed are not
  loaded content (rows, a column, a key). No edge; the constructor holds the `reads`, and `calls` carries the walk.
- git (L §3, 5): `export/export.py:95-96` asks git for the last commit that touched two folders and whether they
  hold uncommitted changes. That is a question about the repository's records and state, answered by git; the body
  takes no content of the folders. No `reads` onto `dir:database/` or `dir:rule/`; the `invokes` edge onto `ext:git`
  says both questions. S98 is for a program that opens the artefact to take its content.
- The duck-typed object (L §3, 6): `slicers/ae.py::slice_doc --calls--> _Groups.groups` is curated from the function
  that brings the pair of objects into the helper and whose result depends on the callee; `_Heads.match` only makes
  the object.
- L §3, 8, the list of what holds no edge: each follows from S85, S95 or S106 as L says.

## Who has work now

| Block | Work |
|---|---|
| A | S108: the two `specifies` from `#9.6`. Done 18:07 (`A-2b-close.md`, section "After S108") |
| L | S110: remove the 27 `writes` at `pull.py::main`, and nothing else. Then `build.py --check --block L --candidates` until block L shows 0 errors and 0 open candidates; bring the counts of `blocks/L/NOTES.md` to the new state; add a section "After S110" at the end of `process/round-1/convert/L-2b-close.md` (the 27 keys removed, the counts before and after, the last check line); empty your scratch folder; stop. Nothing is countersigned |
| R, T, W | nothing |

> **Historical record.** A working paper of the system graph's construction, round 1, phase 3 (cross-review and
> countersigning): "Builder W, round 1, phase 3 (CROSS): report". It records the state of the graph and the repository
> on 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder W, round 1, phase 3 (CROSS): report

Snapshot for everything below: `sysgraph/out/`, `nodes=5448 edges=24884 errors=0 warnings=0 open_candidates=0
uncountersigned=868 unverified=0 hash=ca8d9b42f0667023` (`query.py stats`, 2026-12-25 18:48). Read before any
signature or review, from the files: `process/CHARTER.md` (609 lines, in full: lines 1 to 150 at 18:45, 150 to 609 at
18:46 to 18:48), `process/LEDGER.md` rows S77 to S114 (lines 217 to 289) and its list "Seen in the system" (291 to
352), `process/round-1/review/BRIEF-3.md` (in full), `blocks/T/NOTES.md` lines 60 to 239 (run, ids, how the mechanical
edges are resolved, candidate lists, what the build enforces, countersigning), `schema/edge_types.csv`, `roles.csv` and
`scope.csv` (in full), the rulings S103 and S108 as issued (`convert/RULINGS-2b-close.md:150-153`,
`RULINGS-2b-close-2.md:65-80`).

My sources were not changed in this phase (`ls -la --time-style=full-iso sysgraph/blocks/W/` at 18:48: `edges.jsonl`
12:43:28, `nodes.jsonl` 10:53:58, `NOTES.md` 13:05:05, as at the end of step 2b). Written in this phase:
`blocks/W/countersign.jsonl`, the findings files named below, this report.

**Takeover.** The builder that wrote sections (a) and (b) up to this point stopped on an API limit at about 19:54.
Its successor (from here on "I" means the successor) took over the block on the supervisor's
`review/TAKEOVER-3.md` (21:15), from these files: this report as it stood (19:33, sections (a) and (b) for block L),
`W_on_L.jsonl` (2 findings), `blocks/W/countersign.jsonl` (96 rows, 19:04:49), and the scratch folder
(`PROGRESS.md`, the samples `L_sample.txt`, `T_sample.txt`, `T_curated.txt`, scripts). Read again before going on:
`CHARTER.md` (609 lines, in full), `BRIEF-3.md` (in full), `TAKEOVER-3.md`, `blocks/T/NOTES.md` (headings and the
lines on runs and `cochanges`), `schema/scope.csv` and `roles.csv`, `LEDGER.md` rows S93 and "Seen in the system"
(lines 291 to 352, by search). The snapshot did not change: `query.py stats` at the takeover printed the line above
(`out/` written 18:32:13). What I checked of the predecessor's work, before relying on it, is said in each section
below; the parts I did myself are the review of block T (section (b2)), section (c), and the sections after it.
`build.py --check --block W` after my work: block W `errors 0, warnings 0, cut_to_sign 0`; summary line
`nodes=5452 edges=24893 errors=0 warnings=0 open_candidates=0 uncountersigned=6 unverified=0 hash=35f300dc49f8154f`
(the six are A's, as at 21:13).

## (a) Countersigning: 96 cut edges, 94 confirmed, 2 disputed

Source of the list: `query.py cut --block W --jsonl` (96 rows) and `query.py cut --block W` (the same with evidence),
joined with `out/cut.csv` (writer, signers) and `out/edges.csv` (type, note, evidence).

| Writer | Type | Edges | Confirmed | Disputed |
|---|---|---|---|---|
| A | `mirrors` | 23 | 23 | 0 |
| A | `specifies` | 22 | 20 | 2 |
| A | `reads` | 3 | 3 | 0 |
| A | `documents` | 2 | 2 | 0 |
| L | `mirrors` | 18 | 18 | 0 |
| L | `reads` | 3 | 3 | 0 |
| L | `documents` | 1 | 1 | 0 |
| R | `mirrors` | 11 | 11 | 0 |
| R | `reads` | 7 | 7 | 0 |
| T | `configures` | 2 | 2 | 0 |
| T | `mirrors` | 2 | 2 | 0 |
| T | `reads` | 2 | 2 | 0 |
| | | 96 | 94 | 2 |

Seven of the 96 need two signers (`out/cut.csv`, column `signers`): six of R onto `ext:supabase` (L and W) and one
of L onto `ext:qwen3-vl` (A and W); my row for each is in my file.

**How each kind was verified.** Every one of the 96 by hand: the writer's evidence lines opened in their file and read
in context, and my end opened (the code of the symbol, the line of the house rule, the section's lines, the file).
Each reason in `countersign.jsonl` names the lines opened. What makes an edge of each kind true, settled before the
rows:

- `mirrors` (54: 37 onto a house rule of mine, 14 onto a section of `goals.en.md` or `AGENTS.md`, 3 onto a file of
  mine; the count by end kinds over `out/nodes.csv`): the writer's sentence and the line my node rests on state the same
  rule or fact, wholly or for the part the edge names, so that a change of one means checking the other. For a
  section the quoted line must lie inside the section's lines; for a `conv` it must be a line my node itself cites.
  One program cross-check beside the reading (scratch script, the 54 `mirrors` edges): for 53 a quote of the edge
  stands on a line my node cites, inside my section, or in my file; the 54th
  (`file:optimization/examples/case001.json --mirrors--> file:case_end2end/facts.json`) carries evidence in R's
  file only, and I compared eight values of the two files by hand (date, amount, currency, holding, months, tax rate,
  effective rate, the FIE flag). For the two examples I also checked that no program writes them (`git grep` of the file names over
  the code: readers and test tables only), since a generated copy would be `generates`, not `mirrors`.
- `specifies` (22, all from sections of `agent/orchestration_cli_spec.md` onto the host): the quoted sentence lies
  in that section, states a behaviour, and the symbol is where the host does it (the lines are in each reason). A
  difference between what the row says and what the code does is a defect of the system and leaves the edge true
  (S108: "a stale detail is a defect of the spec, not a reason to leave the code without its section"); a row that
  another row of the spec has replaced gets no edge (S108). The second is the ground of the two disputes.
- `reads` onto `file:.env` (7): the symbol's own body opens the file or hands its path to a helper that takes the
  path as a parameter (§7, clause 1), and the path is the `.env` at the repository root (the constant behind
  `PROJECT`, `ROOT` or `folder` opened in each file). `.env` itself was not opened.
- `reads` onto `ext:supabase` (6 of R): by the paragraph of §7 on the remote library: the constructor builds the
  holder, itself or through an object it builds, on at least one path, keeps it as an attribute, and a method takes
  rows from that attribute; the attributes `when` and `through` are there. Opened for each class: the constructor,
  one method that takes rows, and `rule/tools/common.py:333-350`, `database/tools/dbsource.py:54-55, 66-72, 90-95`.
- `reads` of two tools of block T onto `.env.example` and `apps/web/package.json`: the body takes the content
  through `Files.lines` / `Files.text`, helpers that take the path (clause 1); `git ls-files` shows one file of each
  name in the universe.
- `documents` (3): the quoted passage lies in the section and says how the key or the model is used.
- `configures` (2, `.gitignore` onto two functions of the graph tools): the function's result depends on what git
  ignores (`git check-ignore`, `git ls-files -o --exclude-standard`), opened in `sg_text.py`, `sg_base.py`,
  `sg_universe.py`.

**The two disputes** (both `specifies` written by A, both from leads I gave in `convert/W.md:243`, before S103 and
S108 existed):

1. `sec:agent/orchestration_cli_spec.md#9.10 --specifies--> sym:apps/api/server.py::relay`. The edge rests on item 3
   of §9.10 (line 339: the `[Host]` message after `delivered` "must carry the client's messages received during the
   run (§9.7)"). §9.12a, line 360, replaces that design ("The host refuses client messages while a run is active
   (409)"); the code follows §9.12a (`apps/api/server.py:769-770, 947-948`), and the message `relay` builds (lines
   330 to 332) carries notices and no client message. Nothing in `relay` implements the item.
2. `sec:agent/orchestration_cli_spec.md#9.7 --specifies--> sym:apps/api/server.py::send_message`. The edge rests on
   the first bullet of §9.7 (line 302: feedback while a run is active is recorded "as usual"). The same row of §9.12a
   replaces it; `send_message` refuses at lines 769-770 before line 772 records anything. The other bullets of §9.7
   are not about this handler.

In both cases the replacing row carries the edge already (`#9.12a --specifies--> send_message`, confirmed), which
is the arrangement S108 states for rows 311 to 313 of §9.8. If A reads S108 as a ruling on §9.6 and §9.8 only, the
supervisor has to say whether its criterion holds for every section of that spec; I applied it as general.

After writing the file (19:04:49): `build.py --check --block W` at 19:05: block W `errors 0, warnings 0, cut_to_sign 0`; test
build into my scratch folder: `cut.csv` 156 confirmed, 2 disputed (these two), 710 unsigned (the other blocks were
still signing).

**Checked at the takeover.** The two disputes, from the originals: `agent/orchestration_cli_spec.md` lines 302, 339
and 360 and `apps/api/server.py` lines 326 to 333 and 763 to 773 say what is written above (the refusal is at lines
769-770, the message of `relay` carries notices and the stop, no client message). Both disputes stand as mine. The 94
confirmations were not reopened (the brief: "Do not redo it").

## (b) Ring review of block L (`database/`, `export/`)

**Checked at the takeover** (the predecessor's steps 1 to 5 below, before I relied on them): step 1 rows 7
(`build.py:2296-2310`, `write_status` called with the content `main` computed: clause 3), 25 (the statement at
`dbsource.py:114`) and 29 (`pull.py:200-206, 250-282`: `update` writes the kit's files, `database/.env` among the
generated ones); step 3 the dismissal `data:database/tools/pull.py:STATUS.md` (`pull.py:43, 155-192, 324-337`,
`blocks/L/dismissed.jsonl:28`, `blocks/L/NOTES.md:34`); step 4 `export/export.py` read again to the end (166 lines)
and every edge touching it listed from `out/edges.csv` (the reads of the eight library and four rule tables and of
`mapping.csv`, the writes and generates of the eight output patterns, the folder read for the manifest's hashes,
`git` as `invokes` and `depends_on`, the `mirrors` onto `param.csv`, the scope of `conv:export-stands-apart`): nothing
lacking, as the predecessor found; step 5 the seven calls it had judged by `via` alone, now against the code
(`build.py:500, 1050, 1743, 2115`; `merge.py:33, 36, 55, 75`; `owner.py:72-86`): `slice_cn` and `slice_my` hand the
functions over (S93), the others call through a module alias, a module global or a parameter, all true. The two
findings' conditions: `grep -n '#all'` over `database/tools/*.py` and `slicers/*.py` gives `build.py:1729` and
`th.py:24` only; the five labels at `dbsource.py:195-196` against `build.py:2318-2325`. Nothing of the predecessor's
section changed by these checks; its step 4, called partial in `PROGRESS.md` (19:22), was finished in this report
(19:33), and I took it as finished after the check of `export.py`.

Sizes, from the heads of the three sample outputs on the snapshot: 947 curated edges, 35 dismissals, 60 file roles.
Result: **2 findings, both minor**, in `review/W_on_L.jsonl` (W-R1-01, W-R1-02: two `mirrors` the graph lacks); no
wrong edge, no unsound dismissal, no wrong role, no curated call against S93 among the items read.

| Step | Items read | Wrong | Lacking |
|---|---|---|---|
| 1 curated sample (`sample --block L --source curated --n 30 --seed 3101`) | 30 edges | 0 | |
| 2 first ten rows of `S52-L.tsv` (39 rows) | 10 edges | 0 | |
| 3 `sample --block L --what dismissals --n 10 --seed 3103` | 10 of 35 | 0 | |
| 3 `sample --block L --what roles --n 10 --seed 3103` | 10 of 60 | 0 | |
| 4 five files read to the end (and eleven more, below) | 16 files | | 2 relations (`mirrors`) |
| 5 curated `calls` of the block (all 51; a scratch script over `out/edges.csv`) | 44 against the code, 7 by their `via` | 0 | |

**Step 1.** The 30 by type: `specifies` 10, `writes` 7, `reads` 4, `mirrors` 3, `calls` 2, `governs` 2, `documents`
1, `tests` 1. Every edge was checked at its evidence lines in the file, in context, and at the end it points to.
What was looked at beyond the quoted line: the three `writes` of clause 3 (rows 7, 17, 26: `build.py::main` onto
`STATUS.md`, `upload.py::main` onto `database/.pulled/`, `upload_jur` onto the snapshot's manifest) say "clause 3" in
their notes, and the content they build was followed to the writing callee (`build.py:2231-2305` to `write_status`,
line 2353; `upload.py:408-458`; `upload.py:560-623`); the two `calls` (rows 1, 20) start at the function that hands
the object or the function over (`my.py:60` hands `_SecHeads(b)` to `slice_sections`, which calls `regex.match(ln)`
at `build.py:922`; `build.py:1223` hands `in_title`, called at line 964), as S93 asks; the two cut edges onto
`agent/tools/doc_parse.py` (rows 2, 14) follow from `LEAD_EXTRA` (`upload.py:75, 173-175`) and from the kit loop of
`update` (`pull.py:245-280`); row 29 (`update` writes the collectors' `database/.env`) from `pull.py:204-205, 255-257,
280`; row 25 (`Remote.clause` reads the remote) has the statement in its own lines (`dbsource.py:114`). Row 18 is a
cut edge I had verified and signed in (a).

Not a finding, for the toolsmith's attention: the second quote of row 1, `m = regex.match(ln)`, stands on two lines
of `build.py` (375 in `pick_run`, 922 in `slice_sections`); the build prints the first, the note names the second.
The same in row 9 of the `S52` list (`raw = get(url, key, "kit/manifest.json")`: `pull.py:158` printed, 215 meant).
The edges are right; a reader who follows the printed line lands in the wrong function.

**Step 2.** The clause each of the ten symbols fulfils in its own body: row 1 `fetch.py::main` writes the originals:
clause 3 (it brings the bytes in and hands them to `save`, which writes at line 270; the note says so); row 2
`build.py::main` reads `superseded.csv`: clause 1 (the path handed to the reader at line 2254); row 3 `fetch.py::main`
reads `doc.csv`: clause 1 (line 357); rows 4 and 5 `build.py::main` reads the sets of originals and OCR texts: clause
1 (`f.read_bytes()` at line 2287 in its own loop); row 6 `test_mcp_server.py::main` reads `blocked.csv`: clause 1,
loaded content by attribute (`lib.blocked`, line 85); rows 7 and 8 `upload_all` reads and writes the remote: the
statements stand in its own lines (667; 732 to 745; the note of row 8 also names clause 3); row 9 `pull.py::update`
writes the snapshot's manifest: clause 3 (downloaded at line 215, handed to `write_snapshot` at 304; the note says
so); row 10 `Remote.clause`: the statement at line 114. No edge at a caller that only triggers.

**Step 3.** Dismissals: seven are originals of the slicer samples that `run_slicers.py` opens by name (lines 37, 55,
71, 108, 118, 120, 122 of that file), each accounted for by the edge
`file:database/samples/slicers-2026-10-23/run_slicers.py --reads--> pat:database/samples/<name>/<id>.<ext>`, which is
in the snapshot; `nocaller:` of the viewer's `Handler.log_message` is called by the standard library
(`http/server.py` of the `tax` environment, lines 505, 557, 572); `document.xml` is a member inside a `.docx`
(`build.py:236-240`; `git ls-files` has no file of that name). The tenth, `data:database/tools/pull.py:STATUS.md`,
says that `ROOT_NOTES` is used by the first pull only, which cannot run in this folder: true by `pull.py:43, 180`
(the only use) and `328, 334-337` (a folder that holds `database/doc.csv` is refused; `git ls-files database/doc.csv`
shows the file tracked, so every checkout holds it). I judge it a reason for no edge: the files `fresh` writes lie
in another folder and are no nodes of this graph. The rule behind it is L's own, though (`blocks/L/NOTES.md:34`,
"Not modelled"); see "Rulings" below. Roles: `build.py`, `merge.py`, `recite.py`, `dbsource.py` and
`viewer/index.html` (a page with one script block) `code`; `run_slicers.py` and `test_mcp_server.py` `test`;
`collection_task_sheet.en.md` `spec` (the task sheet is named in the role's definition); the samples' `README.md`
`doc`; `coverage/matrix.csv` `table` with `generated` (written by `coverage.py`).

To judge the seven dismissals and two roles I opened two files under `database/samples/`: `slicers-2026-10-23/
run_slicers.py` (131 lines, in full) and the first 8 lines of its `README.md`. They are the two files ruling S14
names ("Code and documents are never bulk"; the sample originals stay closed); the ruling was given to L, and I
used its reasoning for the same two files and nothing else there.

**Step 4.** The five files and why: `database/tools/pull.py` (341 lines: the tool with the most rulings, and the last
station of path 7 of charter §9.1); `database/tools/dbsource.py` (226: the reader every layer passes in Supabase
mode); `database/tools/mcp_server.py` (312: the `tax-db` server, O5); `export/export.py` (166: the only code of
`export/`, with no spec and no test to catch a missing relation); `database/database_mcp_spec.en.md` (67: a spec
whose `specifies` edges are written per section and per tool). To compare what these files hand to each other I also
read to the end `upload.py` (768; read, never run), `fetch.py` (410; read, never run), `find.py` (142),
`test_mcp_server.py` (109), the slicer files `my.py` (141), `ae.py` (46), `in.py` (17), `th.py` (26), `_template.py`
(27), `kit_root/AGENTS.md` (59) and `export/README.md` (35); of `build.py` (2357) the lines 108-130, 228-242,
352-380, 913-970, 1205-1240, 1640-1665, 1718-1731, 1838-1856, 2180-2357; of `database_spec.en.md` (617) the lines
205-216, 259-287, 370-392, 453-481.

Relations seen in the five files and asked of the graph (`query.py brief` for `dbsource.py` and `mcp_server.py`;
for the others every edge touching the file, its symbols, sections, command and tools, by a scratch script over
`out/edges.csv`): the reads and writes of the tables, the three sets of originals and texts, the snapshot
`database/.pulled/` and its manifest, the collectors' `.env` pattern and the environment keys; the statement edges
onto `ext:supabase` at the symbols that hold the statements (`Remote.rows`, `clause`, `count`, `digest`, `meta`,
`object`; `pull.py::get` for the bucket; `Remote.clauses` passes a table's name to `rows` and holds none, rightly) and the class edge `Library --reads--> ext:supabase`; the twelve tools of
`build_server` with `exposes`, `offers`, `specifies` from the spec's table and `tests` from the test; the dynamic
imports (the slicers by `load_slicers`, the kit's `owner.py` executed by `load_owner`) and the calls through them;
`export.py`'s reads of the library tables and of `rule/` (cut edges), its mapping table and its output pattern; the
`mirrors` between `pull.py` and `upload.py` (four functions and the constants), `dbsource.py` and `upload.py`,
`fetch.py` and `build.py`. All present. **The graph lacks two:**

1. `slicers/th.py::slice_doc` repeats by hand the whole-document clause of the shared slicer (`th.py:24` against
   `build.py:1729`; the docstring says "as the shared slicer would"); no `mirrors` (W-R1-01).
2. `dbsource.py::Remote.status` repeats five row labels of the first table of `STATUS.md` that
   `build.py::write_status` writes (`dbsource.py:195-196` against `build.py:2318-2325`); no `mirrors` (W-R1-02).

`pull.py::fresh` (lines 157 to 191) has no `reads` or `writes` in the graph, only seven mechanical `calls`. That is
L's stated decision and, by the reasoning under step 3, not a missing relation; it is listed under "Rulings".

**Step 5.** All 51 curated `calls` of the block were listed. 44 were checked against the code in files read to the
end or at the lines named above: `mcp_server.py` 7, `pull.py` 6, `my.py` 8, `upload.py` 8, `run_slicers.py` 3, the
viewer's `main` onto `Handler` 1 (`viewer/server.py:168`), `ae.py` 4, `in.py` 1, `_template.py` 1, and of `build.py`
`slice_in` 1 and `slice_doc` onto the four own slicers 4 (line 1658). The other 7 (`build.py`: `pair_gaps`,
`slice_cn`, `slice_my`; `merge.py` 2; `owner.py` 2) were judged by their attribute `via` alone, which for each
hand-over names the handing function as the source. None starts at a helper that calls what it is given.


**Rulings (block L).** One question, no row waits on it. `pull.py::fresh` (lines 157 to 191) writes the kit, the
originals listed in `files.csv`, the four `ROOT_NOTES` and the snapshot into `<folder>/database/`, and `main` refuses
it wherever `database/doc.csv` exists (lines 328, 334-337); `git ls-files database/doc.csv` shows the file tracked,
so in this repository `fresh` can write nothing that is a node. L leaves it out of the graph (`blocks/L/NOTES.md:34`,
"Not modelled") and dismisses the candidate `STATUS.md` with that reason. I judged the dismissal sound under the
charter as written (the files `fresh` writes lie in another folder and are no nodes), but O3 says "every data
artefact a code file reads or writes": if the supervisor reads that as the artefacts by kind, whatever folder they
land in, `fresh` owes `writes` onto the library's patterns and the dismissal is unsound. Not filed as a finding.

## (b2) Review of block T (`sysgraph/`), by S77

Done by me: the predecessor had drawn the curated sample (`T_sample.txt`, the same 30 rows the command prints again)
and listed T's 239 curated edges (`T_curated.txt`), with no verdict recorded on any of them; its last scripts
(`schema_acc.py`, `typelits.py`, `namelits.py`, `lits.py`) list the tools' accesses to the schema tables, with no
result written. I did every step anew on the snapshot, with the brief's seeds. Sizes from the heads of the outputs:
239 curated edges, 19 dismissals, 57 file roles, 1,934 mechanical edges. Result: **2 findings, both minor**, in
`review/W_on_T.jsonl`: W-R1-03 (curated layer: a folder edge the graph lacks), W-R1-04 (mechanical layer: one call
attributed to the module).

| Step | Items read | Wrong | Lacking |
|---|---|---|---|
| 1 `sample --block T --source curated --n 30 --seed 3101` | 30 edges | 0 | |
| 2 the first ten rows of `S52-T.tsv` (11 rows; I read all 11) | 11 edges | 0 | |
| 3 `sample --block T --what dismissals --n 10 --seed 3103` | 10 of 19 | 0 | |
| 3 `sample --block T --what roles --n 10 --seed 3103` | 10 of 57 | 0 | |
| 4 three tool files read to the end (and a fourth, short one) | 4 files | | 0 in them; 1 seen beside them (W-R1-03) |
| 5 curated `calls` of the block (all 49, `out/edges.csv`) | 49 | 0 | |
| mech `sample --block T --source mech --n 20 --seed 3102` | 20 edges | 0 | |
| mech the first 20 rows of `BYNAME-T.tsv` (249 rows) | 20 calls | 0 | |
| mech what the extractor mis-resolves (an `ast` scan, below) | 1 | 1 (W-R1-04) | |

**Step 1.** By type: `reads` 13, `calls` 4, `exposes` 4, `checks` 4, `tests` 2, `writes` 1, `configures` 1,
`documents` 1. Each was checked at its evidence lines in context and at its end. The `reads` of the loaders
(`load_sets`, `load_local`, `load_attrs`, `load_nodes`; rows 5, 14, 22) name the file for `read_jsonl`
(`sg_base.py:347-369`, which takes block and name as parameters and opens `BLOCKS / block / name`): clause 1, the
path handed to a helper that takes it. The `reads` onto the schema tables through the schema object (rows 13, 17,
18, 26, 30) take loaded content by attribute (`g.schema.types`, `.roles`, `.scope`, `self.dims`) or name the table
for `Schema.table`/`rows` (`sg_base.py:122-158`). The law tables (rows 1, 6, 29) are named for `sg_law.rows`, which
reads through the guarded cache (`sg_law.py:26-28`). Rows 21 and 24 (`World.__init__` reads `dir:sysgraph/schema/`
and `dir:sysgraph/blocks/`): `shutil.copytree` of the real folders when no origin is given (`selftest.py:469-472`),
the folder taken as a whole. Row 28 (`codes_of_tools` reads `dir:sysgraph/tools/`): every `*.py` of the folder is
parsed (`selftest.py:1606-1607`). Row 2 (`sg_out.write` writes `out/edges.csv`): `write_text` at line 95 on the
names of `OWN_TABLES`. Row 3 (`query.py::stats` reads `out/candidates.csv`): the name handed to `Snapshot.table`
(`query.py:119-120`). Rows 4 and 25 (`cmd:sysgraph/tools/build.py --checks-->` two of L's source files): the
docstring states the validation (`build.py:2`) and the loaders open the files (`sg_universe.py:40`,
`sg_cand.py:636`). Rows 8, 11, 19, 27 (`exposes`): `main` declares the subcommands (`query.py:686`) and dispatches
(`query.py:709-714`); `build.py::main` parses the options and is handed to `run_main` (`build.py:79-112`). Row 9
(`.gitignore configures drop_existing`): the result depends on `git_ignored` (`sg_text.py:526-532`,
`sg_base.py:76-80`). Row 10: `NOTES.md:77` lies in the section `## Run` (line 64) and documents the command. Rows 12
and 15: the self-test calls `sg_scope.unkept` (`selftest.py:945`) and `sg_law.load` (line 1484). The four `calls`
(rows 7, 16, 20, 23) are curated `dynamic=yes`: `make_world` calls each part through the loop variable
(`selftest.py:832-833`), `load_sets` and `load_local` hand the row function to `guard` (S93). Not a finding, for the
toolsmith: `selftest.py::schema_with` and `contract_cases` hold `reads` both onto `dir:sysgraph/schema/` and onto
`file:sysgraph/schema/edge_types.csv`; the folder edge applies to the file already (§4.1), and the file edge says, in
its note, that the body reads the copy of that table; both are true, the second is redundant for the walks.

**Step 2.** The clause each body fulfils: row 1 `schema_with` and row 5 `contract_cases` read the copy of
`edge_types.csv` in their own lines (`selftest.py:1234`; `fatal` at lines 1584-1594 and the lambdas of its two cases at 1598-1599):
clause 1 on the real table's content just copied; rows 2, 3, 4, 10 (`check_mechanical:368`, `extract:834`,
`one_node:167`, `edge_problem:263`) take `g.schema.types` or `g.schema.kinds`/`.curated` by attribute, also as a test
of presence (clause 1, loaded content); row 6 `make_tree:129-130` takes `g.schema.blocks` and `.block_names`; row 7
`sg_law.load:84` hands the path `JUR` to `rows` (clause 1); row 8 `Walk.flow_steps:259` takes `self.types`, which
`Walk.__init__` sets from `schema.types` (`sg_walk.py:37`); row 9 `Schema.__init__:122` names `dims.csv` for
`Schema.table`; row 11 `sg_out.relation:420` takes `g.schema.types`. No edge at a caller that only triggers.

**Step 3.** Dismissals: five members of `SOURCES` (`sg_base.py:25`; used by `later_source`, `sg_universe.py:172`,
and by the self-test, `selftest.py:57`) and two of `OWN_TABLES`/`OWN_OUTPUTS` (`sg_base.py:36-39`; the writes are
`sg_out.write`'s, and `cmd:sysgraph/tools/build.py generates` both, by `out/edges.csv`): names, nothing opened at the
place; `_spec.zh.md` a suffix (`sg_text.py:542`); `package.json` a path computed by `path_of_id`
(`sg_base.py:339-342`; the file is read by `sg_cand.py::npm_scripts`, whose `reads` onto `apps/web/package.json` is in
the snapshot); `source.json` a violation code (`sg_base.py:363`). All ten sound. Roles by `schema/roles.csv`: six
block source files (`*.jsonl`) `table`; `out/nodes.csv` `table` with `generated=yes`; `sg_out.py` `code`;
`selftest.py` `test`; `schema/node_kinds.csv` `schema`. All ten right.

**Step 4.** The files and why: `sg_base.py` (398 lines: imported by every tool; the schema reader, the guarded file
access, the source reader and the two git calls); `sg_universe.py` (213: the universe, the sets, the local files and
the roles, i.e. gate G2, and the one place that reads three kinds of block source); `sg_law.py` (166: the only tool
that reads the library and rule tables, eight cut edges); and `sg_scope.py` (57: the scope rules, which section (c)
also reviews). Each read to the end; every edge touching the file and its symbols listed from `out/edges.csv` (a
scratch script). Relations seen and found in the graph: the seven schema tables read by `Schema.__init__` and the
three checked by `Schema.check`; the attribute readers (`block_of`, `ends_ok`, `Graph.edge`, `add_set`, `set_attrs`,
`make_tree`, `rules`, `bind`); `git` and `git_ignored` with `invokes` and `depends_on` onto `ext:git`;
`.gitignore configures list_universe`; the loaders' `reads` onto every existing source file of the blocks (`sets` and
`local_files` exist for L and W only, as on disk); the dynamic `calls` through `guard` and `bind --calls-->
Nearest.of` (the object `sg_curated.py:36` hands over; `bind` has that one caller, so S93 does not move it); the
`mirrors` of `SECRET`/`CLOSED` onto `.gitignore`, of `ID_PATH_KINDS` onto `node_kinds.csv`, of the role name `secret`
onto `roles.csv`; `sg_law`'s seven tables at `load`, the jurisdictions at `Law.__init__`, `rule_test.csv` at
`golden_tests`; the self-test's `tests` onto each of the four files. What I judged needs no edge: `COLUMNS`, `VALUES`
and `BLOCK_IDS` restate the schema's columns, values and blocks, but `Schema.rows` and `Schema.check` hold them
against the tables and report a difference (`sg_base.py:145-147, 160-174`), so they are not kept by hand;
`NEVER_IN_SET` and `SOURCES` restate the charter, which lies outside the graph. **Lacking in the four files: none.**
Seen beside them, while checking row 2 of step 1: `sg_out.write` creates `sysgraph/out` and deletes the files in it
that no output names (`sg_out.py:88-93`), and the graph has no edge onto `dir:sysgraph/out/` (W-R1-03).

**Step 5.** The 49 curated `calls` of block T (scratch script over `out/edges.csv`; T's rows carry no `via`, so each
was judged at its line): 3 from the files that hand `main` to `run_main` (`build.py:112`, `query.py:718`,
`selftest.py:1678`), 8 from `query.py::main` and 8 from `selftest.py::asked` dispatching through a table of commands,
3 from `query.py::path` (line 500), 9 from `make_world` through its loop, 8 from six loaders and `settle` that hand the row
function to `guard` (`sg_curated.py:162, 288, 383`; `sg_universe.py:42, 93, 161`; `sg_cand.py::settle:638` picks
`dismiss` or `explain` and hands it on), `World.pointed` (its nested `with_files` calls the real `list_universe` kept
under the local name `list_real`, `selftest.py:506-511`), `contract_cases` (`sig = sg_curated.sig_of`, line 1577),
and 8 calls through objects (`bind`, `code_units` 2, `Resolver.member`, `Resolver.run`, `PyFile.run`, `collect`,
`env_makers`). Lines opened for
the first 41; the 8 through objects judged at the line and its assignment. None starts at a helper that calls
whatever it is given.

**Mechanical sample** (20 of 1,934): 8 `calls`, 6 `contains`, 4 `refers_to` (one from a section), 1 `imports`,
1 `governs`. Each opened at the recorded place: the calls at their lines (`query.py:560`, a module function
`reason` at line 353; `selftest.py:1237`; `sg_universe.py:141`; `sg_law.py:84` with 11 calls of `rows` in `load`;
`sg_curated.py:215, 383`; `sg_universe.py:159`; `selftest.py:1640`, `Walk(...)`); the `contains` against the class
ranges (`PyMod` 54 to 367 holds `syspath_call` at 241; `World.want` at 484 in `World` from 465; `producer_queries`
at 1069; `Resolver` at 423); the section of `R/NOTES.md:26` (`## Stores`, line 22) and `optimize.py` the only file of
that name in the universe; `scope.csv:9` the binding of `AuthPage.tsx`; `sg_law.py` lines 3, 4, 35 for the three
path mentions. All 20 right.

**`BYNAME-T.tsv`, rows 1 to 20.** For each the receiver at the line and what states its class: an annotation of the
parameter (`w: World` in `signatures`, `dismissals`, `sets_and_locals`; `specs: Specs` in `qualifier`; `g: Graph`
in `typescript`, `check_targets`, `find_quote`, `sg_history.load`, `sg_law.load`; `parts: Parts` in `scope`;
`near: Nearest` in `edge_problem`; `walk: Walk` in `relation`), or an attribute set from a constructor
(`self.g = g` with `g: Graph` in `Law.__init__`; `Snapshot.walk = Walk(...)`, `query.py:115`, for `inner`, `up`,
`flow_path`, `notified`; `Graph.schema` and `Graph.files` set in `Graph.__init__`, `sg_base.py:252-254`). Each method
exists in that class (`World.edge` 496, `World.row` 488, `Specs.outside` 235, `Parts.bound` 294, `Walk.up` 52,
`inner` 61, `notified` 222, `components` 231, `Nearest.of` 240, `Files.text` 213). All 20 right.

**What the extractor mis-resolves** (my own search, beside the samples): a call inside a parameter default. An `ast`
scan of every `.py` of the universe for calls inside the defaults of a function or a lambda finds three: two calls of
the builtin `frozenset()` (no edge) and `database/tools/find.py:69`, where the extractor writes `file:database/tools/
find.py --calls--> find.py::squash` although the lambda runs inside `search` (W-R1-04). One instance, not systematic.

## (c) Mechanical review of block W, and the scope rows

| Step | Items read | Wrong |
|---|---|---|
| `sample --block W --source mech --n 20 --seed 3102` | 20 edges | 0 |
| `BYNAME-W.tsv` (4 rows, all) | 4 calls | 0 |
| what the extractor misses on my turf | see below | 0 |
| `schema/scope.csv`, the 13 targets that are block W's nodes | 13 rows | 0, and no node missing |

**Sample.** By type: `calls` 8, `imports` 3, `cochanges` 3, `contains` 3, `refers_to` 3. The calls at their lines
in `apps/api/server.py` (445 `client_text`, imported from `feed`, line 34; 773 `Turn`, a function at 149; 970 and
269 `orch.info`/`orch.scrub`, where `orch` is `agent/tools/orchestrate.py`, put on `sys.path` at line 31 and
imported at 32, both functions defined there, lines 372 and 192; 330 `load` twice; 614; 664; 768; each line inside
the function the edge starts from); the imports at their lines (`Conversation.tsx:10`, `CountryPage.tsx:3`,
`TaxAtlas.tsx:5`); `README.md:18` in `## Run` mentions `.env` (twice: count 2); `deploy_guide.en.md:110` lies in
`### 4.` (lines 77 to 124) and `agent/retrieval_settings.json` exists; `SearchView.tsx:10` names
`optimization/tools/optimize.py`; the three `contains` on disk. One `cochanges` recounted:
`git log --no-merges --no-renames` gives 11 commits that changed both `apps/web/src/api.ts` and
`apps/web/src/hooks/useWorkspace.ts`, the edge's `commits=11` (the rule: `sg_history.py:1-31`).

**`BYNAME-W.tsv`.** All four are `self.tail.read()` in `CodexTurn.poll` (186), `CodexTurn.payload` (212),
`ClaudeTurn.poll` (256) and `ClaudeTurn.outcome` (268); `self.tail = Tail(...)` in each class's constructor (lines
181 and 251, inside `CodexTurn` 154-229 and `ClaudeTurn` 230-), and `Tail.read` is the method (`feed.py:53, 60`).
Right.

**Missed on my turf.** I compared the `orch.X(` calls in `server.py` (14 names) with the resolved `calls` onto
`agent/tools/orchestrate.py` (15 targets): every name is resolved. The four route handlers that hand an `atlas`
function to `atlas_call` (`server.py:1008-1027`) and the module-level `atlas.warm()` (line 1030, a `calls` from the
file, rightly: it runs at import). Nothing missing found.

**Scope rows.** The 13 targets that bind block W's nodes (5 of `scope.cloud-deployment`, 8 of `scope.accounts`;
blocks from `out/nodes.csv`) each are a node and are what their rule names. Missing nodes looked for: the files
named for the cloud or for accounts (`git ls-files -co --exclude-standard` filtered for render, docker, deploy,
auth, cloud, login, signup: `deploy_guide.en.md`, `AuthPage.tsx`, `apps/web/src/auth.tsx`, `apps/web/src/auth.css`,
and `agent/tools/render_pdf.py`, which is the PDF renderer). `auth.tsx` is the gate every local session passes
(`main.tsx:4`; it asks `/auth/session`, line 41, which the local host answers signed in, `server.py:631-633`), with
the e-mail callback inside it (lines 21 to 40): the file is kept, its callback part is the route
`api:POST /api/auth/callback` already bound. `auth.css` styles the sign-in page and also the sidebar, the account
row and the case list (`.sidebar`, `.account-row`, `.case-item`, `.authenticated-shell`), so it is kept. The route
`GET /api/auth/session` is on the local path. `.env.example` names one cloud-only key, `site_url` (line 19), bound;
`render.yaml`, which that line names, is no file of the universe. **No finding; no `W_on_S.jsonl` was written.**

## Own block (W)

Nothing found wrong in block W's sources in this phase: the mechanical sample and the four calls resolved by name
are right, the scope targets complete. My sources were not changed (`blocks/W/` timestamps as at the head of this
report). The two disputes of (a) are A's edges.

## Rulings that seem wrong or unclear

- S93 and objects handed over. The ruling speaks of "a function that is handed over". Block L applies it also to "a
  duck-typed object that is handed to a helper" (`blocks/L/NOTES.md:28`), block T writes `bind --calls-->
  Nearest.of` at the function that receives the object (one caller, a fixed method). Both are true by the code here;
  if the supervisor wants one reading for every block, it is the place for a sentence in the spec.
- O3 and code that writes artefacts outside this checkout (`pull.py::fresh`), see "Rulings (block L)" above.

## Files read in this phase by me (in full unless lines are given)

`sysgraph/process/CHARTER.md`, `review/BRIEF-3.md`, `review/TAKEOVER-3.md`, `review/W.md`, `review/W_on_L.jsonl`,
`review/BYNAME-W.tsv`, `review/S52-T.tsv`, `BYNAME-T.tsv` (rows 1-21), `schema/scope.csv`, `schema/roles.csv`;
`sysgraph/tools/sg_base.py`, `sg_universe.py`, `sg_law.py`, `sg_scope.py`; parts of `sg_out.py` (70-100, 410-425),
`query.py` (105-125, 650-718), `selftest.py` (466-515, 826-836, 940-947, 1226-1240, 1580-1592, 1600-1618),
`sg_curated.py` (155-176, 232-244, 255-268, 362-372), `sg_python.py` (826-840), `sg_walk.py` (34-48, 250-268),
`sg_text.py` (526-536), `sg_cand.py` (630-638), `build.py` (1-6, 76-112), `sg_history.py`; `blocks/T/NOTES.md`
(headings, 70-80, 170-173), `blocks/L/NOTES.md` (28-36), `blocks/L/dismissed.jsonl` (row 28), `blocks/T/
dismissed.jsonl` (6 rows); `export/export.py`; parts of `database/tools/build.py`, `pull.py`, `find.py` (55-75),
`dbsource.py` (97-104), `mcp_server.py` (48-80, 129-132, 234), `merge.py`, `owner.py`, `database_mcp_spec.en.md`
(36, 57), `database_spec.en.md` (380-384); `apps/api/server.py` (24-33, 145-270 by lines, 326-333, 445-455,
625-650, 763-773, 964-1032), `apps/api/feed.py` (53-60), `apps/web/src/auth.tsx`, `auth.css` (head and selectors),
`.env.example`, `README.md` (headings, 18), `deploy_guide.en.md` (headings, 110), `agent/orchestration_cli_spec.md`
(302, 339, 360, 450).

## Unverified

- The `small_commits` count of the recounted `cochanges` edge (only `commits` was recounted).
- The 94 confirmations of (a): taken over as signed, not reopened (the brief and the takeover say not to redo them).
- A lead of the predecessor's `PROGRESS.md`: the host asks for "up to two rewrites" of a long note
  (`agent/orchestration_cli_spec.md:450`) while `card_turn` asks for one ("one rewrite for length only",
  `apps/api/server.py:451`). I did not read the rest of `card_turn` and the delivered relay, so whether they disagree
  is not verified; not listed below.

## Seen in the system

- `database/tools/mcp_server.py:8` (the docstring) and `database/database_mcp_spec.en.md:57` say that in Supabase
  mode "blocked is empty"; the code reads it from the bucket: `Library.__init__` takes every table through
  `self.remote.rows` (`mcp_server.py:51, 59`) and `Remote.rows("blocked")` reads `blocked.csv` from the bucket, empty
  only when an older upload lacks it (`dbsource.py:99-103`). Not in `LEDGER.md`'s list (searched for "blocked").
- Two leads of the predecessor are in `LEDGER.md` already (lines 300 and 301: the logging of `find` and "FastMCP").

## Schema proposals

None.

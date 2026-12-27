> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder L, round 1, step 2b: block L brought to amendment 3". It records the state of the graph and the repository
> on 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder L, round 1, step 2b: block L brought to amendment 3

2026-12-25, 12:27 to 14:10, HEAD `6231c76` (branch `ui-shell`). Brief: `process/round-1/convert/BRIEF-2b.md`, parts
"For everyone" and "L" (the other parts read too), and the rulings of this step,
`process/round-1/convert/RULINGS-2b.md` (S78 to S83, read to the end when your message came; the same rows in set 4
of the ledger read afterwards). T's tools changed twice while I worked. At 13:31:29 (`query.py`, `sg_walk.py`,
`sg_cand.py` and eight more; `build.py` stayed at 09:45:20): since then they hold the `nocaller` list (S71), S59 and
S55. At 13:51:30 (`query.py`, `sg_walk.py`, `sg_out.py`, `selftest.py`): since then `brief` and `impact` show a
folder's producing edges apart (S78). Every walk below is from my last test build (14:03:53, on those tools); where a
number comes from an earlier build, its time stands beside it. §15 is new: what I did under S78. Nothing is
countersigned.

## 1. What changed, in numbers

| file of `sysgraph/blocks/L/` | before | after | what |
|---|---|---|---|
| `edges.jsonl` | 907 | 914 | 3 removed (`reads` 2, `writes` 1), 10 added (`reads` 3, `writes` 7), 119 changed in place |
| `dismissed.jsonl` | 38 | 41 | 3 `nocaller:` dismissals |
| `nodes.jsonl`, `local_files.jsonl`, `file_attrs.jsonl`, `sets.jsonl` | 96, 31, 60, 3 | the same | untouched |
| `NOTES.md` | 45 lines | 43 lines | the placement rule, path 7, the folder rule of S78, the declined proposal |

Where the counts come from: lines of the files, and a script that compares them with the copy I took at 12:27 before
the first change (edges by src, type and dst; the others by id or by whole row). The 119 changed edges: 75 `mirrors`
gained the attribute `what` and nothing else; 44 others (29 `reads`, 5 `writes`, 2 `calls`, 1 `depends_on`,
7 `generates`), of which 31 in the note only, 12 in the evidence list as well (one of these, `Remote.rows`, also in its
attributes) and 1 in an attribute and the note (`Remote.object`). All 914 edges and 96 nodes are `verified`; every edge
has a note, every dismissal a reason (counted by the same script).

Removed:

- `sym:database/tools/mcp_server.py::Library.absent --reads--> file:database/decision.csv` (S52 row 11)
- `sym:database/tools/mcp_server.py::Library.params_for --reads--> file:database/decision.csv` (S52 row 12)
- `sym:database/tools/upload.py::generated_files --writes--> pat:database/.env` (not on the list, the same kind: §3)

Added:

- `sym:database/tools/upload.py::main --writes--> ext:supabase` (the brief's item 2, clause 3: §4)
- `sym:database/tools/upload.py::upload_jur --reads--> env:database_url` and
  `sym:database/tools/upload.py::upload_all --reads--> env:database_url` (two reads my sources lacked: §3)
- `sym:database/tools/mcp_server.py::Library --reads--> ext:supabase` (clause 4; not asked for by the brief, confirmed
  by ruling S82: §5)
- `sym:database/tools/pull.py::update --writes--> file:database/coverage/<name>` for `matrix.csv`, `overview.xlsx`,
  `pairs.csv`, `sources.csv`, `watch.csv` and `watch.md` (six edges, ruling S78: §15)

## 2. S52: the 20 rows of `S52-L.tsv`

Method: for each row I opened the body of the source symbol in the original and looked for the line that performs the
access. **18 stay, 2 are removed, none is re-aimed, no `calls` had to be written.** All 18 stay by clause 1; rows 19
and 20 also hand down content (clause 3), and their notes say both. Every note of the 18 now names the clause and the
line. The script that wrote the notes refused to run unless each line it cites holds the text it claims.

| # | source symbol | edge | callee the list names (depth) | decision | the access in the symbol's own body |
|---|---|---|---|---|---|
| 1 | `build.py::main` | reads `superseded.csv` | `drop_superseded` (2) | stays, clause 1 | line 2254 hands `ROOT / "superseded.csv"` to `read_csv(path)` (def line 101), a helper for any path |
| 2 | `build.py::main` | reads `set:database/ocr/**` | `ocr_pages` (3) | stays, clause 1 | its own `b = f.read_bytes()`, line 2287, over the folders `raw`, `ocr`, `text` (line 2284), for the hashes of `files.csv` |
| 3 | `build.py::main` | reads `set:database/raw/**` | `check_docs` (1) | stays, clause 1 | the same lines |
| 4 | `build.py::slice_all` | reads `set:database/raw/**` | `slice_doc` (1) | stays, clause 1 | lines 2169 to 2171 hand `ROOT / r["file"]` to `real_kind(path, ext)` (def line 128) and to `soffice_convert` |
| 5 | `build.py::to_text` | reads `set:database/raw/**` | `ocr_pages` (1) | stays, clause 1 | `path = ROOT / row["file"]` (line 278); its own reads at lines 282, 293, 320; the path handed to `pdf_pages`, `is_xfa`, `xfa_text` (lines 285 to 288) |
| 6 | `dbsource.py::Remote.clause` | reads `ext:supabase` | `Remote.meta` (2) | stays, clause 1 | its own SELECT, line 114 (one clause row), handed to `Remote.query` |
| 7 | `dbsource.py::Remote.digest` | reads `ext:supabase` | `Remote.meta` (3) | stays, clause 1 | its own SELECT, lines 186 to 188 (a digest the remote computes) |
| 8 | `dbsource.py::Remote.rows` | reads `ext:supabase` | `Remote.object` (1) | stays, clause 1 | its own SELECT, line 95 (a whole table); the two bucket files are `Remote.object`'s edge (§3) |
| 9 | `fetch.py::main` | reads `doc.csv` | `save` (1) | stays, clause 1 | line 357 hands `ROOT / "doc.csv"` to `read_rows(path)` (def line 202) |
| 10 | `mcp_server.py::Library.__init__` | reads `clause.csv` | `Library._load_clauses` (1) | stays, clause 1 | line 67 hands the path to `sha16(path)` (def line 37) for the version stamp |
| 11 | `mcp_server.py::Library.absent` | reads `decision.csv` | `Library._absent` (1) | **removed** | lines 181 to 184 only call `self._absent(jur, slot)` and return what it took |
| 12 | `mcp_server.py::Library.params_for` | reads `decision.csv` | `Library._absent` (1) | **removed** | line 176 only calls `self._absent(jur, slot)`; its own edge onto `param.csv` (line 172) stays |
| 13 | `ocr.py::main` | reads `set:database/raw/**` | `ocr_doc` (1) | stays, clause 1 | lines 99 to 101: `p = ROOT / r["file"]`, its own `p.exists()`, the path handed to `build.real_kind` and `build.pdf_pages` |
| 14 | `pull.py::main` | reads `doc.csv` | `update` (1) | stays, clause 1 | its own existence test, line 328 (attribute `what`: existence only) |
| 15 | `upload.py::main` | reads `env:database_url` | `generated_files` (2) | stays, clause 1 | line 429 hands the key's name to `fetch.secret(name)` (def line 239), a helper for any key |
| 16 | `upload.py::main` | reads `env:supabase_key` | `generated_files` (2) | stays, clause 1 | line 430, the same |
| 17 | `upload.py::main` | reads `env:supabase_url` | `generated_files` (2) | stays, clause 1 | line 430, the same |
| 18 | `upload.py::upload_all` | reads `ext:supabase` | `remote_columns` (1) | stays, clause 1 | its own SELECT on its own cursor, lines 667 and 747 (the object names of the bucket) |
| 19 | `upload.py::upload_all` | writes `ext:supabase` | `Bucket.delete` (1) | stays, clauses 1 and 3 | its own TRUNCATE, DROP and CREATE (lines 732, 737, 741); it builds the rows that `copy_rows` and `Bucket.put` write (lines 643 to 645) |
| 20 | `upload.py::upload_jur` | writes `ext:supabase` | `Bucket.delete` (1) | stays, clauses 1 and 3 | its own DELETE statements (lines 571 to 573); it builds the rows that `copy_rows` writes (line 498) |

Before removing rows 11 and 12 I asked the graph for the `calls` edges that carry the walk
(`query.py neighbors … --type calls --out`): `Library.absent --calls--> Library._absent` at `mcp_server.py:184` and
`Library.params_for --calls--> Library._absent` at `:176`, both mechanical, resolution exact. On my last test
build `path file:database/decision.csv sym:database/tools/mcp_server.py::Library.absent --carry` prints
`Library._absent` (reads, `:179`) then `Library.absent` (calls, `:184`), 2 steps; the same for `params_for` (`:176`).

## 3. The same criterion off the list

A script took all curated `reads` and `writes` of block L whose source is a symbol (294 when I began to read; 301 on
the final sources: 207 `reads`, 94 `writes`; one more `reads` starts at a file) and checked that an evidence line of
each lies inside the body of its source symbol: 0 exceptions, run again at the end. Then I read those lines file by
file. Result:

- **One more edge was of the removable kind**: `upload.py::generated_files --writes--> pat:database/.env`.
  `generated_files` composes the bytes of the collectors' `.env` (line 191) and returns them; `upload_all` puts them
  into the kit (lines 658, 708); the file on a collector's disk is written by `pull.py::update` (line 280), which
  holds the `writes` edge. `file:database/tools/upload.py --generates--> pat:database/.env` stays as the one generator
  (O2); its note now says who composes, who sends and who writes. On the test build the stations
  `env:supabase_key` → `generated_files` → `upload_all` → remote → `pull.py::get` → `update` → `pat:database/.env`
  hold leg by leg (last walk of §6).
- **Two reads were missing**: the line `dsn = fetch.secret("database_url")…` stands three times in `upload.py`
  (lines 429, 552, 718), once in each of `main`, `upload_jur`, `upload_all`; each of the two uploads opens a second
  connection for the table step (lines 555, 720). Only `main` had the edge. Written for the other two.
- **My reading of clause 1 for the remote** (confirmed by ruling S81 while I worked). The remote is one node, so no
  path names the artefact. I put the edge at the symbol in whose own lines the operation on the remote is written: the
  SQL statement (`Remote.rows`, `clause`, `count`, `meta`, `digest`; `remote_tables`, `remote_meta`, `remote_columns`,
  `table_hash`, `copy_rows`, `upsert_meta`, `upload_all`, `upload_jur`) or the HTTP request (`Remote.object`,
  `pull.py::get`, `Bucket.get`, `Bucket.put`, `Bucket.delete`, `Bucket.ensure`). `Remote.query` (`dbsource.py:74-88`)
  runs any statement it is given and holds none: the statement stands in the place of the path, and `query` is the
  helper that takes it as a parameter. A caller that passes the name of a table or of an object and receives the rows
  holds none either: the callers of `Remote.rows`, the one caller of `Remote.object`, the four callers of
  `pull.py::get` (`fresh`, `load_owner`, `remote_data`, `update`: 11 call sites, each checked). The `calls` edges
  carry those walks. The other reading, an edge at `Remote.query` and none at the five methods, would be true as well
  (the session is read-only, `dbsource.py:71`), but it would lose which table each method reads and move the walk off
  the line that S61 names as the station (`dbsource.py:95`).
- **No edge of block L stands by clause 2.** In my first pass I had written "clause 2" into the note of
  `Remote.rows` for the two bucket files whose names it passes to `Remote.object` (lines 98, 101). I withdrew it: by
  the reading above an object's name inside the one node is an identifier, and `pull.py::update` passes such names in
  the same way and holds no edge. `Remote.rows` now describes the tables only (attributes and evidence: line 95), and
  `Remote.object` says that its one caller asks for `superseded.csv` and `blocked.csv` (`.object(` in the tracked
  Python files by `git grep`, in the 24 Python files under `database/` and `export/`, tracked or not, and in the
  samples script: these two calls, and `patch.object` in `agent/tools/test_codex.py`).
- 35 edges of block L now name a clause in their note (a search for "clause 1" to "clause 4" in the notes): 30
  `reads` that stand by clause 1; the 3 `writes` of `upload.py` onto the remote (clause 3 at `main`, clauses 1 and 3
  at `upload_all` and `upload_jur`); the class edge of §5 (clause 4); and the `depends_on` of `upload.py::main`, which
  points to its clause-3 neighbour.

## 4. The edge that was missing by clause 3

`sym:database/tools/upload.py::main --writes--> ext:supabase`, attributes `part: postgres and storage` and `what`.
Evidence: `local, heads = local_tables()` (line 408) and the two hand-over lines, `return upload_all(args, con,
bucket, secrets, old, local, heads, remote, rman, clause, lfiles, lead, snap,` (458) and `return upload_jur(args,
jurs, con, bucket, secrets, old, columns, local, heads, remote, rman, clause, lfiles, lead,` (460).

Verified in the code (`upload.py` was read, never run): `main` takes the ten tables of `DATA` (line 66: the six
filled tables and four note tables) from `local_tables()` (line 408; the reads are at line 123), reads `clause.csv`,
`files.csv` and `session_log.md` itself (lines 422, 423, 426), takes the kit files from `lead_files()` (424) and the
snapshot from `load_snapshot()` (425), and hands all of it to `upload_all` or `upload_jur` (lines 457 to 461). No
line between 408 and 457 binds `local`, `clause`, `lfiles`, `lead`, `snap` or `session_log` again (lines 445 to 447
change `remote` and `heads` in place). `main` itself sends nothing; `copy_rows` writes the rows (line 331, called at
575, 733, 743) and `Bucket.put` the files (line 256). The earlier `local, _ = local_tables()` of line 396 belongs to
the status branch, which returns at line 403 and uploads nothing: the mechanical `calls` edge counts both sites and
prints the first, so the walk shows `:396` where the hand-over is `:408`.

Effect (last test build): `path file:database/param.csv ext:supabase --carry` is 3 steps, `local_tables` →
`main` → the remote, without a station. At the phase-2 boundary the shortest carry walk was the false chain through
`file:database/tools/build.py` (S59). Ruling S79 keeps the three edges of `upload.py` that stand by clause 3 (`main`,
and beside clause 1 `upload_all` and `upload_jur`).

## 5. One edge beyond the brief: the class `Library` of the MCP server and the remote (clause 4)

`sym:database/tools/mcp_server.py::Library --reads--> ext:supabase`, attributes `when: tax_db=supabase`,
`part: postgres and storage`, `what`. Evidence: `mcp_server.py` lines 51, 54, 84, 50.

Why. When `tax_db` is `supabase` the constructor loads `doc`, `param`, `treaty`, `jurisdiction`, `superseded`,
`decision` and `blocked` through `self.remote.rows` (lines 50 to 59), the status, the digests and the clause count
(lines 60 to 64), and starts `_load_clauses`, which takes the clause rows from `Remote.clauses` (lines 70, 84). Every
tool method then answers from these attributes. The constructor itself only passes table names and receives rows, so
it holds no edge (its five curated `calls` onto `Remote.rows`, `status`, `digest`, `version` and `count`, and the
one of `_load_clauses` onto `Remote.clauses`, carry that). But no call joins a tool method to the
constructor, and on the test build of 13:03 `path ext:supabase sym:database/tools/mcp_server.py::Library.param
--carry` printed 4 steps round the folder: `pull.py::get` → `pull.py::update` → `file:database/param.csv` →
`Library.param` (its own edge onto the csv). A chain of true edges, and not how the server reads in this mode: it
reads the remote directly and no `pull.py` runs. This is the case S55 describes for the folder mode
(`rule/tools/common.py:333-350`), met on the remote side. Clause 4 fits it: the class holds the data.

What it gives since T's tools of 13:31, which pass a class edge into the methods (S55): `path ext:supabase
sym:database/tools/mcp_server.py::Library.param --carry` is 1 step ("`Library`, the class that holds the data for
it"), and the tool `mcptool:database/tools/mcp_server.py::param` is reached in 2 (`Library.param` exposes it, the
wrapper line `:257`). On the tools before that the walk to the method still printed the detour, and the tool was
reached in 3 steps through `build_server`.

In folder mode nothing changes: the constructor holds the csv files (clause 1, the path handed to `read_csv`), and
each tool method the file it answers from (clause 1, loaded content): 17 edges of 12 methods, 16 onto csv files and
1 onto `STATUS.md`. I kept them instead of class edges because they say which tool hangs on which table.

Ruling S82 confirms the edge and asks R for the same at `rule/tools/common.py::Library`; R has written it since
(leg 2 of §6, §10).

## 6. Path 7, leg by leg

Test build of mine, `build.py --out <scratch>` at 14:03:53, on T's tools of 13:51 and with the other blocks' sources
of that minute:
`nodes=5432 edges=24433 errors=0 warnings=0 open_candidates=39 uncountersigned=859 unverified=0 hash=b9f2d898afafa8ca`
(the 39 open candidates are block T's; block L has none). Each walk below is the output of
`query.py --snapshot <that build> path …`, uncut: 24 walks. I had printed 23 of them from a build of 13:12 on the
first tools, and all 24 from a build of 13:42 on the tools of 13:31. Against 13:12 seven read differently now and
are named where they stand: four by T's tools (S59 once, S55 three times), one by A's work on its own sources, two
by the class edge that R wrote under S82. These two changed after 13:42; the other 22 walks are word for word those
of 13:42 (compared by script). One walk with stations is dropped, because the plain query now prints what it showed,
and two are new. The stations in the other blocks' files were read in the originals as well:
`rule/tools/common.py:335-336, 386-390`, `rule/tools/eval.py:43, 212, 213, 424`,
`agent/tools/law_index.py:62, 191, 211, 213`.

### Leg 1: the library tables → the upload → the remote library

The first walk is the mechanism without stations. From `main` down to the statement the content moves by flow
(`upload_all` or `upload_jur` → `copy_rows`, line 331, S61's station); a carry walk cannot go from a caller down to
its callee, and a flow walk cannot follow the rows back from `local_tables` to `main`: this is why the leg needs the
clause-3 edge. `clause.csv` and the originals are read by the uploading functions themselves (2 steps). The plain
`--flow` walk from `param.csv` is a chain of true edges through the build (`param.csv` → `build.py::main` →
`clause.csv` → `upload.py::main`), not the way a parameter row travels.

**The S59 leg, judged again on T's tools of 13:31 and of 13:51: it holds.** `path file:database/tools/slicers/my.py ext:supabase
--carry` no longer prints the false chain (`file:database/tools/build.py` imports the slicer, `upload_all` reads the
bytes of `build.py` for a hash at `upload.py:652`), which it still printed at 13:29 on the earlier tools. It prints
the mechanism without a station (last walk of this leg): the slicer is a file of `database/tools/`, `lead_files`
takes that folder into the kit (`upload.py:167`), `main` calls it (`:424`) and hands the kit down (the clause-3
edge).

```
$ query.py path file:database/param.csv ext:supabase --carry
a change of file:database/param.csv is carried to ext:supabase in 3 steps (ext:supabase is in layer 3 of its impact):
  ->  sym:database/tools/upload.py::local_tables in file:database/tools/upload.py  [it --reads--> file:database/param.csv]  @ database/tools/upload.py:123
  ->  sym:database/tools/upload.py::main in file:database/tools/upload.py  [it --calls--> sym:database/tools/upload.py::local_tables]  @ database/tools/upload.py:396
  ->  ext:supabase  [sym:database/tools/upload.py::main --writes--> it]  @ database/tools/upload.py:408

$ query.py path sym:database/tools/upload.py::main sym:database/tools/upload.py::upload_all sym:database/tools/upload.py::copy_rows ext:supabase --flow
flow walk of 1 steps from sym:database/tools/upload.py::main to sym:database/tools/upload.py::upload_all:
  sym:database/tools/upload.py::main  ->  sym:database/tools/upload.py::upload_all   [sym:database/tools/upload.py::main --calls--> sym:database/tools/upload.py::upload_all (mech)  @ database/tools/upload.py:458 {"count":1,"resolution":"exact"}]
flow walk of 1 steps from sym:database/tools/upload.py::upload_all to sym:database/tools/upload.py::copy_rows:
  sym:database/tools/upload.py::upload_all  ->  sym:database/tools/upload.py::copy_rows   [sym:database/tools/upload.py::upload_all --calls--> sym:database/tools/upload.py::copy_rows (mech)  @ database/tools/upload.py:733 {"count":2,"resolution":"exact"}]
flow walk of 1 steps from sym:database/tools/upload.py::copy_rows to ext:supabase:
  sym:database/tools/upload.py::copy_rows  ->  ext:supabase   [sym:database/tools/upload.py::copy_rows --writes--> ext:supabase  @ database/tools/upload.py:331 {"part":"postgres"}]

$ query.py path sym:database/tools/upload.py::main sym:database/tools/upload.py::upload_jur sym:database/tools/upload.py::copy_rows ext:supabase --flow
flow walk of 1 steps from sym:database/tools/upload.py::main to sym:database/tools/upload.py::upload_jur:
  sym:database/tools/upload.py::main  ->  sym:database/tools/upload.py::upload_jur   [sym:database/tools/upload.py::main --calls--> sym:database/tools/upload.py::upload_jur (mech)  @ database/tools/upload.py:460 {"count":1,"resolution":"exact"}]
flow walk of 1 steps from sym:database/tools/upload.py::upload_jur to sym:database/tools/upload.py::copy_rows:
  sym:database/tools/upload.py::upload_jur  ->  sym:database/tools/upload.py::copy_rows   [sym:database/tools/upload.py::upload_jur --calls--> sym:database/tools/upload.py::copy_rows (mech)  @ database/tools/upload.py:575 {"count":1,"resolution":"exact"}]
flow walk of 1 steps from sym:database/tools/upload.py::copy_rows to ext:supabase:
  sym:database/tools/upload.py::copy_rows  ->  ext:supabase   [sym:database/tools/upload.py::copy_rows --writes--> ext:supabase  @ database/tools/upload.py:331 {"part":"postgres"}]

$ query.py path file:database/clause.csv ext:supabase --carry
a change of file:database/clause.csv is carried to ext:supabase in 2 steps (ext:supabase is in layer 2 of its impact):
  ->  sym:database/tools/upload.py::main in file:database/tools/upload.py  [it --reads--> file:database/clause.csv]  @ database/tools/upload.py:422
  ->  ext:supabase  [sym:database/tools/upload.py::main --writes--> it]  @ database/tools/upload.py:408

$ query.py path set:database/raw/** ext:supabase --carry
a change of set:database/raw/** is carried to ext:supabase in 2 steps (ext:supabase is in layer 2 of its impact):
  ->  sym:database/tools/upload.py::upload_all in file:database/tools/upload.py  [it --reads--> set:database/raw/**]  @ database/tools/upload.py:674
  ->  ext:supabase  [sym:database/tools/upload.py::upload_all --writes--> it]  @ database/tools/upload.py:732

$ query.py path cmd:database/tools/upload.py ext:supabase --flow
flow walk of 2 steps from cmd:database/tools/upload.py to ext:supabase:
  cmd:database/tools/upload.py  ->  sym:database/tools/upload.py::main   [sym:database/tools/upload.py::main --exposes--> cmd:database/tools/upload.py  @ database/tools/upload.py:370]
  sym:database/tools/upload.py::main  ->  ext:supabase   [sym:database/tools/upload.py::main --depends_on--> ext:supabase  @ database/tools/upload.py:434 {"part":"postgres and storage"}]

$ query.py path file:database/param.csv ext:supabase --flow
flow walk of 4 steps from file:database/param.csv to ext:supabase:
  file:database/param.csv  ->  sym:database/tools/build.py::main   [sym:database/tools/build.py::main --reads--> file:database/param.csv  @ database/tools/build.py:2231]
  sym:database/tools/build.py::main  ->  file:database/clause.csv   [sym:database/tools/build.py::main --writes--> file:database/clause.csv  @ database/tools/build.py:2282]
  file:database/clause.csv  ->  sym:database/tools/upload.py::main   [sym:database/tools/upload.py::main --reads--> file:database/clause.csv  @ database/tools/upload.py:422]
  sym:database/tools/upload.py::main  ->  ext:supabase   [sym:database/tools/upload.py::main --depends_on--> ext:supabase  @ database/tools/upload.py:434 {"part":"postgres and storage"}]

$ query.py path file:database/tools/slicers/my.py ext:supabase --carry
a change of file:database/tools/slicers/my.py is carried to ext:supabase in 3 steps (ext:supabase is in layer 3 of its impact):
  ->  sym:database/tools/upload.py::lead_files in file:database/tools/upload.py  [it --reads--> dir:database/tools/, which contains file:database/tools/slicers/my.py]  @ database/tools/upload.py:167
  ->  sym:database/tools/upload.py::main in file:database/tools/upload.py  [it --calls--> sym:database/tools/upload.py::lead_files]  @ database/tools/upload.py:424
  ->  ext:supabase  [sym:database/tools/upload.py::main --writes--> it]  @ database/tools/upload.py:408
```

### Leg 2: the remote library → its readers

`dbsource.py` is reached in 1 step (`Remote._connect` depends on the service). The evaluator: 2 steps, through the
class edge that R wrote under S82 after 13:42. R's class `Library` holds the remote's rows (the reader of
`rule/tools/common.py:336`), its method `param_effective` answers from the loaded parameters (lines 386 to 390), and
`Context.eval` calls it (`rule/tools/eval.py:213`). At 13:42 the walk was `Remote.rows` (the SELECT,
`dbsource.py:95`) → R's `Library.__init__` (`common.py:336`) → `RuleSet.__init__` (`eval.py:43`), 3 steps. Both are
the mechanism, and the longer one still holds leg by leg with these stations (asked on the last test build). The law
index: 2 steps, `Remote.digest` (its SELECT, `dbsource.py:186`) → A's `law_index.py::fingerprint` (`:191`): the
mechanism for the digests. At 13:12 this was 1 step through A's own `fingerprint --reads--> ext:supabase`; A has
taken its four `reads` of the remote away since (S52). On this build the `reads`, `writes` and `depends_on` onto
`ext:supabase` start at symbols of block L (14, 8 and 2) and at R's class (1 `reads`; `edges.csv` of the build). With
stations the clause rows go `Remote.rows` → `Remote.clauses` (`dbsource.py:122`) → `law_index.py::read_csv` (`:62`)
→ `law_index.py::build` (`:211`, the first of its five call sites; `:213` is the one for `clause.csv`).

The library's own MCP server (§5): the tool `param` is reached in 2 steps and the method `Library.param` in 1,
through the class edge, which T's tools pass into the methods (S55); the walk with stations through the constructor
holds leg by leg as before. The last walk is the one that did not hold at 13:42: from the remote to R's `eval_cell`
the graph went round the folder through `pull.py --update`, 5 steps. With R's class edge it is direct, 3 steps:
`Library.param_effective` → `Context.eval` (`eval.py:213`) → `eval_cell` (`eval.py:424`).

```
$ query.py path ext:supabase file:database/tools/dbsource.py --carry
a change of ext:supabase is carried to file:database/tools/dbsource.py in 1 steps (sym:database/tools/dbsource.py::Remote._connect is in layer 1 of its impact):
  ->  sym:database/tools/dbsource.py::Remote._connect in file:database/tools/dbsource.py  [it --depends_on--> ext:supabase]  @ database/tools/dbsource.py:70
  sym:database/tools/dbsource.py::Remote._connect  (inside file:database/tools/dbsource.py, where the chain ends)

$ query.py path ext:supabase file:rule/tools/eval.py --carry
a change of ext:supabase is carried to file:rule/tools/eval.py in 2 steps (sym:rule/tools/eval.py::Context.eval is in layer 2 of its impact):
  ->  sym:rule/tools/common.py::Library.param_effective in file:rule/tools/common.py  [sym:rule/tools/common.py::Library, the class that holds the data for it --reads--> ext:supabase]  @ rule/tools/common.py:336
  ->  sym:rule/tools/eval.py::Context.eval in file:rule/tools/eval.py  [it --calls--> sym:rule/tools/common.py::Library.param_effective]  @ rule/tools/eval.py:213
  sym:rule/tools/eval.py::Context.eval  (inside file:rule/tools/eval.py, where the chain ends)

$ query.py path ext:supabase file:agent/tools/law_index.py --carry
a change of ext:supabase is carried to file:agent/tools/law_index.py in 2 steps (sym:agent/tools/law_index.py::fingerprint is in layer 2 of its impact):
  ->  sym:database/tools/dbsource.py::Remote.digest in file:database/tools/dbsource.py  [it --reads--> ext:supabase]  @ database/tools/dbsource.py:186
  ->  sym:agent/tools/law_index.py::fingerprint in file:agent/tools/law_index.py  [it --calls--> sym:database/tools/dbsource.py::Remote.digest]  @ agent/tools/law_index.py:191
  sym:agent/tools/law_index.py::fingerprint  (inside file:agent/tools/law_index.py, where the chain ends)

$ query.py path ext:supabase sym:database/tools/dbsource.py::Remote.rows sym:database/tools/dbsource.py::Remote.clauses sym:agent/tools/law_index.py::read_csv sym:agent/tools/law_index.py::build --carry
a change of ext:supabase is carried to sym:database/tools/dbsource.py::Remote.rows in 1 steps (sym:database/tools/dbsource.py::Remote.rows is in layer 1 of its impact):
  ->  sym:database/tools/dbsource.py::Remote.rows in file:database/tools/dbsource.py  [it --reads--> ext:supabase]  @ database/tools/dbsource.py:95
a change of sym:database/tools/dbsource.py::Remote.rows is carried to sym:database/tools/dbsource.py::Remote.clauses in 1 steps (sym:database/tools/dbsource.py::Remote.clauses is in layer 1 of its impact):
  ->  sym:database/tools/dbsource.py::Remote.clauses in file:database/tools/dbsource.py  [it --calls--> sym:database/tools/dbsource.py::Remote.rows]  @ database/tools/dbsource.py:122
a change of sym:database/tools/dbsource.py::Remote.clauses is carried to sym:agent/tools/law_index.py::read_csv in 1 steps (sym:agent/tools/law_index.py::read_csv is in layer 1 of its impact):
  ->  sym:agent/tools/law_index.py::read_csv in file:agent/tools/law_index.py  [it --calls--> sym:database/tools/dbsource.py::Remote.clauses]  @ agent/tools/law_index.py:62
a change of sym:agent/tools/law_index.py::read_csv is carried to sym:agent/tools/law_index.py::build in 1 steps (sym:agent/tools/law_index.py::build is in layer 1 of its impact):
  ->  sym:agent/tools/law_index.py::build in file:agent/tools/law_index.py  [it --calls--> sym:agent/tools/law_index.py::read_csv]  @ agent/tools/law_index.py:211

$ query.py path ext:supabase mcptool:database/tools/mcp_server.py::param --carry
a change of ext:supabase is carried to mcptool:database/tools/mcp_server.py::param in 2 steps (mcptool:database/tools/mcp_server.py::param is in layer 2 of its impact):
  ->  sym:database/tools/mcp_server.py::Library.param in file:database/tools/mcp_server.py  [sym:database/tools/mcp_server.py::Library, the class that holds the data for it --reads--> ext:supabase]  @ database/tools/mcp_server.py:51
  ->  mcptool:database/tools/mcp_server.py::param  [sym:database/tools/mcp_server.py::Library.param --exposes--> it]  @ database/tools/mcp_server.py:257

$ query.py path ext:supabase sym:database/tools/dbsource.py::Remote.rows sym:database/tools/mcp_server.py::Library.__init__ sym:database/tools/mcp_server.py::build_server mcptool:database/tools/mcp_server.py::param --carry
a change of ext:supabase is carried to sym:database/tools/dbsource.py::Remote.rows in 1 steps (sym:database/tools/dbsource.py::Remote.rows is in layer 1 of its impact):
  ->  sym:database/tools/dbsource.py::Remote.rows in file:database/tools/dbsource.py  [it --reads--> ext:supabase]  @ database/tools/dbsource.py:95
a change of sym:database/tools/dbsource.py::Remote.rows is carried to sym:database/tools/mcp_server.py::Library.__init__ in 1 steps (sym:database/tools/mcp_server.py::Library.__init__ is in layer 1 of its impact):
  ->  sym:database/tools/mcp_server.py::Library.__init__ in file:database/tools/mcp_server.py  [it --calls--> sym:database/tools/dbsource.py::Remote.rows]  @ database/tools/mcp_server.py:51
a change of sym:database/tools/mcp_server.py::Library.__init__ is carried to sym:database/tools/mcp_server.py::build_server in 1 steps (sym:database/tools/mcp_server.py::build_server is in layer 1 of its impact):
  ->  sym:database/tools/mcp_server.py::build_server in file:database/tools/mcp_server.py  [it --calls--> sym:database/tools/mcp_server.py::Library.__init__]  @ database/tools/mcp_server.py:235
a change of sym:database/tools/mcp_server.py::build_server is carried to mcptool:database/tools/mcp_server.py::param in 1 steps (mcptool:database/tools/mcp_server.py::param is in layer 1 of its impact):
  ->  mcptool:database/tools/mcp_server.py::param  [sym:database/tools/mcp_server.py::build_server --exposes--> it]  @ database/tools/mcp_server.py:255

$ query.py path ext:supabase sym:database/tools/mcp_server.py::Library.param --carry
a change of ext:supabase is carried to sym:database/tools/mcp_server.py::Library.param in 1 steps (sym:database/tools/mcp_server.py::Library.param is in layer 1 of its impact):
  ->  sym:database/tools/mcp_server.py::Library.param in file:database/tools/mcp_server.py  [sym:database/tools/mcp_server.py::Library, the class that holds the data for it --reads--> ext:supabase]  @ database/tools/mcp_server.py:51

$ query.py path ext:supabase sym:rule/tools/eval.py::eval_cell --carry
a change of ext:supabase is carried to sym:rule/tools/eval.py::eval_cell in 3 steps (sym:rule/tools/eval.py::eval_cell is in layer 3 of its impact):
  ->  sym:rule/tools/common.py::Library.param_effective in file:rule/tools/common.py  [sym:rule/tools/common.py::Library, the class that holds the data for it --reads--> ext:supabase]  @ rule/tools/common.py:336
  ->  sym:rule/tools/eval.py::Context.eval in file:rule/tools/eval.py  [it --calls--> sym:rule/tools/common.py::Library.param_effective]  @ rule/tools/eval.py:213
  ->  sym:rule/tools/eval.py::eval_cell in file:rule/tools/eval.py  [it --calls--> sym:rule/tools/eval.py::Context.eval]  @ rule/tools/eval.py:424
```

### Leg 3: the remote → `pull.py --update` → the folder

A correction of my phase-2 report (`convert/L.md` §4): I called the shortest walk the mechanism. Its middle step
prints `pull.py:215`, the fetch of the kit's manifest, because `update` calls `get` at three places (215, 280, 293)
and the tools print the first. The rows of a table arrive through `remote_data` (`update` line 219, `get` at line 140)
and are written at line 286 (merged by jurisdiction, line 285). With the stations `get`, `remote_data`, `update` each
leg is 1 step and the mechanism. For the originals (line 293) and the kit files (line 280) the direct call of `get`
is the mechanism; the walk prints `:215` for the same reason.

Two things are new in this leg. The plain query from the remote to the kit file `database/tools/find.py` now prints a
shorter walk of another kind, 2 steps through the class edge: the search of `find.py` works on the clause rows that
the server's `Library` holds (`Library.find` hands `self.body` to it, `mcp_server.py:114`; `find.py:72` calls it). It
is true, and it is not the kit's way. The kit's way is the walk after it, with the stations `get` and `update`: the
file is written through the folder edge onto `dir:database/tools/`, which still stands for it, since it has no
producer of its own (S78). And the walk to `file:database/coverage/matrix.csv` rests on an edge written for S78
(§15): 3 steps, the last `update`'s own `writes` on the file, `pull.py:280`.

```
$ query.py path ext:supabase file:database/param.csv --carry
a change of ext:supabase is carried to file:database/param.csv in 3 steps (file:database/param.csv is in layer 3 of its impact):
  ->  sym:database/tools/pull.py::get in file:database/tools/pull.py  [it --reads--> ext:supabase]  @ database/tools/pull.py:75
  ->  sym:database/tools/pull.py::update in file:database/tools/pull.py  [it --calls--> sym:database/tools/pull.py::get]  @ database/tools/pull.py:215
  ->  file:database/param.csv  [sym:database/tools/pull.py::update --writes--> it]  @ database/tools/pull.py:286

$ query.py path ext:supabase sym:database/tools/pull.py::get sym:database/tools/pull.py::remote_data sym:database/tools/pull.py::update file:database/param.csv --carry
a change of ext:supabase is carried to sym:database/tools/pull.py::get in 1 steps (sym:database/tools/pull.py::get is in layer 1 of its impact):
  ->  sym:database/tools/pull.py::get in file:database/tools/pull.py  [it --reads--> ext:supabase]  @ database/tools/pull.py:75
a change of sym:database/tools/pull.py::get is carried to sym:database/tools/pull.py::remote_data in 1 steps (sym:database/tools/pull.py::remote_data is in layer 1 of its impact):
  ->  sym:database/tools/pull.py::remote_data in file:database/tools/pull.py  [it --calls--> sym:database/tools/pull.py::get]  @ database/tools/pull.py:140
a change of sym:database/tools/pull.py::remote_data is carried to sym:database/tools/pull.py::update in 1 steps (sym:database/tools/pull.py::update is in layer 1 of its impact):
  ->  sym:database/tools/pull.py::update in file:database/tools/pull.py  [it --calls--> sym:database/tools/pull.py::remote_data]  @ database/tools/pull.py:219
a change of sym:database/tools/pull.py::update is carried to file:database/param.csv in 1 steps (file:database/param.csv is in layer 1 of its impact):
  ->  file:database/param.csv  [sym:database/tools/pull.py::update --writes--> it]  @ database/tools/pull.py:286

$ query.py path ext:supabase set:database/raw/** --carry
a change of ext:supabase is carried to set:database/raw/** in 3 steps (set:database/raw/** is in layer 3 of its impact):
  ->  sym:database/tools/pull.py::get in file:database/tools/pull.py  [it --reads--> ext:supabase]  @ database/tools/pull.py:75
  ->  sym:database/tools/pull.py::update in file:database/tools/pull.py  [it --calls--> sym:database/tools/pull.py::get]  @ database/tools/pull.py:215
  ->  set:database/raw/**  [sym:database/tools/pull.py::update --writes--> it]  @ database/tools/pull.py:293

$ query.py path ext:supabase file:database/tools/find.py --carry
a change of ext:supabase is carried to file:database/tools/find.py in 2 steps (sym:database/tools/find.py::search is in layer 2 of its impact):
  ->  sym:database/tools/mcp_server.py::Library.body in file:database/tools/mcp_server.py  [sym:database/tools/mcp_server.py::Library, the class that holds the data for it --reads--> ext:supabase]  @ database/tools/mcp_server.py:51
  ->  sym:database/tools/find.py::search in file:database/tools/find.py  [it --calls--> sym:database/tools/mcp_server.py::Library.body]  @ database/tools/find.py:72
  sym:database/tools/find.py::search  (inside file:database/tools/find.py, where the chain ends)

$ query.py path ext:supabase sym:database/tools/pull.py::get sym:database/tools/pull.py::update file:database/tools/find.py --carry
a change of ext:supabase is carried to sym:database/tools/pull.py::get in 1 steps (sym:database/tools/pull.py::get is in layer 1 of its impact):
  ->  sym:database/tools/pull.py::get in file:database/tools/pull.py  [it --reads--> ext:supabase]  @ database/tools/pull.py:75
a change of sym:database/tools/pull.py::get is carried to sym:database/tools/pull.py::update in 1 steps (sym:database/tools/pull.py::update is in layer 1 of its impact):
  ->  sym:database/tools/pull.py::update in file:database/tools/pull.py  [it --calls--> sym:database/tools/pull.py::get]  @ database/tools/pull.py:215
a change of sym:database/tools/pull.py::update is carried to file:database/tools/find.py in 1 steps (file:database/tools/find.py is in layer 1 of its impact):
  ->  file:database/tools/find.py  [sym:database/tools/pull.py::update --writes--> dir:database/tools/, which contains it]  @ database/tools/pull.py:280

$ query.py path ext:supabase file:database/coverage/matrix.csv --carry
a change of ext:supabase is carried to file:database/coverage/matrix.csv in 3 steps (file:database/coverage/matrix.csv is in layer 3 of its impact):
  ->  sym:database/tools/pull.py::get in file:database/tools/pull.py  [it --reads--> ext:supabase]  @ database/tools/pull.py:75
  ->  sym:database/tools/pull.py::update in file:database/tools/pull.py  [it --calls--> sym:database/tools/pull.py::get]  @ database/tools/pull.py:215
  ->  file:database/coverage/matrix.csv  [sym:database/tools/pull.py::update --writes--> it]  @ database/tools/pull.py:280

$ query.py path cmd:database/tools/pull.py sym:database/tools/pull.py::main sym:database/tools/pull.py::update file:database/param.csv --flow
flow walk of 1 steps from cmd:database/tools/pull.py to sym:database/tools/pull.py::main:
  cmd:database/tools/pull.py  ->  sym:database/tools/pull.py::main   [sym:database/tools/pull.py::main --exposes--> cmd:database/tools/pull.py  @ database/tools/pull.py:311]
flow walk of 1 steps from sym:database/tools/pull.py::main to sym:database/tools/pull.py::update:
  sym:database/tools/pull.py::main  ->  sym:database/tools/pull.py::update   [sym:database/tools/pull.py::main --calls--> sym:database/tools/pull.py::update (mech)  @ database/tools/pull.py:333 {"count":1,"resolution":"exact"}]
flow walk of 1 steps from sym:database/tools/pull.py::update to file:database/param.csv:
  sym:database/tools/pull.py::update  ->  file:database/param.csv   [sym:database/tools/pull.py::update --writes--> file:database/param.csv  @ database/tools/pull.py:286 {"mode":"merge by jurisdiction (tools/owner.py of the kit)"}]

$ query.py path env:supabase_key sym:database/tools/upload.py::generated_files sym:database/tools/upload.py::upload_all ext:supabase sym:database/tools/pull.py::get sym:database/tools/pull.py::update pat:database/.env --carry
a change of env:supabase_key is carried to sym:database/tools/upload.py::generated_files in 1 steps (sym:database/tools/upload.py::generated_files is in layer 1 of its impact):
  ->  sym:database/tools/upload.py::generated_files in file:database/tools/upload.py  [it --reads--> env:supabase_key]  @ database/tools/upload.py:190
a change of sym:database/tools/upload.py::generated_files is carried to sym:database/tools/upload.py::upload_all in 1 steps (sym:database/tools/upload.py::upload_all is in layer 1 of its impact):
  ->  sym:database/tools/upload.py::upload_all in file:database/tools/upload.py  [it --calls--> sym:database/tools/upload.py::generated_files]  @ database/tools/upload.py:658
a change of sym:database/tools/upload.py::upload_all is carried to ext:supabase in 1 steps (ext:supabase is in layer 1 of its impact):
  ->  ext:supabase  [sym:database/tools/upload.py::upload_all --writes--> it]  @ database/tools/upload.py:732
a change of ext:supabase is carried to sym:database/tools/pull.py::get in 1 steps (sym:database/tools/pull.py::get is in layer 1 of its impact):
  ->  sym:database/tools/pull.py::get in file:database/tools/pull.py  [it --reads--> ext:supabase]  @ database/tools/pull.py:75
a change of sym:database/tools/pull.py::get is carried to sym:database/tools/pull.py::update in 1 steps (sym:database/tools/pull.py::update is in layer 1 of its impact):
  ->  sym:database/tools/pull.py::update in file:database/tools/pull.py  [it --calls--> sym:database/tools/pull.py::get]  @ database/tools/pull.py:215
a change of sym:database/tools/pull.py::update is carried to pat:database/.env in 1 steps (pat:database/.env is in layer 1 of its impact):
  ->  pat:database/.env  [sym:database/tools/pull.py::update --writes--> it]  @ database/tools/pull.py:280
```

## 7. S71: the three functions that no edge reaches

| key | decision | what calls it |
|---|---|---|
| `nocaller:database/tools/owner.py::Owners.groups` | dismissed, `dead:` | nothing. Def at line 62. The code that holds an `Owners` object asks `.of`, `.rows`, `.doc`, `.path` only. `groups(` in every Python file of block L: the def; two `.groups()` without arguments on what a pattern's `match` returns (`build.py` 438, a regex match; 925, a regex match or the `_Groups` object of `slicers/ae.py`, where my curated call of `slice_sections` onto `_Groups.groups` stands); that method of `_Groups` (`slicers/ae.py` 32); `changed_groups` (`upload.py` 364, called at 399 and 633). `git grep '\.groups('` over the tracked tree: two more regex calls in block A; no `getattr` in block L's code; `.groups` without a bracket: no hit |
| `nocaller:database/tools/slicers/_template.py::slice_doc` | dismissed, `dead:`, by design | nothing. The file is the form a new slicer is copied from (its lines 1 and 3 say so); `build.load_slicers` loads only names that match `^[a-z]{2}\.py$` (`build.py` 1627, 1639) |
| `nocaller:database/viewer/server.py::Handler.log_message` | dismissed, a framework | the standard library: `BaseHTTPRequestHandler.send_response` calls `log_request` (line 505), which calls `self.log_message` (557), and so does `log_error` (572): `Lib/http/server.py` of the env `tax`, Python 3.11.17. `Handler` extends that class (`viewer/server.py` 15, 132); the override (line 160) silences the viewer's request log |

No curated `calls` was due: none of the three is called through an object, a table of functions or a name.
As the brief says, each dismissal drew the warning `G5 dismiss.stale` ("no candidate has the key") until T's tools
knew the list: the 3 warnings of block L in the checks up to 13:29 are these, at `dismissed.jsonl` lines 39 to 41.
Since T's tools of 13:31 they are gone. The list `nocaller` holds 22 rows for block L: 19 accounted for by a curated
`calls` edge, 3 dismissed by these three keys, none open (`candidates.csv` of the last test build).

## 8. `mirrors` (S58)

Before the step 0 of my 75 `mirrors` edges carried the attribute `what`; each said in the prose of its note what is
mirrored. Now all 75 carry `what` in 11 to 115 characters (counted by script), for example `FILLED (the six filled tables)`,
`SPEC_VERSION = the date of the last row of the spec's change record`, `KEYS and KEY: the key column of each library
table`. The constant names were checked in the code by search. 25 of the 42 cut edges that block L wrote are among
them: their evidence is unchanged, so a signature (ends, type, quotes) is not touched.

## 9. Evidence that finds its place (charter §4.4)

The build records the first line on which a quote stands, and the walks print it. A scan of the 439 edges of block L
that start at a symbol found 23 whose recorded line lay outside the body of the source symbol: 12 `exposes` of the
tool methods, where the quote is the tool's wrapper line in `build_server` by design, and 11 where the same text
stands in two or three functions (`upload_all` against `upload_jur`: 7 reads of the three sets and four specification
files; `slice_sections` against `pick_run`: 2 dynamic calls; the second connections: the 2 new reads). Those 11 got a
first quote that only their own function has; the old quote stays second. Example: `upload_all --reads-->
set:database/raw/**` printed `upload.py:545`, a line of `upload_jur`; it now prints `:674`. For the two calls I
checked that `pick_run` receives compiled patterns only (its callers at `build.py` 471, 537, 584; `slice_articles`,
the caller of 471, is called at 500, 589, 1175 with `RE_` constants), so line 375 is no call onto a slicer's class.
After the change the scan gives 12, the `exposes` (of 446 edges at the end: the class edge of §5 and the six of §15
came later).

## 10. For the other blocks and for you

The four points of this section as I first wrote it, and where each stands at the end:

- **R** (my lead, now ruling S82): at 13:42 `rule/tools/common.py::Library` held class edges onto six csv files
  (`clause`, `decision`, `doc`, `jurisdiction`, `param`, `treaty`) and none onto the remote, though its constructor
  loads the same tables from the remote when `tax_db` is `supabase` (line 335 the switch, line 336 the reader, line
  349 the clause rows), and `path ext:supabase sym:rule/tools/eval.py::eval_cell --carry` was 5 steps round the
  folder (`pull.py::get` → `pull.py::update` → `file:database/param.csv` → `Context.eval` → `eval_cell`). R has
  written the edge since: on my last test build `sym:rule/tools/common.py::Library --reads--> ext:supabase` stands
  beside the six (`edges.csv`, at `rule/tools/common.py:336`) and the walk is direct, 3 steps (leg 2 of §6). It is a
  cut edge that A, L and W sign in phase 3 (`cut.csv`).
- **A**: its four `reads` of `ext:supabase` at consumers are gone on my last test build; the remote reaches the law
  index through `Remote.digest`, `Remote.rows` and `Remote.clauses` (leg 2). The other blocks reach the symbols of
  `dbsource.py` through 29 `calls` edges (A 14, R 15; 8 of them curated, 21 mechanical).
- **T**: (a) S59 is in the tools: the pair of leg 1 prints the mechanism. (b) S55 is in: `ext:supabase` reaches
  `Library.param` in 1 step. (c) The three `nocaller:` keys of §7 match the list. (d) My point on S54 and the folder
  edge `pull.py::update --writes--> dir:database/coverage/` (the six files there have generators of their own,
  `coverage.py` 5 and `watch.py` 1, and `pull.py --update` does replace them by the remote's copies, `pull.py:205,
  255`) is ruled as S78: §15 says what I wrote for it and what T's tools of 13:51 print for it.
- **Supervisor**: the two decisions I put to you are confirmed, the reading of clause 1 for the remote by S81 (§3)
  and the class edge by S82 (§5). For the cleaning at the boundary: a bytecode file lies in
  `sysgraph/tools/__pycache__/` (`sg_base.cpython-311.pyc`, written 13:27:05). I left it in place. As far as I can
  establish it is not from my runs: only `sg_base` is compiled, so a script imported that module alone, and none of
  my scratch scripts imports a module of `sysgraph/tools/` (searched); `build.py` and `query.py`, which I ran, import
  the others too.

## 11. Checks run

All with `PYTHONDONTWRITEBYTECODE=1`; "checked, nothing written" each time, or `--out` into my scratch folder.

| time | command | block L | whole graph |
|---|---|---|---|
| 12:27:16 | `build.py --check --block L` (before any change) | 0 errors, 0 warnings, 0 open, 175 cut to sign, 0 unverified | `nodes=5391 edges=24078 … hash=0eee6698f1e063c4` (the snapshot's) |
| 12:49:00 | `--check --block L --candidates` (S52, clause 3, `what`) | 0, 0, 0, 175, 0 | `edges=24091 … hash=d88ca8ad88b07bd3` |
| 12:49:52 | `--check --block L --candidates --stale` (S71) | 0, **3 warnings** (`dismiss.stale`, expected), 0, 206, 0 | `edges=24137 warnings=7 … hash=97080882e07194ad` |
| 12:50:06 | `--out`, a first test build (walks tried) | the same | the same hash |
| 13:03:26 | `--check --block L --candidates --stale` (first quotes, the remote's notes) | 0, 3, 0, 206, 0 | `edges=24137 … hash=1f464ac2952560ed` |
| 13:03:52 | `--out`, the build on which the detour of §5 was seen | the same | the same hash |
| 13:08:43 | `--out` (the class edge) | 0, 3, 0, 206, 0 | `edges=24138 … hash=3ea15aaceeac6dd8` |
| 13:12:00 | `--check --block L --candidates --stale` (notes file revised) | 0, 3, 0, 206, 0 | `edges=24133 … hash=de07b674dc58a70c` |
| 13:12:29 | `--out`: the test build of §6 | the same | the same hash |
| 13:16:45 | `--check --block L` | 0, 3, 0, 207, 0 | `edges=24118 open_candidates=1 … hash=015b80aee8c13603` (other blocks at work: the open candidate is A's) |
| 13:29:07 | `--check --block L --candidates --stale` (the reason of one dismissal made exact) | 0, 3, 0, 224, 0 | `edges=24168 warnings=19 … uncountersigned=860 … hash=77f79385cc79dab5` |
| 13:29:55 | `--out`: the 23 walks asked again; two read differently, by A's and R's work | the same | the same hash |
| 13:31:55 | `--out`, the first build on T's tools of 13:31:29 | 0, **0 warnings**, 0, 224, 0 | `nodes=5422 edges=24275 warnings=11 open_candidates=37 (block T's) … hash=d4a9a6d72f2a0eb5` |
| 13:32:11 | `--check --block L --candidates --stale` | 0, 0, 0, 224, 0 | the same hash |
| 13:40:03 | `--check --block L --candidates --stale` (the six edges of S78, the notes file) | 0, 0, 0, 224, 0 | `edges=24281 … hash=3dc388b219077a97` |
| 13:40:24 | `--out` | the same | the same hash |
| 13:42:25 | `--out` (path 7 and the cut numbers in the notes file) | 0, 0, 0, 224, 0 | `edges=24281 … hash=5d360477f6922dd0` |
| 13:42:49 | `--out`, made after that build's time and hash were written into the notes file | the same | the same hash: that edit of the notes file changed no node and no edge |
| 13:54:29 | `--check --block L --candidates --stale`, the first on T's tools of 13:51:30 | 0, 0, 0, **225**, 0 | `nodes=5432 edges=24404 warnings=0 open_candidates=39 (block T's) uncountersigned=861 … hash=7b88d83d19bc29dd` (R's class edge is in; no warning is left in any block) |
| 13:54:45 | `--out`: the 24 walks and the prints of §15 asked on the new tools | the same | the same hash |
| 14:03:18 | `--out` (the notes file brought to the last tools and to R's edge) | 0, 0, 0, 225, 0 | `edges=24433 … uncountersigned=859 … hash=b9f2d898afafa8ca` (A at work: 34 curated edges of A and 1 mechanical edge of T new, 6 of A gone; block L's 8,536 edges the same) |
| 14:03:53 | `--out`: **the last test build**, made after that build's time and hash were written into the notes file; the 24 walks asked again, word for word those of 13:54 | the same | the same hash |
| 14:09:43 | `--check --block L --candidates --stale`, last | 0 errors, 0 warnings, 0 open, 225 cut to sign, 0 unverified | `nodes=5432 edges=24433 errors=0 warnings=0 open_candidates=39 uncountersigned=859 unverified=0 hash=b9f2d898afafa8ca` (the hash of the last test build: nothing moved in between) |
| 14:10:30 | `--check --block L`, after my scratch folder was deleted | the same | the same hash |

The whole-graph numbers move between my runs because four other builders write at the same time; block L's line is
the one I answer for. Also run, read-only: the re-reading of every evidence quote of block L against its original
(1,800 quotes of edges and nodes, run last at 14:01, 0 not found; the build checks the same at every run), the two
scans of §3 and §9 (run last at 14:01) and the comparison with the copy of 12:27.

Cut edges on the last test build (`cut.csv`, all 859 unsigned): 42 written by L (to be signed by W 21, A 12, R 8,
A and W 1), 225 for L to sign (written by W 95, R 84, A 42, T 4; 206 at 13:12 and 224 at 13:42: the 225th is R's
class edge onto the remote, which A, L and W sign). No removed or added edge of this step is a cut edge (the 10 and
the 3 looked up in `cut.csv`): the 42 are those of before the step, 25 of them `mirrors` that gained `what` and kept
their ends and quotes.

## 12. What stayed, and why

- The 18 rows of §2, each by a clause read in the body.
- The reads and writes onto the remote at the statements and requests (§3), and `depends_on` at the two symbols that
  open the connection for the others (`Remote._connect`, `upload.py::main`).
- The 17 edges of the MCP server's tool methods onto the files they answer from (clause 1, loaded content, the case
  of S67), without a twin onto the remote (S82).
- The folder edges of `pull.py::update` onto `dir:database/tools/`, `samples/` and `viewer/`: their files have no
  producers of their own and are still reached through the folder (S78; the walk to `find.py` with stations, leg 3).
- `file:database/tools/upload.py --generates--> pat:database/.env`: the one generator (O2).
- The `tests` edges of `test_mcp_server.py` onto the 12 tools: its docstring says "Calls the tools in-process through
  MCPServer.call_tool" (line 2), so S53 (`uses` for a call across a process border) does not apply.
- No edge of block L touches a target of `schema/scope.csv` (searched: 0).

## 13. What I could not settle

- The four things that waited for T's tools in the first version of this report are settled: S59, S55 and the
  `nocaller` list on the tools of 13:31 (§6, §7), the folder rule by ruling S78 and on the tools of 13:51 (§15).
- The two things that were open at 13:42 are done in the others' work: T's tools show a folder's producing edges
  apart from a node's own producers (§15), and R has written its class edge onto the remote (leg 2 of §6).
- Nothing in block L is `unverified`, and I know of nothing in block L that step 2b leaves open.

## 14. Files read in this step

In the originals, by line: `database/tools/upload.py` (lines 62 to 79, 122 to 150, 163 to 193, 226 to 339, 352 to
366, 370 to 764; read only, never run), `dbsource.py` (whole, 226 lines), `mcp_server.py` (the class `Library`,
lines 30 to 230, and `build_server`), `pull.py` (lines 28 to 91, 97 to 103, 134 to 337), `test_mcp_server.py`
(whole, 109 lines), `build.py` in parts (lines 99 to 104, 126 to 143, 194 to 196, 226 to 325, 366 to 378, 436 to
439, 455 to 472, 911 to 926, 1535 to 1542, 1627 to 1660, 2160 to 2217, 2221 to 2300), `fetch.py` (200 to 204, 239 to
270, 292 to 371), `ocr.py` (53 to 109), `owner.py` (26 to 99), `find.py` (60 to 78), `slicers/_template.py` (whole,
27 lines), `slicers/ae.py` (20 to 45), `viewer/server.py` (line 15, 132 to 174); by search, the lines of
`coverage.py` (75, 98, 120, 127, 143, 176) and `watch.py` (5, 90) that name the six coverage files, and the lines of
`merge.py` that use the `Owners` object. Of `database/.pulled/manifest.json`, a runtime file of the block, only the
paths of its entries and its date, by a script. For §15 again in the block: `export/export.py` lines 148 to 156
and, by search, the lines that make or name its output folder (40, 48, 104, 152). Outside the block, read-only:
`rule/tools/common.py` 326 to 352 and 386 to 390, `rule/tools/eval.py` 38 to 50, 206 to 216, 422 to 425,
`agent/tools/law_index.py` 54 to 66, 184 to 214, and `Lib/http/server.py` of the Python of the env `tax` (496 to
506, 548 to 575). Of the process: the brief whole; `RULINGS-2b.md` whole; the charter §4.1 (lines 92 to 129), §4.3,
§4.4, §7, §8 row 2b, §9.1, §11, §12, §13 amendment 3; the ledger rows S52 to S56, S58 to S62, S65 to S67, S71 and
S72 whole, the other rows from S57 to S76 by their first 900 characters, and set 4 (S78 to S83) whole;
`schema/edge_types.csv` (the rows of the types I use) and `schema/scope.csv`. Not opened:
`.env`, `key.md`, `database/clause.csv`, the rows of `database.sqlite`, anything under `database/raw`, `text`, `ocr`,
`index`. Nothing was run but the sysgraph tools, read-only searches and my scratch scripts; no git write. My scratch
folder is empty.

## 15. Ruling S78: content written into a node that has producers of its own

Read for it: `RULINGS-2b.md` to the end, and the code again (`pull.py` 147 to 154, 204 to 205, 244 to 257, 267 to
280; `upload.py` 141 to 147, 183 to 193).

**The six generated files of `database/coverage/`.** `pull.py::update` writes every path of the kit's manifest whose
copy here differs (line 280), and a path under `database/coverage/` always follows the remote (`is_generated`, line
205; line 255; the comment of line 244: "coverage/ and .env follow the remote"). The kit carries every file of that
folder whose name does not begin with a dot (`upload.py::generated_files`, lines 186 to 188). Which files these are,
I checked three ways, and they agree: `git ls-files database/coverage` and the folder's listing give the same six
names; each is written into the folder by its generator (`coverage.py` lines 98, 120, 127, 143, 176; `watch.py` line
90); and the kit manifest this folder last saw (`database/.pulled/manifest.json`, uploaded 2026-11-20) lists these
six and no other under `database/coverage/`.

Written: `sym:database/tools/pull.py::update --writes--> file:database/coverage/<name>` for `matrix.csv`,
`overview.xlsx`, `pairs.csv`, `sources.csv`, `watch.csv` and `watch.md`. Six edges, each with five quotes (the write
of line 280, `is_generated`, the branch of line 255, the kit's line in `upload.py`, and the generator's line that
names this file), clause 1 and the checks above in the note, attribute `mode: replaced by the remote's copy`. The
collectors' `.env`, the other path `is_generated` names, had its edge already.

Changed with them, in the note only: the folder edge `update --writes--> dir:database/coverage/`, which now says that
it speaks of the folder as a whole and does not stand for the six; and the six `generates` edges, which called the
generator "the only writer" and now say "the only code that makes" the file, with the pull's edge beside it.

**The two folder edges onto `pat:database/.pulled/`** (`pull.py::write_snapshot`, `upload.py::write_snapshot`). Each
function makes the folder and fills it: the tables of `DATA` as csv, the session log, the manifest (`pull.py` 149 to
154, `upload.py` 143 to 147). The folder holds one node, `pat:database/.pulled/manifest.json`. It has writers of its
own, and both functions held their `writes` edge on it before: the content is stated at the node, and nothing was
missing (four producing edges end in the folder, two on it and two on the manifest; counted in the sources). I
changed the evidence of the two folder edges so that they rest on the folder's own lines (the csv copies, the session
log, the constant `SNAP`) and no longer on the manifest's line, and their notes say what the edge stands for.

**The folder edges onto `dir:database/tools/`, `samples/` and `viewer/`** are unchanged, as you ruled.

**Every other folder edge of the block, looked at the same way.** On the last test build the producing edges that
block L wrote end on 54 nodes, 11 of them folders or sets (`edges.csv` and the `contains` edges of the build, by
script). Nodes inside that have producers of their own exist in three: `dir:database/coverage/` (the 6 files,
above), `pat:database/.pulled/` (the manifest, above) and `pat:export/out/` (its 7 outputs). In `export/out/`
nothing was missing: each output has its `generates` from `file:export/export.py` and its `writes` from
`export.py::main`, and the folder's two edges speak of the folder as a whole (`main` takes it from `--out`,
`export.py:104`, and fills it). I changed nothing there. The other eight hold no such node: `dir:database/tools/`,
`samples/` and `viewer/` (23, 4 and 2 files, folders and patterns inside, none with a producer of its own), the two runtime
folders `pat:.cache/remote/<id>/` and `pat:database/ocr/.parts/<id>/` (no node inside), and the three sets (their
members are counted files, not nodes). For every pair of a folder edge and a node inside that has producers of its
own, the source of the folder edge holds an edge on the node itself: 14 such nodes (6, 1 and 7), 0 pairs without.

What the last test build prints (T's tools of 13:51, which hold S78):

```
$ query.py brief file:database/coverage/matrix.csv   (the blocks on who makes it, who writes it, and the folder around it)
generated by (never edit by hand: change the generator and run it) (1):
  file:database/tools/coverage.py --generates--> file:database/coverage/matrix.csv  @ database/tools/coverage.py:120
      command that runs it: cmd:database/tools/coverage.py
written by (2):
  sym:database/tools/coverage.py::main --writes--> file:database/coverage/matrix.csv  @ database/tools/coverage.py:120
  sym:database/tools/pull.py::update --writes--> file:database/coverage/matrix.csv  @ database/tools/pull.py:280 {"mode":"replaced by the remote's copy","when":"the kit's copy differs: generated kit files always take the remote's"}
producers of the folders around it, nearest folder first (each speaks of its folder as a whole: the code makes, fills, clears, replaces or deletes it; none is among the node's own generators and writers) (1):
  sym:database/tools/pull.py::update --writes--> dir:database/coverage/  @ database/tools/pull.py:280 {"when":"the kit's copy differs: generated kit files always take the remote's"}

$ query.py brief pat:database/.pulled/manifest.json   (the same blocks; it has no generator)
written by (2):
  sym:database/tools/pull.py::write_snapshot --writes--> pat:database/.pulled/manifest.json  @ database/tools/pull.py:154
  sym:database/tools/upload.py::write_snapshot --writes--> pat:database/.pulled/manifest.json  @ database/tools/upload.py:147
producers of the folders around it, nearest folder first (each speaks of its folder as a whole: the code makes, fills, clears, replaces or deletes it; none is among the node's own generators and writers) (2):
  sym:database/tools/pull.py::write_snapshot --writes--> pat:database/.pulled/  @ database/tools/pull.py:152
  sym:database/tools/upload.py::write_snapshot --writes--> pat:database/.pulled/  @ database/tools/upload.py:145

$ query.py impact sym:database/tools/pull.py::update   (layer 1: 66 nodes; of its nodes the four folders that the function writes as a whole)
  dir:database/coverage/ [L]  [sym:database/tools/pull.py::update --writes--> it]  @ database/tools/pull.py:280  (the edge speaks of the folder as a whole: it stands for 0 of the 6 nodes inside; the other 6 have producers of their own or lie in a folder that has, and brief of each lists the edge apart)
  dir:database/samples/ [L]  [sym:database/tools/pull.py::update --writes--> it]  @ database/tools/pull.py:280
  dir:database/tools/ [L]  [sym:database/tools/pull.py::update --writes--> it]  @ database/tools/pull.py:280
  dir:database/viewer/ [L]  [sym:database/tools/pull.py::update --writes--> it]  @ database/tools/pull.py:280
```

The coverage file shows its one generator and both writers, and the folder's edge apart; the remote reaches the file
in 3 steps (leg 3 of §6). The manifest shows its two writers, and the folder's two edges apart: on the tools of 13:31
they still stood among its writers ("through" the folder, S54's form). `impact` of `pull.py::update` says of the
coverage folder that the edge stands for none of the 6 nodes inside, and it passes into `tools/`, `samples/` and
`viewer/` as before (the files of all three are in layer 1 through the folder, `--all`).

## Seen in the system

New in this step:

- `database/tools/owner.py` lines 62 to 63: `Owners.groups` is dead code. Nothing in the repository calls it (§7).
- `database/tools/slicers/_template.py::slice_doc` is never called, by design (a form to copy): no defect.
- `database/tools/upload.py` repeats the line that reads `database_url` in three functions (429, 552, 718) and opens
  the connection three times (434, 555, 720). Not wrong: each upload closes the first connection around its file
  step (line 551 after it, line 686 before it) and opens a new one for the tables, because the server may drop an
  idle connection (comment, line 551). Three places to change when the key or the driver changes.

- `database/tools/pull.py` line 255: a kit file under `database/coverage/` takes the remote's copy without the
  three-way comparison that guards the other kit files (changed here, on the remote, or on both). By design (the
  comment of line 244), and the run names the files it wrote (line 268). To know, because the six files are tracked:
  after `coverage.py` or `watch.py` has run here, the next `pull.py --update` puts the remote's copies back until the
  tool is run again.

The items of phase 2 stand as reported in `convert/L.md`.

## Schema proposals

None.

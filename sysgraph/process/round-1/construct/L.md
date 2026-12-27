> **Historical record.** A working paper of the system graph's construction, round 1, phase 1 (build): "Builder L,
> round 1, phase 1 (build): block L (`database/`, `export/`, `.cache/`)". It records the state of the graph and the
> repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Builder L, round 1, phase 1 (build): block L (`database/`, `export/`, `.cache/`)

State of 2026-12-25 05:31 (local time), HEAD `6231c76`, branch `ui-shell`. `git status --short` shows only `?? sysgraph/`.

## 1. Delivered

In `sysgraph/blocks/L/`: `sets.jsonl`, `local_files.jsonl`, `file_attrs.jsonl`, `nodes.jsonl`, `edges.jsonl`, `dismissed.jsonl`, `NOTES.md`. This report. No `countersign.jsonl` yet: that is phase 2.

I wrote nothing else in the repository. The four generated library files modified on 2026-12-25 03:25 (`clause.csv`, `files.csv`, `database.sqlite`, `STATUS.md`) were written one minute before the commit of HEAD (03:26:50) and before the charter existed (04:03); they are unchanged against HEAD.

## 2. Counts

Definition: lines of each file of `sysgraph/blocks/L/` (`wc -l`), and tallies over those lines by a Python snippet that reads them back (05:31).

| What | Count |
|---|---|
| sets / declared local-only files / file roles | 3 / 31 / 60 |
| curated nodes | 96 = cmd 18, pat 16, mcptool 12, conv 27, dec 6, env 6, ext 6, api 5 |
| curated edges | 801 = reads 217, specifies 156, writes 110, governs 70, decides 42, exposes 42, checks 33, documents 31, generates 24, depends_on 20, tests 20, handled_by 10, calls_api 5, configures 5, imports 5 (all `dynamic=yes`), invokes 5, translates 4, expects 1, serves 1 |
| edge status | 798 verified, 3 unverified (section 6) |
| evidence items on nodes and edges | 1,454, in 30 evidence files, all of block L |
| dismissed candidates | 32 |
| roles | table 19, code 22, test 3, spec 3, spec_translation 3, doc 5, prompt 2, example 1, lockfile 1, log 1 |

Universe of block L: 685 tracked files (`git ls-files database export .cache`) = `raw/` 319, `text/` 319, `ocr/` 18, others 29. The 60 file roles are those 29 and the 31 local-only files. Tables of `database.sqlite` (sqlite3 read-only, names only): clause, decision, doc, files, jurisdiction, param, treaty, treaty_list.

From the toolsmith's build in memory (`sysgraph/tools/build.py --check`, 05:31:01, nothing written, 3.2 s):

| Block L | Result |
|---|---|
| errors / warnings | 0 / 0 |
| candidates | 163 = cli 17, data 117, env 10, mcptool 12, proc 6, dynload 1; 131 accounted, 32 dismissed, 0 open |
| cut edges block L must sign | 137 = W 81 (governs 55, realised_by 13, documents 6, reads 5, imports 1, specifies 1), A 34 (reads 21, offers 12, served_by 1), R 22 (reads) |
| cut edges block L wrote | 15, all unsigned: onto `mcp:tax-db` 6 and `agent/tools/doc_parse.py` 2 (A), `file:.env` 3 (W), `rule/*.csv` 4 (R) |
| edges of other blocks that end in block L | 2,267, of them 1,903 law-content edges of R (cites 726, uses_param 618, in_jur 559) |

Run again at 05:37:51, after the notes and this report were written: block L unchanged (0 errors, 0 warnings, 0 open, 137 to sign, 3 unverified). The hash of the whole graph moves while the other blocks build.

Whole graph at 05:31:01: `nodes=5182 edges=21139 errors=118 warnings=0 open_candidates=59 uncountersigned=602 unverified=3 hash=df7c106a72d7f289`. The 118 errors are `attrs.missing` of A (72) and T (46). One of A's concerns block L: `agent/tools/doc_parse.py` has no role yet, and two of my edges end on it.

## 3. Method

1. Inventory: `git ls-files database export`, `git status --short --ignored database export`, `ls`. Every file got a role or a set.
2. Code, file by file: for each relation the code shows, an edge with a quote of the line that does it. `sym:` sources where one function is the reader or writer. `generates` is file-level, with the writing function as a parallel `writes`.
3. Specs: `specifies` at file level and at section level, `translates`, the prohibitions as `conv` with `governs`, the dated decisions as `dec` with `decides`.
4. Everything is produced by a scratch generator that checks each row against the originals before it writes: the quote stands on one line of the file, the symbol exists and holds its evidence, the section anchor exists (through the toolsmith's own `sg_text.headings`), the end kinds are allowed, one generator per generated artefact, roles have their targets.
5. Reconciliation with the toolsmith's build, four runs: 05:01 (block L: 3 errors, 1 warning, 38 open candidates), a second run after my fixes and W's declaration of `.env` (0 / 0 / 0), 05:27 and 05:31 (0 / 0 / 0, 3 unverified by my own marking).

### Checks on my own work, and what they showed

- **Fault injection into my verifier**: 16 deliberately wrong rows, 16 caught, each by the intended check. The first run of this test was vacuous: I had used an invented quote, so most cases failed for the wrong reason. Redone with a real line.
- **Seeded sample 1** (30 edges of the code-level types, seed 20261225): each follows from its evidence line. Nothing changed.
- **Seeded sample 2** (34 edges of governs, decides, tests, generates, seed 7), then all 51 `governs` edges read one by one. This changed the result:
  - Two rules were applied to fewer files than their own reasoning covers. `conv:db-others-rows-untouched` now also governs `superseded.csv`, `scope.csv`, `leads.csv`, `blocked.csv`, `raw/` and `ocr/` (owner.py's docstring names each as owned; the kit's AGENTS.md says "rows, files or treaty pairs"). `conv:db-ai-text-english-quotes-original` now also governs `treaty.csv`, `treaty_list.csv`, `superseded.csv`, `leads.csv`, `blocked.csv`.
  - A second pass over every "never / do not / may not" of the spec (sections 1 to 5), the task sheet, the MCP spec and the export README found five rules without a node. Added: `conv:db-jurisdiction-rows-permanent`, `conv:db-no-placeholder-documents`, `conv:db-value-follows-provision`, `conv:db-no-empty-param-use-absence-record`, `conv:db-slicer-own-file-per-jurisdiction`.
  - The out-of-git decision: all 29 file targets checked with `git check-ignore` and `git ls-files` (all ignored, none tracked).
  - Three edges about the unopened samples files were marked `unverified` (section 6).
- **One wrong note, corrected.** A note on `conv:db-english-master-translation-follows` said the root AGENTS.md makes the Chinese spec the authority. That came from the AGENTS.md of the backup folder, which my session shows me as context, not from this repository's file. This repository's AGENTS.md line 60 says the opposite: English is the master. I found it while comparing with block W's node and corrected the note. No edge depended on it.

## 4. Files read

From the record of my own tool calls (268 calls), not from memory.

- **In full**: `database/tools/dbsource.py`, `fetch.py` (410 lines), `find.py`, `mcp_server.py`, `test_mcp_server.py`, `pull.py` (341), `upload.py` (768); `database/kit_root/AGENTS.md`, `CLAUDE.md`; `database/requirements.txt`; `export/README.md`, `export/README.zh.md`; `sysgraph/process/CHARTER.md`, the six schema files, and the toolsmith's `build.py`, `sg_base.py`, `sg_cand.py`, `sg_curated.py`, `sg_text.py`, `sg_universe.py`.
- **All lines, long lines cut at the display width** (200 to 500 characters): `database/database_spec.en.md` (617 lines), `database/database_mcp_spec.en.md` (67). What stands beyond the cut was read only where a search pulled it; the sentences I quote were each printed in full.
- **In part**: `database/tools/build.py` lines 1 to 327 and 1535 to 2357 (the slicer bodies 327 to 1535 by their `def` list and a search for file, process, network and dynamic-load calls: none); `collection_task_sheet.en.md` lines 1 to 86 and 142 to 243 (the example rows 87 to 141 through searches only); `session_log.md` lines 1 to 12, 201 to 211, 248 to 277; `STATUS.md` lines 1 to 22; `export/export.py` lines 1 to 32 and 98 to 164; `viewer/server.py` lines 1 to 24 and 128 to 178, `viewer/index.html` by its `api(` calls; the three Chinese translations by their first lines.
- **By their I/O lines with the enclosing function, not line by line**: `clause_diff.py`, `coverage.py`, `merge.py`, `ocr.py`, `owner.py`, `pairs.py`, `recite.py`, `watch.py`, `xfa_text.py`, the five files of `slicers/`.
- **Headers or names only**: the csv tables (first line), `database.sqlite` (table names), the file names under `database/samples/`, `.cache/remote/`.
- **Never opened**: `.env`, `key.md`, `database/clause.csv` beyond its header, the rows of the sqlite file, anything under `database/raw`, `text`, `ocr`, `index`, and the contents of `database/samples`.

## 5. Decisions I took

- A csv is its `file:` node. `mcp:tax-db`, `served_by` and `offers` stay with block A; block L has the `mcptool` nodes and their `exposes`.
- One `ext:supabase` for both parts; `depends_on` with attrs `part` and `mode`, since `reads` and `writes` may not end on `ext`.
- The viewer's five routes are `api` nodes although the kind is defined for the web host (proposal 5). None of the five occurs in `apps/` (`git grep` today: no hit).
- `database/.env` is a pattern, generated by `upload.py`: it is absent on this machine and never opened. No file with a secret's name exists in block L.
- A `conv` is a prohibition on an act. A column's format stays with `specifies`. Two working rules bind no artefact and have no node ("do not stop the rest of the work because one item was handed over"; "ask a person only in the seven handoff cases").
- `export/README.md` (role doc) `documents` the command and its outputs and `specifies` `mapping.csv`, whose columns it defines. It does not `specifies` `export.py`.
- Not modelled: `pull.py` without `--update` (it writes into a folder that holds no library); spec section 6 (suspended: one `decides` edge).

## 6. Unverified and open

- **3 unverified edges**, all about two files under `database/samples`, which the brief closed to builders: `README.md expects cmd:...run_slicers.py`; `README.md documents dir:database/tools/slicers/`; `run_slicers.py reads pat:database/samples/<name>/<id>.<ext>`. Each rests on spec section 4.9 and says so in its note. **Decision needed from the supervisor**: let the two small files be opened in phase 2, or waive the three edges.
- The `tests` edge `run_slicers.py → build.py` stays verified: the rule to run it is the spec's, and that the script loads `build.py` is the program's own extraction (`run_slicers.py:8`).
- The parts of files listed in section 4 as read in part or by I/O lines: a relation that shows in no I/O line and no search there would be missing.
- The 137 cut edges of other blocks were counted, not yet examined one by one.

## 7. Disclosures

- One `grep -l` of mine named the samples folder among its paths by mistake. It printed nothing from there.
- Because I declared `run_slicers.py` as a local file, the toolsmith's candidate listing printed 24 of its source lines. I did not open the file and wrote no edge from those lines. The 24 dismissals rest on the file names of the folder: 23 names are files there; the 24th, `kr.cita.pdf`, is not a file but, by the candidate's own line, the document id handed to `build.slice_kr_pdf(doc_id, text)`.
- During one self-test case my verifier looked for a quote in the undeclared ignored file `database/.clause_before.csv`. Nothing was printed; the check now skips such a path before reading.
- Scratch folder `...\scratchpad\sysgraph\L\`: deleted at the end, checked by listing. Every Python run used `PYTHONDONTWRITEBYTECODE=1`; `sysgraph/` holds no `__pycache__`.

## 8. Needs from other blocks

- **A**: keep `mcp:tax-db` with `served_by` and the 12 `offers`; give `agent/tools/doc_parse.py` a role; confirm my 8 cut edges.
- **W**: keep `.env` declared; confirm my 3 `reads file:.env`; settle the doubled rules with me (proposal 6).
- **R**: confirm `export.py reads rule/{rule,variable,predicate,decision}.csv`.
- **Supervisor**: the decision of section 6; the schema proposals; the stale bytecode below.

## Seen in the system

Each item was checked against the original today.

1. **A dry run of the upload rebuilds the library.** `database/tools/upload.py` line 407 runs the full build before the `--dry-run` tests at lines 532 and 682, which then print "dry run: nothing written". The generated files are rewritten locally all the same.
2. **The MCP spec contradicts itself on logging, and the server's docstring is wrong.** `database_mcp_spec.en.md` line 19: "each query goes to `cases/_log/find.jsonl`"; line 40: "the service does not touch logs". `mcp_server.py` line 8 says "Nothing is written."; `Library.log_find` (line 126) appends to that file.
3. **The MCP spec names another server class.** Line 36: "FastMCP of the Python `mcp` package"; the code (line 234): `from mcp.server.mcpserver import MCPServer`.
4. **The master language is not carried through.** Spec line 9: the English versions apply. Line 480 still says "See `database/数据库MCP规范.md` (English copy `database/database_mcp_spec.en.md`", and lines 607 and 608 say "its English copy". The docstrings of `build.py`, `clause_diff.py`, `dbsource.py`, `fetch.py`, `ocr.py`, `recite.py`, `viewer/server.py`, `mcp_server.py` and `test_mcp_server.py` cite the Chinese file names. Consequence in the graph: the program's `implements` edges of that code end on the translation's sections, so a query for the code behind a section of the master misses it.
5. **A pull runs code from the bucket.** `pull.py` `load_owner`: `exec(compile(get(url, key, e["key"]).decode("utf-8"), "owner.py", "exec"), mod.__dict__)`.
6. **A pull changes tracked files without a commit.** By my 61 `writes` edges of `pull.py`, `--update` can write 23 tracked files here when the remote differs: the four reader tools, the MCP spec and its translation, the six files of `coverage/`, `session_log.md`, nine tables including the generated `files.csv`, and `agent/tools/doc_parse.py` of block A. This is by design (spec section 4.5); it matters for whoever manages the tree.
7. **Constants kept equal by hand** across `dbsource.py`, `upload.py`, `fetch.py`, `build.py`, `pull.py` (examples in proposal 3).
8. `test_mcp_server.py` line 16 imports `read_csv` and never uses it.
9. `tools/xfa_text.py` is named by no spec, task sheet or kit AGENTS.md ("xfa": 0 hits in the four files). `export/` has no spec and no test; the viewer has no spec.
10. **For the cleaning duty**: `database/tools/__pycache__/` and `database/tools/slicers/__pycache__/` (git-ignored, newest file 2026-11-26 01:35, not from this work).

## For the toolsmith

- `sg_cand.add` (lines 70 to 78): for a key seen again it lowers `line` to the smallest and keeps the `text` of the first site, so a candidate can show one line's number with another line's text (seen on `data:database/tools/pull.py:manifest.json`).
- The `implements` edges that end on a translation (item 4 above) could be routed to the master's section through `translates`.

## Schema proposals

Six, each with three real examples and their quotes, in `sysgraph/blocks/L/NOTES.md`:

1. `reads` / `writes` onto `ext`, or a kind for a remote store: the upload → remote → reader path is not a data path today.
2. Curated `calls` with `dynamic=yes`: the slicers call the build's helpers through a module handed to them.
3. A type `mirrors` for constants kept equal by hand.
4. `reads` / `writes` onto `dir`: kit membership is decided by folder.
5. The `api` kind: "of the web host" does not fit the viewer's own server, and the id has no server part.
6. One rule stated in AGENTS.md and in a spec becomes two `conv` nodes with no relation: three pairs between W and L.

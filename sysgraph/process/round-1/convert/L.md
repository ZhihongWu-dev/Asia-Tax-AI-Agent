> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder L, round 1, phase 2 (convert): block L (`database/`, `export/`, `.cache/`)". It records the state of the
> graph and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Builder L, round 1, phase 2 (convert): block L (`database/`, `export/`, `.cache/`)

State of 2026-12-25 11:02 (local time), HEAD `6231c76`, branch `ui-shell`; `git status --short` shows only `?? sysgraph/`.
I wrote in `sysgraph/blocks/L/` and this report, nowhere else. Phase 1 is in `construct/L.md`; this report says what changed since.

## 1. Result against the definition of done

`python sysgraph/tools/build.py --check --block L --candidates`, last runs at 11:08:10 and after the last edit of this report (section 9):

| Block L | Result |
|---|---|
| errors / warnings | 0 / 0 |
| open candidates | 0 |
| unverified | 0 (907 of 907 edges, 96 of 96 nodes verified) |
| cut edges still to sign | 168 for L to sign, 42 written by L, all unsigned (phase 3) |

Whole graph at my test build of 11:01:54: `nodes=5372 edges=23762 errors=52 warnings=0 open_candidates=64 uncountersigned=762 unverified=0 hash=33fb5cb502595bd8`. The 52 errors and 64 open candidates are block T's. The hash moves while the other blocks convert.

## 2. What was converted

Source of the numbers: `edges.jsonl` now against my copy of the phase-1 file, compared by (src, type, dst): 801 → 907 edges, **191 added, 85 removed, 11 changed**.

1. **S14, the samples.** Opened exactly `database/samples/slicers-2026-10-23/README.md` and `run_slicers.py`. The three `unverified` edges hold as written and are verified at the originals; one got its section as attrs. The two files also gave: 3 `tests` (the run exercises `slicers/my.py`, `ae.py`, `th.py`; `in.py` has no entry in the run), 3 `documents`, 3 dynamic `calls`, 4 `mirrors` (the script repeats by hand how `build.slice_doc` calls a slicer; the README's results table and the family table of spec §4.3 are kept in step by hand), and better evidence on 4 edges and 2 nodes.
2. **S15, the remote as a store.** 13 `reads ext:supabase` (`dbsource.py` 6, `upload.py` 6, `pull.py` 1) and 7 `writes` (all `upload.py`), each from the symbol whose own line holds the SQL statement or the HTTP request, with attrs `part` and what is read or written. `depends_on ext:supabase` went from 12 to 2 (`dbsource.py::Remote._connect`, `upload.py::main`: where the connection is opened).
3. **S16, dynamic calls.** 50 curated `calls`, all `dynamic=yes`: `build.py` 12, `upload.py` 8, `pull.py` 6, `mcp_server.py` 6, the slicers 9, `run_slicers.py` 3, `owner.py` 2, `merge.py` 2, `find.py` 1, `viewer/server.py` 1. Found by read-only scans for five things: functions handed over as objects, attribute loads on a handed module, calls through a parameter, methods without a `calls` edge in the test build, module-level aliases.
4. **S17, S23, O13, `mirrors`: 75.** Constants copied by hand 8 (7 between code files, `SPEC_VERSION` from `build.py` to the spec); functions that must give the same result 11 (`pull.py`/`upload.py` 4, `slicers/my.py`/`build.py` 3, the error answer `err` of the five MCP server modules 4); names of table rows in code or a mapping 4; the library's jurisdictions and scope counts restated in documents 3; documents and their sections 31; onto W's house rules 18 (9 rule to rule, 2 decision to rule, 7 from documents). 25 of the 75 are cut edges (W 18, R 4, A 3).
5. **S18, folders.** 5 `reads` and 4 `writes` on a `dir` where the code takes whatever the folder holds (`upload.py::lead_files`, `generated_files`; `build.py::load_slicers`; `pull.py::update`), and 3 `decides`. They replace 33 `reads` of `upload.py` and 33 `writes` of `pull.py` (32 onto single files and 1 onto a pattern each) and 9 `decides`. Files the code names keep their own edges. Check: the last step of `path ext:supabase file:database/tools/find.py --carry` is printed as `[sym:database/tools/pull.py::update --writes--> dir:database/tools/, which contains it]`.
6. **What sections 6 and 8 of my report left open.** S20: 26 `documents`, 11 onto environment keys, 11 onto externals, 4 others. S25: the six stale mentions of three MCP specs explained (`stale:` dismissals; 32 → 38 rows). 26 older dismissal reasons rewritten: the 24 of the samples script now rest on the script's own lines, 2 of `dbsource.py` named an edge that the S15 conversion replaced. Files read in part: every Python file of the block is now read in full except `build.py` (section 6). That reading gave 5 `reads set:database/raw/**` at the functions that open an original (`build.py` `ocr_pages`, `xml_text`, `slice_all`, `check_docs`; `ocr.py::main`) and the deletion under `--force` on `fetch.py::save writes set:database/raw/**`.
7. **The legs of §9.1**: section 4.

## 3. Counts

Definition: lines of the files in `sysgraph/blocks/L/` read back by a script at 11:02; cut edges from `cut.csv` of the test build of 11:01:54.

| What | Count |
|---|---|
| curated edges | 907 = reads 207, specifies 156, writes 88, mirrors 75, governs 70, documents 57, calls 50, exposes 42, decides 36, checks 33, generates 24, tests 23, depends_on 10, handled_by 10, calls_api 5, configures 5, imports 5, invokes 5, translates 4, expects 1, serves 1 |
| added since phase 1 | 191 = mirrors 75, calls 50, documents 26, reads 23, writes 11, decides 3, tests 3 |
| removed since phase 1 | 85 = reads 33, writes 33, depends_on 10, decides 9 |
| changed since phase 1 | 11 = depends_on 3, specifies 2, documents 1, expects 1, exposes 1, reads 1, tests 1, writes 1 |
| curated nodes | 96, as in phase 1; 3 changed (the samples command and pattern, the note of `ext:supabase`) |
| sets / local files / file roles | 3 / 31 / 60, unchanged |
| dismissed candidates | 38 = data 32, stale 6 |
| evidence items | 1,756 on nodes and edges, in 54 files; 10 of the files lie outside block L, never as an edge's first item |
| nodes of block L in the test build | 1,940, of them sym 293, sec 136, file 60 |
| edges of the test build with L in the column `block` | 8,529 = curated 907, mechanical 7,622 |
| cut edges written by L | 42 = W 21 (mirrors 18, reads `.env` 3), A 12 (specifies 4, mirrors 3, documents 1, governs 1, reads 1, tests 1, writes 1), R 8 (mirrors 4, reads 4), A and W together 1 (documents `ext:qwen3-vl`) |
| cut edges for L to sign | 168 = W 94 (governs 55, realised_by 13, mirrors 7, calls 6, documents 6, reads 5, imports 1, specifies 1), A 40 (reads 21, offers 12, mirrors 5, calls 1, served_by 1), R 34 (reads 22, calls 6, mirrors 5, documents 1) |

## 4. The legs of charter §9.1 through block L

I first read the mechanism in the originals, then asked `query.py --snapshot <test build> path` (builds of 10:48 and 11:02, same answers).

| Leg | Mechanism in the code | Walk printed | Holds |
|---|---|---|---|
| 5: library build → `clause.csv` | `build.py::main` (line 2221) writes it at line 2282 | `--flow` from `cmd:database/tools/build.py`, 2 steps (`exposes`, `writes`); `--carry` from the file, 1 step (`generates`) | yes |
| 5: `clause.csv` → A's law index | `law_index.py::build` line 213, `read_csv("clause.csv")` | `--flow` and `--carry`, 1 step, A's cut edge | yes |
| 4: library tables → R's evaluator | `rule/tools/common.py::Library` reads the tables (lines 337 to 349); `eval.py::RuleSet.__init__` takes it at line 43 | `--carry`, 2 steps, for param, jurisdiction, doc, treaty, decision, clause | yes, by carry |
| the same leg by `--flow` | | 3 steps through `cmd:rule/tools/build.py --reads--> file:database/param.csv` (`rule/tools/build.py:7`) and the rule build's `main` | a detour; R's edge, named in section 7 |

With `tax_db=supabase` the same two paths run through the remote. I checked those legs as well:

- `clause.csv` → remote: `path file:database/clause.csv sym:database/tools/upload.py::copy_rows ext:supabase --flow` prints `main` (reads, line 422) → `upload_all` (458) → `copy_rows` (733) → `writes` (331). The mechanism.
- remote → A's law index: `--carry` prints `Remote.rows` (reads, `dbsource.py:95`) → `Remote.clauses` (122) → A's `law_index.py::read_csv` (62). The mechanism.
- remote → R's evaluator: `--carry` prints `Remote.rows` → `Library.__init__` (`common.py:336`) → `RuleSet.__init__` (`eval.py:43`). The mechanism.
- remote → folder (`pull.py --update`): `--carry` prints `pull.py::get` (reads, line 75) → `update` (215) → `param.csv` (286). The mechanism.
- **A filled table → remote is not printed by one walk.** The data goes up from `local_tables` (reads, `upload.py:123`) to `main` (408) and down to `upload_all` and `copy_rows`. `path file:database/param.csv ext:supabase --flow` prints a detour over the library build and `clause.csv`; `--carry` prints a false chain over `file:database/tools/build.py`, which `upload_all` reads for a hash (line 652). With the tool as a station the answer is right: `path file:database/param.csv file:database/tools/upload.py ext:supabase --flow` prints `local_tables` reads the table, `copy_rows` writes the remote. No edge of mine is missing: every station has its edge. I added no second `reads` at `main` (section 5). The cause is in the walks: section "For the toolsmith".

## 5. Decisions, each with its check

- **A helper that returns what it read keeps the edge; its caller reaches the artefact by `calls`.** I did not add `upload.py::main reads <table>` beside `local_tables reads <table>` to make the flow walk of the last bullet of section 4 print. Check: `main` names no table (line 408 is `local, heads = local_tables()`), ten such edges would rest on one cause, and the carry walk and the station form already print true legs. If the supervisor wants the single walk, ten edges at `main` with lines 408 and 123 as evidence should give table → `main` → `upload_all` → `copy_rows` → remote; I did not build that, so it is not tested.
- **`watch.py::main depends_on ext:official-sites` kept**, although `main` passes through `fetch.get`: it chooses the address and reports the site's answer (stated in the note). Check: it puts the sites at layer 1 of `impact database/tools/watch.py --up --kinds ext`.
- **`check_docs` carries `reads` beside `checks` on `set:database/raw/**`.** Check: it opens every registered original itself (`build.py:1824`), and `main`, which reads and checks the tables, carries both types in the same way.
- **Not mirrored**: the tables' encoding and the small csv readers repeated in the tools (the dialect is the tables' format); `setting()` of `dbsource.py` and `pull.py` (different rules); the environment note in five code docstrings (no block mirrors code onto a house rule; three of the five send to `database/requirements.txt`, which carries the mirror); the jurisdiction codes in the dispatch of `build.py` and two slicers (a branch on a key whose rows are permanent; a new jurisdiction gets its own slicer file, spec §4.9); the collectors' upload rule against W's `conv:upload-only-when-asked` (opposite rules for two audiences, reported below).
- **`err` mirrored as a star from the library's server** to the four other server modules (`rule/tools/mcp_server.py`, `optimization/tools/mcp_server.py`, `agent/tools/case_server.py`, `agent/tools/read_core.py`). Check: the five bodies are equal statement for statement; no file names another, so no side is the derived one.
- **Still not modelled: `pull.py` without `--update`.** Check: `main` refuses a folder that holds `database/doc.csv` (lines 328, 334 to 337), so here it writes nothing of the graph.

## 6. What stays open, and why

- **Nothing unverified, no open candidate, no error.**
- **`build.py` lines 327 to 1535 (the slicer bodies) are not read line by line.** Read: the parts behind the mirrors of `slicers/ae.py` and `slicers/my.py`, and the list of every function there with its docstring and all comments. Scanned today: the 50 functions (48 top-level, 2 nested) and 68 module-level statements of lines 327 to 1534 hold no call that touches a file, a process, the network or the environment, or loads code (`xml_text`, which begins at line 1535, has its edge). Scanned earlier in this phase: handed-over functions, aliases, repeated constants and functions, ids of table rows. A relation none of these shows would be missing.
- **Read in part, as in phase 1**: `session_log.md`, `STATUS.md`, the three Chinese translations (first lines), `viewer/index.html` (API calls, external addresses, category lines), and the long lines of the spec beyond the display width where no search pulled them.
- **Cut edges**: 42 of mine wait for signatures, 168 wait for mine. Both belong to phase 3. I examined none of the 168 yet.

## 7. Needs from other blocks

Each lead below is for its owner to verify; the evidence lies in the owner's file.

- **W**: sign 21. A lead: `requirements.txt` line 24 says "same pins as database/requirements.txt", a `mirrors` from the root file onto `file:database/requirements.txt`.
- **R**: sign 8. Two leads. (1) The flow detour of path 4: `cmd:rule/tools/build.py reads file:database/param.csv` rests on line 7 of the rule build; the reader of the tables is `common.py::Library`. (2) `rule/tools/eval.py` lines 586 to 589 write out the id pattern `"%s.outbound_wht.%s"` and four parameter names (`dividend_rate_reduced`, `holding_pct_min`, `dividend_rate_other`, `dividend_rate`): the same kind of thing as R's mirrors from `optimize.py` and `savings_map.py` onto `file:database/param.csv`.
- **A**: sign 12, and 1 together with W. A lead: `agent/tools/textutil.py` holds `CN_DIGIT` (line 11) and `cn2int` (line 120); `database/tools/build.py` holds the same table as `CN_NUM` (line 82) and its own `cn2int` (line 85). `build.py` entered git with `0973ce1` (2026-11-02), `textutil.py` with `3401499` (2026-11-04), so A's side is the later one.
- **A and the supervisor, for uniformity**: A writes `reads ext:supabase` at four consumers in its own code; L writes it at the reading method of `dbsource.py`, and the consumer reaches it by `calls`. Both are true. They give walks of different length: `path ext:supabase file:agent/tools/law_index.py --flow` is one step and does not show `dbsource.py`.
- **Supervisor**: the decision of section 5, first bullet; proposal 7.

## 8. Scope (S40)

No node of block L exists only for the cloud deployment or for accounts. Check: the five targets of `schema/scope.csv` lie in block W, and my 96 nodes are the library's commands, patterns, MCP tools, viewer routes, rules, decisions, environment keys and externals. The remote library (`ext:supabase`) is maintained and stays as it is.

## 9. Checks and disclosures

- **Runs of the check or a test build**: 22 in this phase whose table for block L stands in my session record, from 09:12:28 to 11:08:25 (local time, the record's UTC plus one hour). The first two, before any change, showed for L 0 errors, 0 warnings, 0 open candidates, 3 unverified. From 09:20:51, after conversion 1, every run showed 0 errors, 0 warnings, 0 open candidates, 0 unverified. The cut edges for L to sign rose from 137 to 168 as the other blocks converted. `--stale` at 10:58:51: the 8 stale mentions of block L (6 keys) are all "explained". The check never broke while T changed the tools.
- **Every row was written by a script** that takes each quote from its original at that moment: on one line, 10 to 240 characters, on at most 3 lines, with the line number guarded by a piece of the line. After the last change of the edges (11:01) all 1,756 evidence items were read against their originals again: 0 problems; every end of every edge exists in the test build.
- **Opened under S14**: the two samples files, nothing else in `database/samples`. Never opened: `.env`, `key.md`, `database/clause.csv` beyond its header, the rows of the sqlite file, anything under `database/raw`, `text`, `ocr`, `index`.
- **Table rows** were touched only by read-only counts and key comparisons that print ids, counts and column names: `param.csv`, `doc.csv` (columns id, file, category), `jurisdiction.csv` (11 codes and names), `scope.csv` (status, region), `treaty_list.csv` (row count), and the example rows of the task sheet against five tables.
- **Other blocks' files**, lines read for evidence or checks: `rule/tools/common.py`, `eval.py`, `build.py`; `agent/tools/law_index.py`, `textutil.py`; `AGENTS.md`, the root `requirements.txt`; the sources of blocks W, R, A; `convert/A.md` and `convert/R.md` for what they ask of L.
- **Run**: the sysgraph tools (`build.py --check`, `build.py --out` into my scratch folder outside the repository, `query.py`), read-only `git`, and scripts that only read. Nothing of charter §11's list. I read my own session record, outside the repository, for the times of the runs.
- **Scratch folder** deleted at the end, checked by listing; `PYTHONDONTWRITEBYTECODE=1` throughout; `sysgraph/` holds no `__pycache__`.
- **Last check**: 11:08:10, `--check --block L --candidates --stale`, after the body of this report was written: L 0 errors, 0 warnings, 0 open candidates, 0 unverified, 168 to sign; whole graph `hash=bebfa347bc0ac79d`. The run that followed the last edit of this report showed the same four zeros. No stale mention comes from this report or from `blocks/L/NOTES.md` (`--check --block T --stale`, searched for both paths).

## Seen in the system

New in this phase. Each was checked against the original today; none was run.

1. **An interrupted first pull cannot be resumed once `database/doc.csv` is written.** `pull.py` line 16 says "an interrupted pull resumes". `main` refuses a folder that holds `database/doc.csv` (lines 328, 334 to 337) and points to `--update`; `--update` refuses a folder without the snapshot (lines 211 to 214); `fresh` writes the snapshot last (line 187).
2. **The task sheet's example rows are out of step with the tables.** `collection_task_sheet.en.md` lines 95 to 99: five example rows of `param.csv` have 12 fields under the 14-column header of line 93. Line 121 (line 119 of the Chinese sheet) says `treaty_list.csv` has "no real row yet"; the table has 731 rows.
3. **The viewer knows nine categories.** `viewer/index.html` lines 75 to 77 and 85 to 86 label categories 1 to 9, and line 177 orders them; the spec has categories 10 and 11 (lines 84, 85) and `doc.csv` holds documents of both. Such a group is shown under its bare number and sorts first.
4. **Opposite upload instructions.** The collectors' `kit_root/AGENTS.md` (lines 33 to 35) and the task sheet (line 39) say upload after `PASSED` "without asking anyone"; the repository's `AGENTS.md` line 63 says never to run `upload.py` unless asked. Each is right for its reader; a session that sees both has a conflict.
5. **Two copies of `parse_csv` differ.** The same reader of csv bytes stands in two files: `pull.py` lines 110 to 114 also remove a byte-order mark inside a column name; `upload.py` lines 98 to 103 do not.
6. **A count written as a number.** `coverage.py` line 111 writes `18` (2 subjects × 9 slots) although it imports `build` (line 22), which holds `SLOTS`.
7. `owner.py::Owners.groups` (line 62) has no caller. `slicers/in.py` and `slicers/_template.py` are not exercised by the samples run.
8. The MCP spec (lines 5, 40) and its translation (lines 3, 38) name three MCP specs by the names they had before commit `47b7d29` (2026-11-26).

The ten items of `construct/L.md` stand.

## For the toolsmith

- **A walk that goes up and then down.** A reading helper returns its result to its caller, and the caller hands it down to a writer: `local_tables` → `main` → `upload_all` → `copy_rows`. `--flow` cannot leave the helper, `--carry` cannot enter the callee, so neither prints "filled table → remote" (section 4). A walk that may take a carry step from a reader to its caller and then flow steps would print it in one query, in every block.
- **Carry through a file node.** `path file:database/param.csv ext:supabase --carry` goes from `build.py::main` (which reads the table) to `file:database/tools/build.py` and on to `upload_all`, which reads that file's bytes for a hash. A change of a table does not change the tool's bytes.
- S47 works for the samples pattern, and an edge on a `dir` answers for the files inside (section 2, item 5).

## Schema proposals

Proposals 1 to 6 of phase 1 are decided (S15, S16, S17, S18, S19) and applied. One new, with three quoted examples in `blocks/L/NOTES.md`:

7. **A node for a module-level constant.** `mirrors` of constants sit on files today, so seven `mirrors` edges start or end on `file:database/tools/build.py` in the test build (five of L, one of R, and one for the messages the task sheet quotes), six of them for constants and each for other ones, and a change of one constant notifies the readers of all.

> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder L, round 1, step 2b: closing round". It records the state of the graph and the repository on 2026-12-25,
> the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row
> "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day.
> Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`,
> `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder L, round 1, step 2b: closing round

2026-12-25. Repository `Asia-Tax-AI-Agent`, branch `ui-shell`, HEAD `6231c76` (`git rev-parse --short HEAD`, 17:59);
`git status --short` shows `?? sysgraph/` only. Read first, to the end: `RULINGS-2b-close.md` (set 5, S84 to S103) with
its rows in `LEDGER.md`, and `RULINGS-2b-close-2.md` (set 6, S104 to S109), which appeared at 17:38 while I worked and
which I read at about 17:55. I wrote in `sysgraph/blocks/L/edges.jsonl`, `nodes.jsonl`, `NOTES.md` and this file, nowhere
else. Nothing is countersigned. The task named one note; reading the two sets against my sources changed more, and
all of it is listed here.

**Last check** (18:02:16, `python sysgraph/tools/build.py --check --block L --candidates`; the same line with `--stale`
at 18:02:21, from my test build of 18:01:57, and once more at 18:07:39, after this report was written and with no
source of block L changed since 18:02:16):

```
block   errors warnings open_candidates cut_to_sign unverified
L            0        0               0         230          0
nodes=5448 edges=24911 errors=0 warnings=0 open_candidates=0 uncountersigned=869 unverified=0 hash=8a1f23b20d71892c
```

The totals move while other blocks write (block A's sources changed between my test builds of 17:50:54 and 17:52:55,
two `specifies` edges more, and its `edges.jsonl` carries the time 17:58:07, before these checks); block L's part is
mine.

**Since ruling S110 the state is another**: 947 edges in `blocks/L/edges.jsonl`, and the last check line is the one in
the section "After S110" at the end of this file. Sections 1 to 4 describe the state of 18:02 and are left as written.

## 1. What changed

Counts are rows of `blocks/L/edges.jsonl` against the copy I took at 16:32:03, before any change.

| | before | now |
|---|---|---|
| edges | 914 | 974: 9 keys removed (8 `calls`, 1 `writes`), 69 added (9 `calls`, 40 `writes`, 20 `reads`), 905 kept |
| kept edges changed | | 38 with another note, 1 of them with other attrs, 1 with two quotes more |
| `calls` / `reads` / `writes` | 50 / 208 / 94 | 51 / 228 / 133; the 18 other types as before |
| `reads` by placement (opening words of the note, attr `what`) | 189 own access, 17 loaded content (then under other opening words), 1 presence, 1 clause 4 | 203 own access, 22 loaded content, 2 presence, 1 clause 4 |
| `writes` by placement | 93 own access, 1 clause 3 | 92 own access, 41 clause 3 |
| nodes | 96 | 96, one note changed (`ext:supabase`) |
| `NOTES.md` | 43 lines | 43 lines, brought to the new state |

`dismissed.jsonl` (41), `local_files.jsonl` (31), `file_attrs.jsonl` (60), `sets.jsonl` (3): unchanged, byte for byte.

**S101, the note.** Your count holds. Counted at 18:00 over the five `edges.jsonl` (rows whose `src` or `dst` is
`ext:supabase`): L 27 (2 `depends_on`, 14 `reads`, 8 `writes`, 3 `documents`), R 6 (`reads`), W 2 (`documents`), A 0,
T 0; the `nodes.jsonl` of L and W declare the node, those of A, R and T do not. The note now reads: "Block W declares
the same id for the same remote (...), and the build merges ext nodes by id. Block A, which used this id when the node
was written, no longer declares it, and no edge of block A touches the node (ruling S101; ...)".

**S93, 8 `calls` out and 9 in.** Each stood at a helper that calls whatever it is given; each now stands at the function
that hands the callee over (`dynamic: yes`, attr `via`, first quote = the hand-over line). Out: `build.py::slice_sections`
onto `ae.py::_Heads.match`, `ae.py::_Groups.groups`, `my.py::_SecHeads.match`, `my_marginal`, `in_title`; `pick_run` and
`split_paras` onto `cn2int`; `find.py::search` onto `Library.body`. In: `slicers/ae.py::slice_doc` onto `_Heads.match` and
`_Groups.groups`; `slicers/my.py::schedules` and `::sections` onto `_SecHeads.match`; `build.py::slice_my` and
`slicers/my.py::sections` onto `my_marginal`; `build.py::slice_in` onto `in_title`; `build.py::slice_cn` onto `cn2int`;
`mcp_server.py::Library.find` onto `Library.body`. Checked with plain `grep` over the block's Python files (the kit is
git-ignored, `git grep` does not see it): `cn2int`, `my_marginal`, `in_title` and `Library.body` are never called by
name, only handed over (build.py:500, 504, 1050, 1223; slicers/my.py:96; mcp_server.py:114); the three methods belong
to objects that the slicers hand to `slice_sections` in place of a compiled pattern (slicers/ae.py:36, 42;
slicers/my.py:60, 95), which calls `regex.match` and `m.groups()` on whatever it is given (build.py:922, 925).

**S84, one folder edge out, 12 notes.** `pull.py::update --writes--> dir:database/coverage/` is gone: `update` rewrites
six files that all have nodes and holds an edge on each (pull.py:280, 255-257; it clears and deletes nothing there);
the six notes say that no folder edge stands beside them.
The three folder edges of `update` on `tools/`, `samples/`, `viewer/` stay by (b) and say so, as do the notes of the
two `write_snapshot` edges on `.pulled/` and of `export.py::main` on `export/out/` (it makes and fills the folder).

**S95, 40 clause-3 `writes`**, each note opening "Hands down the content (charter §7, clause 3; S95)", attr `through`.
- 13 where content that the body builds or brings in goes to a writer: `build.py::main` onto `STATUS.md` and
  `set:database/text/**`; `fetch.py::main` onto `set:database/raw/**` and `doc.csv` (through `save`); `pull.py::update`
  onto `.pulled/` and its `manifest.json`; `upload.py::main` and `upload_jur` onto both, `upload_all` onto the manifest;
  `dbsource.py::Remote.rows` and `Remote.digest` onto `pat:.cache/remote/<id>/` (through `Remote.cached`).
- 27 at `pull.py::main`, a selection: it builds the two sets of names of `--keep` and `--take` from the command line
  (pull.py:333) and hands them to `update`, where membership decides whose rows a table stores (236-241, 285-286), whose
  files a set holds (291, 293, 296-298) and whose copy a kit file keeps (255, 258). Targets: the 11 tables, the 3 sets,
  the 10 named kit files and the 3 kit folders. Read against the ledger's precedent `agent/tools/reasons.py:254`.
  This is the thinnest group of the block; see §3, point 1.

**S87, 5 `reads` and 18 notes.** `test_mcp_server.py::main` takes rows by attribute from the `Library` that
`build_server` returns (lines 46, 51, 56, 83, 85): `param`, `doc`, `clause`, `decision`, `blocked`. The 17 notes of the
tool methods of `Library` now open "Takes the loaded rows of <table> from self.<attr> (line N)"; `Library.__init__` onto
`clause.csv` says that it also counts the loaded rows (line 73; S104, second case).

**S85 and S106, 15 `reads`.**
- 1 test of presence: `dbsource.py::Remote.clause --reads--> pat:.cache/remote/<id>/` (the cache file of the clause
  table, line 111; `what`: existence only).
- 1 own access found on the way: `export/export.py::main --reads--> pat:export/out/` (line 152 hashes every file under
  the folder into `manifest.json`: content taken for another artefact, so S106 does not cover it).
- 13 at `pull.py::update` onto the kit's files: the 3 folders and the 10 named files. Line 251 hashes the copy here of
  every kit path; a copy changed here and on the remote stops the update before its first write (271-274 before 279).
  The access therefore does not only serve the write of the same file. See §3, point 2.
- Said openly: at 17:50 I had written 23 such `reads`, among them 10 where the hash only spares a write of the same
  bytes (the 6 generated files of `coverage/`, the collectors' `.env`, the 3 sets, line 291 through `same()`). S106,
  which I read five minutes later, says no `reads` is owed for those; I took the 10 out at 17:58. The older edge of
  that kind, `ocr.py::ocr_doc --reads--> set:database/ocr/**` (phase 1), stays: its note says what the access is.

**S107, 7 notes.** `viewer/server.py::table` makes the path from the name it is given and holds the `reads` onto seven
tables; eight functions of the module call it, each for its own tables (checked by parsing the module: every call has
a literal name). Each note now names the callers of its table with their lines and says that a walk through `table`
does not show that each caller reaches each table. No other helper of block L with several targets has more than one
calling function (`local_tables`, `lead_files`, `generated_files`, `load_snapshot`, `init_csvs`, `secret`: one each;
the two `write_snapshot` and `Remote.cached` write the same targets for every caller).

**S98, no edge, one note.** `export.py::commit_of` gives git the folder names `database` and `rule` (lines 95-96, called
at 151); the manifest stores the answers (155). I wrote no `reads` onto `dir:database/` or `dir:rule/`: git gets two
folder names and answers from its own records, the code takes no content of the folders. The `invokes` edge onto
`ext:git` now says both questions and this decision, with the lines 96 and 151 as second and third quote. §3, point 5.

No change by S86 (the class edge of `Library` stands at the holder), S88 (no `cmd` holds a `reads` or `writes` here),
S99, S100, S105, S108, S109. No schema proposal.

## 2. Asked again on the graph

Test builds into my scratch folder (`build.py --out <scratch> --block L`), before any change (17:05) and at the end
(18:01). Between them: 70 edges more in the whole graph, of which block L's curated part is +60; no node changed;
candidates of block L unchanged (cli 17, data 85 and 32 dismissed, dynload 1, env 10, mcptool 12, nocaller 19 and 3
dismissed, proc 6); cut rows 867 to 869 (my two new edges onto `agent/tools/doc_parse.py`). The build places each new
edge on the line of its first quote inside the source symbol (pull.py:333 for the 27, pull.py:251 for the 13).

The 27 walks and views printed in `L-2b.md`, asked on both builds: 22 answer the same. The five that differ:
1. `path file:database/param.csv ext:supabase --flow`: same length; now through `build.py::main --writes--> STATUS.md`
   and `upload_all`, which reads it and writes the remote (before: through `clause.csv` and `upload.py::main`).
2. `path ext:supabase file:database/tools/find.py --carry`: was 2 steps through `Library.body` and `find.py::search`,
   the false carry that S93 removes; now 3 steps, `pull.py::get`, `update`, `dir:database/tools/`.
3. `brief file:database/coverage/matrix.csv`: the list of folder producers is gone (S84).
4. `brief pat:database/.pulled/manifest.json`: written by 2 before, 6 now; producers of the folder 2 before, 5 now.
5. `impact sym:database/tools/pull.py::update`: layer 1 from 66 to 67 nodes (`dir:database/coverage/` out, the
   snapshot folder and its manifest in).

New answers: a change of `database/tools/owner.py` is carried to `param.csv` in 2 steps through the folder `reads` of
`update` (the walk found before went through `merge.py::main`, which calls `Owners`); `cmd:database/tools/pull.py`
reaches `param.csv` in 2 flow steps through the clause-3 edge of `main`.

## 3. For the supervisor: lines I drew, with what is due if you rule otherwise

1. **The 27 selection edges at `pull.py::main` (S95).** I wrote them because the two sets come from the command line,
   are built in the body and are applied by membership to choose what is stored, which is the ledger's own precedent;
   `dry_run` is a switch and holds none. They are thin: tables and sets only for a jurisdiction changed on both sides;
   the 13 on kit files hang on the one word `tools`. One filter strikes them (src `pull.py::main`, type `writes`).
2. **The 13 `reads` of `update` on the kit's files (S85 against S106).** Ground: with a copy changed on both sides the
   body writes nothing anywhere, so it does not "do the same with any bytes". If you read the stop as part of the
   write of that file, S106 lets them stay as true (each note says what the access is) or one filter removes them.
3. **`Library.stamp` and `self.version`.** No edge: the dict holds counts, digests and the time of `STATUS.md`, built by
   `__init__`, not rows, a column or a key; every tool is reached from the tables through `__init__` and
   `build_server` (asked: `param.csv` to `mcptool ...::clause`, 3 steps). 6 rows if ruled loaded content.
4. **S84 on `tools/` and `viewer/`.** The folder edges of `update` (and now of `main`) stay by (b) and the ledger row
   of S78, although all 18 and 2 kit paths there have file nodes (`database/.pulled/manifest.json`, paths only). Read
   alone, the last sentence of S84 would give 20 file edges per source instead.
5. **S98 and git.** 2 rows if a status query through git counts as a read of the folders (`dir:rule/` cut, for R).
6. **S93 on a duck-typed object.** `ae.py::slice_doc --calls--> _Groups.groups` is curated from the function that
   hands the object over; the other possible source is `_Heads.match`, which returns it.
7. **Thin clause 3 of the first batch.** `upload.py::main` onto `.pulled/manifest.json` (thinnest), `build.py::main`
   onto `set:database/text/**` (a selection: the rows decide which texts the folder keeps).
8. **No edge**: `ocr.py::main` to `ocr_doc` (the row only locates the file read and the file written); `Library.find`
   to `log_find` (the log rule); `pull.py::fresh` (runs only where no library is; not modelled); `upload_all` onto
   `.pulled/` (it relays the tables). No edge rests on a folder-existence test alone (`log_find` 129, `pull.py::local`
   54, `load_slicers` 1638, `lead_files` 167 and 177, `generated_files` 186, `build.py::main` 2285), nor on the guards
   that S106 names (`init_csvs` 121 and 124, `build.py::main` 2292, `slice_all` 2194, `fetch.py::save` 268,
   `pull.py::update` 297).

## 4. Checks run

| time | what | result |
|---|---|---|
| 17:05:45 | test build before any change | L 0, 0, 0, 230, 0; `edges=24841 hash=7e559c04170a0dc5` |
| 17:09, 17:23 | test builds after S101, S93, S84, then S95 (13), S87, S85 | L 0, 0, 0, 230, 0; `edges=24847`, `24867` |
| 17:31, 17:37 | `--check --block L --candidates` (and `--stale`) | 0 errors, 0 open; `hash=ed7466b7d8c8fa0c`, then `62d6a332aba4edff` |
| 17:50:39 | check after the 23 `reads` and 27 `writes` at `pull.py` | L 0, 0, 0, 230, 0; `edges=24917 uncountersigned=869` |
| 17:58:56 | test build after S106 (10 out) and S107 | `edges=24911 hash=b9bcea4a4d120cd0` |
| 18:01:57 | test build after the notes were made exact about `--take tools` | `edges=24911 hash=8a1f23b20d71892c` |
| 18:02:16 | last check, above | the same line |

My own checks after every change: each of the 2,012 evidence quotes found in its original (10 to 240 characters, on at
most 3 lines), 0 faults; JSON Lines form, LF, final newline, unique keys, all `verified`, 0 faults; the first quote of
each of the 506 `sym`-sourced edges lies in the body of its symbol, except the 12 `exposes` at a command's entry line,
as before. Every line number in a new note is asserted against the original by the script that wrote it; twice such
an assertion stopped a script before it wrote (`find.py` line 133 and `pull.py` lines 242 and 243, each one off in my
draft).

Cut edges at the build of 18:01 (`cut.csv`, column `writer`; signers split on `|`), all unsigned: 44 written by L
(W 21, A 14, R 8, A and W 1; two more than before, both onto `agent/tools/doc_parse.py` for A), 230 for L to sign
(W 95, R 89, A 42, T 4; six of R's are its class edges onto the remote, signed with W). A's two announced edges are
in my list.

Originals read in this round (read-only, nothing run): `database/tools/build.py` (117-125, 248-322, 2160-2353),
`fetch.py` (84-104, 216-226, 258-406), `pull.py` (1-56, 78-340), `upload.py` (122-147, 381-470, 494-500, 556-660,
700-714, 752-764, its other file accesses and its options by search; never run), `dbsource.py` (28-70, 84-190),
`mcp_server.py` (44-232), `find.py`, `test_mcp_server.py` (18-109), `owner.py` (76-100), `ocr.py` (50-112), the hand-over
lines of `slicers/ae.py` and `slicers/my.py`, the file accesses and options of `watch.py`, `coverage.py`, `merge.py`
and the other tools by search, `database/viewer/server.py` (20-162), `export/export.py` (93-162),
`database/.pulled/manifest.json` (paths only); of other blocks `agent/tools/reasons.py` (250-256),
`agent/tools/orchestrate.py` (160-166, 650-661), `optimization/tools/optimize.py` (276-294, 347-353), the five
`edges.jsonl` and `nodes.jsonl`; `A-2b.md` (lines 70-116, 296-320, 494-512), `R-2b-close.md`.

## Seen in the system

Read in the code, not run.
- `database/tools/pull.py --update --take tools` replaces every kit file whose copy here differs from the kit's, one
  changed here only as well: line 255 tests `"tools" in take` before line 258 would keep such a file. The docstring
  (lines 20-24) and the help text (line 318) speak of what changed on both sides and say the lead files go "the same
  way, file by file". A collector who settles one conflict with `--take tools` loses unpublished edits of other kit
  files.
- `export/export.py` never clears `--out`; line 152 hashes every file found under it, so `manifest.json` of a run also
  lists files that an earlier run left there.

My scratch folder is empty; no `__pycache__` under `sysgraph/`; `blocks/L/` holds no `countersign.jsonl`. Looked at
18:11:41, after the folder was emptied: `git status --short` shows `?? sysgraph/` only, and the check prints the line
above again.

## After S110

Added 2026-12-25 from 18:17 on, after the supervisor's rulings on this report: `RULINGS-2b-close-2.md`, section "L"
(S110 to S113; the file of 18:16:35, read to the end). Sections 1 to 4 above describe the state of 18:02 and are left
as written; what S110 changes in them is listed under "What no longer holds above". S110 also confirms point 7 of §3
(the 14 other clause-3 `writes` stand); S111, S112 and S113 confirm points 2 to 6 and 8. None of them asks anything
more of me.

**S110 checked against the originals before I acted.** Read again: `database/tools/pull.py` lines 1-27 and 204-340
(the file of 2026-11-20 19:15:03, 15,985 bytes), `agent/tools/reasons.py` 240-262, `database/tools/build.py` 2252.
- Line 333: `main` splits `--keep` and `--take` into two sets and hands them to `update`; it computes neither from the
  library's material. Holds.
- Lines 229-243: `update` compares the rows of each jurisdiction here, in the snapshot and on the remote; `g in keep`
  (236) and `g in take` (239) are reached only where all three differ. Holds.
- Line 258: `"tools" in keep` is reached only for a kit file changed here and on the remote. Holds.
- Line 255: `"tools" in take` is tested for every kit file that is here, is not generated, and whose copy differs
  from the kit's and from the snapshot's, whether the remote changed it or not. Two sentences of the ruling are
  therefore not exact for `--take tools`: "the same for the kit files" and "In a run without a conflict nothing
  depends on them" (it is the first defect under "Seen in the system"). The decision does not rest on them. The names
  `keep` and `take` occur in `update` only in its parameter list (208) and in these four conditions (checked on the
  syntax tree of the function; `kept` and `taken` are sets that `update` fills itself), so each is a value the callee
  only tests in a condition, which S95 excludes, and neither names a piece of material that `main` computed or
  brought in.
- The two examples of the ruling: `reasons.py:254` tests each sentence number against the set `lines` that `build` is
  given (line 216), and `build.py:2252` hands the document rows to `slice_all`. Where `lane_prepare` computes `lines`
  (block A) I did not open.

I find S110 right for block L and removed the edges.

**The 27 keys removed** (18:20:40), each `sym:database/tools/pull.py::main --writes--> <target>`, each a clause-3 edge
written at 17:50 (note opening "Hands down the content (charter §7, clause 3; S95): a selection", attr
`through: update`, four quotes):
- 11 tables: `file:database/jurisdiction.csv`, `file:database/treaty.csv`, `file:database/treaty_list.csv`,
  `file:database/doc.csv`, `file:database/param.csv`, `file:database/decision.csv`, `file:database/scope.csv`,
  `file:database/leads.csv`, `file:database/superseded.csv`, `file:database/blocked.csv`, `file:database/files.csv`;
- 3 sets: `set:database/raw/**`, `set:database/text/**`, `set:database/ocr/**`;
- 10 kit files: `file:database/requirements.txt`, `file:database/database_spec.en.md`, `file:database/数据库规范.md`,
  `file:database/collection_task_sheet.en.md`, `file:database/采集任务单.md`, `file:database/database_mcp_spec.en.md`,
  `file:database/数据库MCP规范.md`, `file:agent/tools/doc_parse.py`, `file:database/kit_root/AGENTS.md`,
  `file:database/kit_root/CLAUDE.md`;
- 3 folders: `dir:database/tools/`, `dir:database/samples/`, `dir:database/viewer/`.

`main` keeps its `exposes` onto `cmd:database/tools/pull.py` and its three `reads` (`env:supabase_url`,
`env:supabase_key`, `file:database/doc.csv`: existence only). Every other line of `edges.jsonl` is byte for byte the
line of before, in the same order (compared with a copy taken at 18:18). No note of another edge mentioned the 27:
I searched the notes and attrs of the 947 other rows and the five other source files for the selection and for
`main` of `pull.py` with its hand-over, and read in full the 33 notes that name `pull.py` together with `main`,
clause 3 or the two options; they describe the code or `update`'s own edges. None is reworded. `nodes.jsonl`,
`dismissed.jsonl`, `local_files.jsonl`, `file_attrs.jsonl`, `sets.jsonl`: unchanged, byte for byte.

**Counts before and after.** Rows of `blocks/L/edges.jsonl`, and the two test builds into my scratch folder
(18:20:22 before the removal, hash `8a1f23b20d71892c`; 18:20:54 after it, hash `ca8d9b42f0667023`).

| | before | after |
|---|---|---|
| edges of block L | 974 | 947 |
| `writes` | 133 | 106; the 20 other types as before (`reads` 228) |
| `writes` by placement | 92 own access, 41 clause 3 at 9 symbols | 92 own access, 14 clause 3 at 8 symbols |
| `writes` onto a `dir` | 6 | 3 (`update` onto `tools/`, `samples/`, `viewer/`) |
| producing edges (`writes` and `generates`) | 157, of them 34 onto a folder, a pattern folder or a set (10 targets) | 130, of them 28 (the same 10 targets) |
| `reads` and `writes` with a `sym` source | 360 | 333 (one more has a `file` source, as before) |
| evidence quotes of `edges.jsonl` and `nodes.jsonl` | 2,012 | 1,904, each found in its original, 0 faults |
| the graph | 24,911 edges, 5,448 nodes | 24,884 edges, 5,448 nodes: 27 gone, none new, no other edge with another field |
| candidates of block L | 150 accounted, 35 dismissed, none open | the same; no row of `candidates.csv` changed |
| cut rows | 869 | 868: `pull.py::main --writes--> file:agent/tools/doc_parse.py` is gone |
| cut rows written by L | 44 (W 21, A 14, R 8, A and W 1) | 43 (W 21, A 13, R 8, A and W 1) |
| cut rows for L to sign | 230 (W 95, R 89, A 42, T 4) | the same |

**`NOTES.md`** (43 lines): lines 3, 23, 27, 37 and 39 brought to this state. Line 23 now counts 14 clause-3 `writes`
at 8 symbols and says in one sentence that an option which the callee only tests in a condition holds no edge (S110,
with the five lines of `pull.py`); line 27 counts 3 `writes` onto a `dir` and 28 producing edges onto the 10 folders
and sets, and says what the "27 nodes inside" the three kit folders are (26 files and one pattern; none has a
producing edge of its own, counted again on the build of 18:20:54); line 37 has 947 of 947 edges verified; line 39
names the build of 18:20 with its hash and the cut counts above. The build after this edit (18:24:47) has the same
hash.

**Asked on the two builds.**
- The 27 walks and views printed in `L-2b.md`: all 27 print the same before and after the removal. What §2 says of
  them (22 as before the closing round, five that differ) holds for the final state.
- `path cmd:database/tools/pull.py file:database/param.csv --flow`: 3 steps instead of 2: `exposes` (pull.py:311), the
  mechanical `calls` from `main` to `update` (pull.py:333), `update --writes--> param.csv` (pull.py:286). This is what
  the ruling says carries it.
- `brief file:database/param.csv`: written by 4 instead of 5.
- `impact sym:database/tools/pull.py::main`: layer 1 from 57 nodes (127 in layer 2, 954 deeper) to 2
  (`cmd:database/tools/pull.py`, `file:database/tools/pull.py`) and nothing deeper. `calls` carries a change from the
  callee to the caller (`schema/edge_types.csv`: impact `dst>src`), so a change of `main` is no longer carried to what
  `update` writes; `path --flow` and `neighbors` show the way down. Recorded as what the graph now answers, not as an
  objection.
- `path file:database/tools/owner.py file:database/param.csv --carry` (the first new answer of §2): the same.

**What no longer holds above.** §1: the column "now" of the table (974 edges, 133 `writes`, 41 clause 3; against the
copy of 16:32:03 the round now adds 42 keys, 9 `calls`, 13 `writes` and 20 `reads`, since all 27 were among the 69
added) and the second bullet under S95 (of the 40 clause-3 `writes` of the round the 13 of the first bullet remain;
14 with the one of before the round). §2: the graph has 43 edges more than before the round, not 70, and block L's
curated part 33, not 60 (24,841 to 24,884; 914 to 947); "pull.py:333 for the 27"; the second new answer (now the walk
of 3 steps above); the cut rows (868, one new edge of mine onto `agent/tools/doc_parse.py`: the `reads` of `update`).
§3: point 1 is ruled (S110); in point 4 the words "(and now of `main`)" are void. §4: 43 cut rows written by L, one
more than before the round.

**Last check** (18:24:52, `python sysgraph/tools/build.py --check --block L --candidates --stale`, after the edit of
`NOTES.md`; the same line from the check of 18:20:49 and the test builds of 18:20:54 and 18:24:47; the 8 stale places
are explained by the dismissals 33 to 38, as before):

```
block   errors warnings open_candidates cut_to_sign unverified
L            0        0               0         230          0
nodes=5448 edges=24884 errors=0 warnings=0 open_candidates=0 uncountersigned=868 unverified=0 hash=ca8d9b42f0667023
```

Nothing is countersigned. I wrote in `sysgraph/blocks/L/edges.jsonl`, `sysgraph/blocks/L/NOTES.md` and this file,
nowhere else; nothing outside `sysgraph/` and my scratch folder was written, nothing of the system was run.

My scratch folder is empty again. Looked at 18:29:57, after it was emptied: `git status --short` shows `?? sysgraph/`
only (HEAD `6231c76`, branch `ui-shell`), no `__pycache__` under `sysgraph/`, no `countersign.jsonl` in `blocks/L/`,
and the check prints the line above again.

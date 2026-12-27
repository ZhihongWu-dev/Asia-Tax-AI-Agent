> **Historical record.** A report of round 1 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 1: worker L (library: `database/` tracked files, `export/`,
> `.cache/`)". It describes the working tree of that day; phase 1 was audited and committed on 2026-12-27 (commit
> `fe4ac12`, "Campaign phase 1: fix the open defects, enforce move preconditions, audited";
> `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line numbers are those of the tree
> at the time of writing. Current instead: the closing of each defect in `sysgraph/process/defects/DEFECTS.md`, the
> code and specs as committed, and the contract `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not
> cite as the current design.

# Campaign round 1: worker L (library: `database/` tracked files, `export/`, `.cache/`)

2026-12-27, at commit `5c94492` plus the uncommitted work of the other workers. Every item was re-read in the code or text it
names before anything changed (rule 1). Line numbers are those of the files as they stand after my changes.

## Checks run

| Check | Result |
|---|---|
| `python database/tools/test_mcp_server.py --root database` (§6), after all changes | `tax-db checks: PASSED` |
| `python export/test_export.py` (new) | `export checks: PASSED` (6 checks). In the old code it fails the check "a file no manifest listed is left and not listed": the manifest hashed everything under `--out` |
| Kit patches: all six applied with `git apply -p1` one after the other to copies of the current kit files in my scratch | all applied; the 10 Python files parse (`ast.parse`); the viewer's script passes `node --check`; every example row of both task sheets has as many fields as its header (csv parse) |
| Patched `pull.py` `main`, run with `fresh`/`update` stubbed (no network) | empty folder → pull; library and no marker → refused as before; library and `.pulled/incomplete` → the pull resumes; marker and `--update` → refused with "has not finished" |
| `python sysgraph/tools/build.py --check --block L` | errors 0, warnings 0, open candidates 0, to_sign 0, own_disputed 0, unverified 0 |

Line endings: the Python writes turned three CRLF files into LF (`dbsource.py`, `find.py`, `数据库MCP规范.md`). I restored
CRLF to match their HEAD blobs. `git diff --stat` for my paths now shows only the real lines (14 files, 66+/39-).

## Items

### 2 (doc) — stale names in the database MCP spec
- **Verified now: yes, for my part.** `database/database_mcp_spec.en.md:5` named `rule/规则层MCP规范.md`,
  `optimization/优化层MCP规范.md` and `agent/案卷MCP规范.md`, and `:40` named `agent/案卷MCP规范.md`. The translation had
  the same at `:3` and `:38`. None of these files exists: `ls` lists `rule/rule_mcp_spec.md`,
  `optimization/optimization_mcp_spec.md` and `agent/case_mcp_spec.md`.
- **The other parts no longer hold.** No file `agent/polish_agent_spec*` exists. A grep of `agent/*.md` for
  `flowchart.example.json` finds only the archived memo `agent/备忘.md:78`, which does not name that path.
  `deploy_guide.en.md` is deleted. The "22" referred to an old STATUS count.
- **Change:** the names are corrected in both languages (line 5). Line 5 also pointed the library spec at its Chinese
  translation, `数据库规范.md`; it now names the master, `database_spec.en.md` (twice, in both languages).
- **Graph:** the six `stale:` dismissals that explained these mentions are removed (`dismissed.jsonl`, former rows 33-38).
  Edge 553 requoted; NOTES line 33.
- **Proposed marking:** Fixed 2026-12-27.

### 5 (doc) — "nothing is written" vs the find log
- **Verified now: yes.** `mcp_server.py:126-132` (`log_find`) appends to `cases/_log/find.jsonl` when the folder exists.
  The spec said "each query goes to" that file (`:19`) and also "the service does not touch logs" (`:40`). The
  docstring said "Nothing is written" (`mcp_server.py:8`).
- **Change:**
  - Spec `:19` now says the query is appended when that folder exists.
  - Spec `:40` now says "The one file the service writes is the query log of `find` (§2)". The translation matches (`:17`, `:38`).
  - The docstring `:8` now names that one write.
- **Graph:** edges 568 and 753 requoted.
- **Proposed marking:** Fixed 2026-12-27.

### 6 (doc) — FastMCP vs `MCPServer`
- **Verified now: yes.** Spec `:36` said FastMCP; `mcp_server.py:234` has `from mcp.server.mcpserver import MCPServer`.
- **Change:** spec `:36` (both languages) now says "`MCPServer` of the Python `mcp` package (2.x, `mcp.server.mcpserver`)".
- **Graph:** edge 885 requoted.
- **Proposed marking:** Fixed 2026-12-27.

### 7 (doc) — the tools and the spec name the Chinese translations
- **Verified now: yes.** In tracked files: the docstrings `dbsource.py:2`, `find.py:2`, `mcp_server.py:2` and
  `test_mcp_server.py:2`, and MCP spec `:5`. In kit files: `build.py:2, 12, 71, 1733`, `clause_diff.py:2`,
  `fetch.py:12, 182, 374`, `ocr.py:1`, `recite.py:2`, `viewer/server.py:9`, and `database_spec.en.md:480, 607, 608`
  (with the translation `数据库规范.md:479, 606, 607`, which called the English master its "English copy").
  `upload.py:70-74` names the Chinese files on purpose (it uploads them) and is unchanged.
- **Change:** the four tracked docstrings and spec line 5 now name the English masters. The kit part is the patch
  `kit-patches/L-07-english-masters.patch` (15 hunks).
- **Graph:** edge 170 requoted.
- **Proposed marking:** Fixed for the tracked files; the kit part is Owner decision (OWNER entry A).

### 9 rest (hygiene) — duplicated constants, missing tests
- **Duplicated constants: verified, and each copy has a reason.** Proposed **By design**:
  - `pull.py` is standard-library only so that it runs before anything is installed (`pull.py:7-8`), so it cannot import
    `upload` or `build`.
  - `dbsource.py` is tracked and must work in a checkout without the kit; `upload.py` is a kit file outside git
    (`.gitignore:84-88`).
  - `fetch.py` cannot import from `build.py`, because `build.py` imports `fetch` (`build.py:37`
    `from fetch import is_official`).
  - The graph records the copies as `mirrors` edges (77 in block L, e.g. `fetch.py → build.py` with
    `what = DOC_FIELDS, TREATY_PARTS, DOC_TYPES, CATEGORIES`), so a change shows its other places.
- **Missing tests:**
  - `export/export.py` now has `export/test_export.py`. **Fixed.**
  - `xfa_text.py` and the viewer are kit files; a test of them would be a new kit file. **Owner decision** (OWNER entry B).
- **Graph:** node `cmd:export/test_export.py` (role `test`), `exposes`, `invokes` onto `cmd:export/export.py`, and
  `tests` onto `file:export/export.py`. Six dismissals cover the test's temporary files. NOTES lines 12 and 40.
- **Proposed marking:** Fixed (export test); By design (copies); Owner decision (kit tests).

### 38 (doc) — task sheet rows, treaty_list example, viewer categories, old spec names
- **Verified now: yes.**
  - In both task sheets, five of the six `param.csv` example rows have 12 fields against 14 in the header (csv parse).
    A script compared each example row with the table: all are identical except for the two empty trailing fields.
  - The treaty_list heading says "there is no real row yet", but `database/treaty_list.csv` has rows; the first is `ae.eg`.
  - The viewer labels categories 1-9 only (`viewer/index.html:75-77, 85-86`, order at `:177`), but `fetch.py:43` and
    spec §2 have 10 and 11.
  - The old spec names are item 2, fixed there.
- **Change:** the patch `kit-patches/L-38-task-sheet-viewer.patch`:
  - adds `,,` to the five rows;
  - replaces the template with the real row `ae.dz` of `treaty_list.csv`, copied as it stands;
  - adds categories 10 and 11 in both languages and in the order list.
- **Proposed marking:** Fixed for the spec-names part; the rest is Owner decision (kit upload, OWNER entry A).

### 53 (flow) — `coverage/` takes the remote's copy on `--update`
- **Verified now: yes, and it is intended.** `pull.py:204-205` `is_generated` covers `database/coverage/` and the
  collectors' `.env`. `pull.py:244` says "coverage/ and .env follow the remote", and the docstring `:24-25` says
  "coverage/ takes the remote's". `coverage.py` regenerates the folder at any time (`coverage.py:7`).
- **Proposed marking:** By design (the docstring states it; rerunning `coverage.py` recovers the local view).

### 58 (flow) — export never clears `--out`; the manifest lists earlier files
- **Verified now: yes.** The old line 152 hashed every file under `out.rglob("*")`, and nothing removed anything.
- **Change:** `export/export.py`:
  - The two writers record each file in `WRITTEN` (`:32, 43, 52`), and the manifest hashes only those (`:170`).
  - `previous_files` (`:110`) reads the previous manifest. Files it listed that this run did not write are deleted
    (`:171-172`); paths with `..` or absolute paths are ignored.
  - A file no manifest listed is never touched. I did not delete the whole folder, because `--out` may name any folder.
  - The docstring and both READMEs say so. The new test covers the three cases.
- **Graph:** edge 843 removed (`main` no longer reads the whole folder). A new `reads` from `previous_files` onto
  `pat:export/out/manifest.json` (S85: the read decides a deletion). Edge 368 gains `mode` and a new note, and edge 603
  is requoted.
- **Proposed marking:** Fixed 2026-12-27.

### 60 (doc) — the MCP spec points to a renamed Chinese file
- **Verified now: yes.** Spec `:40` and translation `:38` named `agent/案卷MCP规范.md`.
- **Change:** both now name `agent/case_mcp_spec.md` (with item 2).
- **Proposed marking:** Fixed 2026-12-27.

### 63 (doc) — "one process shared by the three agents"
- **Verified now: yes.**
  - `grep -l tax-db .claude/mcp/* .claude/agents/* .codex/agents/*` finds nothing; only `.mcp.json:3` registers it.
  - `agent/retrieval_spec.md:125-126` (§5.3) says no case agent mounts tax-db since 2026-11-03.
- **Change:** spec §4 `:45` (both languages): no write tools and no identity; since 2026-11-03 no case agent mounts
  `tax-db`, which reads through `tax-read` (§5.3); the service stays in `.mcp.json` for sessions working in the
  repository. Line 5 now says "read-only queries of the library" instead of "for the agent layer".
- **Not mine:** `agent/case_mcp_spec.md:143` (§7) still says the front, analysis and review agents mount `tax-db`.
  Please route to A (it may be part of item 62).
- **Graph:** edges 553 and 886 requoted.
- **Proposed marking:** Fixed 2026-12-27 for the library spec; the case spec sentence goes to A.

### Kit items: patches only (§3), each listed for OWNER.md

| Item | Verified now | Patch | What it changes |
|---|---|---|---|
| 4 | yes: `upload.py:407` runs the full build before the dry-run exits at `:532`/`:682` | `L-04-upload-dry-run.patch` | a dry run skips the full build and reads the generated files as they stand; the acceptance `build.py --jur` writes nothing (`build.py:2225` help); `--dry-run` gets a help text |
| 37 | yes: `pull.py:16` promises a resume, but `:328, 334-336` refuse a folder with `doc.csv` and `--update` refuses one without a snapshot (`:211-214`); `parse_csv` differs between `pull.py:114` and `upload.py:103`; `coverage.py:111` writes 18 as a literal | `L-37-pull-resume-parse-csv-slot-cells.patch` | `fresh` writes `database/.pulled/incomplete` first and removes it after the snapshot; `main` resumes a first pull while the marker is there, and `--update` refuses while it is there. `upload.parse_csv` strips a BOM from header names like `pull.parse_csv`. `coverage.SLOT_CELLS = 2 * len(build.SLOTS) - len(build.INDIVIDUAL_ONLY)` (18 today, as `build.coverage_slots` counts them, `build.py:2045-2063`). A folder interrupted under the old `pull.py` has no marker and still needs `database/doc.csv` deleted by hand |
| 46 (`Owners.groups`) | yes: `owner.py:62-63` has no caller; a grep for `.groups(` over all `*.py` finds no call on an `Owners` | `L-46-owner-groups.patch` | removes the method. Please record it in `process/cleanup/REGISTER.md` (it is already a Candidate there; I do not edit that file) |
| 57 | yes: `pull.py:255` tests `"tools" in take` before `:258` could keep a file changed here only | `L-57-pull-take-tools.patch` | `--take tools` applies only to files changed on both sides; a file changed here only is kept, as the docstring `:20-25` and help `:318` say |
| 8 | yes: `pull.py:194-201` `exec`s `owner.py` fetched from the bucket; run from this checkout's `database/tools/`, the default folder is the repository root (`:322`), and this checkout has `database/.pulled/`, so `pull.py --update` here would rewrite tracked files (`:247-286`) | none | a decision, OWNER entry C |
| 39 | yes: `database/kit_root/AGENTS.md:33-34` and `collection_task_sheet.en.md:39` tell collectors to upload as soon as acceptance passes; the root `AGENTS.md` says never run `upload.py` unless asked | none | two audiences; OWNER entry D |

## Questions for OWNER.md (please copy)

| # | Question | Options | Evidence | Raised by |
|---|---|---|---|---|
| A | Upload the kit patches of worker L (items 4, 7, 37, 38, 46, 57) to the collectors? | (1) apply them to the kit files and upload the kit (`upload.py --tools` by the owner); (2) apply some; (3) leave the kit as it is | `sysgraph/process/campaign/kit-patches/L-*.patch`; each applies to the current kit files (checked in a copy) | L |
| B | Should the kit files `tools/xfa_text.py` and `viewer/` get tests? | (1) yes, as new kit files (I write them as patches); (2) no: the viewer is a read-only browser and `xfa_text` runs inside every build (`build.py:36`) | defect 9; `grep` finds no test importing them | L |
| C | `pull.py --update` runs the `owner.py` fetched from the bucket, which anyone with the publishable key can write; run from this repository, it would rewrite tracked files. Keep it so? | (1) keep (the rule of ownership travels with the remote); (2) use the local `tools/owner.py` and warn when the remote's differs; (3) also refuse `--update` in a git work tree unless `--to` is given | `pull.py:194-201, 322, 247-286`; `database/.pulled/` exists in this checkout | L |
| D | Collectors upload without asking (kit `AGENTS.md:33-34`, task sheet `:39`); the repository's `AGENTS.md` forbids running `upload.py` unless asked. Is the split by audience intended? | (1) yes: say so in both texts (collector folder vs this repository); (2) collectors also ask first | defect 39; NOTES of block L line 30 reports the two rules | L |

## Requests to other workers

- **A:** `agent/case_mcp_spec.md:143` (§7, and its `.zh.md`) still lists `tax-db` among the mounts of the three agents;
  `.claude/mcp/*.json` and `agent/retrieval_spec.md:125-126` say none mounts it (defect 63's other half).
- **A (countersign):** four of my edges were requoted and now show `sign.stale` in `A/countersign.jsonl`: row 8
  (`database_mcp_spec #3 --mirrors--> case_mcp_spec #5`), 13 (`database_mcp_spec --specifies--> mcp:tax-db`),
  17 (`test_mcp_server --tests--> mcp:tax-db`) and 216 (`database_mcp_spec #4 --specifies--> mcp:tax-db`).

## Graph rows (block L)

- **edges.jsonl (888 → 891):**
  - requoted: 170, 553, 568, 603, 753, 885, 886;
  - changed (attrs and note): 368;
  - removed: the former 843;
  - added: `previous_files --reads--> manifest.json`, and for `test_export`: `exposes`, `invokes`, `tests`.
- **nodes.jsonl:** + `cmd:export/test_export.py`.
- **file_attrs.jsonl:** + `export/test_export.py` (role `test`).
- **dismissed.jsonl:** six stale rows removed; six temporary-file rows of the test added.
- **NOTES.md:** lines 12, 33, 37 and 40.
- **Check:** `--check --block L` is 0 in every column.

## Files changed

- Tracked:
  - `database/database_mcp_spec.en.md` and `database/数据库MCP规范.md`;
  - `database/tools/mcp_server.py`, `test_mcp_server.py`, `dbsource.py`, `find.py` (docstrings only);
  - `export/export.py`, `export/README.md`, `export/README.zh.md`;
  - new: `export/test_export.py`.
- Kit patches: `sysgraph/process/campaign/kit-patches/L-04, L-07, L-37, L-38, L-46, L-57`.
- Graph: `sysgraph/blocks/L/*`.
- Nothing committed. My scratch (`scratchpad/campaign/L/`) is emptied at the end.

## Countersignatures given (end of round)

W requoted `conv:law-content-is-not-code` after changing the rule (defect 16). I opened `AGENTS.md:53` and each target, and
signed all 20 cut edges as `confirm` in `blocks/L/countersign.jsonl`:

- 18 `governs` edges onto files of `database/` (re-signed): the 12 `*.csv` files match the glob `database/*.csv`, and
  the six spec files and translations fall under "the specs";
- the new `governs` edge onto `export/mapping.csv`, which the rule names itself;
- W's `sec:README.md#taxrora --documents--> dir:export/` (`README.md:13`).

After that, `--check --block L` is 0 in every column, `to_sign` included.

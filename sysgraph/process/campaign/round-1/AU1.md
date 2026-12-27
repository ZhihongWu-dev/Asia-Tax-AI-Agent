> **Historical record.** A report of round 1 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 1: auditor AU1 (workers L and T)". It describes the working
> tree of that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open
> defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to
> "round 4"). Line numbers are those of the tree at the time of writing. Current instead: the closing of each defect
> in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 1: auditor AU1 (workers L and T)

2026-12-27, read-only, at `5c94492` plus the uncommitted tree. Line numbers are the working tree's at the time of the
audit (W was still editing `apps/api/server.py` while T wrote, so T's server.py numbers are shifted, see note N2).
Contract read in full: `BRIEF-AUDIT.md`, `CAMPAIGN.md`. Evidence read: `DEFECTS.md` rows 2, 4-9, 37-42, 53, 57, 58, 60,
63, 65; `V1-result.md` items 5-9, 37-39, 53; `V3-result.md` items 2, 40-42; `LEDGER.md` table rows 2, 4, 57, 58, 60, 63, 65.
Then the diffs, then `round-1/L.md` and `round-1/T.md` claim by claim.

## Checks run

| Command | Last lines |
|---|---|
| `python database/tools/test_mcp_server.py --root database` | `tax-db checks: PASSED` |
| `python export/test_export.py` | 6 × `ok`, `export checks: PASSED` |
| the same test against `git show HEAD:export/export.py` (scratch copy with the same tables) | 3 × `ok`, 3 × `FAIL` (the deletion, the foreign file, the second-run list), `export checks: FAILED (3)` |
| `cd apps/web && npm run build` (`tsc -b && vite build`, `package.json:8`) | `✓ built in 390ms`; only the >500 kB chunk notice; `dist/brand/` = `apple-touch-icon.png`, `favicon.svg` |
| `python sysgraph/tools/build.py --check --block L` and `--block W` | every block 0 in every column; `nodes=5537 edges=25758 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=3cd951b35322af37` |
| the six kit patches: `git apply --check -p1` each against scratch copies of the current kit files, then all six applied in order | each applies alone; all six apply in sequence; the 10 patched `.py` files pass `ast.parse` |
| patched `pull.py` `main` with `fresh`/`update` stubbed (my own script) | empty → fresh; library without marker → refused (rc 1); library + `.pulled/incomplete` → fresh; marker + `--update` → "has not finished" (rc 1); library + `--update` → update |
| patched task sheets: every ```` ```csv ```` block parsed with `csv` | every row has as many fields as its header, both languages |

## Hard limits

- **Kit files not edited: holds.** `find database/tools database/viewer database/kit_root database/samples database/*.md … -newermt "2026-12-27 12:00"` lists only the four tracked tools and the two tracked MCP spec files. Against the kit snapshot `database/.pulled/manifest.json` (sha256 per file): `owner.py`, `pull.py`, `upload.py`, `build.py`, `fetch.py` match it byte for byte (`owner.py`'s mtime 2026-12-27 01:47 is before the campaign; its hash `bf2db561…` equals the manifest's). The kit files that differ from the 2026-11-20 snapshot (`coverage.py`, `watch.py`, the specs and task sheets) all have mtimes of 2026-11-26 or earlier.
- **Law content: holds.** `git status` shows no change to `database/*.csv`, `rule/*.csv`, `optimization/*.csv`, `export/mapping.csv`.
- **Goals documents: unchanged** (`git status`). **Secrets:** no key-like string in the L/T diffs, the new test or the patches (grep for `sk-…`, `eyJ…`, `postgres…@`: 0).
- **Line endings:** `git diff --stat` for L and T paths shows only the real lines (16 files, 2670+/67-, of which 2619 are the notices).

## Per defect: worker L

| # | Result | Evidence |
|---|---|---|
| 2 | **PASS** | `database_mcp_spec.en.md:5` and translation `:3` now name `rule/rule_mcp_spec.md`, `optimization/optimization_mcp_spec.md`, `agent/case_mcp_spec.md`; grep for the three Chinese names over tracked `*.md`/`*.py` outside `sysgraph/process`, `archive` finds only the generated `sysgraph/STATUS.md:308-313` (old build, rebuilt by the supervisor). The polish spec is in `archive/polish-stage-2026-11-06/` (no `agent/polish_agent_spec*`); `deploy_guide*` absent. |
| 5 | **PASS** | spec `:19` and `:40`, docstring `mcp_server.py:8` now match `log_find` (`mcp_server.py:126-132`: append only `if folder.is_dir()`). Note N1. |
| 6 | **PASS** | spec `:36` says `MCPServer` (`mcp.server.mcpserver`) = `mcp_server.py:234`; the other three services use the same class (`rule/tools/mcp_server.py:159`, `optimization/tools/mcp_server.py:326`, `agent/tools/case_server.py:1638`), so the "shared" convention of §3 holds. |
| 7 | **PASS** (tracked part Fixed; kit part a patch) | the four tracked docstrings now name English masters (diff). `L-07` covers every kit mention I found: after applying it, grep for `数据库规范|采集任务单|数据库MCP规范` over the kit tools, viewer and `database_spec.en.md` (excluding `upload.py`, whose `DOCS`/`LEAD_FILES` at `:70-74` name the files it uploads) leaves only the lines that introduce the translations (`database_spec.en.md:3, 9, 11`) and `:480`, which now names the master first. |
| 9 rest | **PASS** | By-design reasons hold: `pull.py:7` "Standard library only"; `build.py:37` `from fetch import is_official`; `dbsource.py` is tracked, `upload.py` ignored (`.gitignore:84-88`); block L has 77 `mirrors` edges incl. `dbsource→upload`, `pull→build`, `pull→upload`, `fetch→build`. `export/test_export.py` exists and passes; xfa_text/viewer tests as an owner question (they are kit files). |
| 38 | **PASS** (patch) | `L-38` applies; patched example rows parse to 14 fields; the new treaty_list example equals `database/treaty_list.csv:3` (`ae.dz…`) byte for byte; categories 10/11 labels match `database_spec.en.md:84-85` and `fetch.py:43`. Spec-names part = item 2. |
| 53 | **PASS** (By design) | `pull.py:204-205` `is_generated`, docstring `:24-25` "coverage/ takes the remote's". |
| 58 | **FINDING F1** | see below. The rest of the change is right: `WRITTEN` filled by both writers, manifest hashes only those, deletion limited to the previous manifest's names, test passes now and fails on the old code. |
| 60 | **PASS** | spec `:40` / translation `:38` name `agent/case_mcp_spec.md`. |
| 63 | **PASS** | spec §4 `:45` matches: `grep -rl tax-db .claude/agents .claude/mcp .codex/agents .claude/agents.json` = nothing; `agent/retrieval_spec.md:125-126` "no tax-db"; `git grep tax-db -- .codex agent/harness.json agent/tools/orchestrate_codex.py agent/tools/codex_adapter.py` = nothing. The other half that L routed to A is done: `agent/case_mcp_spec.md:143` (and `.zh.md:141`) now say tax-db is mounted by no agent. Note N5. |
| 4 | **PASS** (patch) | `L-04`: the full build at `upload.py:407` is skipped on `--dry-run`; the acceptance stays (`build.py:2225` help "writes nothing"; `slice_all(..., write_text=not args.jur)` and the `--jur` branch returns before `write_csv(clause.csv/files.csv)`). |
| 37 | **PASS** (patch) | `L-37`: marker logic tested (table above); `upload.parse_csv` row keys now strip a BOM as `pull.py:114` does; `SLOT_CELLS = 2*len(SLOTS) - len(INDIVIDUAL_ONLY)` = 18 today (`build.py:65-66`, computed), the same cells `coverage_slots` counts (`build.py:2045-2063`). Note N4. |
| 46 (`Owners.groups`) | **PASS** (patch) | `L-46` removes only `owner.py:62-63`; already a Candidate in `cleanup/REGISTER.md:56`. |
| 57 | **PASS** (patch) | `L-57`: a file changed here only now reaches `tool_kept` before `--take` is consulted; `--take tools` writes only files changed on both sides, as docstring `pull.py:20-25` and help `:318` say. |
| 8, 39 | **PASS** (owner questions, no patch) | evidence re-read: `pull.py:194-201` `exec` of the bucket's `owner.py`, `:322` default folder = repo root, `database/.pulled/` exists here; `database/kit_root/AGENTS.md:32-34` and `collection_task_sheet.en.md:39` vs root `AGENTS.md:54`. Writing a patch before the owner picks an option would be premature (rule 1). |

### F1 (item 58): the deletion guard of `export/export.py` does not hold on Windows

- **Where:** `export/export.py:116`:
  `return {n for n in names if ".." not in Path(n).parts and not Path(n).is_absolute()}`.
- **What:** on Windows (the platform this runs on), `Path("/x").is_absolute()` and `Path("C:x").is_absolute()` are both
  `False`, and `out / "/x"` is `\x` on the current drive, `out / "C:x"` is drive-relative (checked in the tax env:
  `'/x' False False \x`, `'C:x' False False C:x`). So a manifest entry without a drive letter but with a leading slash
  passes the guard, and `:171-172` unlinks a file outside `--out`. L's report ("paths with `..` or absolute paths are
  ignored") and the README ("other files in the folder are left alone") do not hold for such entries.
- **Shown:** in my scratch, `out/manifest.json` = `{"files": {"/Users/…/scratchpad/campaign/AU1/demo/victim.txt": "0"}}`,
  then `python export/export.py --out <that out> --as-of 2026-07-01`: rc 0, and `victim.txt` (outside `out`) was deleted.
- **Second gap, same line:** a manifest whose `files` is a list of objects (the shape of the kit's own
  `database/.pulled/manifest.json`) raises an uncaught `TypeError: expected str, bytes or os.PathLike object, not dict`,
  because the comprehension sits outside the `try` (shown by calling `previous_files` on such a folder).
- **Why it matters:** low likelihood (it needs a foreign or edited `manifest.json` in `--out`), but this is new code that
  deletes files, and `--out` "may name any folder" (L's own reason for not clearing it).
- **Fix:** keep only `str` names with no anchor and no `..`, e.g.
  `{n for n in names if isinstance(n, str) and not Path(n).anchor and ".." not in Path(n).parts}`, or test
  `(out / n).resolve().is_relative_to(out.resolve())`. Add a case to `export/test_export.py` (a rooted name pointing at a
  file outside the folder must survive) and make the docstring match.

## Per defect: worker T

| # | Result | Evidence |
|---|---|---|
| 40 | **PASS** | `errors.ts:7-8` add `error:network` and `error:attachment_invalid`; `api.ts:9` makes `network` retryable; zh texts present for every `errors.ts` value (script: all `ok`). The turn codes are `classify`'s three (`orchestrate.py:234-245`), all now in `errors.ts`; the stream error path is `server.py:829-834`. Retry is safe: `stopped_turn` saves with `touch=False` (`server.py:780`, `save` `:134-137`), so the retried send's `revision` still matches (`:791`), and `client_prompt` copies uploads (`put_document(..., src_path=…)`, `:747`), so the ids still resolve. |
| 41 (UI) | **PASS** | upload endpoint raises only `attachment_type` and `pdf_too_large` (`server.py:888, 891`), UI fallback `pdf_invalid` (`attachments.ts:31`); `git grep` for the removed keys, `case_limit`, the warning keys and `attachmentWarnings` outside `sysgraph/process` finds only W's updated edge note (`blocks/W/edges.jsonl:886`, "case_limit is gone"). `attachmentText` and `.warnings` have no reader in `apps/web/src` (grep: 0). `Attachment` now has `id?` (host returns it, `server.py:895`). 16 zh lines removed = 6 pdf + 3 warnings + 6 attachment + case_limit. |
| 42 | **PASS** (T part: no apps/web change needed) | every point lies outside `apps/web`: `vite.config.ts:4` already explains `TAXRORA_API_URL`; the jargon list, "polished", the counters and README were routed to W and A, and the tree shows them changed (`server.py:49` `FRONT_JARGON = words.FRONT_JARGON`; `README.md:13, 15, 30`). Whether those changes are right is AU2's and AU3's audit. |
| 65 | **PASS** | `package-lock.json`: 113 non-dev entries (incl. the nested `parse-entities/node_modules/@types/unist`), 9 `@types`, 104 others = 4 existing + 100 appended; my script finds every non-`@types` package with its locked version as a header (React, React DOM, scheduler under their old labels), no extra and no duplicate header; the five named packages present (`d3-geo 3.1.1`, `topojson-client 3.1.0`, `world-atlas 2.0.2`, `react-markdown 10.1.0`, `remark-gfm 4.0.1`). |
| 15 (logo part, routed) | **PASS** | `git grep logo-mark` outside `sysgraph`/`archive` = nothing; `apps/web/index.html:7-8` link only favicon and touch icon. W keeps byte-identical copies in `archive/brand-marks-2026-12-27/` (sha256 equal to `HEAD:` blobs); T's report does not mention that archive, W's does (`W.md:93-97`). |

## Notes (not findings; for the supervisor or phase 2)

- **N1.** Spec `database_mcp_spec.en.md:19` lists the logged fields as "(words, filters, number of hits, relaxed words)";
  the row also has `time` (`mcp_server.py:130`).
- **N2.** T's `server.py` line numbers are those of an earlier state (e.g. `attachment_invalid` at `:722, 731`, now
  `:740, 749`; upload endpoint `:859-870`, now `:883-895`). T says W was editing at the same time; the claims hold at the
  current lines.
- **N3.** L: "in the old code it fails the check 'a file no manifest listed…'". True, but it fails three checks (table above).
- **N4.** When the owner applies `L-37`, block L's rows `pull.py::parse_csv --mirrors--> upload.py::parse_csv` (note
  "the two differ in the last line") and `coverage.py --mirrors--> build.py` (note "the 18 …") become stale. Worth a line
  in OWNER entry A.
- **N5.** `database_mcp_spec.en.md:11` (§1) still says "Agents want three things" while §4 now says no case agent mounts
  tax-db. Not wrong (repository sessions are agents too), but for N1's terminology pass.
- **N6.** `database/tools/__pycache__/dbsource.cpython-311.pyc` (12:18 today) was written by some run without
  `PYTHONDONTWRITEBYTECODE`; for K1.
- **N7.** `OWNER.md` is still empty; L's entries A-D (`L.md`, "Questions for OWNER.md") and the kit patches wait to be
  copied there (§3 says each patch is listed in `OWNER.md`).

## Verdict

1 finding (F1, item 58, `export/export.py:116`); all other items of L and T PASS; no hard-limit breach.

VERDICT: FINDING (1)

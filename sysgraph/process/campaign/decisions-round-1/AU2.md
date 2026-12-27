verdict: FINDINGS (1)
hash: 4be6151c62573e06

# Owner-decision round 1: auditor AU2 (OWNER.md row 8; rows 2, 4, 5: the kit patches)

Scope: the work done on the supervisor's decisions of 2026-12-27 (`sysgraph/process/campaign/OWNER.md:20-38`). Run by
AU2; read-only except this file.

Ground rules for this audit:
- Nothing was uploaded.
- Nothing wrote to Supabase.
- `upload.py` was never run.
- No `.env` was opened.
- `pull.py` ran only from copies in scratch, with the Supabase variables removed from the environment.

## (1) Row 8: a full-rewrite fallback starts empty

**What runs when.** `orchestrate.py:869-876` acts when a revised edition's `analysis` or `review_draft` asks for a full rewrite (`asked_full`). It then does three things:
1. sets the impact level to `full` (`review_says_full=True`);
2. calls `panel.clear_blocks(case_id, cur["run_id"])`;
3. sends the analysis back with the reason "write the report in full … all three blocks".

**Does it really start empty?** Yes.
- `clear_blocks` (`panel.py:1227-1240`) removes `blocks/strategy.md`, `blocks/plan.json` and `blocks/points.json`, together with their `.prev` copies.
- It also removes the draft put together from them: `briefing.md` and `briefing.sources.json` of this run.
- These are exactly the files `copy_baseline` (`:1212-1224`) copies, plus the draft built from them.
- The impact level is `full` afterwards, so `pack.carries_baseline` (`pack.py:52-59`) carries nothing again.

**Are the program blocks untouched?** Yes.
- `clear_blocks` touches only the `AI` names (`panel.py:24-26`).
- The program's parts are rendered from this run by `build`, which `clear_blocks` calls for a panel run. `build` handles missing agent blocks: `missing` is set and no draft is made (`:982-1000`).

**Can it delete anything outside this run?** No.
- Every path is a fixed name under `report/<run_id>/` or `report/<run_id>/blocks/` of the current round's registered run.
- The current round is never set aside (phase-2 round 3), and the baseline's folder is not touched.

**Does a missing block stop the run clearly?** Yes.
- The redo writes only some blocks, so no `briefing.md` is put together.
- The node then ends with `agent_failed`: "analysis finished without updating briefing.md" (`orchestrate.py:864-865`).
- The test checks this stop and its detail.

**The 5 `rewrite_checks`** (`test_orchestrate.py:196-248`) all print `ok` (orch.log lines 36-40). They check:
- the analysis is sent back once, with "its blocks were removed";
- `plan` and `points` are gone, with no `.prev` left;
- the block written again holds the new text;
- the impact level is `full`;
- no draft remains, and the stop names `briefing.md`.

**Spec and docstring.** §9.6 (`agent/orchestration_cli_spec.md:291`, `.zh.md:289`) and the `pack.carries_baseline` docstring describe the same behaviour in English and Chinese.

**Observations (not findings):**
- The stop detail names the missing draft, not the missing blocks. The panel shows which blocks are missing.
- The fakes write no `frame/figures.json`, so the `build` call inside `clear_blocks` is not exercised by these checks. I read `build` and it handles missing blocks.
- Row 8's own text says the change was checked with the fakes and not end to end.

## (2) Rows 2, 4, 5: the local kit files and `kit-patches/`

### Do the patches reproduce the local files?

I copied the 16 files the patches target into scratch. Then I replayed the patches with GNU `patch -p1 --binary -F0`: byte for byte, with no fuzz.

- **Reverse.** In the order L-39, L-08, L-57, L-46, L-38, L-37, L-07, L-04, every reverse application succeeded, with exit 0 and no `.rej`.
- **Forward.** From that reconstructed original, I applied them forward in two orders:
  - `04 07 37 38 46 57 08 39`;
  - `04 07 08 37 38 39 46 57`.
  Both reproduce all 16 local files byte for byte (`diff -rq` against the local copies: 0 differences).

`kit-patches/.gitattributes` (`*.patch -text`) keeps the mixed CRLF/LF patches byte-exact. This matters: a first try with `git apply` under `core.autocrlf=true` rewrote line endings, while `patch --binary` does not.

**Not verified:** whether the reconstructed original equals the kit in the bucket. That needs a read from the remote, and this audit stays offline. Git holds no usable copy: the kit files are git-ignored, and `git log` has old versions only for `upload.py` and the spec.

### Is `pull.py --update` now safe?

**The remote `owner.py` is never executed.** `load_owner` (`database/tools/pull.py:203-221`) runs this folder's `tools/owner.py` (`exec` at `:221`). The remote copy is fetched only to count the differing lines.

I tested this on a scratch copy, with `get` stubbed to return remote code that raises if it is ever executed:
- With differing hashes, it warned "the remote's tools/owner.py differs …", loaded the local module, and did not run the remote code.
- With equal hashes, it fetched nothing.
- With no `owner.py` on the remote, it used the local file.
- With no local `owner.py`, it raised a clear `RuntimeError`.

The remote's version still comes in with the tool files (L-57) and is used from the next `--update`. The warning and the docstring say exactly that. This matches decision row 4, which asks to use the local file and warn. Every other kit tool also comes from the bucket and is run by the collectors anyway.

**`--update` refuses inside a git work tree without `--to`.** `git_work_tree` is at `:225` and the check at `:357`. Offline runs on copies, with no keys:

| Run | Result |
|---|---|
| A copy inside `git init` + `--update --dry-run` | exit 1, "lies in the git work tree … Name the folder with --to" |
| Same with `--to gitproj` | passes the check, then stops at "give --url and --key" |
| Outside git, `--update` | stops at "give --url and --key" |
| First pull into an empty folder | stops at "give --url and --key" |

Run from this repository, the default folder is the repository root, which holds `.git`, so the refusal applies before any setting is read.

### Does anything break the collectors' pull / build / upload?

**Pull.**
- A first pull behaves as before: `--to` now defaults to `None`, which means `.`.
- L-37 adds an `incomplete` marker. It refuses `--update` while a first pull is unfinished and lets a rerun resume.
- L-57 makes `--take tools` settle only files changed on both sides.

**Build and upload.**
- L-04: `upload.py --dry-run` no longer rebuilds. It says so and reads the generated files as they stand.
- L-37: upload strips a BOM from CSV header names.

**L-46** removes `Owners.groups`. A grep for `.groups(` in `database/tools/*.py` and `database/viewer/*.py` finds no caller.

**Every changed Python file parses** with `ast.parse`: pull, upload, build, clause_diff, fetch, ocr, recite, coverage, owner, merge and `viewer/server.py`.

**L-39 states the audience split in both texts** (kit `AGENTS.md`, task sheet en and zh), in line with decision row 5. Repo `AGENTS.md:59` carries the matching sentence.

**One new condition for collectors.** A collector whose folder is itself under git must now add `--to`. The message says so. Task sheet step 10 still shows `pull.py --update` without `--to`; that form is right for the usual folder outside git.

## Reruns

| Check | Result |
|---|---|
| `agent/tools/test_orchestrate.py` | exit 0; `orchestrator checks: PASSED`; temporary folder removed |
| `agent/tools/test_case_server.py` | exit 0; `tax-case checks: PASSED`; temporary folder removed |
| `agent/tools/test_codex.py` | exit 0; `OK` |
| `database/tools/test_mcp_server.py --root database` | exit 0; `tax-db checks: PASSED` |
| `sysgraph/tools/build.py --check` | `errors=0 warnings=0 … hash=4be6151c62573e06` |

`cases/_log/find.jsonl` went from 6371 to 6487 bytes during the database test. I truncated it back to 6371. Its md5 equals the one taken before the runs (`3f33f08b…`).

## Leftovers

- `%TEMP%` has no `taxcase-*`, `taxorch-*`, `taxpack-*`, `taxapi-*`, `taxexport-*`, `taxopt-*` or `sysgraph-selftest-*` folder.
- `cases/` holds the same four entries.
- There is no `optimization/products/test-*`.

**F1 (minor, leftover): `database/tools/__pycache__/pull.cpython-311.pyc` is in the working tree.**
- It was written 2026-12-27 18:03:57 (`ls --time-style=full-iso`), during the kit work and before my runs.
- I did not create it: all my runs set `PYTHONDONTWRITEBYTECODE=1`, and my `pull` import ran from a copy in scratch.
- It is git-ignored (`database/tools/*`). Still, it is a temporary cache inside the project. Whether `upload.py --tools` would notice it was not verified.
- **Fix:** remove it (CAMPAIGN §7, cleaners), and import kit tools with bytecode writing off.

VERDICT: FINDINGS (1)

verdict: FINDINGS (1)
hash: dfb761829a86f495

# Campaign phase 2, round 1: auditor AU2 (code and data changes since fe4ac12)

Scope: every code and data change since `fe4ac12` in the working tree of 2026-12-27. Run by AU2; read-only except
this file. The rules of `sysgraph/process/campaign/BRIEF-AUDIT.md` apply.

## Is `check.py --tests` needed?

`git diff fe4ac12 --name-only -- optimization/tools/optimize.py rule/*.csv optimization/*.csv database/*.csv` printed
nothing. Neither the optimizer nor any law table changed, so I did not run `--tests` or `--counterfactual`.

## Changes read

- **`agent/tools/read_core.py:104` (`Reader.close`).**
  - It closes `_law`, every `_prod` connection and the `con` of every `_case` entry, then resets them to None, `{}`
    and `{}`.
  - These are the only sqlite handles. The other caches (`_lib`, `_vec`, `_dense`) hold Python data, not files.
  - The getters reopen lazily when a handle is None, so a reader still works after `close`.
- **`agent/tools/orchestrate.py:625,643`.**
  - `read_hint` sets `r = None` first and closes the reader in `finally` only if it was opened.
  - The task strings now say "report draft" instead of "briefing draft". They agree with `make_agents.py` STAGES, the
    regenerated `.claude/agents.json` and `.claude/agents/review.md:9`, and `agent/orchestration_cli_spec.md:136` /
    `.zh.md:134`.
  - No program parses the old string (grep "briefing draft" over `agent/`, `apps/` and `.claude/`).
- **`agent/tools/test_case_server.py:31,47-51` and `test_orchestrate.py:100-115`.**
  - Each test makes a `mkdtemp` root (`taxcase-` / `taxorch-`), runs `checks()` inside try/finally, and removes the
    root with `remove_tree`.
  - `test_case_server.py --root` keeps a root the user gives.
  - See F1 for the message printed about the removal.
- **`apps/api/server.py:57,646`.** `OLD_NODE_AGENT` comes after `NODE_AGENT` and `LANE_AGENT` in `blocks_of`, and the
  default is still "program". Logs written before 2026-11-06 now attribute `polish`, `review_final` and
  `review_final_legal` to an agent again.
- **`apps/web/src/components/RunPanel.tsx` and `locales/zh.ts`.**
  - The new English labels ("Report draft", "Polish agent") have Chinese entries.
  - The old node labels are kept under the comment that says why.
  - `ReportPanel.tsx` and `workspace.ts` change only in comments.
- **`sysgraph/tools/query.py:660-673` (`outdated`, `shown_path`).**
  - `outdated` compares the snapshot's `cut.csv` mtime with the blocks' `*.jsonl` files and the schema `*.csv` files.
  - The note goes to stderr only, so `--jsonl` output stays clean.
- **The 4 new selftest cases (`sysgraph/tools/selftest.py`, `cut_queries`, called at :1136).**
  - They test: a stale signature listed as "sign anew"; the same row under `--jsonl`; the stale-snapshot note; and a
    stdout under `--jsonl` that holds only rows.
  - The snapshot whose mtime the test sets is `scratch/"snapshot"`, under `mkdtemp(prefix="sysgraph-selftest-")`
    (:1856, :1879), not `sysgraph/out`. Its time is put back in `finally`.
- **Other `sysgraph/tools/sg_*.py` and `build.py`.** Only docstrings and comments changed, plus the STATUS text that
  pointed at the charter and now points at `sysgraph/sysgraph_spec.md` sections. No logic changed (`git diff fe4ac12`
  of those files).
- **`case_server.py` and `textutil.py`.** Only docstrings changed.
- **`validation/build_hand_calculation.py` and `hand_calculation.xlsx`.**
  - One section title changed, from "This dividend, and the adverse case" to "This dividend, and the case against the
    client".
  - I compared every cell of the xlsx with openpyxl against `git show fe4ac12:validation/hand_calculation.xlsx`.
    Exactly one cell differs, `JP-SG dividend!B64`, and it holds the new title.
- **`case_end2end/expected/`.**
  - I reran every command under "Regenerating" in `case_end2end/README.md` (lines 50-64) into scratch.
  - All 9 outputs are identical to the committed files once line endings are ignored. My Windows outputs are CRLF; the
    repo files are LF.
  - The trace output reads `items=8 failed=0`.
  - The README's CNHK facts equal `case_end2end/facts.json` flattened: no key missing, none extra, no value different.

## Checks run (exit code, last line)

| Check | Result |
|---|---|
| `rule/tools/build.py --root <scratch copy of rule> --db database` | exit 0; `rules=453 … tests=1368 failed=0 errors=0`; the copy's `STATUS.md` is identical to `rule/STATUS.md` |
| `rule/tools/test_mcp_server.py` | `tax-rule checks: PASSED` |
| `optimization/tools/test_mcp_server.py` | `tax-opt checks: PASSED` |
| `optimization/tools/test_check.py` | `test_check: PASSED` |
| `agent/tools/test_case_server.py` | `tax-case checks: PASSED` |
| `agent/tools/test_orchestrate.py` | `orchestrator checks: PASSED (… removed)` |
| `agent/tools/test_codex.py` | `Ran 10 tests … OK` |
| `database/tools/test_mcp_server.py --root database` | `tax-db checks: PASSED` |
| `export/test_export.py` | `export checks: PASSED` |
| `apps/api/test_server.py` | `all passed` |
| `apps/web`: `npm run build` | `✓ built`; only the existing warning that a chunk exceeds 500 kB |
| `sysgraph/tools/selftest.py` | `selftest: 537 cases, 0 failed` |
| `sysgraph/tools/build.py --check` | `errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=dfb761829a86f495` |

I ran the rule build on a scratch copy, as in phase 1, so that `rule/STATUS.md` was not rewritten. Its output is
identical to the file in the repo.

**Leftovers.**
- Before the runs, `%TEMP%` held 0 folders named `taxcase-*`, `taxorch-*`, `taxpack-*`, `taxapi-*`, `taxexport-*` or
  `taxopt-*`. After the runs it still held 0, and also no `sysgraph-selftest-*`.
- There is no `optimization/products/test-*`.
- There is no `cases/CASE-CODEX-NATIVE-*`. That count was 0 before the runs as well, so the tests created none.

## Findings

**F1 (minor): `test_orchestrate.py` reports a removal that has not happened yet and might not happen.**
- **The message comes too early.** `checks()` prints `orchestrator checks: … (root %s, removed)` at
  `agent/tools/test_orchestrate.py:311`. The removal runs after `checks()` returns, in `main`'s `finally` (:114-115).
- **A failed removal is silent.** `remove_tree` (:100-106, and the same function in `test_case_server.py:31-37`) calls
  `rmtree(ignore_errors=True)` 10 times. If the folder is still there after that, it returns without saying so.
  - A held file would then leave a `taxorch-*` or `taxcase-*` folder behind while the output says "removed".
  - The tests are now required to clean up, so they should not claim a removal that was never checked.
- **In this run** the removal worked: no such folder remains (see Leftovers).
- **Fix:** print the removal after `remove_tree`, and have `remove_tree` report a folder it could not remove (a line
  on stderr, or a non-zero exit).

**Observations (not findings):**
- No test exercises `OLD_NODE_AGENT` (grep of `apps/api/test_server.py` finds no `polish` or `review_final`).
- No test exercises `Reader.close` (grep of `agent/tools/test_*.py` finds no `.close()` on a Reader).
- Both changes are small, and I verified them by reading the code.

VERDICT: FINDINGS (1)

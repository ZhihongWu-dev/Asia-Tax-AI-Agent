verdict: FINDINGS (1)
hash: 8ca8589c15a4a9dc

# Campaign phase 2, round 2: auditor AU2

Scope:
- a re-check of my round-1 finding F1;
- the round-2 code changes:
  - `RunPanel.tsx`: the `no_change` stop note and `problem`;
  - `query.py`: `stale_note` and its selftest case;
  - the text changes in `make_agents.py` and `make_codex.py`;
- reruns of the tests the coordinator listed.

Run by AU2; read-only except this file.

## F1 of round 1: closed

The two test files now handle their temporary folders as follows:

- **Failure is reported.**
  - `remove_tree` returns True when the folder is gone.
  - Otherwise it prints `WARNING: could not remove the temporary folder …` on stderr and returns False.
  - This holds in both `agent/tools/test_case_server.py` and `agent/tools/test_orchestrate.py`.
- **The removal is reported only after it has been tried.**
  - `main()` runs `checks()` inside try/finally and calls `remove_tree(base)` in the finally.
  - Only then does it print `temporary folder …: removed|NOT removed`.
  - It returns `code or (0 if gone else 1)`, so the run fails if the folder stays.
- **`checks()` no longer claims a removal.**
  - In `test_orchestrate.py` the line "(root …, removed)" now reads "(root …)".
  - The `shutil.rmtree(root.parent)` inside `checks()` is gone.
- **The pack folder is now a check.** `taxpack-*` is removed through `check("pack: its temporary folder is removed", remove_tree(pd), pd)`. That check printed `ok` in my run (orch.log line 55).
- **A root given with `--root` is kept.** `test_case_server.py --root` returns `checks(Path(a.root))` without removing it.

My run printed `temporary folder …taxcase-aiur40yh: removed` and `temporary folder …taxorch-w64sjq5o: removed`.

## The `no_change` stop

**What the UI does now.** `RunPanel.tsx` adds the note "Nothing the report uses has changed, so the delivered report stands." It also no longer counts `no_change` as a problem (`!["delivered", "need_front", "no_change"].includes(...)`). `zh.ts:61` carries the Chinese text.

**What the host does with it.**
- `apps/api/server.py:432` treats `no_change` as a relayed outcome, like `delivered` and `need_front`.
- Its fallback note says, at `server.py:72`: "It does not change the conclusions of your report, which stands as delivered."

**Where the orchestrator stops with it.** `agent/tools/orchestrate.py` stops with `no_change` in two places:

1. **`:587-588`, impact level `none`: settled.**
   - `impact.py:284-285` gives level `full` when there is no delivered edition.
   - `baseline()` (`impact.py:56-66`) is the last delivered edition of an earlier round, by the case server's own `delivered()` rule.
   - So `none` always means that a delivered report exists and stands.
2. **`:583-584`, `if run_id in earlier`: not always settled.** See F2.

**F2: the `run_id in earlier` branch says "the report stands" when no report was delivered, or when another report was.**

- **What "earlier" is.** `earlier_runs` (`orchestrate.py:513-515`) lists the run ids of every earlier round, delivered or not.
  - A round's run is registered before its report is written: `round_set_run` at `orchestrate.py:589`, before the analysis.
- **When the same run id comes back.** The run id is the date plus a hash of the input and the code (`optimization/tools/mcp_server.py:147`). The same facts on the same day give the same id. Two paths then reach this stop without a report that fits:
  - **No report delivered.**
    1. Round N's draft review returns RETURN: front.
    2. The case server opens a new round without a delivered report; it allows this explicitly (`case_server.py:537`).
    3. The client's answer leaves `run_input.json` unchanged on the same day.
    4. The run stops with `no_change`: "the facts are unchanged since run X, so the report stands". Nothing was ever delivered.
  - **Another report delivered.**
    1. Round 1 (facts F1) and round 2 (facts F2) are both delivered on the same day.
    2. In round 3 the client goes back to F1.
    3. Round 1's run id is in `earlier`, so the run stops with `no_change`. The delivered report that stands is round 2's, which was written for F2.
- **What the client is told.** In both cases the client hears that their report "stands as delivered" (`server.py:72`, `RunPanel.tsx` note). The panel shows no problem.
- **Age of the branch.**
  - The branch dates from 2026-11-02 (`git blame -L 583,588 agent/tools/orchestrate.py`: 0973ce1 / 3401499).
  - Round 2 did not create it, but now presents it as a settled outcome everywhere.
  - Before round 2 the panel marked `no_change` as a problem and gave it no note.
- **How I established this.** I read the code. No case was run, because end-to-end runs are outside an audit. The paths are therefore shown by the code, not reproduced.
- **Suggested fix.** Stop with `no_change` at `:583` only when `run_id` equals the delivered baseline: `impact.baseline(case_id)["run_id"]`. In every other case, carry on to the impact comparison, which already handles a missing baseline.
  - Not verified: whether `round_set_run` accepts a run id that an earlier round already registered. Check this before changing the code.
- **The UI change itself is right** for the `:588` path and for the `:584` path once that path is narrowed.

## `query.py` `stale_note` and its selftest case

**What the code does.**
- `stale_note` prints only to stderr, so the rows on stdout stay clean.
- `cut` calls it with `cut.csv`, blocks and schema only. `candidates` calls it with `candidates.csv` and `code=True`.
- With `code=True`, `outdated` also compares every file that `git ls-files -c -o --exclude-standard` lists. It leaves out `sysgraph/process/` (`OUTSIDE`, `sg_base.py:49`) and the build's own outputs (`OWN_OUTPUTS`, `sg_base.py:39`: the out tables, `STATUS.md` and `MAP.md`).
- The files are only stat'ed, never opened. Git-ignored files are not listed.
- The suggested command reads `build.py --check --block W --candidates` (or `--cut`), which matches the build's options.

**What the new selftest case covers.**
- It ages the snapshot's `candidates.csv` to mtime 0, then expects three things: the stderr note, the pointer to `build.py --check --block W --candidates`, and a stdout that still starts with the count line.
- It restores the mtime in `finally`.
- The snapshot is the selftest's scratch copy under `mkdtemp(prefix="sysgraph-selftest-")`, not `sysgraph/out`.
- `asked()` now captures stderr, and the earlier `cut` cases still pass.

**Result.** Selftest: `538 cases, 0 failed`.

## `make_agents.py` and `make_codex.py`

**Review stage selection still matches the task texts.**
- `STAGES` names "report draft", and `prompt_of` says "Check the report draft" is stage 2.
- The orchestrator's tasks agree:
  - `orchestrate.py:57`: "Check the intake package of case …";
  - `:60`: "Check the report draft of case …";
  - `:74`: "Check the legal reasoning …".
- `agent/orchestration_cli_spec.md:134,136` and `.zh.md:132,134` agree.

**The generated Claude files match the generators.** I imported `make_agents` and compared its output with the files on disk, without writing anything:
- `DESC[n]` equals `.claude/agents.json[n].description` for front, analysis and review.
- `prompt_of(n)` (first 3000 characters) appears in both `.claude/agents/<n>.md` and `agents.json`.

**The Codex prompt cannot drift.** It is built live: `codex_adapter.py:100` calls `make_codex.instruction(role)`, which calls `prompt_of(role)`. The stage sentence is therefore the same as Claude's.

**The new session sentence in `BRIDGE` matches the code.**
- `codex_adapter.session_record` (`:166-177`) keys a session by round for the front, and by round and run for every other node. A new round or run starts fresh.
- `:213-222` resumes the last session, or forks the first one for the nodes listed in `sessions.fork`.
- `agent/harness.json:9` sets `"sessions": {"resume": true, "fork": ["analysis"]}`.

## Reruns

| Check | Result |
|---|---|
| `agent/tools/test_case_server.py` | exit 0; `tax-case checks: PASSED`, `temporary folder …: removed` |
| `agent/tools/test_orchestrate.py` | exit 0; `orchestrator checks: PASSED`, `temporary folder …: removed` |
| `agent/tools/test_codex.py` | exit 0; `Ran 10 tests … OK` |
| `apps/api/test_server.py` | exit 0; `all passed` |
| `apps/web`: `npm run build` | exit 0; `✓ built`, with only the existing warning that a chunk exceeds 500 kB |
| `sysgraph/tools/selftest.py` | exit 0; `538 cases, 0 failed` |
| `sysgraph/tools/build.py --check` | `errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=8ca8589c15a4a9dc` |

**Leftovers.**
- **`%TEMP%`.** It held 0 folders matching `taxcase-*`, `taxorch-*`, `taxpack-*`, `taxapi-*`, `taxexport-*`, `taxopt-*` or `sysgraph-selftest-*`, both before and after the runs.
- **Repo.**
  - There is no `optimization/products/test-*` and no `cases/CASE-CODEX-NATIVE-*`.
  - `cases/` holds only `CASE-20261102-a032c0`, `CASE-20261125-a1b2c3`, `_log` and `_uploads`, all dated November.
  - The folder's mtime of 16:19:18 matches the end of `test_codex.py` (codex.log 16:19:18.69). That test creates its case there and removes it through `addCleanup` (`test_codex.py:145-148`).
- **Not verified:** the `.codex/runtime/<case>` cleanup of `test_codex.py`. I did not look under `.codex/runtime`, which is a hard limit.

VERDICT: FINDINGS (1)

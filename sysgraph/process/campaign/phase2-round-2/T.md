# Campaign phase 2, round 2, worker T

No folder was named for this round; this one follows `phase2-round-1/`. Nothing is committed.

## 1. Stop notes for `no_change` and `busy` (AU1)

How a stop reaches the UI: `RunPanel.tsx:104` takes the note from `run.stop`. The host fills `run.stop` from the last row of `cases/<case>/log/runs.jsonl` when that row is a stop event (`apps/api/server.py` `snapshot`, `log_rows`). `git grep 'event="stop"'` over `agent/` and `apps/` finds only two writers of stop rows:
- `agent/tools/orchestrate.py:997` (end of `run_case`);
- `apps/api/server.py:990` (the stop button, `stopped`).

**`no_change`: it reaches the UI (verified now: yes).**
- `optimizer_run` returns it in two places (`orchestrate.py:584`, `:588`); `run_node` copies it into the state (`:885-888`); `run_case` logs it as the stop (`:997`).
- `STOP_NOTE` had no entry for it, so the panel showed no note. `problem` still counted it as a problem.
- The host treats it as a settled outcome, not a fault: it is relayed with a fallback text (`server.py:72`, `:432`).

Change:
- `RunPanel.tsx:36`: `no_change: "Nothing the report uses has changed, so the delivered report stands."`
- `RunPanel.tsx:109`: `problem` leaves out `no_change`, as it leaves out `delivered` and `need_front`. The note is not shown in red.
- `zh.ts:61`: 报告所依据的内容没有变化，已交付的报告仍然有效。
- `npm run build` passes.

**`busy`: it cannot reach the UI (verified now: yes); nothing changed for it.**
- `run_case` returns `busy` when the case lock is taken, before the graph runs (`orchestrate.py:981-982`). It writes no log row, because the stop row at `:997` is written only after a full run.
- The host starts `orchestrate.py run` as a child process (`server.py` `start_run`). The returned dict goes only to that process's output.
- `orchestrate_codex.py:91` hands the result to the front agent in the command-line loop, not to the web host.
- `apps/api/feed.py` has no stop handling.

## 2. `query.py candidates`: the same stale-snapshot note

- **One shared helper.** `query.py:657` `stale_note(g, table, what, check, code=False)` prints the note on stderr. It finds the changed file through `outdated` (`query.py:667`), which now takes the snapshot's table as an argument.
  - Sources counted: the blocks' source files and the schema tables.
  - With `code=True`, also every file of the universe (from `git ls-files -c -o --exclude-standard`), apart from the build's own outputs and `sysgraph/process/`, since a change of code opens or settles candidates.
- **Callers.**
  - `cut` (`query.py:641`) prints the same note as in round 1.
  - `candidates` (`query.py:623`) names `build.py --check [--block B] --candidates`.
- **Example on the published snapshot:** `note: sysgraph/out was written before sysgraph/tools/query.py changed: candidates opened or settled since then are not in this list. The current list: python sysgraph/tools/build.py --check --block T --candidates, or build.py --out DIR and this query with --snapshot DIR`
- **Stdout is unchanged.** The extra cost is one `git ls-files` (about 0.3 s per `candidates` call).
- **Self-test.**
  - `asked()` now takes `err=` and otherwise discards stderr, so the note does not leak into the self-test's own output.
  - New case in `cut_queries`: with the snapshot's `candidates.csv` aged, the note is on stderr with the right command, and stdout is the list.
  - I checked that it can fail: with the call disabled, that case failed; then I restored the code.
  - `selftest.py --quiet`: 538 cases (537 + 1), 0 failed.
- **Spec §3.3, English and Chinese:** `cut` and `candidates` give the note; for `candidates` every file of the universe counts.
- **Graph rows.**
  - Removed my round-1 edge `query.py::outdated --reads--> file:sysgraph/out/cut.csv`. By S118 the table is named by the callers, and `cut` and `candidates` already hold `reads` onto `cut.csv` and `candidates.csv` (`edges.jsonl:212`, `:213`).
  - The two edges onto `dir:sysgraph/blocks/` and `dir:sysgraph/schema/` were requoted to the new `paths = ...` line. Their note says the stat of every file of the universe is no edge, as with the extractors (spec §6, item 13).
  - New dismissal: `data:sysgraph/tools/selftest.py:candidates.csv` (the scratch snapshot's file).

## 3. Checks

- `npm run build` (tsc and vite): built.
- `selftest.py --quiet`: 538 cases, 0 failed.
- `build.py --check --block T --candidates --cut`: T 0 in every column. Whole graph: errors 0, warnings 0, open candidates 0, uncountersigned 0.
- No `__pycache__`; the scratch folder is empty.
- W gets a change note for `RunPanel.tsx` and `zh.ts`.

## For OWNER.md

None.

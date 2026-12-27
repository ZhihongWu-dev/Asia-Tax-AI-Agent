verdict: PASS
hash: b380531020c0a5b1

# Campaign phase 2, round 4: auditor AU2 (A's fix of my round-3 F1: a refused rename in `set_aside`)

Scope: A's fix of my round-3 finding F1, audited adversarially. Run by AU2; read-only except this file. The hash above
is the one my `build.py --check` printed.

## The fix

**`Case.set_aside`, `agent/tools/case_server.py:598-623`.**
- The rename is tried `RENAME_TRIES` times, with `RENAME_WAIT` between tries (`RENAME_TRIES, RENAME_WAIT = 5, 0.2`, `:179`).
- `except OSError` covers `PermissionError`, which is a subclass of `OSError`; my round-3 scratch test raised a `PermissionError [WinError 5]`. The same handler also covers a folder that vanishes between `rd.exists()` and the rename.
- On the last try it returns `(None, err("conflict", …))`. The detail names the folder, the target and the exception; `folder=` is added through `err(**extra)` (`:76-79`).
- `save_ledger` is called only after the loop has broken on a successful rename (`:620-622`). A refused rename therefore leaves the ledger and the folder untouched.
- Every other branch returns a `(name, None)` pair.
- `time` is imported at `:18`.

**Callers of `set_aside`.** `grep -rn set_aside --include=*.py` finds:
- `round_set_run` (`:587-589`): `_, e = self.set_aside(...)`, and it returns `e`.
- `set_aside_run` (`:632-633`): `kept, e = ...`, and it returns `e or {...}`.
- `orchestrate.py:585-589`: this caller uses `set_aside_run`'s dict and checks `aside.get("error")`, which is unchanged.
- The tests.

No caller still expects the old single return value. `set_aside_run` is not an MCP tool: no `@s.tool()` wraps it; only `round_set_run` is exposed, at `:1718`.

**Blocking time.** The worst case is 4 sleeps of 0.2 s, about 0.8 s plus five failed rename calls. This happens:
- inside the orchestrator process, under the case's run lock;
- or in the case server's `round_set_run` call.

It blocks nothing for long.

**Remaining edge, already in round 3 and not a finding.** If `<kept>` already exists, the rename is skipped and the ledger still records `report`. I found no path that leads there with `rd` also present.

## The 5 new checks in `agent/tools/test_orchestrate.py`

- **The baseline folder is never moved.** `set_aside_run` on D1 returns `set_aside: None` and no error. `briefing.pdf` is still in `report/<run_id>`, and the `rounds.json` bytes are unchanged (`:134-137`).
- **A refused rename (D4).** The test patches `Path.rename` to raise `PermissionError` and sets `RENAME_WAIT` to 0, then restores both in `finally` (`:166-182`, patch at `:175`). It expects:
  - `round_set_run` returns `conflict` with "could not be moved";
  - `optimizer_run` returns `agent_failed` with `set_aside_run` and `PermissionError` in the detail;
  - `run_case` ends with stop `agent_failed`, and the last row of `log/runs.jsonl` is a `stop` row with `agent_failed`;
  - the `rounds.json` bytes are unchanged, `report/<run_id>/briefing.md` is still there, and no `.round-1` folder exists.
- **The patch catches no other rename.** The patch replaces `pathlib.Path.rename` for the whole process during those three calls. No other `Path.rename` call exists in `case_server.py` or `orchestrate.py`: `save_ledger` uses `write_text` (`:434-435`). The stop detail must contain "could not be moved", so the failure the test sees is the one from `set_aside`.
- **`optimizer_run` is put back as the rest of the file expects.** It is reset to `fake_optimizer`, which `checks()` installs at `:222`, before `same_run_checks` is called at `:284`.

All 5 checks print `ok` (orch.log lines 23 and 32-35).

## DEFECTS row 71

- The row now says that a refused rename "is retried, then answered as a `conflict` with the ledger and folder unchanged, which `optimizer_run` stops as `agent_failed`". That matches the code.
- It gives "14 checks" (9 from round 3 plus 5 now).
- Its known limit about the old chat PDF link matches what my round-3 report recorded as a residual.

My awk recount:
- All 71 rows have 8 fields, that is 7 pipes.
- Verdicts: confirmed 60, not confirmed 2, partly 9.
- Impact: doc 26, flow 25, hygiene 17, scope 2, result 1.

This equals the counts line at `DEFECTS.md:88`.

## Reruns

| Check | Result |
|---|---|
| `agent/tools/test_orchestrate.py` | exit 0; `orchestrator checks: PASSED`; temporary folder removed |
| `agent/tools/test_case_server.py` | exit 0; `tax-case checks: PASSED`; temporary folder removed |
| `agent/tools/test_codex.py` | exit 0; `OK` |
| `apps/api/test_server.py` | exit 0; `all passed` |
| `sysgraph/tools/build.py --check` | `errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=b380531020c0a5b1` |

**Leftovers: none.**
- `%TEMP%` holds no `taxcase-*`, `taxorch-*`, `taxpack-*`, `taxapi-*`, `taxexport-*`, `taxopt-*` or `sysgraph-selftest-*` folder.
- `cases/` holds the same four entries as before the runs.
- There is no `optimization/products/test-*`.

VERDICT: PASS

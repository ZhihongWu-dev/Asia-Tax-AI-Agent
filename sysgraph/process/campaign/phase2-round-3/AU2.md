verdict: FINDINGS (1)
hash: 145896bd7c158fea

# Campaign phase 2, round 3: auditor AU2 (A's fix of my F2: set-aside of a reused run's report)

Scope: A's fix of my round-2 finding F2, audited adversarially. Run by AU2; read-only except this file.

The fix touches:
- `optimizer_run` in `agent/tools/orchestrate.py` (lines 572-604);
- `report_dir`, `last_delivered` and `Case.set_aside` / `set_aside_run` in `agent/tools/case_server.py` (lines 179-191 and 593-618);
- the two callers in `agent/tools/impact.py`: `baseline` and the revise chain;
- 9 checks in `agent/tools/test_orchestrate.py`;
- specs §2 and §9.8, and the case spec's `round_set_run` row, in English and Chinese;
- DEFECTS row 71.

The hash above is the one my `build.py --check` printed, not the coordinator's `8ca8589c15a4a9dc`. Other work changed the graph in the meantime.

## (1) The three cases

`optimizer_run` handles a run id that an earlier round already registered as follows:

- **The run is the delivered baseline's.** It stops with `no_change` at `orchestrate.py:583`. This happens before `set_aside_run`, so nothing is moved. Test D1 checks it.
- **The run belongs to an undelivered earlier round.** `set_aside` (`case_server.py:593-609`) renames that round's `report/<run_id>` to `<run_id>.round-<n>` and records `report` in that round's ledger entry. The round then goes on: impact, `round_set_run`, and the diff against an earlier run that is not itself. Test D2 checks the result `(run_id, None, "")`, status `ran`, the ledger `report` field, the moved `briefing.md` and `review.md`, and that no diff is made against the run itself.
- **The run belongs to a delivered round that is no longer the last edition.** That round is set aside in the same way. The baseline stays the later round. Test D3 checks status `ran`, that `baseline() == round 2`, and that the diff is made against round 2's run.

**Result:** all 9 checks print `ok` in my run (orch.log lines 22-30). The behaviour matches the spec text, `agent/orchestration_cli_spec.md:83` and `.zh.md:81`.

The spec's history note says that on 2026-11-02 such a run stopped with `need_front`. `git show 0973ce1:agent/tools/orchestrate.py` lines 338-339 confirm that wording.

## (2) Readers of `report/<run_id>` after a set-aside

**Code that lists report folders:** none. A grep for an `iterdir` or `glob` over `report/` in `agent/tools`, `apps/api`, `export`, `validation` and `sysgraph/tools` found no match.

Every reader either builds `report/<run_id>` from a known run id or goes through `report_dir`. I sorted them by where that run id comes from.

**From the current round:**
- the case server: `status` (`:458`), `pending_return`, `edit_*`, `render`, `report_check` (`:484`, `:644`, `:832` onwards);
- `orchestrate.py` (`:335`, `:419`, `:426`, `:656`, `:698`, `:708`, `:734`, `:797`, `:831`);
- `pack.py`, `read_core.cite_check` (`:976`) and `read_core.map` (`:233`);
- `read_index.report_sources` (`:479`), `reasons.py:209`, `panel.py:42` and `sections.report_dir`;
- `apps/api/server.py`: `report_url`, `polished`, the panel route and relay (`:303`, `:311`, `:400`, `:669`, `:1020-1034`).

**Is the current round ever set aside?** No:
- `set_aside` excludes the current round (`held … r["round"] != cur["round"]`).
- It returns None when the current round already has this run.

So every reader above still finds the current round's own folder.

**From the baseline:** `impact.py:282` (`bimp`), `impact.py:344` (`draft`), `sections.baseline_names` and `carry` (`:101`, `:648`), `panel.copy_baseline`, `access.baseline_of`, and `case_server.py:1598`. All of them build `report/<baseline_run>` directly.

That is correct only as long as the baseline round never carries `report`. I checked that this holds:
- `last_delivered` is the latest delivered earlier round.
- `set_aside` returns None when `base["run_id"] == run_id and not base.get("report")`.
- Otherwise the rounds held for that run cannot include the baseline, since they share the run id and the baseline's run id is different.
- A later round only ever writes into its own run's folder. So a delivered round stays delivered, and a newer delivered round keeps a set-aside one from ever becoming the baseline again.

**Through `report_dir`:** `last_delivered` and the revise chain in `impact.py:290-297`. These follow `report`.

**Old cases:** they have no `report` key, so `report_dir` falls back to `report/<run_id>`. An old ledger where two rounds share a run whose later round is the baseline is never moved, by the guard above.

**Residual (not a regression, not counted as a finding):** a PDF link already written into the chat, `/api/cases/<case>/report/<run_id>/briefing.pdf` (`server.py:403`), always resolves to `report/<run_id>`.
- After a set-aside, an old link to the earlier round's edition serves the new round's PDF once that exists, and a 404 until then.
- The route's `re.fullmatch(r"[\w-]+", run_id)` (`server.py:1042`) cannot serve a `<run_id>.round-<n>` folder at all.
- Before the fix the two rounds shared one folder, so the link showed the newer content then as well.
- Only cases whose delivery note carries a PDF link are affected, that is, those without `panel.json`. The panel button always opens the current run (`server.py:1015-1034`).

## (3) The baseline's folder cannot be moved or overwritten

- **Moves:** `set_aside` renames only `report/<run_id>` of rounds that hold `run_id` and are neither current nor already set aside. It never renames the baseline's folder, as shown in (2).
- **Overwrites by the orchestrator:** none. It stops with `no_change` first (`:583`).
- **Overwrites through `round_set_run`:** if the front calls `round_set_run` directly with the baseline's run, `set_aside` does not move it. The round then reads the baseline's folder as its own and shows status `delivered`. Nothing is written over it, and that report does stand for this run. The behaviour is unchanged from before the fix.
- **Tests:** none exercises `set_aside`'s own refusal for the baseline. D1 stops before `set_aside` is reached. This is a gap in the tests, not a defect.

## (4) Collision or loss of a renamed folder

- **Name collisions:** run ids have the form `YYYYMMDD-<8 hex>` (`optimization/tools/mcp_server.py:147`) and contain no dot. So `<run_id>.round-<n>` cannot clash with a run folder.
- **Two rounds set aside in turn:** with three rounds on one run, round 1 becomes `.round-1` and later round 2 becomes `.round-2`. Round 1 is no longer in `held`, because it now carries `report`.
- **An existing `<kept>` folder:** if it exists, the rename is skipped (`:604`) and the ledger still records `report`. This happens only when an earlier rename succeeded but its ledger save did not, and then `rd` is normally gone. I found no path that leads to mixed content.
- **A failed rename:** see F1.

**F1: a rename that Windows refuses crashes the run, with no stop recorded.**

- **Where:** `set_aside` calls `rd.rename(...)` at `case_server.py:605` with no handling.
- **Why it can fail:** on Windows, renaming a folder fails while any file inside it is open. I tested this in scratch with Python: holding `X/briefing.pdf` open and calling `Path("X").rename("X.round-1")` raised `PermissionError [WinError 5]`. An earlier edition's PDF open in a viewer, or a host download still streaming, is enough.
- **What happens then:**
  - The exception goes up through `set_aside_run` (`:611-618`). That function returns `err(...)` only for its permission and case checks.
  - `optimizer_run`'s check `if aside.get("error")` (`orchestrate.py:586`) is never reached.
  - `run_case` (`orchestrate.py:980-1003`) has no `except`. The run dies with a traceback, and no `stop` row is logged, so the host and panel learn nothing.
  - The same exception escapes the `round_set_run` MCP tool.
- **What is not lost:** nothing. The ledger is saved only after the rename, and the folder stays where it was.
- **Suggested fix:** catch `OSError` around the rename and return `err("conflict", "report/<run_id> is in use: …")` from `set_aside_run` and `round_set_run`, which `optimizer_run` already turns into `agent_failed` with a detail. A few short retries could come first, as `remove_tree` does.

## (5) DEFECTS row 71

I recounted the table with awk over `^| <n> |` rows:
- Every one of the 71 rows has 8 fields, that is 7 pipes. Row 71 included.
- Verdicts: confirmed 60, not confirmed 2, partly 9.
- Impact: doc 26, flow 25, hygiene 17, scope 2, result 1.

This equals the counts line at `DEFECTS.md:88` ("71 rows … confirmed 60 … flow 25 …"). Row 71's "9 checks" matches the 9 new checks: D1 has 1, D2 has 4, D3 has 4.

## Reruns

| Check | Result |
|---|---|
| `agent/tools/test_orchestrate.py` | exit 0; `orchestrator checks: PASSED`; temporary folder removed |
| `agent/tools/test_case_server.py` | exit 0; `tax-case checks: PASSED`; temporary folder removed |
| `agent/tools/test_codex.py` | exit 0; `Ran 10 tests … OK` |
| `apps/api/test_server.py` | exit 0; `all passed` |
| `sysgraph/tools/build.py --check` | `errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=145896bd7c158fea` |

**Leftovers:** none.
- `%TEMP%` holds no folder named `taxcase-*`, `taxorch-*`, `taxpack-*`, `taxapi-*`, `taxexport-*`, `taxopt-*` or `sysgraph-selftest-*`, both before and after the runs.
- `cases/` holds the same four entries as before.
- There is no `optimization/products/test-*`.

VERDICT: FINDINGS (1)

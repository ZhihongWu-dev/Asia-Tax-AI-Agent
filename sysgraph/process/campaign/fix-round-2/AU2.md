verdict: PASS
hash: c17db69f449dfee5

# Fix round 2: auditor AU2 (re-check of fix-round-1 F1: the link fallback)

Scope: the re-check of my fix-round-1 finding F1. Run by AU2; read-only except this file. The database/ files that L and R are editing were ignored.

## F1 of fix round 1: closed

**The fallback.** `link_report` (`agent/tools/case_server.py:186-207`) handles a run that no round holds any more:
- If `report/<run_id>` is a folder, it serves it.
- Otherwise it answers `not_found` (`:198-200`).
- The rest of the logic is unchanged: with a round, that round's folder (`report_dir`); without a round, `ambiguous` once a round of that run was set aside.

**My probe.** A TestClient on a scratch cases root; the root is deleted.

| Case | Result |
|---|---|
| Ledger `{round 1: R2}`, `report/R1/briefing.pdf` present; link `R1?round=1` | 200, R1's PDF (served before row 71's fix, 404 after it, now served again) |
| The same with `?round=9`, and with no round | 200, R1's PDF |
| No holder and no folder | 404 |
| A holder set aside whose folder is missing, other round asked | 404 |
| Broken `rounds.json` | 404 |
| Run id `..%2F..%2Fx`, `..`, `.` | 404 |

### Can it escape the case folder?

No.
- The route admits only `run_id` matching `[\w-]+` (`apps/api/server.py:1047`), and `valid_case` checks the case id.
- The fallback path is `cd / "report" / run_id` with that `run_id`.
- `round` is an integer, and the fallback ignores it.

### Can it serve a wrong round's PDF?

Not in practice. Every round that ever registered a set-aside folder still names its run, because `report` is recorded on that round's entry. So the fallback reaches only the plain folder of a run that no round names any more.

**The one residual sequence** (observation, not a finding):
1. Round a registers R1, then registers R2 in the same round.
2. Round b registers R1 again on the same day. `set_aside` finds no holder, so b writes into `report/R1`.
3. Round b then also registers another run in the same round.
4. A link `R1?round=a` now serves b's edition. The fallback does not check `round`: the probe gave 200 for `round=9`.

**Why this does no harm:**
- It needs the front to skip `round_new` twice; its spec requires it (`agent/front_agent_spec.md:72, 131`).
- Both editions belong to the same run id. The run id is the date plus a hash of the same input and code (`optimization/tools/mcp_server.py:147`), so the PDF answers the same facts.

**If this is ever wanted**, keep the run ids a round replaced (a `runs` list in its ledger entry), so `link_report` can match the round exactly.

## Tests

`apps/api/test_server.py:170-175` adds two checks:
- the same-round rerun case, a ledger `{round 1: another run}` with `?round=1`, gives 200 with the folder's bytes;
- `?round=one` gives 422.

Both print `ok` (test_server.log lines 26-27).

## Spec, README and DEFECTS agree

The fallback is described in:
- orchestration spec §2 (`agent/orchestration_cli_spec.md:83`; `.zh.md:81`, "链接的 run 已没有哪一轮登记…");
- §8 (`:183`, "and for a run its round replaced"; `.zh.md:181`, "以及一轮换了 run 的情形");
- `README.md:121`, "no round holds any more (its round ran again) is served from `report/<run_id>`";
- the closing of DEFECTS row 71, which still has 8 fields.

The code's docstring says the same.

## Reruns

| Check | Result |
|---|---|
| `apps/api/test_server.py` | exit 0; `all passed`, 0 FAIL |
| `agent/tools/test_case_server.py` | exit 0; PASSED; temporary folder removed |
| `agent/tools/test_orchestrate.py` | exit 0; PASSED, 0 FAIL; temporary folder removed |
| `sysgraph/tools/build.py --check` | `errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=c17db69f449dfee5` |

## Leftovers: none

- `%TEMP%` holds no `taxcase-*`, `taxorch-*`, `taxpack-*`, `taxapi-*`, `taxexport-*`, `taxopt-*` or `sysgraph-selftest-*`.
- `cases/` holds the same four entries.
- There is no `optimization/products/test-*` and no `__pycache__` under `agent`, `apps` or `sysgraph`.

VERDICT: PASS

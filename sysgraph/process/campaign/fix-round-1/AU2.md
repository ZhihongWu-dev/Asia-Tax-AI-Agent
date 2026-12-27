verdict: FINDINGS (1)
hash: 1baa763934dbd57c

# Fix round 1: auditor AU2 (DEFECTS row 71: PDF links carry their round)

Scope: A's change to the report PDF links. The host now writes `/api/cases/{case}/report/{run}/briefing.pdf?round=<n>`
and resolves it through `case_server.link_report`. Run by AU2; read-only except this file. The database/ files that L
and R are editing were ignored.

## Correctness

### Every link the host writes carries the round

`report_url(case_id, run_id, rnd)` (`apps/api/server.py:303-308`) has three callers. Each passes the round of the
current round, taken from `orch.info`:

- the delivery relay (`:405-407`, `now.get("round")`);
- the case summary (`:672`, `cur.get("round")`);
- the panel export (`:1038`, `cur.get("round")`).

The folder `report_url` checks, `report/<run_id>`, is the current round's own. The current round is never set aside
(`Case.set_aside` excludes it). The web UI builds no PDF link of its own: it uses the `report` and `export` URLs the
host sends (grep of `apps/web/src`).

### The path cannot escape the case folder

- `round` is typed `int | None` (`server.py:1043`).
- The folder comes from the ledger: `report_dir` gives `report/<report or run_id>` (`case_server.py:182-185`), and only the server writes the ledger.
- `run_id` must match `[\w-]+` (`:1047`), and `valid_case` checks the case id.

I probed the route with a TestClient on a scratch cases root:
- `run_id` = `..%2F..%2Fsecret` → 404.
- A crafted ledger `report: "../../x"` → 404, because no file exists there. The ledger is not client-writable, so this is not an attack path.

### A non-integer round fails cleanly

Same probe:

| Query | Result |
|---|---|
| `?round=abc`, `1.5`, `../../x`, `None`, empty | 422 `int_parsing` (FastAPI validation) |
| `?round=-1` | 404 |
| `?round=1` | 200 |

### Old stored chats

A link without a round still works until a set-aside, then answers 410 `report_link_outdated` (`link_report`
`:201-203`, `server.py:1050-1051`). A link with a round that did not register the run answers 404. Both match the
specification.

### F1 (minor): a link written before a same-round rerun now answers 404

**The behaviour.** `link_report` with a round looks only for that round among the rounds whose `run_id` is the link's run (`case_server.py:197-200`). Suppose a round's `run_id` is later replaced by another run in the same round. Then the old link (`run=R1&round=n`) finds nothing and answers 404, although `report/R1/briefing.pdf` is still on disk and no other round uses it.
- Probe: ledger `{round 1, run_id R2}`, link `R1?round=1` → 404.
- The same link without a round → 200.
- Before this change, that link served R1's PDF.

**How it is reached.** A delivered round, then a new intake write and a new run in the same round.
- `write_intake` has no status guard (`case_server.py:686-716`), so nothing stops it.
- `round_set_run` (requires `intake_ok`) replaces `cur["run_id"]`.
- The front's spec says to call `round_new` first (`agent/front_agent_spec.md:72, 131`), so this needs the front to skip it.
- I did not reproduce it with an agent run (no end-to-end runs).

**Suggested fix.** With a round given and no round holding the run, fall back to `report/<run_id>` when it exists. No other round can then claim that folder. Alternatively, enforce `round_new` after delivery.

## Spec, code and README agree

- **Orchestration spec §2** (`agent/orchestration_cli_spec.md:83`, `.zh.md:81`) and **§8** (`:183`, `.zh.md:181`) say that the link carries its round, that the host serves that round's folder through `link_report` and `rounds.json`, and that a link without a round answers 410 after a set-aside.
- **README.md:121** gives the route with `?round=<n>` and the 410 case.
- **The route's docstring** (`server.py:1044-1045`) says the same.
- **DEFECTS row 71** has 8 fields and describes the same behaviour.
- None of these texts mentions the same-round case in F1.

## The tests exercise the cases

**`apps/api/test_server.py` `pdf_links` (`:143-169`).** It builds the set-aside layout: `R.round-1` with round 1's PDF, `R` with round 2's, and a ledger whose round 1 carries `report`. It then checks:
- the URL carries `?round=2`;
- `?round=1` serves round 1's bytes and `?round=2` round 2's;
- no round → 410 with `report_link_outdated`;
- `?round=7` → 404;
- with nothing set aside, no round → 200.

All 6 print `ok`.

**`agent/tools/test_orchestrate.py:164-170`.** On case D3, built by the real set-aside, it checks:
- `link_report` with round 1 gives the set-aside folder and round 3 the new one;
- `None` is `ambiguous` and round 2 is `not_found`;
- a run never set aside keeps its plain link.

All 3 print `ok`.

**Not tested:** a non-integer round (my probe above covers it) and the F1 case.

## Reruns

| Check | Result |
|---|---|
| `apps/api/test_server.py` | exit 0; `all passed`, 0 FAIL |
| `agent/tools/test_case_server.py` | exit 0; PASSED; temporary folder removed |
| `agent/tools/test_orchestrate.py` | exit 0; PASSED, 0 FAIL; temporary folder removed |
| `sysgraph/tools/build.py --check` | `errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=1baa763934dbd57c` |

## Leftovers: none

- `%TEMP%` holds none of the test folders: `taxcase-*`, `taxorch-*`, `taxpack-*`, `taxapi-*`, `taxexport-*`, `taxopt-*` or `sysgraph-selftest-*`.
- `cases/` holds the same four entries.
- There is no `optimization/products/test-*` and no `__pycache__` under `agent`, `apps`, `sysgraph` or `database/tools`.
- My probe's scratch cases root is deleted.

VERDICT: FINDINGS (1)

> **Historical record.** A report of round 3 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 3: auditor AU3". It describes the working tree of that day;
> phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce
> move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line
> numbers are those of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 3: auditor AU3

2026-12-27, read-only. Base: HEAD `5c94492` plus the uncommitted working tree. Read first: `BRIEF-AUDIT.md`, `CAMPAIGN.md` with its two
§12 amendments of 2026-12-27, and the code and texts each item points to; only after that `round-3/R.md` and `round-3/A.md`. No
secret was opened. My round-2 report could not be written (the permission check refused it). Its full text went back in the hand-back
to the supervisor. Its one finding was F7.

## Checks run

| Command | Last lines |
|---|---|
| `python sysgraph/tools/build.py --check` (tax env, `PYTHONDONTWRITEBYTECODE=1 tax_db=folder`) | `checked, nothing written in 5.2 s`; T, L, R, A, W all 0 in every column; `nodes=5542 edges=25794 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=a783e25914467b4d` |
| `python optimization/tools/optimize.py --help` | `--moves MOVES  evaluate: moves for every hop, ';'-separated, as in graph.json (a hop without that edge is evaluated without them: moves_not_applied)` |
| `git status --short \| md5sum` before and after | `6ac8f10185a057cadfd45ef99ccebf68` both times |

I did not run `optimization/tools/test_mcp_server.py` or `check.py`. They are R's checks, which AU2 audits, and the supervisor reruns
the golden suite.

## F7 (round 2): the list of reasons a move is not applied: PASS

- **The code.** `why_no_edge` (`optimization/tools/optimize.py:2729-2760`) now returns, in this order:
  1. not a move of move.csv;
  2. a path move;
  3. an entity move ("a node attribute, not on an edge");
  4. any other kind (move.csv has none: kinds fact, path, entity);
  5. a move requested more than once;
  6. an argument outside `arg_domain`;
  7. restructuring not allowed;
  8. over `max_moves`;
  9. the client's conduct;
  10. a precondition false;
  11. a precondition that does not evaluate;
  12. no such edge.
- **The spec.** `optimization_layer_spec.md:320` and `.zh.md:316` list the same eleven reasons in the same order. The twelfth, "any other kind",
  cannot occur today. The wrong text "is a entity move, expressed by the path" is gone (`:2739-2740`).

## Cross-file consistency of the round-3 changes

| Item | Verdict | Evidence |
|---|---|---|
| R-3: move order in `evaluate` | PASS | `wanted = tuple(sorted(moves, key=<row in move.csv>))` before the lookup (`optimize.py`, evaluate, `order = {m["move_id"]: i …}`). §4.10 en `:320` / zh `:316` say "matched in move.csv order, whatever order they are given in". `moves_requested` keeps the caller's order, as both specs say |
| Tie-break among equal labels: code | PASS | `tie_key` (`optimize.py:200-211`) compares, hop by hop: the node path; then each hop's moves, as (count, move.csv row and argument position by `move_order`, `:195-197`); then each hop's restructuring. It is used at `:889` |
| Tie-break: spec | PASS | §4.2 en `:151` "Equal labels …" and zh `:149` "相等的标签 …" say the same, including `wait_months(6)` before `(12)`. The §4.3 pseudo-code lines (en `:165, :167`; zh `:163, :165`) follow it. The §4.8 sentence is en `:310`, and §7 item 4 is en `:391` / zh `:387`. The dated note is en `:430` / zh `:426` |
| check.py item 4 | PASS | `check.py:197-211` recomputes the same order from the exhaustive enumeration, skips candidate 0 as the spec says, and fails with "4: of equal labels the frontier kept …" |
| en/zh parity | PASS | `git diff -U0` hunk count: `optimization_layer_spec` 17 en / 17 zh; `optimization_mcp_spec` 8 / 8 |
| MCP spec vs CLI | PASS, with F8 | The MCP `evaluate` row (`optimization_mcp_spec.md:20`) takes `moves[]` and names the three result fields. The CLI splits `--moves` on `;` (`optimize.py:2867`), and its help (`:2852`) matches §4.10 |
| Golden row `exit_jp.best` | PASS, under the amendment | The diff of `optimization/optimization_test.csv:7` changes only the path (`jp:company->sg:company->sg:individual` to `jp:company->hk:company->sg:individual`); the figures stay `5 5`. "hk" sorts before "sg" in the node path, so the row is what `tie_key` gives. This is law-adjacent content changed to fit a test, so it depends on the supervisor's §12 amendment of 2026-12-27 (made for the owner) and on the spec's own notes of 2026-11-11 (`:422`) and 2026-11-12 (`:424`). Those notes record the row's path as one pick from a tie. The owner should see this amendment |
| A round 3: defect 33 relabel | PASS (label only) | `round-3/A.md` changes no file. Its evidence `sysgraph/process/defects/V2-result.md:65` is AU2's to judge |

## Findings

**F8 (low, documentation; it predates round 1).** The module docstring of `optimization/tools/optimize.py:5` gives the usage
`… evaluate … [--moves holding_pct=100]`, and `git show HEAD:optimization/tools/optimize.py` has the same line 5. Moves are written as in
graph.json, `holding_pct(100)`:
- the help says so (`:2852`);
- `move_order` builds that form (`:197`);
- `why_no_edge` splits on `(` (`:2734`).

Given as in the example, the move answers "holding_pct=100 is not a move of move.csv". The two spec usage lines (en `:406`, zh `:402`)
write `[--moves …]` and are not wrong. Fix (R): `[--moves 'holding_pct(100)']`. It could also go to phase 2 N1. R corrected the help
text this round but not this example.

## Hard limits

- **Law content.** Of `rule/*.csv`, `database/*.csv`, `optimization/*.csv` and `export/mapping.csv`, `git status` lists only
  `optimization/optimization_test.csv`. It is covered by the §12 amendment; see the table.
- **Goals and secrets.** The goals documents are unchanged. No secret path appears in `git status` apart from `.env.example`.

VERDICT: FINDINGS (1: F8, low, a stale usage example in a docstring; F7 PASS; the round-3 changes are consistent across code, specs en/zh, MCP spec and CLI help; the graph check is clean)

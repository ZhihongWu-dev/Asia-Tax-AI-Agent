> **Historical record.** A report of round 3 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Round 3, auditor AU2 (worker R), 2026-12-27". It describes the working tree
> of that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open
> defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to
> "round 4"). Line numbers are those of the tree at the time of writing. Current instead: the closing of each defect
> in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Round 3, auditor AU2 (worker R), 2026-12-27

Audited:
- R-3 (evaluate).
- F7 (the reasons a move is not applied).
- The deterministic tie-break among equal labels, with the golden row `optimization_test.csv:7`.

Sources: the working tree (uncommitted against `5c94492`) and `round-3/R.md`. Read-only. I did not run `check.py --tests` or
`--counterfactual`.

## R-3 PASS
- **Move order.** `evaluate` now sorts the requested moves by their move.csv row before the lookup (`optimize.py:2768-2775`, `wanted` at `:2770`).
  `build_graph` writes edge moves in that order (`:763-773`, `:802`). `moves_requested` keeps the caller's order (`:2785`).
- **Repeated and out-of-domain moves.** `why_no_edge` names them: "requested more than once" and "argument is outside the
  move's domain" (`:2744`, `:2747`).
  - The domain test compares strings, as `load_moves` builds `args` from `arg_domain` (`:233-246`), so a valid `holding_pct(100)`
    is not misreported.
  - The generic "no such edge … infeasible" is now reached only when every listed check passes, i.e. the infeasible case
    (`build_graph` `:792-794`).
- **Help text.** The `--moves` help now says "moves for every hop" (`:2852`).
- **Spec.** §4.10 says "matched in move.csv order, whatever order they are given in" (`optimization_layer_spec.md:320`). The zh
  copy says 按 move.csv 的顺序匹配，与给出的顺序无关.
- **Tests.** `test_mcp_server.py` prints these three "ok" lines, plus "tax-opt checks: PASSED":
  - "moves given out of move.csv order are applied";
  - "(domain)";
  - "(more than once)".

## F7 PASS
- `why_no_edge` has one message per kind: path, entity ("a node attribute, not on an edge") and any other kind (`:2729-2743`; entity message `:2740`).
  move.csv's `payee_type` is kind `entity` (`optimization/move.csv:7`).
- "A precondition that does not evaluate" comes from the `except` branch (`:2759`).
- §4.10 lists all 11 reasons in both languages: en `:320`, and the zh list from 不是 move.csv 的动作 through 图里没有这条边.
- The MCP spec row names the three fields (`optimization_mcp_spec.md:20`, zh `:18`).

## Tie-break among equal labels: conformant and deterministic; one design finding (R-4) and one test finding (R-5)
- **The rule.**
  - `tie_key` (`optimize.py:200-210`) builds three parts: the node path as a tuple, the moves of each hop, and the restructuring
    of each hop.
  - The moves part orders hops by `(count, move.csv row, position of the argument in arg_domain)`, from `move_order`
    (`:195-197`).
  - The search uses it in three places:
    - `:920`, discard: an equal label stays only if it sorts first;
    - `:931`, truncation;
    - `:947`, frontier.
  - A node path as a tuple sorts the same as `signature()`'s `">".join`, because all node ids have the form `jj:company` or
    `jj:individual`. This matches §4.2 (`optimization_layer_spec.md:151`, "Equal labels" sentence), §4.3 (`:165`, `:167`), §4.8
    (`:310`) and §7 item 4 (`:391`). The zh copy is in step (diffed). The change-log entry is `:430` (zh `:426`).
- **It no longer depends on edge numbering** (tested).
  - The test renumbered every edge id of a fresh `case_exit_jp` graph at random, shuffled the edge list, and reran
    `Optimizer.labels`, for seeds 1, 2 and 3.
  - Each run gave the same frontier, as (tail, head, moves) chains: "seed 1/2/3 same frontier".
  - `tie_key` reads no edge id. The heap still breaks ties by `label_id` (`:912`), but that changes only the order of
    processing, not the outcome.
- **Candidate 0 cannot lose its place.**
  - It is appended first and unconditionally from the as-is edge (`optimize.py:997-1001`), whatever the labels are.
  - The tie-break only decides which frontier label is linked to it (`:1013-1015`). Two labels are equal only if they mutually
    dominate, which includes equal `hops` (`:184`). So only one-hop labels on the same source→payee path can tie with the as-is
    label, and there the plain edge has 0 moves and sorts first.
  - Under `receive_at_destination`, the only 1-move edges a destination head gets are those with `remit(true)` (`conduct_blocks`, `:834`), and
    `plain()` accepts that edge.
  - check.py leaves candidate 0 out of the tie check, because it keeps the as-is edges (`check.py:207`).
- **check.py item 4** (`check.py:197-211`) recomputes the order from the exhaustive enumeration.
  - Fresh `case_exit_jp` run: "4: exhaustive search 84984 paths to the destinations, 4 non-dominated; frontier 4, 4 in common /
    checks: PASSED".
- **The golden row.** `optimization_test.csv:7`: only the path changed, `jp:company->sg:company->sg:individual` →
  `jp:company->hk:company->sg:individual`; `5 5` is unchanged (`git diff`).
  - The spec's own note says the old expectation came from a tie (`optimization_layer_spec.md:424`, 2026-11-12: "ties the Hong
    Kong route on every key, and the search keeps one of equal labels").
  - The fresh run ranks c3 jp→hk→sg:individual 5.0/5.0 first.
  - No other optimizer CSV changed: `move.csv` and `counterfactual_test.csv` have no diff, and no rule or database CSV changed.
- **R-4 FINDING (design; owner or supervisor to decide).** The order puts the jurisdiction code before the number of moves. In
  `case_exit_jp` it therefore prefers a route that asks the client for one more instruction.
  - **The two routes, in the fresh run's search trace** (`search.json`):

    | Label | Route | Moves | Instructions |
    |---|---|---|---|
    | L157, kept | jp→hk:company→sg:individual | hop 1: `wait_months(6)`, `remit(false)` | wait six months, and keep the money outside Hong Kong |
    | L337, "dominated by L157" | jp→sg:company→sg:individual | hop 1: `wait_months(6)` | wait six months |

  - R confirms the two are equal on every key (R.md, `labels.json` comparison). "hk" sorts before "sg", so the node path decides
    before the moves are compared.
  - `remit(false)` is a conduct move that the client must keep (§4.7a, `move_variants` `:1030`). The 2026-11-12 entry
    `:426` records the harm of recommending money kept abroad "at no cost" when no one had asked.
  - An order of total moves (or per-hop moves) before the node path would be just as deterministic. It would also keep its order
    on common continuations, since equal labels have equal hops. It would pick the Singapore route, which is the 2026-11-12
    expectation.
  - Fix: either reorder the key, or record the present order as an Owner decision in OWNER.md with this example. R already
    marked both departures "for the owner to confirm" (R.md).
- **R-5 FINDING (test).** The new item-4 tie check has no tampered-copy test in `test_check.py`. The test file covers items 1, 8
  and 9 only (`optimization/tools/test_check.py:68`, `:76`, `:85`). CAMPAIGN §5 asks for a tampered-copy test with each added check. Fix: a
  case where a frontier label's path is swapped for an equal path that sorts later.
- **Observation, not counted.** Dominance ignores the `moves` resource (`dominates_label` `:180-194`), while `max_moves` limits
  continuations (`:903`). Of two equal labels, the one kept may have less of the move budget left. This predates the round.
  check.py item 4 enumerates with the same limit, so a lost frontier path would fail the check. It passes for case001 and
  exit_jp. Ordering by moves first (R-4) would also keep the larger remaining budget.

## Checks (env `tax`, `PYTHONDONTWRITEBYTECODE=1`, `tax_db=folder`)
- `rule/tools/build.py --root <scratch copy> --db database`: "rules=453 … tests=1368 failed=0 errors=0". STATUS.md is identical.
- `rule/tools/test_mcp_server.py`: "tax-rule checks: PASSED".
- `optimization/tools/test_mcp_server.py`: "tax-opt checks: PASSED", including the 5 evaluate checks of defects 70 and R-3.
- `optimization/tools/test_check.py`: "test_check: PASSED".
- `optimize.py run --input optimization/examples/case_exit_jp.json --out <scratch>`: 4 candidates, 6 branches, 6 ranked. Then
  `check.py --products` on it: PASSED, item 4 as quoted above.
- `sysgraph/tools/build.py --check`: errors 0, warnings 0, open candidates 0, uncountersigned 0; hash `25202ac7587debc1`.

## Hard limits
- No rule, database or mapping CSV changed, and no goals document changed.
- `optimization/optimization_test.csv` changed in one cell: the path of row 7, justified above. Its figures are unchanged.
- No secret was opened. I wrote only this file; my scratch is emptied.

## Findings: 2
- R-4: tie order, jurisdiction code before the number of instructions.
- R-5: no tampered-copy test for the item-4 tie check.

VERDICT: FINDINGS (2)

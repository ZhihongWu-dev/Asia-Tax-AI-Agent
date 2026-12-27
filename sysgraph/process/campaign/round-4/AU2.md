> **Historical record.** A report of round 4 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Round 4, auditor AU2 (worker R), 2026-12-27". It describes the working tree
> of that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open
> defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to
> "round 4"). Line numbers are those of the tree at the time of writing. Current instead: the closing of each defect
> in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Round 4, auditor AU2 (worker R), 2026-12-27

Audited:
- R-4, the supervisor's decision: among equal labels, the fewest moves over the whole path first, then the round-3 key.
- R-5, the tampered-copy test of the tie check.

Sources: the working tree (uncommitted against `5c94492`) and `round-4/R.md`. Read-only. I did not run `check.py --tests` or
`--counterfactual`.

## R-4 PASS
- **The key.** `tie_key` (`optimization/tools/optimize.py:200-210`) now returns
  `(sum of moves over the path, node path, moves of each hop, restructuring of each hop)`.
  - The search uses it through `tie()` (`:886`) in three places:
    - every node (`:920`);
    - the truncation sort (`:931`);
    - the frontier (`:947`).
  - check.py item 4 builds the same four-part key from the enumerated paths (`check.py:200-202`).
- **Consistent on continuations.** Two equal labels at one node share every continuation, which adds the same number of moves to
  both. So the order of the totals cannot be reversed later, and the rest of the key keeps its round-3 property.
- **Spec.**
  - §4.2 "Equal labels" (`optimization_layer_spec.md:151`) puts "fewer moves over the whole path first", with the reason (the
    2026-11-12 lesson).
  - The 2026-12-27 change-log entry (`:430`) records the first version's Hong Kong pick (two moves) and says the expected best
    stays the Singapore route, now by the rule.
  - The zh copy has the same in the 相等的标签 paragraph and `.zh.md:426`.
  - §4.3, §4.8 and §7 item 4 refer to the §4.2 order and need no change.
- **Golden table.** `git diff HEAD -- optimization/optimization_test.csv` is empty, and `git status --short` on the file is
  empty. Row 7 reads `best jp:company->sg:company->sg:individual 5 5`.
  - No optimizer, rule, database or mapping CSV and no goals document differs from HEAD (`git diff HEAD --stat` on them: empty).
- **Fresh `case_exit_jp` run.**
  - Candidates:

    | Candidate | Route | Moves per hop | Label |
    |---|---|---|---|
    | c0 | jp:company→jp:individual | `[[]]` | L113 (`as_is` true) |
    | c1 | jp→sg:company→jp:individual | `[[wait_months(6)], [remit(false)]]` | |
    | c2 | jp→sg:individual | `[[]]` | |
    | c3 | jp→sg:company→sg:individual | `[[wait_months(6)], []]` | L337 |

  - Ranking: 1 c3.b0 5.0/5.0, 2 c1.b0, 3 c2.b0, 4 c0.b0, 5 c1.b1, 6 c0.b1.
  - The Singapore route (one move) now beats the Hong Kong route (two moves). That resolves my round-3 R-4 concern.
- **Candidate 0 is unaffected.**
  - It is still added first from the as-is edge (`optimize.py:997-1001`).
  - In this run it keeps its label L113 and ranks 4 and 6.
  - Only one-hop labels on the as-is path can tie with it, and with moves counted first the edge with fewest moves wins. That
    edge is the plain one, or `remit(true)` when the conduct rule blocks the plain one (`plain()` accepts it).
- **Random renumbering, repeated on case_exit_jp.**
  - For seeds 1, 2 and 3, every edge id of the fresh graph was renumbered at random and the edge list shuffled, then
    `Optimizer.labels` was rerun.
  - Each time: "same frontier".
  - The frontier, as move chains: `jp→jp:individual (remit(true))`; `jp→sg:company (wait_months(6)) → jp:individual (remit(false))`;
    `jp→sg:company (wait_months(6)) → sg:individual ()`; `jp→sg:individual ()`.

## R-5 PASS
- **The test.** `optimization/tools/test_check.py:76-87` builds two equal edges cn:company→hk:company, one with no moves and one
  with `remit(false)`, and one frontier label.
  - The consistent copy (candidate on the plain edge) gives no "4:" failure.
  - The tampered copy (candidate on the `remit(false)` edge) fails with "4: of equal labels …".
  - Run: "4: the equal label without moves is kept ok", "4: keeping the equal label with a move is caught ok", "test_check:
    PASSED".
- **Observation, not counted.** The test separates 0 moves from 1 on the same node path. It does not pin the part decided in this
  round, total moves before the node path. The golden row `exit_jp.best` does pin it, and it is checked by the supervisor's
  `--tests` run.

## Checks (env `tax`, `PYTHONDONTWRITEBYTECODE=1`, `tax_db=folder`)
- `rule/tools/build.py --root <scratch copy> --db database`: "rules=453 … tests=1368 failed=0 errors=0". STATUS.md is identical.
- `rule/tools/test_mcp_server.py`: "tax-rule checks: PASSED".
- `optimization/tools/test_mcp_server.py`: "tax-opt checks: PASSED".
- `optimization/tools/test_check.py`: "test_check: PASSED".
- `optimize.py run --input optimization/examples/case_exit_jp.json --out <scratch>`: 4 candidates, 6 branches, 6 ranked. Then
  `check.py --products` on it: "4: exhaustive search 84984 paths to the destinations, 4 non-dominated; frontier 4, 4 in common /
  checks: PASSED".
- `sysgraph/tools/build.py --check`: errors 0, warnings 0, open candidates 0, uncountersigned 0; hash `855fe0cd2010f704`.

## Hard limits
- No law CSV and no goals document changed.
- No secret was opened.
- I wrote only this file; my scratch is emptied.

## Findings: 0

VERDICT: PASS

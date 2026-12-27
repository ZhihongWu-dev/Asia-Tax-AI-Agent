> **Historical record.** A report of round 3 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Round 3, worker R". It describes the working tree of that day; phase 1 was
> audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce move
> preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line
> numbers are those of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Round 3, worker R

## F7 (AU3): the list of reasons a move is not applied

`sysgraph/process/campaign/round-2/AU3.md` does not exist in the checkout, so I could not read the finding itself. I checked the claim against the code instead.

- **The spec list was incomplete.** `optimization/optimization_layer_spec.md:320` (and `.zh.md:316`) listed seven reasons. `why_no_edge` (`optimization/tools/optimize.py:2703`) also returned two more:
  - the move is of a kind other than fact or path, which for move.csv means `payee_type`, kind `entity` (`optimization/move.csv:7`, note "a node attribute, not an edge variant");
  - a precondition that does not evaluate (the `except` branch).
- **The message was wrong for entity moves.** The kind was put into one shared message, so `payee_type` read "is a entity move, expressed by the path", which is false: an entity move is a node attribute.
- **Fix:**
  - `why_no_edge` now has one message per kind. "is a path move, expressed by the path, not on an edge"; "is an entity move, a node attribute, not on an edge"; and "is a move of kind X, not on an edge" for any other kind. move.csv today has only fact, path and entity.
  - Both spec languages now list all nine reasons; R-3 below adds two more, making eleven.
- **Tests.** No test matched the old message. The defect-70 check looks only for "precondition".
- **Extra fix.** While checking `evaluate` I found that its CLI help for `--moves` said "moves of the last hop". The code looks each hop up with the requested moves (now `optimize.py:2747`), and §4.10 says so. The help now reads "moves for every hop … (a hop without that edge is evaluated without them: moves_not_applied)".
- **Checks.** `optimization/tools/test_mcp_server.py` gives "tax-opt checks: PASSED". `build.py --check --block R --candidates --stale` gives 0 in every column for R.

## R-3 (AU2): evaluate missed edges when moves came in another order

I read `sysgraph/process/campaign/round-2/AU2.md:41-43` (cases B and C) and checked each point in the code.

- **Move order.** Edges list their moves in move.csv order: `build_graph` stacks the fact moves in that order (`optimize.py:761-773`) and writes `"moves"` from that list (:802). `evaluate` looked a hop up by the exact tuple of requested moves. So `wait_months(12);holding_pct(100)` missed the existing `('holding_pct(100)', 'wait_months(12)')` edge and fell back to no moves.
  - **Fix:** `evaluate` now sorts the requested moves by their row in move.csv before the lookup (`optimize.py:2744-2747`). `moves_requested` keeps the caller's order.
- **Out-of-domain and repeated moves.** For these, `why_no_edge` reached the generic "no such edge".
  - **Fix:** it now names a move requested more than once ("one move at most once per edge", as `build_graph` builds) and an argument outside the move's `arg_domain` in move.csv, for example `holding_pct(80)` against `pct:25;50;100`. Both checks come after the kind checks and before the restructuring check.
- **Help text.** The `--moves` help is corrected: see F7 above.
- **Spec.** §4.10 in both languages now says the moves are matched in move.csv order, whatever order they are given in. The reasons list gains "a move requested twice" and "an argument outside the move's domain".
- **Tests.** `optimization/tools/test_mcp_server.py:135-144` adds three checks:
  - The two moves of a graph edge on the first hop, given in reverse order, must be applied.
  - `holding_pct(80)` must give a reason containing "domain".
  - `holding_pct(100)` twice must give a reason containing "more than once".

  All three pass on the new code ("tax-opt checks: PASSED"). On the code before this round they would fail: the exact-tuple lookup misses the reversed pair, and the generic reason has neither word. This is reasoned from the old lines; I did not run the old code.
- **Graph.**
  - The test now reads graph.json of its own temporary run. That is dismissed like its other work-root reads (`blocks/R/dismissed.jsonl`, S119/S120), and NOTES.md now says 31 dismissals.
  - `--check --block R --candidates --stale` gives 0 in every column. No other block needs to countersign anything.

## The supervisor's failure `exit_jp.best`

I ran only that row (`optimization/optimization_test.csv:7`, input `optimization/examples/case_exit_jp.json`) with `Optimizer(inp).run(out)`, as `check.py run_tests` does. The runs used `tax_db=folder`:
- on a detached `git worktree` of HEAD 5c94492 in my scratch folder, removed afterwards;
- on the working tree.

**HEAD passes.** Rank 1 is jp:company→sg:company→sg:individual, moves `wait_months(6)`, per_100 5.0/5.0.

**The working tree gives the supervisor's result.** Rank 1 is jp:company→hk:company→sg:individual, moves `wait_months(6), remit(false)`, 5.0/5.0. Ranks 2-6 are the same in both runs: same paths, taxes and keys. Both rank-1 rows have the same keys `[5.0, [1, 0.0], 5.0, 5.0, 2, 1, 2, 'c3.b0']`; they differ only in the path.

**Cause: my round-1 precondition change** (§4.4, `precondition_ok`).
- The case's payment has `holding_pct: 100` (`case_exit_jp.json`). move.csv:4 gives `holding_pct` the precondition `holding_pct < <arg>`. On HEAD that precondition raised an error that was swallowed, so it never filtered anything. Every hop also had `holding_pct(25|50|100)` edges, which would lower or keep a 100% holding.
- The fix builds none of them. graph.json has 11,088 edges on HEAD and 2,772 on the working tree, exactly a quarter. Each of the four hops above has 48 edge variants on HEAD and 12 on the working tree, with no `holding_pct` left.
- All other edges keep the same moves, but their `edge_id` values are renumbered.

**Why the first structure changed.** At sg:individual the two routes produce equal labels. `labels.json` shows HEAD L637 and working-tree L157 identical in every dominance field (`optimize.py:180-194`):
- w 0.051293/0.051293;
- the same four MISSING needs;
- hops 2;
- restructure 0;
- transfers `['sell:jp:company']`;
- new 2 (the input has no `entities`, so both the Singapore and the Hong Kong company are new).

The search keeps the first of equal labels (`optimize.py:894`, and the frontier rule `j < i` at :920-921). Spec §4.2/§4.3 says only "one of any equal labels" (`optimization_layer_spec.md:151`, :167 "of equal ones only one"). Which label arrives first depends on the order of the edges (sorted by `edge_id`, :872) and on heap ties broken by the `label_id` string (:912). The renumbering changed that order, so the Hong Kong label now arrives first and the Singapore one is never a candidate.

**The Singapore route is still 5%.** `evaluate` of jp:company;sg:company;sg:individual with `wait_months(6)` on the working-tree products gives x-1.b0 5.0/5.0. Caveat: `evaluate` applies the move to both hops; the second hop, to an individual, is taxed the same.

**Against the spec's ranking keys** (§4.7, `:232`; tie-break `:303`):
- Both routes tie on floor, payback, ceiling, every-point-against tax, new entities (2 each) and deferral (both `wait_months`), and on hops.
- The only key left is `branch_id`. That is the candidate's number, and it depends on which label survived.
- The `:303` rule "a route through more new companies never makes an equal route through the group's own disappear" does not apply: neither company is the group's own here.

**The spec says the expectation was set on a tie.** Its own history note (`optimization_layer_spec.md:424`, 2026-11-12): "Golden test `exit_jp.best` now expects jp:company→sg:company→sg:individual: with a six-month wait that route is 5% on both sides and ties the Hong Kong route on every key, and the search keeps one of equal labels." So the law-derived part of the row is the tax, 5/5. The path is one pick from a tie.

I have not edited `optimization_test.csv`.

**Proposal for OWNER.md** (the supervisor enters it):

| Question | Options | Evidence | Raised by |
|---|---|---|---|
| Golden test `exit_jp.best` names one of two routes that tie on every ranking key (spec 2026-11-12 note). The precondition fix renumbered edges, and the search now keeps the Hong Kong route. Same tax 5/5. How should the test and the search treat the tie? | (1) let the row accept either tied route (e.g. `best jp:company->sg:company->sg:individual|jp:company->hk:company->sg:individual 5 5`, a small `check.py` syntax change); (2) make equal labels deterministic by a structural key (e.g. prefer the label whose path sorts first by node ids, written into §4.2 both languages), then set the row to what that rule gives; (3) change the row to the Hong Kong route (fragile: the next renumbering may flip it again) | `optimization_test.csv:7`; `optimization_layer_spec.md:151, 167, 232, 303, 424`; `optimize.py:872, 894, 912, 920-921`; HEAD vs working-tree runs above | R |

My recommendation is (2), or (1) if the owner wants no change to the search. Option (2) changes which of two equal structures is reported. It changes no tax figure.

## Supervisor decision: a deterministic tie-break among equal labels, and `exit_jp.best`

**Change.**
- `optimize.py:200` `tie_key` orders equal labels:
  1. the node path, as in `signature()`;
  2. each hop's moves, fewer first, then in move.csv order (the move's row, then the argument's position in `arg_domain`; `move_order` at :195);
  3. each hop's restructuring.

  Hops are compared one by one.
- The search applies it in three places:
  - at every node: an equal label is kept only if its path sorts first (`:920`);
  - in the truncation order (`:931`);
  - in the frontier (`:947`). This replaces "the first in the bucket".
- `check.py:197-211` (item 4): without truncation, each frontier label must be, of the enumerated paths equal to it, the one whose path sorts first. Candidate 0 is left out, because it keeps the as-is edges.

**Two departures from a literal `signature()` order**, each verified on a run. Both changes are for the owner to confirm.
- **Moves are not compared as one sorted text.**
  - *Ordering:* that list can reorder when a common continuation adds moves. If it decided at intermediate nodes, the label kept there need not be the label that sorts first at the end. A per-hop key keeps its order on every common continuation, because two equal labels at one node share every continuation.
  - *Wrong advice:* sorted as text, `wait_months(12)` comes before `wait_months(6)`. My first version did that, and `exit_jp` then reported the HK route with `wait_months(12)`: the 2026-11-12 mistake of advising a twelve-month wait where six suffice.
- **Fewer moves first.** A version that used move.csv order alone preferred `wait_months(6), remit(true)` over `remit(true)` alone on the as-is hop. Candidate 0 then lost its label, and the case grew a fifth candidate.

**Spec (en and zh).**
- §4.2: the Dominance paragraph, "Equal labels".
- §4.3: the pseudo-code lines for discard and frontier.
- §4.8: the baseline sentence.
- §7 item 4.
- A dated change-log entry 2026-12-27: `optimization_layer_spec.md:430`, `.zh.md:426`. It cites the 2026-11-12 note on the tie.

**Golden row.** `optimization/optimization_test.csv:7` is now `best jp:company->hk:company->sg:individual 5 5`.
- The figures are unchanged. Rank 1 is 5.0/5.0, and ranks 2-6 have the same paths, moves, per_100 and answers as the HEAD 5c94492 run reported above. The case still has 4 candidates.

**Runs** (`tax_db=folder`, on the final code):
- only the `exit_jp.best` row, through `check.run_tests` on a one-row copy: PASSED;
- `check.py --products` on a fresh case_exit_jp run (item 4: 84,984 paths, 4 non-dominated, 4 in common): PASSED;
- the same on a fresh case001 run (26,194 paths, 11 non-dominated, 11 in common): PASSED;
- `test_check.py`: PASSED;
- `test_mcp_server.py`: PASSED.

I did not run the full golden suite; the supervisor reruns it. Whether the new item-4 tie check fails on HEAD's products is reasoned only: there the Singapore route was kept, and it sorts after the Hong Kong one. Not run.

**Graph.** Edge `blocks/R/edges.jsonl:296` (`check.py::run_tests` reads `case_exit_jp.json`) is requoted to the new row. `--check --block R --candidates --stale` then gives 0 in every column. Nothing needs countersigning.

## F8 (AU3): the `--moves` example in the optimize.py docstring

- **Verified.** `optimize.py:5` showed `[--moves holding_pct=100]`. Graph edges and `evaluate` write moves as `holding_pct(100)`: see `build_graph`, `"moves": [m["move_id"] + ("(%s)" % a ...)]`, and the `--moves` help "as in graph.json".
- **Fix.** The example now reads `[--moves 'holding_pct(100)']`; the quotes keep the parentheses from the shell.
- **Graph.** The node `cmd:optimization/tools/optimize.py evaluate` (`blocks/R/nodes.jsonl:6`) quoted that line, and is requoted. `--check --block R --candidates --stale` then gives 0 in every column.

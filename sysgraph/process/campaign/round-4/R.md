> **Historical record.** A report of round 4 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Round 4, worker R". It describes the working tree of that day; phase 1 was
> audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce move
> preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line
> numbers are those of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Round 4, worker R

## R-4 (AU2, supervisor decision): fewer moves over the whole path first

**Rule.** Of equal labels the search now keeps the one whose path sorts first in this order:
1. the total number of moves over the whole path, fewer first;
2. the node path, in `signature()` order;
3. each hop's moves: fewer first, then move.csv order with numeric argument order;
4. each hop's restructuring.

The key is `optimize.py:200` `tie_key`, whose return value now starts with the sum of the moves. The search uses it at every node (the `by = next(...)` line), in the truncation sort and in the frontier. Check item 4 uses the same key: `check.py` `tie = lambda ids: (sum(len(...moves...)), ...)`.

**Why a later hop cannot change the choice.** Two equal labels at one node share every continuation, and a continuation adds the same number of moves to both. So the order of the totals holds on every continuation, and the order of the rest of the key holds as before.

**Spec (en and zh).**
- §4.2, "Equal labels": the new first key, with the reason that advice should ask the client to keep no more conditions than it needs (the 2026-11-12 lesson).
- The 2026-12-27 change-log entry (`optimization_layer_spec.md:430`, `.zh.md:426`) now:
  - gives that reason;
  - records that the first version chose the Hong Kong route, with two moves, over the Singapore route, with one;
  - says that the expected best stays the Singapore route, now by the rule.

**Golden row.**
- `case_exit_jp` now gives rank 1 jp:company→sg:company→sg:individual, moves `wait_months(6)`, 5.0/5.0.
- That is HEAD's row, so `optimization/optimization_test.csv` is restored. `git diff -- optimization/optimization_test.csv` and `git status --short` on the file are both empty.
- Graph edge `blocks/R/edges.jsonl:296` is requoted back to the HEAD row.
- Ranks 2-6 are the same as in the HEAD 5c94492 run of round 3: the same paths, moves, per_100 and answers.

**Candidate 0 holds.**
- `case_exit_jp`: c0 jp:company→jp:individual, `as_is` true, label L113. It is ranked 4 and 6.
- `case001`: c0 cn:company→hk:company is `as_is` with no frontier label. That is as before: 12 candidates for 11 frontier labels in item 4, the same counts as round 3.

## R-5 (AU2): a tampered-copy test of the tie check

`optimization/tools/test_check.py` (the block after "item 4: of two equal labels") builds a small products folder:
- two equal edges cn:company→hk:company, one without moves and one with `remit(false)`;
- one frontier label;
- candidate 1 on the edge without moves.

Item 4 gives no failure on this folder. The tampered copy points candidate 1 at the `remit(false)` edge. It fails with "4: of equal labels the frontier kept …".

On the code before round 3 (no tie check) the tampered copy would pass, so the test would fail there. This is reasoned, not run.

The module docstring now names items 1, 4, 8 and 9.

## Runs (`tax_db=folder`, final code)

- the `exit_jp.best` row alone, through `check.run_tests` on a one-row copy: PASSED;
- `check.py --products`, fresh `case_exit_jp` run (item 4: 84,984 paths, 4 non-dominated, 4 in common): PASSED;
- `check.py --products`, fresh `case001` run (26,194 paths, 11, 11): PASSED;
- `test_check.py`: PASSED (11 cases, 2 new);
- `test_mcp_server.py`: PASSED.

The full golden suite was not run; the supervisor reruns it.

## Graph

`--check --block R --candidates --stale` gives 0 in every column. Nothing needs countersigning.

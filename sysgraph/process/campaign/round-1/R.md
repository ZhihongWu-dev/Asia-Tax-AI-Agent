> **Historical record.** A report of round 1 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Round 1, worker R (rule/, optimization/, validation/), 2026-12-27". It
> describes the working tree of that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign
> phase 1: fix the open defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows
> "CAMPAIGN phase 1, round 1" to "round 4"). Line numbers are those of the tree at the time of writing. Current
> instead: the closing of each defect in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and
> the contract `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Round 1, worker R (rule/, optimization/, validation/), 2026-12-27

Items: 17 (rest), 19 and 64, 20, 21, 22, 35, 36, 48, 61, test-output hygiene of `check.py --tests`. Routed to me: defect 50 (R part), W's cut
edges for countersignature. Working tree at `5c94492` plus the uncommitted changes of all workers; nothing committed by me.

## Results per item

### 17 (rest): §7 items 1, 8, 9
- **Verified now:** yes.
  - Item 1. `check.py` did not test move preconditions.
  - Item 8. `interest_cap`, `fine_min`/`fine_max` and `total_N` appeared nowhere in check.py.
  - Item 9. `diff.json` appeared nowhere in check.py.
  - Item 1 also had a defect in the optimizer, found with rule 1. `Optimizer.precondition_ok` parsed the move.csv precondition
    `holding_pct < <arg>` without putting in the argument. The parse raised `CondError` ("expected a variable, $param or constant,
    found '<'": run by hand), and the old code caught it and returned True ("a bad precondition is reported by check.py", but check.py
    reported nothing). It also tested the facts after the move, not "the as-is facts" that `optimization_layer_spec.md:175` (§4.4) asks
    for. The result: every `holding_pct(25|50|100)` edge was built, including edges that lower a holding.
  - Evidence that the products were affected: in the old products `optimization/products/test-case001.best`, the graph has
    1386 edges each of `holding_pct(25)`, `(50)` and `(100)`. The new check reports 3960 precondition failures there.
- **Change:**
  - `optimization/tools/optimize.py`:
    - `precondition_ok(fm, tail, head)` (line 827) puts `<arg>` into the condition and tests it on the hop's facts before its moves
      (`hop_facts(tail, head, [], [])`). It no longer catches a parse error.
    - The call site in `build_graph` tests before building the facts.
    - `diff(..., write=True)` (line 2740): with `write=False` it only computes, for check.py.
    - The `one_off` docstring no longer names total_N.
  - `optimization/tools/check.py`:
    - `structure()` (lines 72-83): every move on a graph edge must meet its precondition, checked independently of the optimizer's
      helper.
    - New `penalty_bounds()` (line 268): interest must not exceed `interest_cap` % of the cell's tax, and a fine must lie in
      `[fine_min, fine_max]` %, both read from the penalty file the exposure cell names.
    - New `diff_file()` (line 321): diff.json, when present, must equal a fresh diff against the directory it names. A named
      directory that is gone fails.
    - Both new checks are in `run_all` (lines 337-338).
  - total_N: N-year totals were removed on 2026-11-04 (`optimization_layer_spec.md` §0, line 22), so the check would be wrong. I
    corrected the spec instead: §7 item 8 lost the total_N clause, and the §6 `rank` row lost "(+ one_off, when N is given)". Both
    language versions.
  - New test `optimization/tools/test_check.py`. It builds small products folders from `examples/case001.json` in a temporary
    folder, then checks each new check twice: no failure on the consistent copy, the expected failure on a tampered copy (9 cases).
- **Tests:**
  - `test_check.py`: PASSED.
  - A fresh `optimize.py run --input optimization/examples/case001.json` into scratch, then `check.py --products` on it: PASSED.
    - The run gave 12 candidates and 2970 edges, with holding moves 150 / 24 / 24.
    - The exhaustive baseline found 11 of 11 in common.
- **Result impact:** the graph is smaller wherever a holding move does not raise the holding. For case001 the candidate count is
  unchanged (12). I did not run the golden tests (`--tests` / `--counterfactual`): the supervisor's round run decides whether any
  expected row moves.
- **Marking:** Fixed 2026-12-27. Also record the optimizer precondition defect.

### 19 and 64: past session path as the default `--work`
- **Verified now:** yes. `optimization/tools/test_mcp_server.py:24` was `DEFAULT_WORK = Path(r"C:/Users/L8770/.../scratchpad/optmcp")`.
- **Change:** without `--work`, the test uses a new `tempfile.mkdtemp(prefix="taxopt-mcptest-")` (line 38) and removes it at the end
  (try/finally). A given `--work` is emptied first and kept. The docstring says this.
- **Tests:** `test_mcp_server.py` PASSED, run twice. No taxopt-* folder was left in %TEMP%.
- **Marking:** Fixed 2026-12-27 (both rows).

### 20: optimizer specs against the code
Verified now: yes, each point read again. Changes, in the English and Chinese versions together:

- **`optimization_layer_spec.md` §8:**
  - The `run` line is now `run --input <input.json> --out …`. The old switches never existed: the parser at `optimize.py:2781-2787`
    has `--input`, `--out`, `--products`, `--path`, `--moves`, `--against` and nothing else.
  - `… version` prints the versions.
- **§6:** the `version` row now says the command prints the versions (`Query().version()`, `optimize.py:2789`), and that version.json
  is written by `run`.
- **§7 item 10:** the columns are `test_id, input, expect`, the expect forms are those of `run_tests`, and the test folders are
  removed after each row.
- **`optimization_mcp_spec.md`:**
  - **run_id:** UTC date plus the SHA-256 of the input bytes with optimize.py, rule.csv and param.csv (`mcp_server.py:141-147`).
  - **`evaluate`:** it writes the products again with the `x-` candidate added (`optimize.py` `evaluate` returns
    `self.products(out, cands)`); already ranked rows are unchanged.
  - **§7:** reworded to match.
  - **MCPServer:** the spec now names `MCPServer` (`mcp_server.py:326`) instead of FastMCP.
  - **Third process:** `tax-opt-calc` is named, a `--role reader` process with `--only evaluate,fx` (`.mcp.json:127-145`;
    `agent/retrieval_spec.md` §5.3). Analysis and review mount it (`.claude/agents/analysis.md` and `review.md`).
  - **§5:** `--only` added to the start parameters.
- **`rule/rule_mcp_spec.md:38`:** FastMCP changed to MCPServer (`rule/tools/mcp_server.py:159`).
- **Marking:** Fixed 2026-12-27.

### 21: requirements in two shapes, unnamed input.json, `card`
- **Verified now:**
  - Two shapes: yes. `optimize.py:2470` wrote `{"version", "cand_id", "requirements"}`; the CLI wrote it without `version`.
  - input.json named by no spec: yes.
  - `card`: no longer. `agent/orchestration_cli_spec.md:348` now says the preview card comes from `agent/tools/impact.py` (`card`
    at line 135), and `grep "card --products"` over the agent specs finds nothing.
- **Change:**
  - The CLI `requirements` command writes the same shape, with `version` taken from version.json (`optimize.py:2805-2809`).
  - `optimization_layer_spec.md` §5 (both languages) now names `input.json` and says where diff.json goes.
- **Marking:** Fixed 2026-12-27. The `card` part was already fixed on A's side.

### 22: generator of `validation/program_results.json`
- **Verified now:** yes. No tracked file wrote it. The sources are the session scripts `program_results.py` and `assemble_program.py`
  in the scratchpad root; I read them.
- **Change:**
  - New `validation/program_results.py` merges the two scripts:
    - Cases 2-4 are three example runs in a temporary folder `taxval-*`, removed at the end. It changes to the repository root
      because `case_relocate_cn.json` names its fx file relatively.
    - Case 1 comes from `--figures`/`--figures-source`, or else is kept from the present file.
    - `--commit` is required. It runs no git.
  - The `build_hand_calculation.py` docstring names the generator.
  - `program_results.json` itself is not regenerated.
- **Test:** I ran it with `--out` to scratch. Cases 2-4 came out identical to the committed figures with today's code (every value
  compared by program), and jp_sg was kept as it was.
- **Cleanup:** the two root scripts in the scratchpad can now go (CAMPAIGN §7 K2).
- **Marking:** Fixed 2026-12-27. The fx file's missing command line (the item's second half): By design. Its fetch is recorded
  inside it (`retrieved_at`, `source`, `url`).

### 35: intake_check and validate_input, the run input, constraint keys
- **Verified now:** yes. `agent/tools/case_server.py:1316-1318` builds `op.Optimizer(facts)` itself.
  `agent/tools/orchestrate.py:563-564` hands `intake/run_input.json` to the run.
- **Change:**
  - `optimization_mcp_spec.md` (both languages): `run` takes the input file of §8 (the orchestrator writes `run_input.json`), and
    `validate_input` says that intake_check does the same check in process.
  - `optimization_layer_spec.md` §8 lists all ten constraint keys (`optimize.py:257-260`).
  - §3 names `allowed_subjects`, with its meaning read from `optimize.py:391-393`. The old text had the meaning reversed ("not
    allowed to stop").
- **Still open, A's file:** `agent/case_mcp_spec.md:120` (and `.zh.md:118`) still says intake_check "calls `validate_input` of
  `tax-opt`".
- **Marking:** Fixed for R. Route the agent spec line to A.

### 36: rest of the item
- **Silent fallback of 12:** `owner_safe_harbour` now returns None (nothing derived) when the library lacks
  `cn.outbound_wht.bo_safe_harbour_holding_months_min` (`optimize.py:1072-1075`). No number is assumed. The parameter exists
  (`database/param.csv:201`, 12 months), so no figure moves.
- **Unknown fact names:** the `rule/tools/eval.py` command line now warns on stderr about any fact whose name, without a payer./payee.
  prefix, is not in variable.csv (line 782). Checked by hand: `overdu_months` and `payee.bogus` are reported.
- **D-cn-11:** the wording now reads "the rule layer's decision D-cn-11 in rule/decision.csv" (`build_hand_calculation.py:297`). I
  rebuilt `hand_calculation.xlsx`: compared cell by cell with openpyxl, it differs only in that cell (E42). The committed workbook had
  no cached values either.
- **The four untested files:** `lever_audit.py`, `savings_map.py`, `build_hand_calculation.py`, and now `program_results.py`. They are
  tools run by hand and generators; their docstrings say so, and the savings map is cited by `case_end2end_jp/README.md:3`.
- **Marking:** Fixed for the fallback, the fact names and the wording. By design for the untested files (tools run by hand, not part
  of a run).

### 48: `hops_store` filled but never written
- **Verified now:** yes. `optimize.py:967` (`path_weight`) and `:809` (`build_graph`) store items, and `check.py` baseline and
  `savings_map.py` never call `products`.
- **No change.** The entries are memory of one process; nothing reads or writes them, and no result depends on them. Avoiding them
  would mean a flag through `path_weight` and `build_graph` for no effect.
- **Marking:** By design (reason as above).

### 61: rule spec §9 example
- **Verified now:** yes. `rule_layer_spec.md:275` had `cn|all|outbound_wht|hk`; `rule.csv:76` has `cn|company|outbound_wht|hk` with
  the safe harbours.
- **Change:** §9 of both languages now shows the table's slots and the cap_5 holding-months clause, shortens the safe harbours to `…`,
  and says the table is the master. Doc only: rule.csv is not touched.
- **Marking:** Fixed 2026-12-27.

### Test-output hygiene of `check.py --tests`
- **Verified now:** yes. There are 43 `optimization/products/test-*` folders, about 40,000 files each (`test-case001.best/edges`
  has 39836).
- **Change:** `run_tests` runs each row inside try/finally and removes its folder after the row (`check.py:371-377`). `--keep` leaves
  it. The checks of a row moved into a new `expect_fails(t, out)`, with no change to the logic.
- **Not tested by me:** `--tests` itself (it is the supervisor's run).
- **Marking:** Fixed 2026-12-27, once the supervisor's `--tests` run shows no folder left.

### 50 (R part, routed from A)
- **Verified:** A's diff makes `case_server.CONSTRAINT_KEYS = (five) + CONDUCT + ("declared_on",)`. In optimize.py the four conduct
  keys were written twice: `CONDUCT_KEYS` (line 106) and the defaults dict (old lines 257-260).
- **Change:** the defaults dict now takes them from `CONDUCT_KEYS` (`optimize.py:257-260`). A comment names the copy in
  case_server.py.
- **Why the copy stays:** case_server must not import the optimizer at module load; it imports optimize only inside intake_check.
- **Checked:** the key set is equal to `case_server.CONSTRAINT_KEYS` (by program). The constraints hash is unchanged (`sha` sorts the
  keys).
- **Marking:** Fixed for R.

## Checks run (CAMPAIGN §6; `tax_db=folder`)
- `rule/tools/build.py --root rule --db database`: 453 rules, 1368 tests, failed 0, errors 0.
- `rule/tools/test_mcp_server.py`: PASSED.
- `optimization/tools/test_mcp_server.py`: PASSED, again after the last optimize.py edit.
- `optimization/tools/test_check.py`: PASSED.
- `check.py --products` on a fresh case001 run: PASSED.
- On the old test product `test-case001.best`: 3960 precondition failures. This is expected: it was built before the fix.
- `git status` of my paths showed nothing new from the checks.

## Graph, block R
`--check --block R --candidates --stale`: 0 errors, 0 warnings, 0 open candidates, 0 to sign. The whole build reports uncountersigned 7,
none of them waiting on R.

- **Requoted:**
  - check.py edges: 19, 57, 290, 303, 565, 568-571, 607, 608, 772-778 (now nine checks), 890, 923, 924.
  - optimize.py edges: 97, 189, 639, 822, 833, 867.
  - Spec edges: 223, 224, 254-256, 464, 473, 481, 483, 496, 500, 504, 810, 832, 943.
  - Nodes: conv 39, test-<id> 121.
- **Changed:**
  - Edge 817: dropped the MCP-spec quote for facts.json.
  - Edge 306: `reads test-<id>/` now has `expect_fails` as its source.
  - Dismissals 4-6 reworded.
  - The conv node `conv:tax-opt-existing-product-files-unchanged` was renamed `conv:tax-opt-writes-only-run-evaluate-diff`, with a
    new label, because the spec changed. Its 4 edges followed.
- **Removed:** the edge `sec:…layer_spec#6 specifies Optimizer.version`. The §6 row now specifies the printing command, and edge 464
  holds that.
- **Added:**
  - Calls edges `run_all → penalty_bounds`, `run_all → diff_file`.
  - `diff_file` reads and checks diff.json.
  - `rerun_hops` checks penalty and deltas (from earlier today).
  - `§5 specifies input.json`.
  - test_check.py: file role, cmd node, exposes, reads case001.json, and 3 `tests` edges.
  - program_results.py: file role, cmd node, exposes, generates, writes, and 4 reads.
  - program_results.json is now `generated: true`.
  - 18 dismissals of files in temporary folders (S119).
- **NOTES.md:** counts and texts updated.
- **Countersigned for W** (each opened at the cited line):
  - `conv:law-content-is-not-code governs` × 16 (AGENTS.md:53).
  - `.env.example` and `README#keys-and-env` documents `env:bot_api_key` (`.env.example:19,21` only; `fx.py:175`).
  - `README#taxrora documents dir:validation/` (README:15).
  - `case_end2end/facts.json expects eval.py`.
  - `req:goals#4-2`, `做法-2`, `做法-7` realised_by.
- **Countersigned for A:** `case_server.py mirrors optimize.py`. A's note gives lines 160-165, which are now 186-189.
- **Removed sign row:** the gone row for `orchestrate.py mirrors optimize.py`.

## Requests to other workers (the supervisor routes them)
- **A:** `agent/case_mcp_spec.md:120` and `.zh.md:118`: intake_check does not call `validate_input` (item 35).
- **A:** edge `A/edges.jsonl:1598` quotes the old `self.constraints = dict({…` line. Requote it to `optimize.py:258`; I then sign
  the new sig again.
- **L:** re-sign `optimize.py mirrors database/param.csv` (sig 468e2fb2fe38) and `Optimizer.owner_safe_harbour reads
  database/param.csv` (sig 1a13a25708c2). I requoted both to `optimize.py:1072`.
- **W:** README:15 could also name `python validation/program_results.py` (optional). `AGENTS.md:21` describes `validation/`
  without the generator.

## For OWNER.md
None. No law content was changed or found wrong.

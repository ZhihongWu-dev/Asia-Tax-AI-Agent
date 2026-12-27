> **Historical record.** A report of round 2 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Round 2, auditor AU2 (workers R and A), 2026-12-27". It describes the
> working tree of that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix
> the open defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1,
> round 1" to "round 4"). Line numbers are those of the tree at the time of writing. Current instead: the closing of
> each defect in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Round 2, auditor AU2 (workers R and A), 2026-12-27

Audited:
- R's round-2 items: R-1, R-2, defect 70.
- A's round-2 items: A-33a, A-33b, A-50, A-55, A-62, A-66 and the regenerated `review.md`.

Sources: the working tree (still uncommitted against `5c94492`), `round-2/R.md` and `round-2/A.md`. Read-only. I did not run
`check.py --tests` or `--counterfactual`.

## R

- **R-1 PASS.**
  - `optimization/optimization_mcp_spec.md:51` (table header) and `:57` now say: `tax-opt` is mounted by no agent, analysis and
    review mount `tax-opt-calc`, and no deny list is needed.
  - The zh copy `:49`, `:55` says the same.
  - This matches `agent/case_mcp_spec.md:143` and `agent/tools/mcp_call.py:31-35`, which builds `tax-opt`/`tax-opt-front` in
    process.
- **R-2 PASS.**
  - `optimization_layer_spec.md:175` and zh `:173` now say "the hop's facts before its moves (§4.1), `<arg>` replaced …".
  - This matches `optimize.py` `precondition_ok` and `check.py:72-76`.
  - §4.1 is "Building the graph" (`:135`).
- **Defect 70: FINDING R-3, with the main part correct.**
  - **Method.** I ran `optimize.py run` on `examples/case001.json` (max_moves 2) into scratch. Six `evaluate` calls each ran
    twice on copies of it: once with the new code, once with HEAD's `evaluate` (copied verbatim from `5c94492` into my script).
  - **What changed.** Across the six cases, `tax.json`, `deltas.json`, `ranking.json`, `branches.json`, `open_items.json`,
    `variants.json` and `brief.json` are identical between old and new. The candidate differs only in `moves` and in the two new
    fields. So the tax is unchanged; only the label is corrected.
  - **The six cases, as written by the new code.**

    | Case | Path | Requested | `moves` | Reason in `moves_not_applied` | True? |
    |---|---|---|---|---|---|
    | A | cn→hk | `holding_pct(50)` | `[]` | precondition | true: 70 < 50 is F |
    | D | cn→hk→sg | `holding_pct(100)` | `["holding_pct(100)"]` | hk→sg: precondition | true: a new-entity hop holds 100%, `optimize.py:441-443` |
    | F | cn→hk→sg | `wait_months(12)`, `remit(true)`, `holding_pct(100)` | `[]` | both hops: max_moves (2) | true: combos stop at `max_moves`, `:770-771` |
    | E | cn→hk→sg | `wait_months(12)` | `["wait_months(12)", "wait_months(12)"]` | none | per edge, like run candidates `:992`, `:1028`; old `["wait_months(12)"]` |
    | B | cn→hk | `holding_pct(80)` | `[]` | generic: "no such edge in graph.json (for instance infeasible: the hop's tax is 100% or more)" | not the cause (R-3) |
    | C | cn→hk | `wait_months(12)`, `holding_pct(100)` | `[]` | the same generic reason | not the cause (R-3) |

    Cases A, D and F give reasons true to `build_graph`. The order of the checks in `why_no_edge` (`:2703-2729`) follows
    `build_graph` (`:763-797`): restructure, max_moves, conduct, precondition, infeasible.
  - **R-3 FINDING.** The reasons are incomplete, and one hides a real miss.
    - Case C: the edge `('holding_pct(100)', 'wait_months(12)')` exists in this graph (Counter of cn→hk edge moves). `evaluate`
      looks it up by the exact tuple (`optimize.py:2740`), so a request whose moves are in another order than move.csv's falls
      back to the plain edge. `why_no_edge` then blames a possibly infeasible edge (`:2729`).
    - Case B: 80 is outside `arg_domain` `pct:25;50;100`; `build_graph` only builds `m["args"]` (`:770`). It gets the same
      generic reason. "No such edge" is literally true, but its example is not the cause.
    - The MCP `evaluate` takes `moves[]` with no stated order (`optimization_mcp_spec.md:20`).
    - The CLI help still says "moves of the last hop" (`optimize.py:2819`). The code and the new §4.10 apply them to every hop.
    - Fix:
      - put the requested moves into move.csv order before the lookup;
      - in `why_no_edge`, name an argument outside `arg_domain` and a move given twice;
      - change the CLI help to "moves of every hop".
  - **Tests.** `optimization/tools/test_mcp_server.py:122-134` cover cases A and "applied"; they pass. No test covers order or
    domain.
  - **Observation, not counted.** §4.10 still begins "this layer builds its edges per §4.1" (`optimization_layer_spec.md:320`,
    zh likewise), while the same sentence now says that each hop takes the graph's edge. Phase 2 (N1) can align the wording.

## A

- **A-33a PASS.**
  - `agent/tools/orchestrate.py:1044` passes `claude_env("front", "front", a.case_id)`.
  - `apps/api/server.py:263` passes `orch.claude_env("front", label, case_id)`, with `case_id` and `label` the
    `ClaudeTurn.__init__` arguments (`:253`) (W's file).
  - `access.node_of` maps every node beginning with `front` to `front` (`access.py:42-46`), so the label as `TAX_NODE` is safe.
  - `test_orchestrate.py:263-264` checks `TAX_NODE`/`TAX_CASE`.
- **A-33b FINDING (label only).** The fact holds: `V2-result.md:65` says "block" and "own test" are undefined and that 18 cannot be
  checked. But A proposes the marking **Out of scope**. CAMPAIGN §1.1 defines Out of scope as the owner's 2026-12-25 rule (cloud
  deployment and sign-in). Fix: mark this part "not confirmed (not checkable)", as rows 3 and 10 are marked, with the
  `V2-result.md:65` evidence.
- **A-50 PASS.**
  - The kit's `database/tools/build.py:85` `cn2int` sits in a file git ignores (`.gitignore:81-88`, kit pulled from Supabase).
  - The file imports only the standard library (`:16-25`).
  - `agent/tools/textutil.py:120-121` also accepts digits. "By design (self-contained kit)" is a design reason and holds.
- **A-55 PASS.**
  - `pack.carries_baseline` (`agent/tools/pack.py:52-59`) keeps the old condition, and `pack.build` uses it (`:113`).
  - The docstring now states the `REWRITE: full` fallback truthfully (`orchestrate.py:859-862`, `panel.py:1215`).
  - `test_orchestrate.py:267-279` runs 5 checks (no impact.json, revise, full, none, no baseline edition), all "ok". The test
    folder `taxpack-*` is removed in `finally`.
  - Not clearing the copied blocks on the fallback is left to the supervisor, as A says.
- **A-62 PASS.** `agent/review_agent_spec.md:78` and zh `:76` now name the re-check after a run (`case_server.py:439-440`) and that
  the allowlist then lets it read this run's products and report.
- **A-66 PASS.**
  - "Optimal Plan" now appears in all of these: `review_agent_spec.md:49,163`, `.claude/agents/review.md:41`,
    `orchestration_cli_spec.md:272` (zh `:270` 最优方案), and the test sample at `test_case_server.py:312`.
  - It matches `agent/tools/sections.py:21`.
  - The zh review spec already said 最优方案 (`:47`, `:161`).
- **The round-1 claim correction** (`round-1/A.md:157`): accepted. HEAD had 4 "polished report"; the file now has 0.

## Checks (env `tax`, `PYTHONDONTWRITEBYTECODE=1`, `tax_db=folder`)
- `rule/tools/build.py --root <scratch copy> --db database`: "rules=453 … tests=1368 failed=0 errors=0". STATUS.md is identical
  to `rule/STATUS.md`.
- `rule/tools/test_mcp_server.py`: "tax-rule checks: PASSED".
- `optimization/tools/test_mcp_server.py`: both new evaluate checks "ok"; "tax-opt checks: PASSED".
- `optimization/tools/test_check.py`: "test_check: PASSED".
- `optimization/tools/check.py --products <scratch case001 run>`: "checks: PASSED".
- `agent/tools/test_case_server.py`: "tax-case checks: PASSED".
- `agent/tools/test_orchestrate.py`: "orchestrator checks: PASSED".
- `agent/tools/test_codex.py`: "Ran 10 tests … OK". There were 4 `cases/CASE-CODEX-NATIVE-*` folders before and after.
- `sysgraph/tools/build.py --check`: "checked, nothing written". All blocks show 0 errors, 0 warnings, 0 open candidates and
  0 to sign; uncountersigned 0, hash `c31b70414c914123`.
- `test_case_server.py` and `test_orchestrate.py` leave their `taxcase-*`/`taxorch-*` roots in %TEMP%; this predates the round
  (CAMPAIGN §7 K2 lists them). I removed the two of my runs.

## Hard limits
- `git diff HEAD --name-only -- goals.en.md 目标.md rule/*.csv optimization/*.csv database/*.csv export/mapping.csv`: empty (R.md: docs plus `optimize.py`; A.md: docs, `orchestrate.py`,
  `pack.py`, tests).
- No secret was opened.
- I wrote only this file; my scratch is emptied.

## Findings: 2
- R-3: evaluate's order-sensitive lookup, and the incomplete reasons of `why_no_edge` (defect 70 not complete).
- A-33b: closing label.

VERDICT: FINDINGS (2)

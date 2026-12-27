> **Historical record.** A report of round 1 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Round 1, auditor AU2 (workers R and A), 2026-12-27". It describes the
> working tree of that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix
> the open defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1,
> round 1" to "round 4"). Line numbers are those of the tree at the time of writing. Current instead: the closing of
> each defect in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Round 1, auditor AU2 (workers R and A), 2026-12-27

Audited: the uncommitted diff against `5c94492` in `rule/`, `optimization/`, `validation/` (R) and `agent/`, `.claude/`,
`.codex/README.md`, `.mcp.json` (A), against the rows of `defects/DEFECTS.md`, their evidence in `defects/V1-result.md` /
`V2-result.md`, then the claims in `round-1/R.md` and `round-1/A.md`. Read-only. I did not run `check.py --tests` or
`--counterfactual`. The A half was audited by a fork of this auditor. I spot-checked its findings for 28, 33, 55, 62, 66 and
the A.md claim myself (commands below).

## Worker R

### The move.csv precondition (part of 17): the logic is correct, the spec wording is not (finding R-2)
- **The old code never ran.**
  - `ev.parse_condition("holding_pct < <arg>")` raises `CondError: expected a variable, $param or constant, found '<'` (run by me).
  - HEAD's `precondition_ok` caught the error and returned True (`git diff HEAD -- optimization/tools/optimize.py`, old lines 827-839).
  - move.csv has one precondition only, `holding_pct < <arg>` on `holding_pct` (move.csv dump).
- **The new code.** `optimize.py:827-834` puts in the argument and evaluates it on `hop_facts(tail, head, [], [])`, before
  the moves. It drops an edge only on `F`; a missing fact gives `U` and the edge is kept. Checked by me with `ev.Context`:
  `{}` gives U in record and plan mode, and `holding_pct=20` gives T.
- **What is now excluded.** Same input (`examples/case001.json`, as-is holding 70%), run twice into scratch. The old run
  monkeypatches `precondition_ok` to always return True, which is HEAD's behaviour.

  | | Edges | `holding_pct(25)` | `holding_pct(50)` | `holding_pct(100)` |
  |---|---|---|---|---|
  | Old | 6930 | 1386 | 1386 | 1386 |
  | New | 2970 | 24 | 24 | 150 |

  The edges kept in the new run, by the holding before the move:

  | Holding before the move | Moves kept | Edges |
  |---|---|---|
  | 70% (hops from the source, `optimize.py:435-437`) | `(100)` only | 126 |
  | unknown (`:444-445`) | all three | 24 each |

  - Every move kept is one that raises the holding, or one where the holding is unknown.
  - All removed edges either lower the holding or keep it the same. That includes every holding move on a new-entity hop:
    `hop_facts` sets 100% there (`:441-443`).
  - move.csv describes the move as "Increase the holding … by buying shares from third parties", so nothing legitimate is
    excluded.
  - `transfers` already ignored such non-increases (`base`/`pct` test in `transfers`, "3. acquisitions by fact moves").
- **Products: no figure moves for case001.** Once edge ids are mapped to `tail>head>moves`, these files of the two runs are
  equal: `tax.json`, `ranking.json`, `deltas.json`, `open_items.json`, `branches.json`, `variants.json`, `brief.json`,
  `sequence.json` and `scenarios.json`. `paths.json` differs only in the label ids. Both runs give 12 candidates and the same
  top five.
- **Golden rows.** The rows with holding facts (`counterfactual_test.csv:6,9,18,29`) keep their moves: `holding_20` → 20 < 25.
  I did not run them; the supervisor's run decides.
- **check.py item 1** (`check.py:72-83`) applies the same test independently. On a fresh case001 run:
  `check.py --products <scratch>/c001` → "4: … frontier 11, 11 in common / checks: PASSED". R's figure of 3960 failures on the
  old products equals 3×1386 − (24+24+150).
- **R-2 FINDING (doc).** `optimization_layer_spec.md:175` (zh `:173`) still says the precondition is "evaluated against the as-is
  facts". The code (`optimize.py:828`) and check.py (`:72`) use "the hop's facts before its moves". These differ on every
  non-as-is hop, e.g. 100% on new-entity hops (`optimize.py:441-443`). R's report equates the two (R.md §17).
  - Fix: change both language versions to "evaluated against the hop's facts before its moves (§4.1), `<arg>` replaced by the
    move's argument".
- **Observation, not counted.** `evaluate` falls back to the edge without moves when the requested one is absent, and still lists
  the move in the `x-` candidate (`optimize.py:2711-2721`). This predates R and also happens for conduct-blocked moves
  (`:783`). It is now reachable for a precondition-failing holding move too.

### Per defect
- **17 (rest) PASS** (the precondition part apart, see R-2).
  - `penalty_bounds` (`check.py:268-284`) follows the formula in spec `:287-288` and `optimize.py:1731-1737`.
  - `diff_file` (`check.py:321-335`) recomputes with `diff(..., write=False)` (`optimize.py:2740-2775`).
  - total_N: dropping the clause is right. Spec `:22` removed N-year totals on 2026-11-04, and no total_N is left in
    optimization code (grep: only a jargon pattern at `agent/tools/case_server.py:45`).
  - `test_check.py`: 9 of 9 ok, "test_check: PASSED".
- **19 and 64 PASS.**
  - `test_mcp_server.py:36-38` uses `mkdtemp(prefix="taxopt-mcptest-")`, removed in `finally` (`:135-139`).
  - Run: "tax-opt checks: PASSED", and 0 `taxopt-*` folders in %TEMP% before and after.
- **20 PASS.**
  - The §8 run line matches the parser (`optimize.py:2781-2787`), and `version` prints (`:2789`).
  - The MCP run_id matches `mcp_server.py:141-147`, and MCPServer matches `:326` and `rule/tools/mcp_server.py:159`.
  - `--only` matches `mcp_server.py:332-337,436`. The zh copies are in step (diffed).
- **21 PASS.** The CLI shape (`optimize.py:2805-2809`) now equals the `products()` shape (`:2468`), and the spec names
  `input.json` in both languages.
- **22 PASS.**
  - I reran `python validation/program_results.py --commit AUDIT --out <scratch>` (6 min, exit 0). jp_sg, cn_reloc, jp_ae and
    kr_sg are equal to the committed `program_results.json`, with the source strings left out of the comparison. No `taxval-*`
    folder was left.
  - Logic checked against the two scratchpad sources (`program_results.py`, `assemble_program.py`). The dropped clause "not yet
    in git" is now outdated anyway.
  - The fx half closed as By design holds (`V1-result.md:87-92`).
- **35 PASS** for R's files.
  - The §3 `allowed_subjects` text now matches `optimize.py:391-393`.
  - The ten keys match: the key set equals `case_server.CONSTRAINT_KEYS`, and `CONDUCT` equals `CONDUCT_KEYS`. Command output:
    `True 10 True`.
  - The agent-spec half is A's, now at `agent/case_mcp_spec.md` (intake_check row, diff shows "built in process").
- **36 PASS.**
  - `optimize.py:1072-1075` returns None without the param.
  - The `eval.py:780-782` warning goes to stderr only.
  - Wording: D-cn-11 is at `rule/decision.csv:206`, with 0 hits in `database/decision.csv`.
  - `lever_audit.py` and `savings_map.py` are hand-run tools whose docstrings say so (both cite spec §4.7a). The savings map is
    cited by `case_end2end_jp/README.md:3`.
- **48 PASS** (By design accepted).
  - The entries are only in memory, and no product or check reads them (`V1-result.md:147-152`).
  - The cost in memory of check.py's baseline: not verified.
- **61 PASS.**
  - The example rows match `rule/rule.csv:75-76,78` (slot `cn|company|…`, the holding_months clause, the safe harbours as `…`).
  - Doc only: `git diff HEAD --name-only -- rule/*.csv` is empty.
- **Test hygiene PASS** (code). `check.py:371-377` uses try/finally plus rmtree, and `--keep` is wired (`:470,479,481`).
  Whether the round run leaves no folder: not verified; that is the supervisor's run.
- **50 (R part) PASS.** `optimize.py:257-260` takes the keys from `CONDUCT_KEYS`; the order and the hash are unchanged
  (`sha` sorts the keys).

### Other R findings
- **R-1 FINDING (doc, cross-file).** `optimization/optimization_mcp_spec.md:57` and zh `:55` still say "`Bash(*optimize.py run*)`
  is additionally added to the deny list of analysis and review as a second safeguard (case specification §7)".
  - Case spec §7 now says the opposite: "analysis and review have no Bash, so no deny list is needed" (`agent/case_mcp_spec.md:143`).
  - No such deny entry exists: grep of `deny|disallowedTools|optimize.py run` over `.claude/agents.json`,
    `.claude/settings.json` and `agent/tools/make_agents.py` finds nothing.
  - R edited this same sentence in this round.
  - Fix: drop the clause in both languages, or say "analysis and review have no Bash".

### R's claims
- Every claim I checked holds, with the line numbers above:
  - 1386 edges per holding move in the old products;
  - 3960 failures;
  - 2970 edges and 12 candidates;
  - cases 2-4 identical;
  - xlsx cell E42 only;
  - 453 rules / 1368 tests;
  - both MCP tests pass.
- `validation/hand_calculation.xlsx`: compared with HEAD by openpyxl on value, number format, bold, font colour, fill and wrap.
  Exactly one cell differs: `CN relocation!E42`, "the library's decision D-cn-11" → "the rule layer's decision D-cn-11 in
  rule/decision.csv". The zip parts that differ are `xl/worksheets/sheet3.xml` and `docProps/core.xml` only.
- `rule/`: the only changes are 4 spec files and `rule/tools/eval.py`; no `rule/*.csv` changed.

## Worker A (fork audit, spot-checked)

- **24 PASS.** `agent/case_mcp_spec.md:143` matches `make_agents.SERVERS` (`make_agents.py:26-30`). The polish/review_final
  grep gives 0 in the harness files, the `.mmd` and `.mcp.json`.
- **25 PASS.** `test_codex.py:145-148` uses addCleanup. There were 4 `CASE-CODEX-NATIVE-*` folders before and 4 after the run.
- **26 PASS.** `orchestrate.py:160-166` sets `TAX_NODE` and `TAX_CASE`, and `:290` passes the label. Whether Claude Code passes
  the variables on to stdio MCP servers: not verified (A says the same).
- **28 PASS.**
  - The doc points are fixed (`case_mcp_spec.md:143`, `retrieval_spec.md:49`, `.codex/README.md:110-111`).
  - The machine Python path is now `OWNER.md` row 6. It was absent when the fork read the file and present when I read it.
- **33 FINDING.**
  - (a) On the Claude path the front session is still not bound to a case.
    - `apps/api/server.py:263` calls `orch.claude_env("front")` (W's file).
    - `agent/tools/orchestrate.py:1044` calls `claude_env("front")`, though `a.case_id` is available.
    - The Codex path passes `--case` for every role.
    - Fix: pass the case at both sites; route `server.py` to W.
  - (b) The "18 code files without a test" part of the row has no closing in A.md. It needs one, e.g. not confirmed
    (`V2-result.md:66`).
- **50 PASS, with a minor finding.**
  - `case_server.py:186-187` and `orchestrate.py:34,561` are right; the `[5:9]` slice is gone.
  - The kit `cn2int` is closed "By design" for the reason "git-ignored, cannot edit". That is a permission limit, not a design
    reason. Record the real reason (the kit ships alone, `.gitignore:81-84`) or file a kit patch (CAMPAIGN §3).
- **51 PASS.** `orchestration_cli_spec.md:287,306,320,342,438` matches `orchestrate.py:471`, `access.py` and `server.py:68,339,377,469,474`. The zh copy aligns.
- **52 PASS.** `case_server.py:712-713`; covered by `test_case_server.py:86-89`.
- **54 PASS.** `guard_hook.py:38-46,94-95`, and the 4 new checks at `test_case_server.py:402-428` pass.
- **55 FINDING (changed behaviour without a test).**
  - `pack.py:103-105` now calls `copy_baseline` only at level `revise`, and no test covers it.
  - The comment "a full rewrite starts empty" fails after a `REWRITE: full` fallback:
    - `orchestrate.py:859-862` rewrites `impact.json` to `full` after the blocks were copied;
    - `copy_baseline` then returns early (`panel.py:1215`).
  - Fix: a unit test for `full` and for `revise`, and either a corrected comment or clearing the blocks on the fallback.
- **59 PASS.** `analysis_agent_spec.md:41` matches `report_form.py:194`.
- **62 FINDING (point 3).**
  - `review_agent_spec.md:78` (zh `:76`) says the intake lane always "runs before the round has a run".
  - But `case_server.py:439-440` returns `intake` when a run_id exists and the package changed after its check. Then
    `access.py:96-103,124-140` let the lane read this run's products and report.
  - Fix: "usually before …; when it re-checks a changed package after the run, the allowlist does not tell it apart from the
    draft lane".
- **66 FINDING.**
  - The analysis spec is fixed, but the review spec still names Part 4 "Optimal": `agent/review_agent_spec.md:49`, `:163` and
    the generated `.claude/agents/review.md:41`.
  - The code says "4. Optimal Plan" (`agent/tools/sections.py:21`).
  - Fix: both lines, then `make_agents.py`.
- **A-claim FINDING.** A.md:157 says "'client copy', not 'polished report' (8 places)". HEAD has 4 occurrences
  (`git show HEAD:agent/tools/case_server.py | grep -c "polished report"` → 4), and the working tree has 0.
- **Generated definitions:** the fork ran `make_agents.py` in a scratch copy. `front.md`, `analysis.md`, `review.md`,
  `agents.json` and `mcp/*.json` are byte-identical to the repo.

## Checks run (env `tax`, `PYTHONDONTWRITEBYTECODE=1`, `tax_db=folder`)
- `rule/tools/build.py --root <scratch copy of rule/> --db database`: "rules=453 … tests=1368 failed=0 errors=0
  coverage_gaps=24". Its STATUS.md is identical to `rule/STATUS.md`. It ran on a copy so as not to write into the repo.
- `rule/tools/test_mcp_server.py`: "tax-rule checks: PASSED".
- `optimization/tools/test_mcp_server.py`: "tax-opt checks: PASSED".
- `optimization/tools/test_check.py`: "test_check: PASSED".
- `optimize.py run --input optimization/examples/case001.json --out <scratch>`: 12 candidates, 39 branches, 31 ranked, 38 s.
  Then `check.py --products <scratch>/c001`: "checks: PASSED".
- `validation/program_results.py --commit AUDIT --out <scratch>`: exit 0, all four blocks equal.
- `agent/tools/test_case_server.py`: "tax-case checks: PASSED".
- `agent/tools/test_orchestrate.py`: "orchestrator checks: PASSED".
- `agent/tools/test_codex.py`: "Ran 10 tests … OK".
- `sysgraph/tools/build.py --check --block R`: "checked, nothing written". All blocks show 0 errors, 0 warnings, 0 open
  candidates and 0 to sign; uncountersigned 0, hash `934692ca6693ad84`. The supervisor rebuilt the graph during the audit
  (`sysgraph/out/*` modified), so the fork's earlier hash `3cd951b35322af37` differs.

## Hard limits
- `git diff HEAD --name-only -- goals.en.md 目标.md rule/*.csv optimization/*.csv database/*.csv export/mapping.csv`: empty.
- No secret file was opened by me or the fork.
- No file outside this report was written to the repository: `git status --short | wc -l` gave 99 before and after.
- The kit files are AU1's to compare.

## Findings: 8
- R-1 deny-list clause in the optimization MCP spec.
- R-2 precondition wording in spec §4.4.
- A: 33, 50 (closing reason), 55, 62, 66, and the A.md "8 places" claim.

VERDICT: FINDINGS (8)

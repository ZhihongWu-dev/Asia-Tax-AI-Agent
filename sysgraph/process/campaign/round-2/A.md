> **Historical record.** A report of round 2 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 2: worker A". It describes the working tree of that day;
> phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce
> move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line
> numbers are those of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 2: worker A

Worker A, 2026-12-27. Nothing committed; no secret file opened.

## AU3 F6: §8 of the orchestration spec against the host

- **Verified now: yes.**
  - `agent/orchestration_cli_spec.md:183` (zh `:181`) said that `POST /api/cases/{id}/run` "continues from the current
    status".
  - The host does more than that: `apps/api/server.py:966-970` (`resume_run`) answers 409 `run_active` when `start_run`
    refuses. `start_run` (`:508-516`) refuses while a run or a front turn has the case.
  - `claim` (`:93-100`) takes the check and the claim under one lock for front turns, and `send_message` answers 409
    `run_active` when the claim fails (`:811-812`).
  - None of this was in §8.
  - The same section also said that only `delivered` and `need_front` are relayed to the front. But `settle` relays
    `no_change` too (`server.py:427`, `:434-435`).
- **Change (en and zh):**
  - §8 has a new bullet "One claim per case (defects 68 and 69)": a front turn and a run never hold a case together; the
    check and the claim are taken under one lock (`claim`, `start_run`); a client message while the case is held gets 409
    `run_active`.
  - The `POST …/run` bullet now says that the route starts the orchestrator, which continues from the current status, and
    answers 409 `run_active` while a run or a front turn has the case.
  - The run-end bullet now names `no_change` beside `delivered` and `need_front`.
- **Tests:** documentation only; no code changed.
- **Proposed marking:** F6 Fixed 2026-12-27.
- **Left for N1 (AU3's phase-2 notes, not changed):**
  - §8 writes `{id}` where the host and the README write `{case_id}`.
  - `:189` says "a run needs Claude Code", but since the Codex default `TAX_HARNESS=claude` is only the alternative
    (README:20).

## Countersignature

- I signed `sec:AGENTS.md#checks --documents--> cmd:agent/tools/test_codex.py` (sig eafed52e6513), the cut edge W's
  round-2 changes left. Evidence: `AGENTS.md:43` in the Checks block `:34-46`. Its comment matches the tests in
  `test_codex.py`: credentials `:84`, routing `:76`, role isolation `:93`. No test calls a model.

## Graph

`--check --block A --candidates`: errors 0, warnings 0, open candidates 0, to sign 0. No quote of block A pointed at the
changed lines of §8, so no requote was needed.

## AU2 findings on A (round-1/AU2.md), each re-verified

### A-33 (a): the front session on the Claude path was not bound to a case
- **Verified: yes.** `agent/tools/orchestrate.py:1044` called `claude_env("front")` although `a.case_id` was at hand.
- **Change:** `:1044` now passes `claude_env("front", "front", a.case_id)`. With no case id the binding stays empty, as
  before, so a front session that opens a new case is not refused. W fixed `apps/api/server.py:263`
  (`orch.claude_env("front", label, case_id)`).
- **Graph:** the evidence of the 6 rows `env:* --configures--> agent:front` (`edges.jsonl` 1481, 1484, 1487, 1490, 1493,
  1496) and of `orchestrate.main --invokes--> ext:claude-code-cli` is requoted to both lines as they stand.

### A-33 (b): "18 code files without a test"
- **Closing:** not confirmed, and it cannot be checked. `V2-result.md:65` says that `agent/tools/` has 33 `.py` files, 3 of
  them tests, and that neither "block" nor "own test" is defined.
- **Proposed marking:** this part of row 33 Out of scope as stated (not checkable). A concrete request (one named file and
  the test it lacks) would be a new item.

### A-50: the reason for the kit's `cn2int`
- **Correction:** my round-1 reason ("git-ignored, cannot edit") was a permission, not a design reason.
- **The real reason:**
  - `database/tools/build.py:85` belongs to the collector kit. `.gitignore:81-88` keeps it out of git because collectors
    pull it from the kit on Supabase (`kit/` in the bucket).
  - The kit runs on its own: `build.py` imports only the standard library (`:16-25`), nothing from `agent/`. So it cannot
    share `agent/tools/textutil.py:120`.
  - The two functions are not the same function. textutil's accepts digits and strips the input; the kit's reads only
    numerals.
- **Proposed marking:** By design (the kit is self-contained by distribution). Merging them would mean the kit depends on
  `agent/`, which needs an owner decision and an upload (`upload.py` never runs here).

### A-55: copy_baseline without a test; wrong comment
- **Verified: yes.**
  - `pack.py` had no test.
  - "A full rewrite starts empty" is false after a `REWRITE: full` fallback. `orchestrate.py:859-862` rewrites
    `impact.json` to `full` after the blocks were copied, and `copy_baseline` returns early when the folder exists
    (`panel.py:1215`). So the copied blocks stay.
  - `panel.write_block` (`:865-877`) replaces only the blocks the analysis writes again.
- **Change:**
  - The condition is now `pack.carries_baseline(cd, run, last)`, and `pack.build` calls it.
  - Its docstring states the fallback truthfully: the copies stay, each block the analysis writes replaces its copy, and
    nothing forces all three to be rewritten.
  - `test_orchestrate.py` has 5 new checks: no impact.json, levels revise, full and none, and no baseline edition.
- **Not changed:** I did not add logic that clears the copied blocks on the fallback. That would change the flow without
  an end-to-end run; the option is open for the supervisor.
- **Tests:** `test_orchestrate.py` PASSED (the 5 new checks ok), `test_case_server.py` PASSED, `test_codex.py` OK.
- **Graph:** the `reads` edge to `report/<run>/impact.json` now starts at `pack.py::carries_baseline`. The test's
  temporary `impact.json` is dismissed.

### A-62 point 3: the intake lane after the run
- **Verified: yes.** `case_server.status` returns `intake` when a run_id exists and the package changed after its check
  (`case_server.py:439-440`). `access.py:99-106` and `:124-140` check the run, not the lane.
- **Change:** `review_agent_spec.md:78` and `.zh.md:76` now say the lane usually runs before the round has a run; when it
  re-checks a changed package after the run, the allowlist lets it read this run's products and report as it lets the
  draft lane.

### A-66: "Optimal" in the review spec
- **Verified: yes.** `review_agent_spec.md:49, :163` said "Optimal".
- **Change:**
  - Both lines now say "Optimal Plan". I regenerated `.claude/agents/review.md` with `make_agents.py`.
  - The same search also found `orchestration_cli_spec.md:272` ("4 Optimal") and zh `:270` ("4 最优"): now "4 Optimal Plan"
    and "4 最优方案".
  - The test sample heading at `test_case_server.py:312` is now `## 4. Optimal Plan`.
  - The code says `4. Optimal Plan` (`sections.py:21`).

### The "client copy (8 places)" claim
- **Correct figure:** HEAD had 4 "polished report" in `case_server.py`, and the file now has 0. The 8 I wrote counted the
  lines that say "client copy" afterwards; HEAD already had 4 of them.
- **Change:** `round-1/A.md:157` is corrected.

### Countersignatures (round 2)
- I re-signed A/countersign 32 and 33 (`optimization_mcp_spec` §4, new sigs 760642fe0db7 and c19b04146a76) against
  `optimization_mcp_spec.md:49-53` and `.mcp.json` (`tax-opt --role reader`, `tax-opt-front --role front`,
  `tax-opt-calc --role reader --only evaluate,fx`).

`--check --block A --candidates`: errors 0, warnings 0, open candidates 0, to sign 0.

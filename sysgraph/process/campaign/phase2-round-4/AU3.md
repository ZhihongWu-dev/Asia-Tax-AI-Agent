verdict: FAIL (2 findings, both minor; the code, tests, counts and graph rows are consistent)
hash: b380531020c0a5b1

# Campaign phase 2, audit round 4: auditor AU3

**Scope.** Cross-file consistency of block A's fix of AU2 F2 (a false `no_change`) and of its follow-up (AU2 phase2-round-3
F1, a refused rename). I checked:
- `DEFECTS.md` row 71 and the counts line;
- the orchestration and case specs against the code;
- graph blocks A and W;
- READMEs, `HISTORY.md`, `GLOSSARY.md` and `NAMING.md`.

I was read-only: nothing but this file was written in the repo.

## 1. Graph

`python sysgraph/tools/build.py --check`:
`nodes=5587 edges=26237 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=b380531020c0a5b1`.

`git status --short | md5sum` was `b065143f…`, the same before and after.

## 2. What is consistent (evidence)

**Code.**
- `optimizer_run` (`agent/tools/orchestrate.py:572-604`) works in this order:
  1. It stops `no_change` at :583-584 only when `run_id == imp().baseline(case_id)["run_id"]`.
  2. Otherwise it calls `case().set_aside_run` (:585). An error there stops the run as `agent_failed` (:586-587).
  3. The impact check follows (:591-593).
  4. `round_set_run` follows (:594).
  5. The diff is taken against the last earlier run other than this one (:598-603).
- `Case.set_aside` (`case_server.py:598-623`) does the following:
  - It does not move a round's folder when that round holds the last delivered edition (:606).
  - It renames `report/<run_id>` to `report/<run_id>.round-<n>` (:609-618).
  - It retries `RENAME_TRIES, RENAME_WAIT = 5, 0.2` times (:179), then returns `conflict` with `folder=` (:615-616).
  - It writes `report` into the held rounds and saves the ledger only after a successful rename (:620-622).
- `round_set_run` (:581-596) accepts the duplicate. `report_dir` (:182-185) and `last_delivered` (:188-193) follow the
  `report` field, and `impact.impact` (`impact.py:290-294`) uses `report_dir`.
- `access.py:124-132` refuses an identity a folder `<run>.round-<n>`, because its name is not the current run. A
  set-aside report therefore counts as an earlier run's report, and that is the intended reading.

**Tests.**
- `same_run_checks` (`agent/tools/test_orchestrate.py:111` ff., called at :284) holds exactly 14 `check(` calls: 9 for
  F2 and 5 for the refused rename.
- The row's "14 checks in `agent/tools/test_orchestrate.py`" is true.

**DEFECTS row 71 and the counts line.**
- The claims in the row match the code above.
- The known limit is real: old PDF links point to `report/<run_id>`, since `apps/api/server.py:1041` builds
  `CASES / case_id / "report" / run_id / "briefing.pdf"`.
- The history in the row is true:
  - `0973ce1:agent/tools/orchestrate.py:337-338` has `earlier = earlier_runs(case_id)` / `if run_id in earlier:`;
  - `3401499` (2026-11-04) introduced the `no_change` strings (its diff, lines 313 and 317).
- My awk recount of the 71 rows gives verdicts confirmed 60, partly 9, not confirmed 2, and impact doc 26, flow 25,
  hygiene 17, scope 2, result 1. This equals the counts line at `DEFECTS.md:88`.

**Specs against code.**
- `orchestration_cli_spec.md:83` (§2) and `.zh.md:81` describe the rule in the same terms, and so do §9.8 at
  `orchestration_cli_spec.md:310` and `.zh.md:308`: `no_change` only for the run of the last delivered edition; set
  aside as `report/<run_id>.round-<n>`, recorded as `report`; impact against the baseline; full report if none.
- `case_mcp_spec.md:112` and `.zh.md:110` (`round_set_run`) also match: the duplicate is accepted, and the folder is
  moved unless that round holds the last delivered edition.

**The texts the client sees are now true.**
- `RELAY_FALLBACK["no_change"]` at `apps/api/server.py:72` says the report "stands as delivered", and
  `RunPanel.tsx:36` says "the delivered report stands".
- Both now hold, because `no_change` comes only for the delivered edition's run.

**Graph rows.**
- **A.** `sysgraph/blocks/A/edges.jsonl:1908-1910` are the three set-aside edges:
  - `optimizer_run` calls `Case.set_aside_run`. The note cites `orchestrate.py:374-376` (`def case()` … `Case(CASES,
    "front")`, true) and `case_server.py:625` (`def set_aside_run`, true).
  - `set_aside` writes `rounds.json` (quote `r["report"] = kept`, true).
  - `set_aside` writes `report/<run>/`. Its quote `rd.rename(...)` is true, as is the note's range `598-623`
    (`def set_aside` at :598, `return kept, None` at :623) and the retry and conflict it describes.
  - Edge :722 (`impact` reads `impact.json`, "through case_server.report_dir since 2026-12-27") is true.
- **A NOTES.** `NOTES.md:3-4` counts 70 file roles, 237 nodes, 1,910 edges and 99 dismissals. `wc -l` gives 70, 237,
  1910 and 99.
- **W.**
  - Countersign rows `W/countersign.jsonl:64-65` cite true lines: spec :310; `relay` at `server.py:345` with its stop
    prompt at :350; `RELAY_FALLBACK` used at :367, :392 and :396; `settle` at :427 with `relayed = …` at :432.
  - W's other added edges are README, `case_end2end` and spec-governance rows. None of them touches the set-aside.

**READMEs and campaign records.**
- `grep` for `no_change`, "report stands", "set aside", `round-<n>`, `rounds.json` and "ledger" finds no statement in
  the READMEs, `AGENTS.md`, `HISTORY.md` or `NAMING.md` that these changes made false.
- In `GLOSSARY.md`, I re-read every line it cites against the current files and each still points at the text it
  quotes:
  - the `round` row (`:20`), citing `case_mcp_spec.md:37` and `:110`;
  - the `run_id` row (`:25`), citing `:112`;
  - the Stop row (`:97`), citing `orchestration_cli_spec.md:73-81`, `:310` and `:186`.
- "one run_id per round" is still true: each round has one run_id, although two rounds can now share one.

## 3. Findings

**F1 (minor, `DEFECTS.md:86`, row 71: two cited records do not exist).** The row cites "phase2-round-3/A.md" and
"phase2-round-4/A.md" as the records of the fix. `ls sysgraph/process/campaign/phase2-round-3/` holds only `AU2.md`, and
`phase2-round-4/` holds only `AU2.md` (plus this file). `grep -rn "phase2-round-[34]/A.md"` finds the two names only in
`DEFECTS.md`. A later agent who follows the citation finds nothing. Fix: write A's two reports to those paths, or cite
where they are recorded instead.

**F2 (minor, the specs omit the refused-rename path and the set-aside layout that the code has).**
- **The conflict.** `case_server.set_aside` answers `conflict` ("report/… could not be moved … close it and run again",
  `case_server.py:615-616`), and `round_set_run`, an MCP tool of the front identity, passes it on (:587-589). The
  orchestrator stops `agent_failed` on it (`orchestrate.py:586-587`). No spec says so:
  - `case_mcp_spec.md:112` and `.zh.md:110` say the folder "is first moved" and name no conflict;
  - `orchestration_cli_spec.md:83` (§2) and the stop table's `agent_failed` row (`:78`, "Process failure, timeout,
    turn limit, or no file updated") do not mention it.

  DEFECTS row 71 describes the path, but the specs do not.
- **The layout.** The case spec's own layout does not show what the code now writes:
  - the tree at `case_mcp_spec.md:28` has `report/<run_id>/` only, with no `report/<run_id>.round-<n>/`;
  - the `rounds.json` shape at `:37` and `.zh.md:35` has no `report` field.

  The field is named only in row `:112`.

Fix, in en and zh:
- in the `round_set_run` row, add: "a folder Windows will not let move (a file inside open) is retried, then answered as
  `conflict`, nothing changed";
- in §2, add: "the orchestrator then stops `agent_failed`";
- add the set-aside folder to the tree and `report` to the `rounds.json` shape.

## 4. Notes (not findings)

- `sysgraph/blocks/A/countersign.jsonl:109` (edge `settle --mirrors--> orchestrate.py`) still cites "orchestrate.py:584,
  :588 (no_change)". The second `no_change` is now at :593. The reason is dated "Re-read 2026-12-27 (campaign round 1)",
  and `build.py --check` accepts the signature, so it is a dated line number and not a false claim.
- The spec dates the new rule "since 2026-12-27". This matches the row and the uncommitted tree; there is no commit yet
  to cite.

VERDICT: FAIL (2 minor findings: F1, F2)

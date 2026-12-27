verdict: FINDINGS (4)
hash: b380531020c0a5b1

# Campaign phase 2, round 4: auditor AU1 (block A after my round-2 PASS: set-aside of an earlier round's report)

Scope, as the coordinator set it:
- the English and Chinese specs say the same thing;
- the spec text matches the code (`no_change` only for the run of the delivered baseline; set-aside folder `report/<run_id>.round-<n>`; `conflict` on a refused rename);
- the terms match `GLOSSARY.md` (nothing added to it; report any new term that needs a row).

I was read-only and wrote only this file and scratch. The hash above is the one `python sysgraph/tools/build.py --check` printed, with `errors=0 warnings=0`.

## Checks run

- `agent/tools/test_orchestrate.py`: "orchestrator checks: PASSED".
  - These checks print `ok`:
    - "same run as the delivered edition: no_change"
    - "set_aside does not move the folder of the last delivered edition"
    - "same run as an undelivered earlier round: no no_change, the round goes on"
    - "same run as an earlier delivered round that is not the last edition: no no_change"
  - Its temporary folder was removed.
- `agent/tools/test_case_server.py`: "tax-case checks: PASSED".

## What holds

**English and Chinese say the same thing.** I read each pair side by side; they match clause for clause, dated history included.
- Orchestration spec §2: en `agent/orchestration_cli_spec.md:83`, zh `.zh.md:81`.
- §9.8 "Stop reasons": en `:310`, zh `:308`.
- Case spec `round_set_run`: en `agent/case_mcp_spec.md:112`, zh `.zh.md:110`.
- The Chinese uses 移到 for "set aside" / "moved to" in both specs.

**`no_change` stops only for the run of the delivered baseline.**
- `orchestrate.py:582-584` stops only when `run_id == imp().baseline(case_id)["run_id"]`.
- `impact.baseline` (`agent/tools/impact.py:56-62`) is the case server's `last_delivered` (`case_server.py:188-193`). That is the latest earlier round whose report folder is delivered, found through `report_dir`.
- The second `no_change` (impact level `none`, `orchestrate.py:592-593`) is the second clause of §9.8 `:310` ("or nothing the report uses changed since it").
- This matches §2 `:83` and §9.8 `:310`, en and zh.

**Set-aside folder name.**
- The code builds the name as `"%s.round-%d" % (run_id, max(r["round"] for r in held))` (`case_server.py:608`) and writes it into every held round's `report` (`:620-621`). The base folder is skipped when the last delivered edition holds the run (`:606-607`).
- `report_dir` reads it back (`:182-185`).
- This matches §2 ("set aside as `report/<run_id>.round-<n>` … recorded as `report` in that round's ledger entry") and the case spec `:112`.
- The rule "Within one round the same run_id resumes the round's own report" is `cur.get("run_id") == run_id` → no move (`:607`).

**A refused rename gives a conflict (code).**
- `set_aside` retries `RENAME_TRIES` times with `RENAME_WAIT` between tries (`:179`, `:611-619`). On the last try it returns `err("conflict", "... could not be moved ...")` and leaves the ledger untouched (`save_ledger` only after a move, `:622`).
- `round_set_run` returns that error (`:587-589`).
- `optimizer_run` stops with `agent_failed` (`orchestrate.py:585-587`).
- DEFECTS row 71 (`sysgraph/process/defects/DEFECTS.md:86`) describes exactly this.

**Glossary terms.**
- "last delivered edition" in §2 and §9.8 is the glossary's "baseline edition: the last delivered report" (`GLOSSARY.md:28`).
- `no_change` is in the stop row (`GLOSSARY.md:97`, which cites `:310`, still correct).
- `round_set_run` is cited at `case_mcp_spec.md:112` (`GLOSSARY.md:25`, still correct).

## Findings

**F1 (doc): the refused-rename `conflict` is in no spec, in either language.**
- **Where the specs stop short:**
  - The case spec's `round_set_run` row (`agent/case_mcp_spec.md:112`, zh `:110`) says only that the folder "is first moved".
  - The case spec's list of conflict kinds (`:87`: "overwriting an append-only file, wrong ledger status, directory already exists") does not include a folder that cannot be moved.
  - Orchestration §2 (`:83`, zh `:81`) and §9.8 do not say that a refused set-aside stops the run with `agent_failed`.
- **Where it is described:** only in the code (`case_server.py:611-619`, `orchestrate.py:586-587`) and in DEFECTS row 71.
- **Suggested fix:** add one clause to the `round_set_run` row, en and zh: "a folder Windows will not let go of (a file inside open) is retried, then `conflict`, ledger and folder unchanged". Add one clause to §2: "the orchestrator then stops with `agent_failed`".
- **Optional:** the `rounds.json` shape at `case_mcp_spec.md:37` does not list the new `report` field either. That shape already omits other stored fields, such as `run_registered` (`case_server.py:593`), so I do not count this separately.

**F2 (doc): §2 describes an earlier edition with the same run_id as one "for other facts" (en `:83`, zh `:81`, 一份为别的事实写).**
- **Why it is wrong:** §2 itself says the run_id names the input, so "the same facts on the same day give the same run_id". An earlier round that registered this run_id therefore answered the same facts. The edition for other facts is the later delivered one that replaced it. The DEFECTS row says it correctly ("the delivered report answered other facts").
- **Suggested wording:** "an earlier edition for these facts that a later edition, for other facts, replaced". Apply it in both languages.

**F3 (glossary line references): four references drifted after A's edits.**
- **Cause:** block A added `RENAME_*`, `report_dir` and `last_delivered` at `case_server.py:179-193`, which pushes later lines down by 17. It also added lines in `optimizer_run`. I checked by script every `GLOSSARY.md` reference into the seven files in scope and read each line it prints. All spec references are still correct; these four are not:

| Glossary line | Cites | Now there | The cited item is at |
|---|---|---|---|
| `GLOSSARY.md:96` | `agent/tools/case_server.py:435-456` (status derivation) | the end of `save_ledger` | `:452-473` (`def status` at `:452`) |
| `GLOSSARY.md:137` | `case_server.py:340` (comment saying "briefing") | `"""key -> the answer that favours the client …"""` | `:357` (`report_form: the template side of the briefing …`) |
| `GLOSSARY.md:137` | `case_server.py:1764` | `def edit_block(...)` | `:1821` (`Read-only self-check of a briefing …`) |
| `GLOSSARY.md:27` | `agent/tools/orchestrate.py:1030` (preview products in `intake/products/<run_id>`) | the preview's optimizer `run` call | `:1036` (`imp().card(case_id, CASES / case_id / "intake" / "products" / run_id, answers)`) |

- The glossary header allows for drift ("When lines drift again, search for the quoted name"). The four corrections above are one edit.

**F4 (glossary, a new term needs a row): the set-aside report folder.**
- **The new convention:**
  - an earlier round's report can now live in `report/<run_id>.round-<n>/`;
  - its ledger entry carries `report`;
  - the code resolves it through `report_dir` (`case_server.py:182-185`).
- **Why a row is needed:** the glossary's "report" row (`GLOSSARY.md:86`) defines the report's place only as `report/<run_id>/`. A later agent that finds a `report/<run_id>.round-<n>/` folder, or a `report` key in `rounds.json`, has no entry to look it up.
- **Suggested row:** "set aside (report folder): `report/<run_id>.round-<n>/`, the report of an earlier round whose run_id a later round registered, not the last delivered edition; recorded as `report` in that round's ledger entry; defined `agent/orchestration_cli_spec.md:83`, `agent/case_mcp_spec.md:112`, code `case_server.py:598-623`; zh 移到".
- Per the instruction, I did not add it.

## Not findings (checked)

- **Can the baseline itself be a set-aside folder?** `set_aside` never moves the round that `last_delivered` returns (`:606-607`). A round that was set aside can become the baseline only if no later round is delivered. But it can be set aside only after a later round registered its run, and the orchestrator stops with `no_change` before setting aside while that round is the baseline. I found no path where `impact.names` (`impact.py:78`, `report/<run_id>/…`) or the revise read allowlist would look in the wrong folder. Not verified by a test.
- **Set-aside followed by impact `none`.** `optimizer_run` sets aside before impact (`:585`), so a run that then stops `no_change` at `:592-593` has already moved an earlier, non-baseline round's folder. That round is recorded in the ledger and is not the baseline, so nothing the client is told changes. The comment at `:590` ("a run that changes nothing does not open a report") is still true: `round_set_run` is not reached.

Scratch emptied at the end of this audit.

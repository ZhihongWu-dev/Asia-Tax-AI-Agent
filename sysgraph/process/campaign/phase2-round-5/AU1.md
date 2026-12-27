verdict: PASS
hash: 3a34211f476adcb3

# Campaign phase 2, round 5: auditor AU1 (re-check of my round-4 findings F1-F4)

I was read-only and wrote only this file and scratch. The hash above is the one `python sysgraph/tools/build.py --check` printed, with `errors=0 warnings=0`.

## F1: the refused-rename conflict is now in the specs. Fixed.

- **Case spec `round_set_run` row** (`agent/case_mcp_spec.md:113`, zh `.zh.md:111`): "A folder Windows will not let move (a file inside open) is retried briefly, then answered as `conflict` naming the folder; nothing is registered and the ledger and the folder are unchanged". The Chinese says the same.
- **Conflict kinds** (`case_mcp_spec.md:88`, zh `:86`): "a report folder that cannot be moved" / 报告文件夹移不开.
- **Orchestration §2** (`agent/orchestration_cli_spec.md:83`, zh `:81`): the case server retries, answers `conflict`, ledger and folder unchanged; the orchestrator stops with `agent_failed` and that detail.
- **Stop table, `agent_failed` row** (`:78`, zh `:76`): "a program step's error, with its detail (for example the case server's `conflict` when an earlier round's report folder cannot be set aside …)".
- **All of this matches the code:**
  - `set_aside` retries and returns `err("conflict", "... could not be moved ...", path=str(rd))` (`agent/tools/case_server.py:611-619`); `save_ledger` runs only after a successful move (`:620-622`).
  - `round_set_run` returns that error before registering anything.
  - `orchestrate.py:585-587` stops with `agent_failed`.
- **The new `path`** fits the error shape `{"error", "detail", "path"}` at `case_mcp_spec.md:88`. It is an absolute path string, as in the other errors at `case_server.py:446` and `:536`.
- **The check:** `test_orchestrate.py:185-186` requires `path` to equal `root/D4/report/<run_id>`. My run printed "ok   a refused rename: round_set_run answers conflict, it does not raise" and "orchestrator checks: PASSED"; its temporary folder was removed.

## F2: the §2 wording is corrected. Fixed.

- **English** (`orchestration_cli_spec.md:83`): "or an earlier edition: the same run_id means the same input, so that edition answered these facts, and the later edition that replaced it answered other facts".
- **Chinese** (`.zh.md:81`): 同一个 run_id 意味着同样的输入，所以那份版本回答的正是这些事实，取代它的后来版本回答的才是别的事实. It says the same.

## F3: the glossary line references are correct. Fixed.

My script resolved every `path:N` and `:N` reference in `GLOSSARY.md`, 184 in all, and printed the line each one points to:
- "refs 184 bad 0": no missing file and no range past the end of a file.
- I read all 184 printed lines against their rows, which covers the requested 25 and more. Each one is the item cited.

The four references that had moved now point to the right lines:

| Glossary line | Now cites | Line content |
|---|---|---|
| `:97` | `case_server.py:452-473` | `def status(self, cd, ledger):` |
| `:139` | `case_server.py:357` | `report_form: the template side of the briefing …` |
| `:139` | `case_server.py:1821` | `Read-only self-check of a briefing …` |
| `:27` | `orchestrate.py:1036` | `imp().card(case_id, CASES / case_id / "intake" / "products" / run_id, answers)` |

The rows that shifted by one also resolve correctly:
- `:86` "report", including `report_dir` at `case_server.py:182-185`;
- `:98` "stop", where `:310` and `RunPanel.tsx:33-42` still point to the stop rows;
- `:18`, `:20` and `:25`, which point to `case_mcp_spec.md:20-35`, `:38`, `:111` and `:113`.

One range is still loose, as I noted in round 2: `:103` cites §5.5 as `sysgraph/sysgraph_spec.md:371-409`. The row names the section, so I do not count it.

## F4: the set-aside folder row exists and is right. Fixed.

- **The row:** `GLOSSARY.md:87`, "set-aside report folder, ledger field `report`".
- **Its definition matches the code and the specs:**
  - never the last delivered edition (`case_server.py:606-607`; `orchestrate.py:583-584` gives `no_change`);
  - recorded as `"report": "<run_id>.round-<n>"` only in that round's entry (`:620-621`);
  - a refused move is retried, then `conflict`, ledger unchanged.
- **Every reference in the row resolves:**
  - `case_mcp_spec.md:33`: the new tree line `report/<run_id>.round-<n>/`;
  - `case_mcp_spec.md:38`: the ledger shape, now with `report` and the note "present only in a round whose report folder was set aside";
  - `case_mcp_spec.md:113` and `orchestration_cli_spec.md:83`;
  - `case_server.py:598-623` (`def set_aside`) and `orchestrate.py:585` (`set_aside_run`);
  - `case_mcp_spec.zh.md:31`: the Chinese tree line.
- **The Chinese ledger shape** (`.zh.md:36`) matches the English.

## No new findings

Scratch emptied at the end of this audit.

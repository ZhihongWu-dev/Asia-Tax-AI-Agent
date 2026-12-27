verdict: FAIL (1 minor finding, in the LEDGER phase-2 row; round-4 F1 and F2 closed)
hash: 3a34211f476adcb3

# Campaign phase 2, audit round 5: auditor AU3

Baseline: HEAD `fe4ac12` plus the uncommitted working tree. Read-only; nothing but this file was written in the repo.

## 1. Graph

`python sysgraph/tools/build.py --check`:
`nodes=5587 edges=26237 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=3a34211f476adcb3`.
This is your hash.

`git status --short | md5sum` was the same before and after the run.

## 2. Re-check of round-4 F1 and F2

**F1: PASS.** `DEFECTS.md:86` (row 71) now cites "phase2-round-2/AU2.md F2, phase2-round-3/AU2.md F1,
phase2-round-4/AU2.md; LEDGER row "CAMPAIGN phase 2"". All of these exist:
- F2 is at `phase2-round-2/AU2.md:52`;
- F1 is at `phase2-round-3/AU2.md:81`;
- `phase2-round-4/AU2.md` exists;
- the LEDGER row is `LEDGER.md:93`.

**F2: PASS.**

The code (`case_server.py:610-619`):
- the refused rename now returns `err("conflict", "report/%s could not be moved to report/%s …", path=str(rd))`;
- `path=` is the same key the other conflicts use (`:446`, `:536`).

The case spec:
- **Tree:** `case_mcp_spec.md:33` reads "`report/<run_id>.round-<n>/` the report of an earlier round n whose run_id a
  later round registered, set aside (2026-12-27, defect 71)". `.zh.md:31` says the same.
- **`rounds.json` shape:** `case_mcp_spec.md:38` and `.zh.md:36` now carry `"report": "<run_id>.round-<n>"`, "present
  only in a round whose report folder was set aside".
- **`round_set_run` row:** `case_mcp_spec.md:113` and `.zh.md:111` read "A folder Windows will not let move … is retried
  briefly, then answered as `conflict` naming the folder; nothing is registered and the ledger and the folder are
  unchanged". The code matches: `round_set_run` returns before `cur["run_id"] = run_id` (`:587-589`).

The orchestration spec:
- **Stop table:** the `agent_failed` row at `orchestration_cli_spec.md:78` and `.zh.md:76` adds "a program step's error,
  with its detail (for example the case server's `conflict` …)".
- **§2:** `orchestration_cli_spec.md:83` and `.zh.md:81` say the orchestrator "stops with `agent_failed` and that
  detail". This matches `orchestrate.py:586-587`.

**Countersign A row 109: PASS.** It now cites:
- `server.py:432` (`relayed = …`, verified);
- `orchestrate.py:734`, `:736` and `:742` (the `delivered` / `need_front` stops, verified);
- `:584` and `:593` (the two `no_change` returns, verified).

The row says "line numbers corrected 2026-12-27, campaign phase 2 round 5".

## 3. A's one-line insert in case_mcp_spec*.md

The tree line was inserted at en `:33` and zh `:31`, so every later line moved down by one.
- `HISTORY.md`, `NAMING.md`, the READMEs and `AGENTS.md` cite no line number in `case_mcp_spec*.md`. `grep` finds only
  `HISTORY.md:82`, which quotes the build-record titles as anchors, and `agent/README.md:17`, which describes the file.
  Nothing there went stale.
- `GLOSSARY.md` (outside the asked scope, checked because it cites the spec most) is already updated. Each of its
  references hits the text it means:
  - `:11`, `:12`, `:14`, `:20`, `:27`, `:28-32`;
  - `:33` (the new tree line) and `:38` (the shape);
  - `:42-49` (the status table: `:44` intake, `:47` drafted, `:49` delivered);
  - `:100` (`write_report`, the `name ∈ {briefing, sources}` argument) and `:104` (`bug_append`);
  - `:111` (`round_new`) and `:113` (`round_set_run`);
  - `:144`, `:171` (the polish build record) and `:190` (the read allowlist);
  - zh `:31`.

## 4. The two new LEDGER rows

**Row 92, "CAMPAIGN cleaners after phase 1".** The state that can be checked agrees:
- `cases/CASE-CODEX-NATIVE-*`, `pre/` and `export/out/` are gone (`ls`: no such file).
- `export/out/` is regenerable: `export/README.md:20` and `export/export.py:4` (`--out export/out`).
- The prefixes match the test code: `test_codex.py:143` (`"CASE-CODEX-NATIVE-"`), `test_case_server.py:50`
  (`taxcase-`) and `test_orchestrate.py:210` (`taxorch-`).
- `REGISTER.md:44` (U17) records the retired scratch scripts.
- The kept items exist: `database/index/` and `.cache/remote` are in the repo. `report_backup/` is in the supervisor's
  scratch folder (`LEDGER.md:100`: "helpers and `report_backup/` kept"; `ls` confirms it under the session scratchpad),
  not in the repo.

Not verified: the counts (6 `__pycache__`, 5 temp folders, about 7 MB) and the removal of the 4
`.codex/runtime/CASE-CODEX-NATIVE-*` folders. No cleaner report is on disk (`grep -rl "K1"` finds only the contract and
the phase-1 reports), and `.codex/runtime/` is a hard limit for me.

**Row 93, "CAMPAIGN phase 2 (normalisation), rounds 1-4".** Most of it is true against the files:
- `archive/README.md` exists.
- `case_end2end/expected/` was regenerated; I verified this in round 1.
- The tests remove their temp folders and fail if they cannot: `test_case_server.py:31-56` (`remove_tree` returns
  False, and the run returns 1, "NOT removed"), and the same in `test_orchestrate.py`.
- `query.py` warns that the snapshot is older than the sources (`stale_note`, `query.py:657-664`).
- `no_change` gets a stop note in the UI (`RunPanel.tsx:36`, added in the diff).
- AU2's count "1 then 1 then 1" fits the reports: phase2-round-1 F1, round-2 F2, round-3 F1, then round 4 PASS.

Not verified: "One rule slip: a block worker's repo-wide grep printed lines from `.codex/runtime/`". No file in
`sysgraph/process/` records it; I found only `phase2-round-2/AU2.md:132`, which says that auditor did not look there.

## 5. Finding

**F1 (minor, `LEDGER.md:93`: the audit tally and the round range do not match the reports).**

The row is titled "rounds 1-4" and counts "AU1 3 (…), … AU3 5 (line references, archive README, render_pdf spec text);
all fixed. Final verdicts: AU1, AU2, AU3 PASS". The reports say:
- **AU1:** 3 findings in `phase2-round-1/AU1.md` and 4 more in `phase2-round-4/AU1.md` (verdict line "FINDINGS (4)":
  the rename conflict in no spec, the §2 wording "for other facts", glossary references, and a new glossary row). Its
  PASS is in `phase2-round-5/AU1.md:1`, so it falls in round 5.
- **AU3:** 5 findings in round 1 (one of them, P2-5, the superseded CHARTER-row text, is not named in the row's list) and
  2 more in `phase2-round-4/AU3.md` (verdict "FAIL (2 findings …)"). AU3's final verdict is this report, also round 5.

A later agent reading the row would undercount the findings and look for the final verdicts in rounds 1-4. Fix:
- "rounds 1-5";
- "AU1 3 then 4 (…; the rename conflict and set-aside folder in the specs and glossary)";
- "AU3 5 then 2 (…, superseded text in HISTORY; missing cited records in DEFECTS row 71, the refused-rename conflict
  and set-aside layout in the specs)";
- final verdicts in round 5 for AU1 and AU3, and round 4 for AU2.

## 6. Notes (not findings)

- Row 93 says "N3 history headers on 118 files". 117 changed files carry an N3 header today (`git diff` per file:
  `^+> **`). The difference is `case_end2end/README.md`, whose header was removed again when W regenerated
  `expected/`, as `HISTORY.md` records. `OWNER.md` got rows, not a header.

VERDICT: FAIL (1 minor finding: F1 in `LEDGER.md:93`)

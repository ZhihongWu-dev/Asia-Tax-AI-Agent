# Defects of the system seen while building the graph: verified (2026-12-26)

Every row of the ledger table "Seen in the system" (`process/LEDGER.md`), numbered in its order. Verdict and impact:
items 1-66 not in the list below were verified by the supervisor (2026-12-25/26, evidence in the ledger row); the rest by
three read-only verifiers (`BRIEF-VERIFY.md`; lists `V1-items.md`..`V3-items.md`; evidence in `V1-result.md`..`V3-result.md`),
spot-checked by the supervisor (items 8, 13, 17, 26, 32, 40, 41 and the `baseline()` rule of items 23 and 56: all held).
Impact: **result** can change a figure or what the report says; **flow** a step can fail or do the wrong thing;
**doc** a text disagrees with the code; **hygiene** tidiness; **scope** out of maintenance by the owner (2026-12-25). Nothing is fixed.

| # | Reported by | Verdict | Impact | What | Verified by |
|---|---|---|---|---|---|
| 1 | T and W | confirmed | scope | sign-in routes the host lacks; accounts are out of maintenance | supervisor |
| 2 | T | partly | doc | Chinese MCP spec names in database MCP spec (and translation) and the polish flowchart path hold; deploy_guide is deleted in the index; "22" not verified | de |
| 3 | T | not confirmed | hygiene | §4.7a, §4.3, §4.2 exist in the optimization spec; only the document is unnamed | de |
| 4 | L | confirmed | flow | upload.py --dry-run still rebuilds the library and rewrites generated files | supervisor |
| 5 | L | confirmed | doc | spec :19 vs :40 and docstring "Nothing is written" vs `log_find` append (only if `cases/_log/` exists) | de |
| 6 | L | confirmed | doc | spec says FastMCP, code imports `MCPServer` | de |
| 7 | L | confirmed | doc | spec 480/607/608 and nine tool docstrings name the Chinese files | de |
| 8 | L | partly | flow | `exec` of bucket `owner.py` and repo-root rewrite confirmed; "23 files" not verified | de |
| 9 | L | confirmed | hygiene | **Partly cleaned 2026-12-27** (the unused `read_csv` import removed, `process/cleanup/REGISTER.md` U10); the duplicated constants and the missing tests stay open. duplicated constants across five tools, unused `read_csv`, no tests for xfa_text/export/viewer (export has a README) | de |
| 10 | L | not confirmed | hygiene | no `__pycache__` under `database/tools/` now | de |
| 11 | W | confirmed | doc | README lists 13 of 21 routes and writes `{id}` for `{case_id}` | de |
| 12 | W | confirmed | doc | `site_url` read by nothing, `render.yaml` absent; `bot_api_key` documented only in fx.py | de |
| 13 | W | confirmed | flow | **Fixed 2026-12-26** (`process/maintenance/2026-12-26-defect-13.md`): no code sets it; each load passes `local_files_only` when the model is cached (`hf_cache.py`), requirements.txt says so. HF_HUB_OFFLINE forced to 1 in six places (harness.py overrides) against "downloaded on first use"; no doc names it | de |
| 14 | W | confirmed | doc | goals.en.md and 目标.md: 5 jurisdictions, polish agent, relocation "in progress" | de |
| 15 | W | confirmed | hygiene | no apps/api test, UI check is the build, logo-mark x2, THIRD_PARTY_NOTICES, .node-version unreferenced | de |
| 16 | W | confirmed | doc | AGENTS.md law-content rule omits optimization/*.csv and export/mapping.csv | de |
| 17 | R | partly | flow | **Fixed 2026-12-27 (the two never-failing spots)**: the penalty files are compared whole with fresh `eval_cell` reruns under the overdue months of the exposure cells that name them, and a file named by no cell or a cell naming a missing file fails; the unused placeholder is gone (REGISTER U11). Still open: §7 items 1 (precondition), 8 (interest_cap, fine bounds, total_N) and 9 (diff.json) are described but not checked. `pass` and `and False` placeholder confirmed; §7 items 1/8/9 partly checked, not "never mentioned" | de |
| 18 | R | confirmed | flow | **By design, closed 2026-12-27**: `STATUS.md` is the build report and is meant to record a failed build (spec §10, commit ce5aa74); `rule.sqlite` had no reader and was removed instead (`process/cleanup/REGISTER.md` U1). a failed rule build still overwrites rule.sqlite and STATUS.md | supervisor |
| 19 | R | confirmed | hygiene | default `--work` is a past session's scratch path | de |
| 20 | R | confirmed | doc | run switches, `version`, test columns, run_id, "only adds", FastMCP, `tax-opt-calc` all disagree | de |
| 21 | R | confirmed | doc | two requirements shapes, unnamed `input.json`, spec's `card` subcommand lives in `agent/tools/impact.py` | de |
| 22 | R | partly | hygiene | no generator for `program_results.json` (note records sources); fx file records its fetch | de |
| 23 | A | confirmed | flow | **Fixed 2026-12-26** (`process/maintenance/2026-12-26-defects-23-31.md`). baseline() needs review_final.md, which no node writes: revisions, preview cards and the light intake review are unreachable | supervisor |
| 24 | A | confirmed | doc | polish/review_final left in .mcp.json, harness files, the .mmd, the front prompt and generated definitions; tax-db, tax-opt given to no agent | de |
| 25 | A | confirmed | hygiene | test_codex.py leaves a test case in cases/ | supervisor |
| 26 | A | confirmed | flow | TAX_NODE only set on Codex; on Claude the review lanes share reads and bugs/review.md | de |
| 27 | A | confirmed | flow | **Fixed 2026-12-26** (`process/maintenance/2026-12-26-defects-27-32.md`). sections.py and panel.py read doc.csv and clause.csv from the folder, bypassing the remote switch | supervisor |
| 28 | A | confirmed | doc | case spec polish/tax-db, law index location, README 6 vs 111-112, missing deny list, machine Python path | de |
| 29 | T | confirmed | hygiene | seven gateway keys copied by hand | de |
| 30 | supervisor | confirmed | scope | site_url and the cloud README section: cloud deployment is out of maintenance | supervisor |
| 31 | A | confirmed | flow | **Fixed 2026-12-26** (`process/maintenance/2026-12-26-defects-23-31.md`). draft checklist, blocks/, edges/, front pack under report/ all refused by access.py | de |
| 32 | A | confirmed | flow | **Fixed 2026-12-26** (`process/maintenance/2026-12-26-defects-27-32.md`). read_index.JUR lacks ae; the cause was wider: the two regexes of `plain` held literal backspace characters (0x08) for `\b`, so no jurisdiction or predicate code was ever verbalised | de |
| 33 | A | partly | flow | **update.json removed 2026-12-27** (REGISTER U2); `--preview` kept as a manual option for people (REGISTER, Kept); the rest stays open. update.json unread, --preview unused, reader unbound on Claude; MCP key removal is not redundant; "18 files" unclear | de |
| 34 | A | confirmed | doc | **Fixed 2026-12-27**: the polish leftovers removed and the specs brought in line (`process/cleanup/REGISTER.md` P1-P7). stale README/spec lines and polish branches in code | de |
| 35 | R | partly | doc | intake_check and run input confirmed; constraint keys mostly named in spec §3 line 119 | de |
| 36 | R | partly | flow | **`NUMBER_UNITS` removed 2026-12-27** (REGISTER U8); the rest stays open. fallback 12 (= library value), unchecked CLI fact names, unused `NUMBER_UNITS`, D-cn-11 wording confirmed; the "four files" not settled | de |
| 37 | L | confirmed | flow | interrupted first pull cannot resume; `parse_csv` copies differ; literal 18; `groups` uncalled | de |
| 38 | L | partly | doc | 5 of 6 example rows short; treaty_list 731 rows; viewer 9 categories; old spec names | de |
| 39 | L | confirmed | doc | kit and task sheet say upload without asking; repo AGENTS.md says only when asked | de |
| 40 | W | confirmed | flow | `network` and `attachment_invalid` reach the banner untranslated; no Retry for `network` | de |
| 41 | W | confirmed | flow | **Word/Excel parsing fixed 2026-12-26** (`process/maintenance/2026-12-26-defect-41.md`); the UI parts (unused upload codes, case_limit, Attachment id) are not. Word/Excel accepted but parsed to no pages; 13 of 16 upload codes, 3 warnings, case_limit never produced; Attachment lacks id | de |
| 42 | W | confirmed | flow | jargon filter vs spec list (7 of 15/9 shared), "polished report", counters differ, README folders, TAXRORA_API_URL | de |
| 43 | W | confirmed | doc | README `{bo}` vs expected `DISCRETION:bo, DISCRETION:parent_bo` | de |
| 44 | W | partly | hygiene | numbering outside lock confirmed; host excludes concurrent runs, only a narrow relay window, no overwrite | de |
| 45 | W | confirmed | hygiene | "archived" guards; nothing moves log/runs files except deleting a case | de |
| 46 | L | confirmed | hygiene | **Candidate 2026-12-27**: `Owners.groups` sits in a kit file outside git and waits for an approved kit upload (REGISTER, Candidates). `Owners.groups` dead; dsn line and connect repeated three times (reconnects deliberate) | de |
| 47 | R | confirmed | hygiene | **Fixed 2026-12-27**: the four methods removed (REGISTER U6-U8). four methods nothing calls | supervisor |
| 48 | R | confirmed | hygiene | baseline and savings_map fill `hops_store` that is never written | de |
| 49 | A | confirmed | hygiene | **Fixed 2026-12-27**: removed (REGISTER U3-U5). unchanged_from, scenario_words unused; panel.inp unused | de |
| 50 | A | confirmed | hygiene | constraint keys in five places, [5:9] by position; two cn2int | de |
| 51 | A | confirmed | doc | card-note rewrites, figure check source, guard_hook vs access.py, intake_changes.md, polish rows | de |
| 52 | A | confirmed | hygiene | --preview unused; dialogue.md read twice in one expression | de |
| 53 | L | confirmed | flow | `coverage/` takes the remote's copy on `--update`, by design | de |
| 54 | A | confirmed | flow | Claude path: the guard checks only the folder a search starts from | supervisor |
| 55 | A | confirmed | doc | 10 leaves vs 40 lines, no exemption for full rewrite, baseline files, no_change message, copy_baseline on any level | de |
| 56 | A | confirmed | flow | **Fixed 2026-12-26** (`process/maintenance/2026-12-26-defects-23-31.md`). documents compared by name; unreachable because baseline() needs review_final.md | de |
| 57 | L | confirmed | flow | pull.py --update --take tools replaces locally changed kit files | supervisor |
| 58 | L | confirmed | flow | export.py never clears --out; the manifest lists files of earlier runs | supervisor |
| 59 | A | confirmed | doc | two agent specs disagree on where the flowchart goes | supervisor |
| 60 | AS | confirmed | doc | database MCP spec points to a renamed Chinese file | supervisor |
| 61 | R | confirmed | doc | rule spec §9 examples drifted from rule.csv | supervisor |
| 62 | A | confirmed | doc | five spec/allowlist disagreements; (3) narrow | de |
| 63 | A | confirmed | doc | database MCP spec says three agents share tax-db; none is given it | supervisor |
| 64 | AC | confirmed | hygiene | test_mcp_server.py hard-codes a past session scratch folder (same as item 19) | supervisor |
| 65 | AC | confirmed | doc | THIRD_PARTY_NOTICES omits five UI dependencies | supervisor |
| 66 | A | confirmed | doc | Part 4 title: Optimal Plan in code, Optimal in spec | supervisor |
| 67 | supervisor | confirmed | flow | **Fixed 2026-12-26** (backspaces replaced by `\b`; new check in `test_case_server.py`; the corrected patterns match none of the 10 reports in `cases/`). `case_server.py:46` LEAKS: three patterns (product record ids, case record ids, `cite@n`) hold literal backspace characters (0x08) for `\b`, so the report check never catches these system ids in client text; found 2026-12-26 while fixing 32 (a scan of all tracked code found no other file) | supervisor |

Counts: verdict confirmed 56, not confirmed 2, partly 9; impact doc 26, flow 22, hygiene 17, scope 2 (row 67 added 2026-12-26).

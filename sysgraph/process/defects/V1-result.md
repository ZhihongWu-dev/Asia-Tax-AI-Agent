> **Historical record.** Part of the verification of the defects seen while building the graph (2026-12-26, commit
> `84a726f`, "System graph: verification record of the 66 defects seen in the system"): "V1 result (verifier V1,
> 2026-12-26)". It describes HEAD `6231c76` and the working tree of that day. The verdicts were carried into
> `sysgraph/process/defects/DEFECTS.md`, where every row has since been closed (Fixed, By design, Out of scope or
> Owner decision; `sysgraph/process/LEDGER.md`, row "CAMPAIGN phase 1, round 4": "Every DEFECTS row carries its
> closing", commit `fe4ac12`, 2026-12-27). Current instead: `sysgraph/process/defects/DEFECTS.md` and the code.
> Historical record: do not cite as the current design.

# V1 result (verifier V1, 2026-12-26)

Repository `C:\Coding\Projects\TUM\project_study\Asia-Tax-AI-Agent`, HEAD `6231c76`; working tree has `AGENTS.md`, `README.md` modified and `deploy_guide.en.md` deleted (not mine). Line numbers are those of the working tree unless HEAD is named.

## Item 5
verdict: confirmed
impact: doc — the server does write the find log; only the spec and the docstring say otherwise, nothing runs differently.

- `database/database_mcp_spec.en.md:19`: "`find` | ... each query goes to `cases/_log/find.jsonl`"
- `database/database_mcp_spec.en.md:40`: "Call logs are not recorded by the service: ... the service does not touch logs."
- `database/tools/mcp_server.py:8`: "... errors come back as {"error": kind, "detail": text}. Nothing is written."
- `database/tools/mcp_server.py:115`: `self.log_find(words, jur, doc, len(hits), relaxed)`; `:128-132`: `folder = self.root.parent / "cases" / "_log"` / `if folder.is_dir():` / `with (folder / "find.jsonl").open("a", ...)`

The append happens only when `cases/_log/` already exists.

## Item 6
verdict: confirmed
impact: doc — naming of the server class only.

- `database/database_mcp_spec.en.md:36`: "FastMCP of the Python `mcp` package, stdio transport; ..."
- `database/tools/mcp_server.py:234`: `from mcp.server.mcpserver import MCPServer`; `:9` docstring: "(2.x: mcp.server.mcpserver.MCPServer)"

## Item 7
verdict: confirmed
impact: doc — the Chinese files still exist, so the references resolve; they point at the translation, not the master.

- `database/database_spec.en.md:3`: "This English text is the master (since 2026-11-20). `数据库规范.md` is its Chinese translation"
- `:480`: "See `database/数据库MCP规范.md` (English copy `database/database_mcp_spec.en.md`; ..."
- `:607`: "... `数据库MCP规范.md` and its English copy change with it."; `:608`: "Task sheet (`采集任务单.md` and its English copy) ..."
- Docstrings naming the Chinese files, nine tools: `build.py:2`, `clause_diff.py:2`, `dbsource.py:2`, `fetch.py:12`, `find.py:2` (`采集任务单.md`), `mcp_server.py:2` (`database/数据库MCP规范.md`), `ocr.py:1`, `recite.py:2`, `test_mcp_server.py:2` (all under `database/tools/`; the others cite `数据库规范.md`).

## Item 8
verdict: partly
impact: flow — remote code runs in the local process and a `--update` in the lead's repository rewrites tracked files; no tax figure is involved.

- `database/tools/pull.py:194-201` `load_owner`: `exec(compile(get(url, key, e["key"]).decode("utf-8"), "owner.py", "exec"), mod.__dict__)` — code fetched from the bucket is executed. Confirmed.
- `:322` default folder: `default = here.parents[2] if here.parent.name == "tools" and here.parents[1].name == "database" else Path(args.to)` — run from the repo, the target is the repo root; `:247-258` then collects changed kit files (`writes.append(p)`), `:280` `write(local(folder, p), ...)` writes them and `:281-286` rewrites `database/<table>.csv`. No git step anywhere in the file.
- The count "23 tracked files" depends on the remote `kit/manifest.json`: not verified.

## Item 9
verdict: confirmed
impact: hygiene — values agree today; the risk is a future change in one copy only.

- Hand-kept duplicates: `dbsource.py:34` `TABLES = (...)      # upload.ORDER` vs `upload.py:64` `ORDER = [...]`; `pull.py:44` `FILLED = (...)` vs `build.py:62` `FILLED = [...]`; `pull.py:45` / `upload.py:65` `NOTE_TABLES`; `pull.py:47` / `upload.py:79` `SNAP = ".pulled"`; `pull.py:48` / `upload.py:76` `ROOT_FILES`; `dbsource.py:33` / `pull.py:42` `BUCKET = "database"`; `fetch.py:40,42,43` / `build.py:74,67,68` `TREATY_PARTS`, `DOC_TYPES`, `CATEGORIES` (all `database/tools/`). `pull.py` is standard-library-only by design (`:7`), which explains its copies.
- `database/tools/test_mcp_server.py:16`: `from mcp_server import build_server, read_csv  # noqa: E402`; `read_csv` occurs once in the file.
- No test or check imports `xfa_text.py` (only `build.py:36`), `export/export.py` or `database/viewer/server.py`; no `*_spec` covers them. Note: `export/` sits at the repo root, not under `database/`, and has `export/README.md` describing it.

## Item 10
verdict: not confirmed
impact: hygiene — git-ignored bytecode only.

- `ls -la database/tools/ database/tools/slicers` (2026-12-26): no `__pycache__`; `find database -name __pycache__` (raw/text/ocr not searched): nothing. Folders dated `Dec 25 06:48`: the stale folders are already gone.

## Item 17
verdict: partly
impact: flow — a check step that cannot fail where §7 says it should; no product figure is changed by it.

- `optimization/tools/check.py:110-116`: the penalty loop ends `if fresh["rules_applied"]["ceiling"] != stored["rules_applied"]["ceiling"] and stored["status"] != "absent":` / `pass  # overdue-dependent rules may differ; values checked in exposure()`; there is no `def exposure` in the file (only `exposure_if_denied` sums at `:215-222`).
- `:257`: `used = any(k in it.get("conditions", {}) and False for items in hops for it in items)  # placeholder` (`used` is never read).
- Spec items overstated: §7 item 1 (`optimization_layer_spec.md:387`) is mostly checked (`check.py:58` "1: candidate 0 missing", `:63` move.csv, `:68` duplicate edge; only "precondition" never appears); item 8 (`:394`): exposure and one-off sums are checked (`:215-229`), but `interest_cap`, `fine_min`/`fine_max` and `total_N` never appear; item 9 (`:396`): requirements (`:280-284`) and requested paths (`:207`) are checked, `diff.json` never appears.

## Item 19
verdict: confirmed
impact: hygiene — a stray machine- and session-specific default; `--work` overrides it.

- `optimization/tools/test_mcp_server.py:24`: `DEFAULT_WORK = Path(r"C:/Users/L8770/AppData/Local/Temp/claude/c--Coding-Projects-TUM-project-study-self/7d2d869a-7976-44b2-8fc2-389dd64ca44a/scratchpad/optmcp")`; `:35` `ap.add_argument("--work", default=str(DEFAULT_WORK))`; `:38-40` rmtree then `mkdir(parents=True)`.

## Item 20
verdict: confirmed
impact: doc — every point is a spec/code disagreement; the code runs as written.

- `optimization/optimization_layer_spec.md:404`: "`... optimize.py run --facts <facts.json> --destinations '...' --date YYYY-MM-DD [--mode plan] [--assume …] [--max-hops 3] ...`" vs `optimization/tools/optimize.py:2796-2797`: `ap.add_argument("--input", help="case input JSON (run)")` / `ap.add_argument("--out", ...)` (no other run switch; the spec's own `:411` says "`run --input`").
- `:373` "`version` | → version.json" vs `optimize.py:2803-2804`: `if a.command == "version": print(json.dumps(Query().version(), ...))` (version.json is written only by `products`, `:2505`).
- §7 item 10 (`:397`) "`test_id, facts, destinations, date, answers, expect`" vs `optimization/optimization_test.csv:1` `test_id,input,expect`.
- `optimization/optimization_mcp_spec.md:19` "run_id (date + first 8 characters of the input hash)" vs `optimization/tools/mcp_server.py:143,147` hash of `raw + code` (optimizer, rule.csv, param.csv). `:80` "`evaluate` only adds" (and `:20` "do not change existing files") vs `optimize.py:2741` `return self.products(out, cands)`, which rewrites `paths.json`, `tax.json`, `ranking.json`, `deltas.json` ... (`:2471-2506`).
- `optimization_mcp_spec.md:41` and `optimization_mcp_spec.zh.md:39` "FastMCP" (also `rule/rule_mcp_spec.md:38`) vs `optimization/tools/mcp_server.py:326` `from mcp.server.mcpserver import MCPServer`.
- `.mcp.json:151` `"tax-opt-calc": {` ... `"--role", "reader", "--only", "evaluate,fx"`; `grep "calc" optimization/*.md`: no hit (the spec's `:57` says "Both processes are written in `.mcp.json`").

## Item 21
verdict: confirmed
impact: doc — readers take only `["requirements"]`, so the two shapes do not break anything; the `card` subcommand exists only in the spec.

- `optimization/tools/optimize.py:2485`: `jdump({"version": version["inputs_sha256"], "cand_id": cid, "requirements": req}, out / "requirements" / ...)`; `:2821`: `jdump({"cand_id": c["cand_id"], "requirements": opt.requirements(c, hops)}, ...)` (no `version`).
- `:2506` `jdump(self.inp, out / "input.json")`; `grep input.json` over `*.md` outside `cases/`, `node_modules/`, `sysgraph/` (excluding `run_input`): no spec hit.
- `agent/orchestration_cli_spec.md:234`: "from a new optimization-layer subcommand `card --products <preview> --against <baseline products> --answers <answers.json>`" vs `optimize.py:2795` choices `("run", "evaluate", "requirements", "diff", "version")`; the card is built by `agent/tools/impact.py:134` `def card(case_id, products, answers):`.

## Item 22
verdict: partly
impact: hygiene — reproducibility of fixtures; no run reads them as law.

- `validation/build_hand_calculation.py:18`: `PROG = json.loads((HERE / "program_results.json").read_text(...))`; no file outside `cases/`/`sysgraph/` writes `program_results.json` (grep: only `AGENTS.md`, `build_hand_calculation.py`). Its provenance is recorded in the file itself (`"note": "Case 1 takes the program's figures from the delivered report ... rebuilt on 2026-12-20 with commit 865cb44 ..."`). Confirmed.
- `optimization/examples/fx_case001.json` does carry a record of its fetch: `"retrieved_at": "2026-10-31T15:48:33+00:00"` and per-rate `"source"`/`"url"`; only the command line is missing. So "no record of its run" holds only in that narrow sense.

## Item 35
verdict: partly
impact: doc — the code validates and runs correctly; the specs describe another route and file name.

- `optimization/optimization_mcp_spec.md:35` "read; the case service's `intake_check` calls it"; `agent/case_mcp_spec.md:122` "(calls `validate_input` of `tax-opt`)" vs `agent/tools/case_server.py:1365-1367`: `import optimize as op` / `os.chdir(PROJECT)` / `op.Optimizer(facts)`. Confirmed.
- `optimization_mcp_spec.md:19` "input (path of facts.json ...)" vs `agent/tools/orchestrate.py:570-577`: `(intake / "run_input.json").write_text(...)` ... `done = optimizer_tool("run", {"case_id": case_id, "input": rel})`. Confirmed.
- `optimization/optimization_layer_spec.md:411` "`constraints {exclude, allow_restructure, payback_max}`" vs `optimize.py:257-259` ten keys (`exclude, consider, allow_restructure, payback_max, allowed_subjects, receive_at_destination, this_payment_can_wait, declared_to_payee, this_payment_to_payee, declared_on`). But the same spec's §3 `:119` names `consider` and the four conduct keys plus `declared_on` and describes allowed subjects in words; only the key name `allowed_subjects` appears nowhere in the spec.

## Item 36
verdict: partly
impact: flow — a misspelled fact on a CLI run is silently ignored; the `or 12` fallback equals the library value today, so no figure moves.

- `optimization/tools/optimize.py:1086`: `months_min = float((self.lib.params.get("cn.outbound_wht.bo_safe_harbour_holding_months_min") or {}).get("value") or 12)`; the param exists in `database/param.csv` with value `12`. Confirmed (silent, currently harmless).
- `rule/tools/eval.py:101-102`: `v = self.variables.get(name)` / `t = v["type"] if v else "text"`; `main()` (`:764-791`) passes `parse_kv(a.facts)` straight on with no name check. Confirmed.
- `rule/tools/common.py:33` `NUMBER_UNITS = (...)`: the only occurrence in all `*.py`. Confirmed.
- "four code files reached by no test or check": the item does not name them; `optimization/tools/lever_audit.py`, `optimization/tools/savings_map.py` and `validation/build_hand_calculation.py` are imported by nothing else; a fourth not verified.
- `validation/build_hand_calculation.py:297`: "(the library's decision D-cn-11 reads it the same way)"; D-cn-11 is `rule/decision.csv:206`, and `database/decision.csv` has 0 hits. Confirmed.

## Item 37
verdict: confirmed
impact: flow — an interrupted first pull leaves a folder that neither mode accepts; deleting `database/doc.csv` by hand is the way out, which no message says.

- `database/tools/pull.py:16`: "one already there with the right hash is skipped, so an interrupted pull resumes."; `:328` `has_library = (folder / "database" / "doc.csv").exists()`; `:334-336` "already holds a library; bring it up to date with ... --update" / `return 1`; `:211-214` `--update` refuses without `.pulled/manifest.json`, which `fresh` writes only at its end (`:187` `write_snapshot(...)`). `doc.csv` is a kit file (`:129-131` `kit_data_path`, written in the first loop `:162-168`).
- `pull.py:110-114` keys cleaned with `(k or "").replace("\ufeff", "")`; `upload.py:98-103` `{k: v or "" for k, v in r.items() if k is not None}`: they differ (only for a BOM inside a header name, since both decode `utf-8-sig`).
- `database/tools/coverage.py:111`: `"slots": "%d/18" % (18 - sum(...))` (9 `SLOTS` × 2 subjects, not derived from `build.SLOTS`).
- `database/tools/owner.py:62-63` `def groups(self, table, rows):`: no caller in any `*.py` (pull uses `own.Owners`, `own.by_group`, `own.splice`).

## Item 38
verdict: partly
impact: doc — the files run as they are; the texts and labels are out of step.

- `database/collection_task_sheet.en.md:93` header 14 fields; parsed with `csv`: line 94 has 14 fields, lines 95-99 have 12. Five of the six example rows, not all.
- `:121`: "**treaty_list.csv** (format only: the lists are still to be transcribed, so there is no real row yet)" vs `database/treaty_list.csv`: 731 rows. Confirmed.
- `database/viewer/index.html:75-77` (and `:85-86` Chinese) label categories `"1"` to `"9"` only; `:177` `const order = ["1",...,"9","page_treaties","page_rates","page_deadlines",""];` vs `database/tools/fetch.py:43` categories up to `"11"`. Confirmed.
- `database/database_mcp_spec.en.md:5` names `rule/规则层MCP规范.md`, `optimization/优化层MCP规范.md`, `agent/案卷MCP规范.md`, `:40` `agent/案卷MCP规范.md`; none exists (now `rule/rule_mcp_spec.md`, `optimization/optimization_mcp_spec.md`, `agent/case_mcp_spec.md`). Confirmed.

## Item 39
verdict: confirmed
impact: doc — two instruction texts for two audiences; nothing in the code differs.

- `database/kit_root/AGENTS.md:33-34`: "As soon as `python database/tools/build.py --jur <code>` prints `PASSED`, upload it (step 10) without asking anyone"
- `database/collection_task_sheet.en.md:39`: "10. **Upload** (spec §4.5; as soon as the jurisdiction's acceptance prints `PASSED`, without waiting for anyone's approval ..."
- `AGENTS.md` (HEAD) `:63`, working tree `:52`: "`database/tools/upload.py` overwrites the shared remote database; never run it unless asked."

The kit file is installed at a collector folder's root by `pull.py` (`:48`, `upload.py:76-77`), so in this repository it sits under `database/kit_root/` and the root `AGENTS.md` governs.

## Item 46
verdict: confirmed
impact: hygiene — dead method and repeated lines; behaviour is correct.

- `database/tools/owner.py:62-63`: `def groups(self, table, rows):` / `return {self.of(table, r) for r in rows} - {""}`; no caller (see item 37).
- `database/tools/upload.py:429`, `:552`, `:718`: each `dsn = fetch.secret("database_url").replace("postgresql+psycopg://", "postgresql://")`, followed by `psycopg.connect(dsn, connect_timeout=30)` at `:434`, `:555`, `:720`. The reconnects are deliberate: `:551` `con.close()  # idle through the file step; the server may have dropped it`.

## Item 48
verdict: confirmed
impact: hygiene — memory only; no product file or check result depends on these entries.

- `optimization/tools/check.py:139`: `ew = self.opt.path_weight(e, {... "label_id": "dfs", ...})`; `optimize.py:967-968` in `path_weight`: `if e["amount_dependent"]:` / `self.hops_store["edges/%s.%s.%s.json" % (e["edge_id"], L["label_id"], side)] = items`. The Checker's optimizer never calls `products`/`run` (`check.py:322` `opt.run(out)` is a separate `opt` in the golden tests, `:321`).
- `optimization/tools/savings_map.py:54-55`: `g = o.build_graph()` / `lab, allab = o.labels(g)`; `build_graph` fills `hops_store["edges/%s.json"]` (`optimize.py:809`) and labels go through `path_weight`; `savings_map.py` has no `jdump`, `products` or `run`.

## Item 53
verdict: confirmed
impact: flow — after `--update` the coverage reports show the remote's copies until `coverage.py` is run again; by design and recoverable.

- `database/tools/pull.py:204-205`: `def is_generated(path):` / `return path.startswith("database/coverage/") or path == "database/.env"`; `:244` comment "coverage/ and .env follow the remote"; `:255` `if is_generated(p) or lv == bm.get(p) or lv is None or "tools" in take:` → `writes.append(p)`.
- `database/tools/coverage.py:7` "Writes database/coverage/"; `database/tools/watch.py:89-90` writes `coverage/watch.md`. Whether the owner wants it so: not verified.

## Summary

| Item | Verdict | Impact | One line |
|---|---|---|---|
| 5 | confirmed | doc | spec :19 vs :40 and docstring "Nothing is written" vs `log_find` append (only if `cases/_log/` exists) |
| 6 | confirmed | doc | spec says FastMCP, code imports `MCPServer` |
| 7 | confirmed | doc | spec 480/607/608 and nine tool docstrings name the Chinese files |
| 8 | partly | flow | `exec` of bucket `owner.py` and repo-root rewrite confirmed; "23 files" not verified |
| 9 | confirmed | hygiene | duplicated constants across five tools, unused `read_csv`, no tests for xfa_text/export/viewer (export has a README) |
| 10 | not confirmed | hygiene | no `__pycache__` under `database/tools/` now |
| 17 | partly | flow | `pass` and `and False` placeholder confirmed; §7 items 1/8/9 partly checked, not "never mentioned" |
| 19 | confirmed | hygiene | default `--work` is a past session's scratch path |
| 20 | confirmed | doc | run switches, `version`, test columns, run_id, "only adds", FastMCP, `tax-opt-calc` all disagree |
| 21 | confirmed | doc | two requirements shapes, unnamed `input.json`, spec's `card` subcommand lives in `agent/tools/impact.py` |
| 22 | partly | hygiene | no generator for `program_results.json` (note records sources); fx file records its fetch |
| 35 | partly | doc | intake_check and run input confirmed; constraint keys mostly named in spec §3 line 119 |
| 36 | partly | flow | fallback 12 (= library value), unchecked CLI fact names, unused `NUMBER_UNITS`, D-cn-11 wording confirmed; the "four files" not settled |
| 37 | confirmed | flow | interrupted first pull cannot resume; `parse_csv` copies differ; literal 18; `groups` uncalled |
| 38 | partly | doc | 5 of 6 example rows short; treaty_list 731 rows; viewer 9 categories; old spec names |
| 39 | confirmed | doc | kit and task sheet say upload without asking; repo AGENTS.md says only when asked |
| 46 | confirmed | hygiene | `Owners.groups` dead; dsn line and connect repeated three times (reconnects deliberate) |
| 48 | confirmed | hygiene | baseline and savings_map fill `hops_store` that is never written |
| 53 | confirmed | flow | `coverage/` takes the remote's copy on `--update`, by design |

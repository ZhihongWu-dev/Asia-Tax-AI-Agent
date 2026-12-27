> **Historical record.** A working paper of the system graph's construction, round 1, phase 3 (cross-review and
> countersigning): "Phase 3 of round 1: block R (`rule/`, `optimization/`, `validation/`), report". It records the
> state of the graph and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Phase 3 of round 1: block R (`rule/`, `optimization/`, `validation/`), report

Builder R, 2026-12-25 evening. I took the block over from the builder R that stopped on the API limit at 19:58
(`review/TAKEOVER-3.md`). All samples and lists below are read on the snapshot of `BRIEF-3.md`
(`sysgraph/out/`, `hash=ca8d9b42f0667023`); `build.py --check --block R` at the end of my work printed
`R 0 errors, 0 warnings, 0 open, 0 cut_to_sign, 0 unverified` (whole build: `nodes=5456 edges=24910 errors=0
warnings=0 open_candidates=0 uncountersigned=6 unverified=0 hash=9edac70ca31344ac`; the 6 wait for block A).

Files written in this phase: `review/R_on_A.jsonl` (2 findings), `review/R_on_T.jsonl` (2 findings), this report.
No `R_on_S.jsonl`: no finding on the scope table. Block R's sources were not touched (BRIEF-3).

## Takeover: the state I found and what I checked of it

- (a) was finished: `blocks/R/countersign.jsonl`, 334 rows, 330 `confirm`, 4 `dispute`. The predecessor's scratch
  held its tools: `sign.py` (one hand-written reason per kind and row; the program only placed line numbers and
  stopped when a cited line did not hold the quoted piece) and `chk_offers.py` (an `ast` check of the two MCP modules
  against `.mcp.json`). I did not redo (a). I checked: (1) every row's `sig` equals the `sig` of its edge in
  `out/cut.csv` and every row's edge is in the cut list: 334 of 334 (program); (2) five confirmations opened by hand,
  one per writer: W `apps/api/atlas.py::rule_vars --reads--> rule/rule.csv` (atlas.py:197-209, :60; eval.py:46-48),
  A `agent:analysis --reads--> .../hops/<id>.json` (access.py:15, :88-95), L `export/export.py::main --reads-->
  rule/decision.csv` (export.py:102-114), T `sg_law.py::golden_tests --reads--> rule/rule_test.csv` (sg_law.py:125-130),
  A `offers` of `tax-opt-calc` (`.mcp.json:151-166`, `optimization/tools/mcp_server.py:330-360`): each reason holds;
  (3) the condition of the four disputes, re-read (below). The signatures stand as mine.
- (b) was not begun in the files: no `R_on_A.jsonl`; the scratch held the curated sample (`sampleA.txt`, identical
  to what `query.py sample --block A --source curated --n 30 --seed 3101` prints now: `diff`, no output) and no
  verdicts. I did all five steps myself.
- (c) was begun: three scripts (`misses.py`, `handed.py`, `params.py`) had listed calls of block R that the snapshot
  has no edge for, and `d7.py`/`d7b.py` recomputed the mechanical law edges of the rules; no output of the last two was
  kept and no finding was drafted. I ran the sample and the BYNAME rows myself, read the three lists against the code,
  and ran `d7.py` and `d7b.py` again (read-only).

## (a) Countersign: 334 rows (done by the predecessor, checked as above)

Counted from `blocks/R/countersign.jsonl` joined with `out/cut.csv` (writer, type) by program:

| Writer | Type: confirmed | Disputed |
|---|---|---|
| A (174) | `reads` 87, `offers` 48, `documents` 17, `mirrors` 6, `served_by` 4, `uses` 4, `imports` 2, `specifies` 2 | `reads` 4 |
| W (147) | `realised_by` 59, `governs` 24, `documents` 14, `expects` 11, `reads` 10, `generates` 9, `mirrors` 8, `calls` 7, `specifies` 4, `checks` 1 | 0 |
| L (8) | `mirrors` 4, `reads` 4 | 0 |
| T (5) | `reads` 5 | 0 |

How each kind was verified (from the reasons in the file and the predecessor's scripts): every row by hand, the
reason naming the lines opened on the writer's side and on block R's side; the program placed the line numbers and
checked that each cited line holds the quoted piece. 66 reasons name a check by program beside the hand reading
(counted: rows whose reason says "by program"): `offers` 48 and `served_by` 4 (per server, the set of tools that
`build_server` registers under the server's `--role`/`--only` options, parsed with `ast`, nothing imported or run,
equals the set of `offers` edges: tax-opt 15, tax-opt-calc 2, tax-opt-front 17, tax-rule 14; each `served_by`
carries the args string of its `.mcp.json` entry), `realised_by` 7 (rows or values of block R's
tables counted), `mirrors` 3 (names compared with a table's column), `generates` 2 and `expects` 2 (the expected file equals `json.dumps(..., indent=1)` of its own content, the
form `eval.py --json` prints). My own hand sample of the confirmations: 5 (above).

**The four disputes** (all A, `reads`, `sym:agent/tools/read_index.py::product_files` onto
`pat:cases/<case>/intake/products/<run>/` `branches.json` (sig a8f26abffb0d), `gap.json` (bc966de9be0e),
`variants.json` (4fa7597cfebf), `version.json` (f97a954523f1)). Reason, the same for the four: block R's end is right
(`Optimizer.products` writes the files, optimize.py:2472, 2481, 2477, 2505), the source symbol is not.
`product_files` (agent/tools/read_index.py:187-193) builds the list of paths (line 190) and returns it; its body
opens none, tests none, takes no stat, and calls nothing that does (its only calls are `is_dir` and `glob` on four
sub-folders, line 192). The stat is taken by `fingerprint` (lines 160-167, `st = p.stat()` line 165), a helper that
takes the paths as a parameter; the body that hands the paths to it is `build_products` (line 200). So no clause of
§7 holds at `product_files` (clause 2 asks for a callee of the builder that accesses; `fingerprint` is a callee of
`build_products`); by clause 1 the stat-only read belongs at `build_products`, with the note that only size and time
are taken. I re-read lines 155-205 on 2026-12-25: the condition holds. Block A's own edge at `Case.pending_return`
(row 10 of `S52-A.tsv`, below) puts the same kind of access (paths returned by `draft_files`, handed to `newest`) at
the body that hands them on, which is the reading of the disputes.

## (b) Ring review of block A

### Step 1: curated sample, `--n 30 --seed 3101` (30 of 1,907 edges)

Each edge read against its evidence in context, and the end on the other side opened. Result: **30 right; 1 with a
note that falls short of clause 1** (item 5).

| # | Edge (short) | Verdict and what I opened |
|---|---|---|
| 1 | `pack.outline_section --reads--> report/<run>/briefing.md` | right, clause 1: `p.read_text` (pack.py:20-23) on the paths it is given |
| 2 | `Reader.card_of --reads--> intake/index/case.sqlite` | right: the SELECT on `record` stands in its lines (read_core.py:864), connection from `record_owner` -> `casefile` (701-713); S100 |
| 3 | `orchestration_cli_spec §16 --specifies--> codex_adapter.plan` | right: line 459 under `## 16` (453); `plan` (codex_adapter.py:212-228) resumes/forks by the session record |
| 4 | `agent:review --reads--> briefing.sources.json` | right: review spec:160; access.py:127 admits it |
| 5 | `read_index.report_sources --reads--> briefing.polished.sources.json` | edge right (existence test, read_index.py:480); note does not say it is existence only: **R-R1-01** |
| 6 | `orchestrate_codex.front --writes--> intake/prompt.md` | right, clause 3: `input()` (line 76) handed to `Case.client_said`, which writes the page (case_server.py:717-719) |
| 7 | `Case.case_new --exposes--> mcptool ...::case_new` | right: the wrapper at case_server.py:1695-1697 returns `case.case_new(case_id)` |
| 8 | `case_mcp_spec §4 --specifies--> write_review` | right: line 103 inside `## 4. Tools` (86-126) |
| 9 | `codex_mcp.py --imports--> case_server.py` (dynamic) | right: `runpy.run_path` (line 162) of the script from `.mcp.json` |
| 10 | `mcp:tax-case-review --offers--> write_review` | right: `.mcp.json:85-93` `--agent review`; registered under `if agent == "review"` (case_server.py:1793-1795) |
| 11 | `case_mcp_spec §6 --specifies--> round_set_run` | right: line 138; `round_set_run` refuses unless `intake_ok` (case_server.py:548-556) |
| 12 | `test_orchestrate.fake_optimizer --calls--> Case.round_set_run` (dynamic) | right: `orch.case()` returns a `Case` (orchestrate.py:367-369); no function handed over (S93 not concerned) |
| 13 | `test_codex.py --tests--> mcp:tax-case-front` | right: connects and asserts on `case_new` (test_codex.py:155-158) |
| 14 | `Case.write_section --writes--> report/<run>/sections/` | right: writes `<section>.md` and `<section>.sources.json` (case_server.py:906-911), files without nodes of their own (only the `.prev` pattern exists) |
| 15 | `orchestrate.optimizer_tool --invokes--> cmd:mcp_call.py` | right: `subprocess.run([... "mcp_call.py" ...])` (line 499) |
| 16 | `test_case_server.py --tests--> mcptool bug_append` | right: called through the tool (line 263-264), asserted at 265 |
| 17 | `case_mcp_spec §4 --specifies--> round_set_run` | right: line 114 = the code's two conditions |
| 18 | `Reader.search --writes--> cases/_log/read.jsonl` | right by S95 as ruled (A's reading: the tool method builds the logged call; see "Rulings") |
| 19 | `agent:review --reads--> log/review_changes-<node>.md` | right: the task names it (orchestrate.py:792), access.py:143 admits it |
| 20 | `mcp:tax-opt-calc --offers--> evaluate` | right: `--only evaluate,fx`, the wrapper at optimization/tools/mcp_server.py:332-337 |
| 21 | `Case.intake_check --reads--> intake/constraints.json` | right, clause 1 (case_server.py:1372-1375) |
| 22 | `orchestration_cli_spec §9.12 --specifies--> guard_hook.py` | right: §9.12 (350-353) names the file and what it must do; the note says honestly where the rule stands today |
| 23 | `Case.bug_append --writes--> bugs/<name>.md` | right, clause 1: path at 1322 handed to `self.append` (1336) |
| 24 | `case_mcp_spec §6 --specifies--> notes_append` | right: line 137 |
| 25 | `orchestration_cli_spec §3 --specifies--> orchestrate.claude_env` | right: the table rows 120, 124 = the keys set at orchestrate.py:157-158 |
| 26 | `agent:front --reads--> intake/facts.json` | right: host task (orchestrate_codex.py:85), front spec:121, access.py:13, 76 |
| 27 | `Case.round_revise --writes--> rounds.json` | right, clause 3: counts the revision (544), hands the ledger to `save_ledger` (545) |
| 28 | `reasons.build --calls--> Reader.exact_law` (dynamic) | right: `r = reader or read_core.Reader(...)` (reasons.py:218); an object, not a function, is handed over |
| 29 | `case_mcp_spec §7 --specifies--> .claude/mcp/front.json` | right: line 146 governs the per-agent server lists generated by `make_agents.py` |
| 30 | `review_agent_spec §3a --specifies--> flow:orchestrate.review_legal` | right: line 64 under `## 3a` (62-75) |

### Step 2: `S52-A.tsv`, rows 1 to 10

| Row | Edge | Clause the body fulfils |
|---|---|---|
| 1 | `Case.report_check --reads--> briefing.polished.sources.json` | 1: its nested `load` reads `sj` (case_server.py:1563-1573) |
| 2 | `orchestrate.preview --reads--> intake/answers.json` | 1: `answers_p.read_text` (orchestrate.py:1013-1014) |
| 3 | `Case.report_check --reads--> products/<run>/past_payments.json` | 1: reads it at 1546-1547 |
| 4 | `Case.write_review --reads--> report/<run>/briefing.md` | 1, existence only, the note says so (1130-1131) |
| 5 | `sections.build_frame --reads--> products/<run>/brief.json` | 1: path handed to `jload` (sections.py:339) |
| 6 | `Reader.cite_check --reads--> briefing.polished.sources.json` | 1: `json.loads(sj.read_text(...))` (read_core.py:967-) |
| 7 | `codex_adapter.call_agent --reads--> log/runs/<id>-<node>.err` | 1: `err.read_text` (codex_adapter.py:295, 297) |
| 8 | `orchestrate.agent_node --reads--> report/<run>/sections/` | 1, existence of the marker `.sectioned` (a file with no node of its own), the note says so |
| 9 | `Case.block_replacements --writes--> report/<run>/briefing.md` | 3: facts from the reading callee `facts_of` (808-813) handed to `panel.build` (1240) |
| 10 | `Case.pending_return --reads--> briefing.sources.json` | 1: hands the paths of `draft_files` to `newest`, which stats them (133-140, 460); mtime only, the note says so |

10 of 10 right; no caller that only triggers.

### Step 3: dismissals and roles, `--n 10 --seed 3103` (10 of 84 dismissals, 10 of 72 roles)

Dismissals, each reason checked in the code: test_codex.py:103 (paths expected to be refused), test_case_server.py:271,
74, 110 and test_orchestrate.py:115 (files of the test's own temporary cases root: test_case_server.py:35-38,
test_orchestrate.py:103-104), access.py:13 twice (`INTAKE_FILES` compared with a path part, line 76), codex_mcp.py:101
(the prefix loop of lines 99-101; `OPENAI_API_KEY`, `QWEN_API_KEY` set by `harness.process_env`, harness.py:59-67,
`agent/harness.json:5` names `QWEN_API_KEY` as `env_key`; both have `writes` edges from `codex_mcp.main`), test_codex.py:112
(an argument value expected to be refused), render_pdf.py:365 (`r.tex` inside `tempfile.TemporaryDirectory`,
line 358). **10 of 10 sound.** Roles: `panel.py`, `log_hook.py`, `harness.py`, `report_form.py`, `codex_mcp.py` code;
`.claude/mcp/review.json` config, generated (make_agents.py:72-75); `.codex/README.md` doc; `report_words.json` config
(read through `words.py`, imported by case_server.py:41, orchestrate.py:79, reasons.py:25); `agent/schemas/analysis_reply.json`
schema; `agent/备忘.md` memo. **10 of 10 right** by `schema/roles.csv`.

### Step 4: five files read to the end

Chosen for the end-to-end paths of charter §9.1 and for few curated edges per line, code and specs first:
`agent/tools/render_pdf.py` (390 lines, path 3), `agent/tools/law_index.py` (329, path 5), `agent/tools/doc_parse.py`
(207, the OCR model, O8), `agent/tools/pack.py` (260, reads many case files), `agent/front_agent_spec.md` (136, a spec).

| File | Relations of §7 seen (and in the graph) | Lacking |
|---|---|---|
| render_pdf.py | `cmd` + `exposes`; `main` reads `briefing.polished.md`, writes and the file generates `briefing.pdf`; `invokes`/`depends_on` `ext:xelatex`; `imports words`; `tests` from test_case_server.py; `runs` from `flow:orchestrate.render`; `invokes` from `Case.render_pdf` | the reads of `briefing.pdf` by `layout` (line 294) and `previews` (339): **R-R1-02** |
| law_index.py | `cmd` + `exposes`; `build` and `fingerprint` read the four library tables and `rule/rule.csv`; `build` reads (the fingerprint row decides the rebuild) and writes `law.sqlite`; `build_vectors` reads/writes `law.sqlite`, `vec_cache.sqlite`, writes `vec.npy`, `vec_ids.txt`; four `generates`; `depends_on` bge-m3, huggingface; `HF_HUB_OFFLINE` read and set; imports `textutil`, `dbsource` | none |
| doc_parse.py | `cmd`; `parse` reads `intake/documents/<name>` and writes `intake/index/parsed/<id>.json` (generated by the file); `cached` reads it; `ocr_engine` `depends_on` qwen3-vl, huggingface, `HF_HUB_OFFLINE`; callers in read_index.py and database/tools/ocr.py | none |
| pack.py | two `generates`/`writes` (the pack in `report/<run>/pack/` or `intake/index/pack/`); `build` reads `intake/handoff.md`, `case.sqlite` and `records.sqlite` (its own SELECTs; the helper `cards` holds none), `briefing.md` (path built, clause 2), `frame/frame.md`, `frame/names.json`; eight curated `calls` onto `Reader` methods (an object handed in); imports | none |
| front_agent_spec.md | `specifies agent:front`; §3 `specifies` the eleven intake patterns, §4a the notebooks, §5 `to_collect.md`, §6a `bugs/<name>.md`; `translates` to `.zh.md`; `prompted_by` from `agent:front` onto §8; `mirrors` onto `database/jurisdiction.csv` and (§8) `.mcp.json`; four `governs` onto the file or §6; `make_agents.prompt_of` reads it | none the schema can hold; see "Schema" for the front starting `orchestrate.py run` itself (line 115) |

Relations seen: 97, counted as the graph edges the table names (render_pdf 10, law_index 30, doc_parse 9, pack 24,
the spec 24; the mechanical calls inside each file not counted); lacking: 1 (at two symbols of one file).

### Step 5: curated `calls` met in steps 1 to 4

Twelve: items 12 and 28 of the sample, `pack.build` onto seven `Reader` methods and `pack.inventory` onto `Reader.map`.
Each is written from the body that names the method on an object it was given or built; none is a function handed
over and called by a helper (S93). No finding.

## (c) Mechanical review of block R

### Step 1: `sample --block R --source mech --n 20 --seed 3102` (20 of 6,556)

Every edge opened at its place: the D7 edges against the rows of `rule/rule.csv` and `rule/rule_test.csv` (uses_param
of `th.inbound.exemption`, interpreted_by `D-kr-7`, `D-vn-2`, `D-cn-6`, cites with clauses `i1;i2`, `10.2`, `4`, uses_var
`payer_resident`, `consideration_in_shares`, `payee_resident`, in_slot `final`, tests = 3 for
`hk-th.restructure.treaty_exempt`); the `contains` edges against the definitions (`Optimizer.delta` is a
`@staticmethod` of `Optimizer`, optimize.py:1457-1458); `sec:rule/rule_mcp_spec.md#2 --refers_to--> rule/tools/eval.py`
(lines 28-30 under `## 2`, the only `eval.py` of the repository). **20 of 20 right.**

### Step 2: `BYNAME-R.tsv`, rows 1 to 20 (of 114)

For each row the call line and the assignment that gives the receiver its class: `self.opt = op.Optimizer(...)`
(check.py:37; rows 1, 2, 18); `self.tool = RuleTool(...)` (query.py:36; row 3); `st = State(...)` in `build_server`,
used in its nested wrappers (rule mcp_server.py:160; rows 4, 5; `flow_or_slot` is a `@staticmethod` of `State`,
126-127); `q = Query(...)` (query.py:228; row 6); the tuple `self.rs, self.lib, self.tool = self.q.rs, self.q.lib,
self.q.tool` with `self.q = Query(...)` and `Query.tool = RuleTool` (optimize.py:248-249, query.py:36; rows 7, 19,
and `self.q` for rows 15, 16); `State.tracer = Tracer(...)`, `State.tool = self.q.tool` (rule mcp_server.py:84-87;
rows 8, 14); `st = State(...)` (optimization mcp_server.py:329; rows 9, 11, 12, the methods at 133, 166, 240);
`self.rs = ev.RuleSet(...)`, `self.lib = Library(db)` in `Tracer` (trace.py:36-37; rows 10, 13, 20; `RuleSet.pvalue`
eval.py:82, `Library.clause` common.py:352); `opt = Optimizer(inp)` (optimize.py:2807, the only binding before
line 2808; row 17). **20 of 20 right.**

### Step 3: what the extractor misses on block R's turf

- The scripts' lists (186 calls whose name is a function of the repository and that have no edge from the calling
  symbol; calls on parameters; names used as values) read against the code: all but two kinds are nested functions
  or lambdas of the same symbol (`plain`, `asked`, `pick`, `info`, `iso`, `num`, `code`, `node`, `operand`, `sha`,
  `run` in `apply_anti_abuse`, `table` in `Library.__init__`), calls on objects of other libraries (`ws.cell`,
  `wb.save`, `server.run`, `asyncio.run`, `con.close`, `datetime.now`, `re.search`), or calls block R has curated
  (`Optimizer.conduct_runs --calls--> Optimizer.run` through `copy.copy`, `savings_map.one` onto four `Optimizer`
  methods after `__new__`).
- **Recursion**: eight functions call themselves and the graph records no self-call (0 in the snapshot; by design,
  `edge.loop`), which the notes do not say: **R-R1-04** (minor).
- **`listed()` in a rule's condition**: the recomputation of the rules' law edges from the tables by the rule layer's
  own grammar (`d7.py`, `d7b.py`) agrees with the snapshot for uses_var 664, uses_param 618, uses_pred 213, in_jur
  453, in_slot 453, interpreted_by 289, cites 579 (clause attributes included), overrides 7 and 1,368 tests over 426
  rules; but the 12 parameters `cn.cfc.cfc_whitelist_<x>` that `listed(cn.cfc.cfc_whitelist, payer_jur)` makes
  `rule:cn.cfc.include` read have no `uses_param`, so `impact` of each of them is empty: **R-R1-03** (major, one
  cause, twelve items).

### Scope rows

No row of `schema/scope.csv` binds a node of block R, and none should: `git grep -i` over `rule/`, `optimization/`,
`validation/` for render.com, deploy, cloud, site_url, auth/, sign-in, signup, login finds nothing.

## Findings filed

| Id | File | Severity | Subject |
|---|---|---|---|
| R-R1-01 | R_on_A.jsonl | minor | note of the two existence-only reads of `report_sources` |
| R-R1-02 | R_on_A.jsonl | minor | no `reads` of `briefing.pdf` by `render_pdf.layout` / `previews` |
| R-R1-03 | R_on_T.jsonl | major | `listed()` parameters: 12 `uses_param` lacking for `rule:cn.cfc.include` |
| R-R1-04 | R_on_T.jsonl | minor | recursive calls are no edges; the notes do not say so |

## My own block

Found by me in this phase: nothing wrong in block R's sources (step 1 and 2 of (c) are T's layer; (a) touches the
other blocks' edges). Filed by L on block R and waiting for phase 4: `L-R1-01` (the free `--out` files of fx.py,
savings_map.py, lever_audit.py: no `writes`) and `L-R1-04` (eight `reads` of `check.py::run_tests` onto the case
products' patterns, which L rates a blocker). I have not verified either yet; I re-verify both from the originals
in phase 4 before fixing or disputing (R1.2).

## Rulings

- **S95, "the row a log keeps about a call is built by the method that logs; its callers hold no edge".** Two
  readings fit the words: the method whose call is logged (`Reader.search`, which assembles the tool's name,
  arguments and answer) or the method that writes the log (`Reader.tick`, which builds the dict `row` and appends it,
  read_core.py:107-117). Block A reads the first (`convert/A-2b.md` §8 point 2) and S95 confirms "A's 54", which
  include the eight `Reader` methods onto `cases/_log/read.jsonl`; I judged sample item 18 by that. If the second
  reading was meant, those eight edges are wrong together (one cause). A sentence in the spec would close it.

## Schema proposals

- None formally (charter §4.5 asks three examples in `NOTES.md`; my sources stay unchanged in this phase). A question
  for the supervisor: an agent that starts a command of the system itself has no edge type. `agent/front_agent_spec.md:115`
  tells the front to run `agent/tools/orchestrate.py run <case_id>` through Bash (the Claude Code path), :92 to run
  `optimize.py version` once, :52 lists `fx.py` and the CLI among its tools; `invokes` and `runs` take no `agent` as
  source (`schema/edge_types.csv` rows 5 and 25). Path 1 of §9.1 goes through the web host instead, so nothing of the
  audit depends on it.

## Seen in the system

- The pass verdict of a draft checklist: `agent/case_mcp_spec.md:103` and `agent/front_agent_spec.md:7` give
  `POLISHABLE`, the code `DELIVERABLE` (`agent/tools/case_server.py:34`; `POLISHABLE` is kept only as
  `LEGACY_PASS` for checklists written before 2026-11-06, line 36). `agent/front_agent_spec.md:9` and :115 still
  name the polish stage ("It runs review, the optimization layer, analysis and polish by itself"), which `AGENTS.md:30`
  says was removed on 2026-11-06 (the code keeps `final` for old cases only, case_server.py:35).

## Files read

In full: `sysgraph/process/CHARTER.md`, `review/BRIEF-3.md`, `review/TAKEOVER-3.md`, `blocks/R/NOTES.md`,
`agent/tools/render_pdf.py`, `agent/tools/law_index.py`, `agent/tools/doc_parse.py`, `agent/tools/pack.py`,
`agent/front_agent_spec.md`. In part: `blocks/T/NOTES.md` (identifiers, mechanical edges, candidates, countersigning),
`convert/RULINGS-2b-close.md` (S87 to S100), `convert/A-2b.md` (§2.1 and §8), `LEDGER.md` (S95), `schema/scope.csv`,
`schema/roles.csv`, `schema/edge_types.csv`, the lines of block A's code and specs cited above, `rule/tools/eval.py`,
`rule/tools/common.py`, `rule/tools/query.py`, `rule/tools/mcp_server.py`, `rule/tools/trace.py`,
`optimization/tools/optimize.py`, `optimization/tools/check.py`, `optimization/tools/mcp_server.py`,
`optimization/tools/savings_map.py`, `rule/rule_layer_spec.md`, `rule/rule_mcp_spec.md`, `sysgraph/tools/sg_law.py`,
`sg_python.py`, `sg_curated.py` at the lines cited, `review/L_on_R.jsonl`, `review/T_on_A.jsonl`. Never opened:
`.env`, `key.md`, `database/.env`, anything under `.codex/runtime/` or `.codex/claude-runtime/`, `cases/`.

## Unverified

- The 325 confirmations of (a) that I did not open myself rest on the predecessor's reasons and scripts (checked as
  described: signatures 334 of 334 current, 5 reasons re-read, the 4 disputes re-read).
- `L-R1-01` and `L-R1-04`: not yet verified (phase 4).
- Rows 21 to 114 of `BYNAME-R.tsv`: not read (the brief asks the first 20).

The scratch folder `scratchpad/sysgraph/R/` (the predecessor's files and mine) is deleted at the end of this phase.

verdict: FAIL
hash: 9092a0a4e80f5caa

> **Historical record.** A working paper of the system graph's construction, the audit of round 1: "Audit AS
> (soundness and use), round 1". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit AS (soundness and use), round 1

Auditor AS, seed 4103. Build audited: `nodes=5521 edges=25177 errors=0 warnings=0 open_candidates=0 uncountersigned=0
unverified=0 hash=9092a0a4e80f5caa`, confirmed first with `python sysgraph/tools/build.py --check` (exit 0, that line).
Lens: G1, G4, G10, and G0 and G11 in my lens. Findings: 0 blocker, 1 major, 6 minor (`AS.jsonl`).

The verdict rests on one major finding: one management question of twelve is answered wrongly (AS-R1-01). Charter
§9 lists "a management question answered wrongly" as **Major**, and PASS means no major. G10's own threshold, "at
least 11 of 12", is met (11/12). The charter has these two rules side by side and does not say which one decides
(see Suggestions). I applied the severity rule as written. If the supervisor rules that the 11-of-12 threshold
governs, nothing else in my lens stands in the way of PASS.

## Gates

| gate | result | basis |
|---|---|---|
| G1 | holds | two `--out` builds in my scratch folder print the snapshot's hash, and their outputs are byte-identical to `sysgraph/out/`, `STATUS.md`, `MAP.md`; `cat out/nodes.csv out/edges.csv \| sha256sum` = `9092a0a4e80f5caa`, the hash by its definition; `selftest.py --scratch` exits 0: "516 cases, 0 failed", with no case passed over (the last line has no "passed over" part; `selftest.py:1787`); seven checks made to fail on a scratch copy, each reported (method 2) |
| G4 | holds | my own script over `out/nodes.csv` and `out/edges.csv` (method 3) |
| G10 | questions 11/12 (one major); MAP true but for one minor; spec en/zh agree, the invocations work, three minor faults in the spec; maintenance works, with one unstated limit | methods 4 to 7 |
| G0 (lens) | holds for the repository; one minor finding | `git status --short` = `?? sysgraph/` only, before and after my runs; no `__pycache__` or `.pyc` under `sysgraph/`; nothing in `sysgraph/` changed during my run except the supervisor's `LEDGER.md` and `BRIEF-AUDIT.md` (both 22:14:09) and the other auditors' files. Builder scratch folders `A L R T W` are empty. The supervisor's folder `S` holds 47 files from earlier phases (AS-R1-07) |
| G11 (lens) | holds for `STATUS.md` (written by the build, identical to my scratch build; spot check: the universe of 981 = 916 tracked + 65 new from `git ls-files`; 235+65+33 file nodes + 681 set members = 981); two minor findings: a MAP column that does not count what its stated definition says (AS-R1-04), and an unnamed number in the spec (AS-R1-05) | |

## Method, with counts

All my experiments ran on copies in
`C:\Users\L8770\AppData\Local\Temp\claude\f85b62f735f29ba8\00bebc49-e04d-4a3e-b33b-70107585aae2\scratchpad\sysgraph\AS\`.
The folder has been emptied.

### 1. The scratch copy of the repository

The spec does not say how to point the build at another folder of sources (AS-R1-06). `build.py` takes only `--check
--out --block --candidates --cut --stale --max` (`build.py:83-90`), and `ROOT`, `SCHEMA`, `BLOCKS` are fixed from the
tools' own location (`sg_base.py:16-19`). So I made a copy of the repository:
- `git clone --no-hardlinks` of the repository failed: "could not fetch 691b2ca6… from promisor remote".
- `git clone --depth 1 file://…` succeeded at HEAD `6231c76` (916 tracked files).
- On top of that I copied `sysgraph/` (without `process/`) and the 31 non-secret local-only files that the blocks'
  `local_files.jsonl` declare, and created `.env` and `key.md` as **empty** placeholders. The originals were never
  opened.
- Baseline `build.py --check` in the copy: exit 0, `nodes=5521 edges=24835`, 0 errors. The 342 missing edges are the
  D8 `cochanges` that a one-commit history cannot give (342 is the count of `cochanges` in `out/edges.csv`).

### 2. G1: checks made to fail

These experiments were run by my script, one mutation at a time with a restore after each. Target choice used
`random.Random(4103)`. Each line gives the mutation and what the build printed; every run exited 1.

| # | check (gate) | mutation | build output |
|---|---|---|---|
| E1 | quote not in its file (G3) | W `edges.jsonl:161`, `conv:law-content-is-not-code --governs--> file:database/database_mcp_spec.en.md`, " ZQX " inserted into its quote | `error G3 evidence.bad … evidence 1 (AGENTS.md) is not in the file`, and `warning G7 sign.stale` for L's signature |
| E2 | file covered by nothing (G2) | R `file_attrs.jsonl`: row of `rule/decision.csv` removed | `error G2 attrs.missing rule/decision.csv: a file of the universe that no source covers` |
| E3 | second generator (G4) | L: `file:export/export.py --generates--> file:database/files.csv` added (evidence a real quote of export.py) | `error G4 gen.count file:database/files.csv: generated, with 2 generates edges` |
| E4 | type between kinds the schema forbids (G1) | A: `sym:agent/tools/read_core.py::Reader.dense_law --calls--> env:HF_HUB_OFFLINE` | `error G1 edge.kinds … calls goes from [sym file] to [sym], not from sym to env` |
| E5 | open candidate (G5) | W `dismissed.jsonl`: dismissal of `call:apps/web/src/components/worldMap.ts:* *worldUrl` removed | `open_candidates=1` |
| E6 | stale signature (G7) | the evidence list of the cut edge `sym:rule/tools/build.py::main --reads--> file:database/clause.csv` (writer R, signer L) changed; the quotes still stand in their files | `warning G7 sign.stale … signed as fb7f625a920c, the edge is now a9b4a7b35ca4`, `uncountersigned=1` |
| E7 | test without target (G6) | A: the 36 `tests`/`checks`/`expects` rows from `file:agent/tools/test_case_server.py` removed | `error G6 target.test … role test, but no tests / checks / expects edge leaves it` |

### 3. G4: invariants

Checked by my own script over the build's tables.

| invariant | count |
|---|---|
| nodes, edges read | 5521, 25177 |
| dangling ends; duplicate (src,type,dst); self-loops other than `flows_to` | 0; 0; 0 |
| `contains` edges | 5074 |
| nodes with more than one `contains` parent | 0 |
| nodes in a `contains` cycle | 0 |
| dir/file/sym/sec/table/set/req nodes without a parent | 0 |
| nodes whose root is `repo:.` | 4977 |
| pattern roots | 7, none under a directory node that prefixes it; 105 nodes in pattern trees |
| artefacts flagged generated (file 43, pat 77, set 2) | 122 |
| of them without exactly one generator | 0 |
| `generates` targets that are not flagged generated | 0 |
| generation chain (`generates`, a `cmd` mapped to the files of its exposing code) | 34 nodes, 0 cycles |
| `translates` edges | 18 |
| translations with other than one master | 0 |
| `spec_translation` roles without a master | 0 of 16 |
| translations that are also masters | 0 |

### 4. G10: the 12 management questions

Nodes were chosen by `random.Random(4103)` over `out/nodes.csv`, each from the pool given in the second column.
For each question I first derived the answer from the originals, then asked with the invocation the spec documents
(`sysgraph_spec.md` §4.1).

| # | type | node (pool size) | invocation | result |
|---|---|---|---|---|
| Q1 | generator / hand edit | `file:rule/decision.csv` (R files, 51) | `brief` | correct. No generator: `rule/tools/build.py:10`, "Authored (in rule/): … decision.csv"; `init_csvs` (build.py:34-37) only creates the file when it is missing. The house rules include law-content-is-not-code |
| Q2 | generated file / hand edit | `file:.claude/agents/front.md` (A generated files, 13) | `brief` | correct. `make_agents.py:80` writes it, and the head of the written file says "edit the spec, not this file" (line 79) |
| Q3 | tests after changing a symbol | `sym:database/tools/build.py::slice_kr_lawpage` (L py symbols, 293) | `impact` | correct. Layer 1 = the only two callers (`build.py:1688` `slice_doc`, `run_slicers.py:59`). The tests `run_slicers.py` and `clause_diff.py` are what its header says to run after a tool change. Deeper chain checked line by line: `build.py:2188`, `:2252`, `:2282` (writes `clause.csv`), then `rule/tools/build.py:436` |
| Q4 | tests after changing a symbol | `sym:rule/tools/eval.py::Context.__init__` (R py symbols, 347) | `impact` | correct. Layer 1 = the only instantiations (`eval.py:422` in `eval_cell`, `optimize.py:833` in `precondition_ok`). Tests: rule build (`build.py:477` `run_test`), `rule_test.csv`, `check.py` and its tables. Layer 2 checked: `atlas.py:92`, `check.py:112`, `eval.py:730` |
| Q5 | spec section → code, translation | `sec:agent/analysis_agent_spec.md#6a` (A spec sections, 119) | `brief sec:` | correct, with a remark. No code cites §6a, so "implemented by" is empty. "specifies" names `pat:cases/<case>/bugs/<name>.md`, whose writer and reader are `Case.bug_append` and `Case.open_defects` (`case_server.py:1311`, `:1285`), the code that does what §6a says; that takes one more `brief`. Translation `sec:agent/analysis_agent_spec.zh.md#6a` = the zh file's line 101, "## 6a. Bug 报告" |
| Q6 | library document cut anew | `lawdoc:treaty.ae-jp.2013.mli.en` (319) | `impact … --depth 4` | correct. `param.csv:506` (the one parameter citing it); `rule.csv:221` (the one rule citing it, which also uses that parameter); `rule_test.csv:598-601` (its 4 tests, "4 tests in all"); no decision cites it |
| Q7 | who reads/writes a case file | `pat:cases/<case>/intake/products/<run>/sequence.json` (95) | `brief pat:` | correct. Written by `Optimizer.products` (`optimize.py:2494`), plus `Optimizer.run` and `State.run` by clause 3. Its only named reader, `check.py:356`, reads the test products of `pat:optimization/products/test-<id>/` (S120), not this place. `panel.py`, `sections.py` read `brief["sequence"]`, not this file. `read_index.product_files` (`:188`) does not list it. The folder readers are shown through `pat:cases/<case>/` |
| Q8 | house rules of a path | `file:apps/web/src/components/atlasFormat.ts` (W files, 85) | `brief` | correct. AGENTS.md:41, 43, 61, 64, 65, goals.en.md:5, 24 hold the rules shown; the deploy rule is marked no longer in force |
| Q9 | report PDF upstream | `pat:cases/<case>/report/<run>/briefing.pdf` | `impact … --up` | correct. Layer 1 = the generator `render_pdf.py` and the two writers (`render_pdf.py:374` copies the PDF; `case_server.py:1084-1088` names it and starts the script). Deeper chains checked: `brief.json` → `report_check` (`case_server.py:1557`) → `render_pdf` (`:1071`); `ext:xelatex` (`render_pdf.py:355`) |
| Q10 | env keys and externals | `file:sysgraph/tools/sg_map.py` (T py files, 15) | `impact … --up --kinds env,ext --all` | correct (empty). `sg_map.py` imports only `collections` and names from `sg_base` (constants and `Graph`); it runs no git and reads no key |
| Q11 | what realises a requirement | `req:goals.en.md#4-7a` (60) | `brief req:` | **wrong** (AS-R1-01). The report clause "the report gives both" has no realiser; `agent/tools/sections.py:456-480` builds the Part 1 table with both rows |
| Q12 | agent's MCP tools and code | `agent:analysis` (3) | `brief agent:`, `brief mcp:tax-opt-calc --all` | correct. Servers = `make_agents.py:28` plus `tax-files` (`codex_adapter.py:127`). `tax-opt-calc` offers `evaluate`, `fx` (`.mcp.json` `--only evaluate,fx`), served by `optimization/tools/mcp_server.py` and, under Codex, `codex_mcp.py` |

One extra question, outside the 12: `impact apps/api/feed.py --up --kinds env,ext --all`. Layer 1 is
`ext:claude-code-cli` and `ext:codex-cli`. This is true: `feed.py:30` and `:40` parse the two CLIs' event formats, and
the file imports only `json` and `re`.

### 5. G10: MAP.md

134 lines (at most 200). I checked ten statements against the build and the originals; nine hold and one is minor:

1. The summary line is the build's.
2. File nodes per block: T 65, L 60, R 51, A 72, W 85, recounted from `nodes.csv`.
3. Curated nodes per block do not count what the MAP's stated definition says (AS-R1-04).
4. Nodes by kind and edges by type are the build's, recounted.
5. Commands 90 (A 29, L 18, R 27, T 10, W 6), recounted.
6. `api:DELETE /api/cases/{case_id}` → `delete_case` and the `@app.middleware("http")` `own_page_only`
   (`server.py:92-97`, `:672`).
7. Tools per case-server identity (13/15/9/7). From `case_server.py:1693-1830`: front 8, front+analysis 1, analysis
   6, polish 3, review 1, 6 shared.
8. Tools of `tax-db` 12, `tax-rule` 14, `tax-read-*` 8, `tax-opt` 15 / `tax-opt-front` 17, by `.tool(` counts and
   `mcp_server.py:6`, `:340`.
9. `agent:analysis` and `agent:front` use the servers of `make_agents.py:27-28` plus `tax-files`.
10. The flow lines `render runs cmd:agent/tools/render_pdf.py` and `review_draft runs agent:review,
    flow:orchestrate.review_legal` (evidence `orchestrate.py`, `case_server.py`).

### 6. G10: the spec in English and Chinese, and the invocations

Comparison of the two texts:
- Same section tree: 30 headings, pairwise.
- Same 74 table rows, identical code blocks (`diff` empty), the same set of ruling numbers.
- The code spans per section differ only in placeholders the zh text translates.
- I read zh §3.1, §4.1, §6 and §7 against the English: same content.

I tried every invocation the spec documents:
- `build.py --check --block A --candidates --cut --stale --max 5`
- `--check --out DIR` (refused as documented)
- `--out` inside the repository (refused)
- `selftest.py --quiet --scratch DIR`
- `query.py` with `brief [--all] [--snapshot]`, `impact --up --depth --dims --kinds --all`, `path` with `--flow
  --dims` and with three stations, `neighbors --type --in/--out`, `sample` with `--block --source --type`, with
  `--what roles` and with `--what dismissals --spread`, `candidates --block --open` and `--list env`, `cut --block A
  --jsonl`, `stats`

All behave as written. The plain build was not run: it writes `sysgraph/out/`, and §3.1 reserves it for the
supervisor. Its equivalent `--out DIR` was run twice. Faults in the spec: AS-R1-02, AS-R1-03, AS-R1-05, AS-R1-06.

### 7. G10: maintenance, following spec §5 on the scratch copy (`build.py --check --block B --candidates`)

| # | event | result |
|---|---|---|
| M1 | changed line under an evidence quote | First seeded pick: `agent/tools/sections.py:124`, under the quote of `name_structures --reads--> …/brief.json`. The build said nothing (exit 0), because the quote also stands on line 193. In a `--out` build the edge's place moved to `sections.py:193`, inside `baseline_cand`, outside its source symbol (AS-R1-02). A unique quote (line 125, the `paths.json` read) gave `error G3 evidence.bad … edges.jsonl:675` as §5.4 says |
| M2 | new file `apps/api/zz_audit_helper.py` | `error G2 attrs.missing` and an open `nocaller:` candidate |
| M3 | route `GET /api/zz_audit_probe` appended to `apps/api/server.py` | open `route:GET /api/zz_audit_probe` (hint: `api:` node with `handled_by`) and `nocaller:` |
| M4 | new script with a `__main__` guard | open `cli:agent/tools/zz_audit_cli.py`, and `attrs.missing` |

## Files read in full

`sysgraph/process/CHARTER.md`, `sysgraph/process/round-1/audit/BRIEF-AUDIT.md`, `sysgraph/sysgraph_spec.md`,
`sysgraph/MAP.md`, `sysgraph/tools/build.py`.

Read in part:
- `sysgraph_spec.zh.md` (§3.1, §4.1, §6, §7, and the structural comparison)
- `RULINGS-3.md` (each row's first 400 characters)
- `STATUS.md` (head, coverage table, section list)
- `selftest.py:1-60, 560-600`, `sg_base.py:195-250`, `sg_universe.py:1-80`, `sg_map.py:66-100`
- the system files cited above at their lines

## Seen in the system

- The repository is a partial clone whose promisor object `691b2ca6631a31897e0599b613384febf7ea3a67` cannot be
  fetched. A full `git clone` of it fails; a shallow clone works.

## Suggestions (do not touch the verdict)

- Charter §9: say whether one wrong answer of twelve is Major (the severity list) or within G10's threshold
  ("at least 11 of 12"). As written the threshold can never be used.
- `brief sec:` could list the writers and readers of the artefacts a section specifies when nothing cites the
  section (Q5 needed a second `brief`).
- The build could warn when an edge's first quote no longer lies in its source symbol and its place falls back to a
  hit elsewhere (M1). A quote standing on two or three lines could be warned like one on more than `VAGUE`.
- `selftest.py --scratch DIR` refuses a folder that does not exist; the spec could say so.

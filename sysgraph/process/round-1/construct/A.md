> **Historical record.** A working paper of the system graph's construction, round 1, phase 1 (build): "Builder A,
> round 1, phase 1 (BUILD): block A". It records the state of the graph and the repository on 2026-12-25, the day it
> was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 |
> MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current
> instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder A, round 1, phase 1 (BUILD): block A

Block A = `agent/`, `.claude/`, `.codex/`, `.mcp.json` and the runtime case folder `cases/` (charter §5). Repository
`Asia-Tax-AI-Agent`, branch `ui-shell`, HEAD `6231c76` (`git rev-parse`, 2026-12-25). Every number and line reference
below was taken from the files on the day of writing, by the command or script named with it. Nothing of the system was
run: every statement on behaviour is from reading code, and says so where it matters.

## 1. Delivered

| File | Size | Content |
|---|---|---|
| `sysgraph/blocks/A/file_attrs.jsonl` | 72 rows | role and `generated` of every file of the block |
| `sysgraph/blocks/A/nodes.jsonl` | 221 rows | agents, flow nodes, commands, servers, tools, case-file patterns, environment keys, externals, house rules |
| `sysgraph/blocks/A/edges.jsonl` | 1,361 rows | the curated relations, each with a verbatim one-line quote |
| `sysgraph/blocks/A/dismissed.jsonl` | 79 rows | candidates that are not a relation, each with what the occurrence is |
| `sysgraph/blocks/A/NOTES.md` | 60 lines | the block in short, five schema proposals |
| `sysgraph/process/round-1/build/A.md` | this file | |

No `sets.jsonl` and no `local_files.jsonl` (decision 1).

## 2. Counts

Definition: rows of the JSON Lines files of `sysgraph/blocks/A/`, counted by a script after the last edit.

- **Nodes 221**: `agent` 3, `cmd` 29, `conv` 32, `env` 12, `ext` 12, `flow` 8, `mcp` 14, `mcptool` 37, `pat` 74 (26 with
  `attrs.generated`).
- **Edges 1,361**: `reads` 366, `specifies` 221, `offers` 140, `writes` 116, `tests` 84, `governs` 80, `exposes` 66,
  `documents` 52, `generates` 39 (13 files, 26 patterns), `configures` 34, `checks` 33, `served_by` 24, `prompted_by` 22,
  `invokes` 19, `uses` 16, `runs` 15, `depends_on` 14, `flows_to` 13, `imports` 4 (all `dynamic=yes`), `supersedes` 3.
  By source kind: `sym` 598, `sec` 234, `file` 220, `mcp` 164, `conv` 80, `agent` 37, `flow` 21, `cmd` 7. By destination
  kind: `pat` 540, `mcptool` 253, `file` 205, `sym` 72, `cmd` 62, `mcp` 58, `flow` 49, `agent` 40, `conv` 33, `ext` 23,
  `env` 19, `sec` 5, `dir` 2.
- **Evidence**: 2,339 quotes (374 on nodes, 1,965 on edges) from 50 distinct files; no node or edge without one; 665
  edges carry a note; status `verified` on all 1,582 rows, `unverified` 0.
- **File roles 72** (= `git ls-files -- agent .claude .codex .mcp.json cases`): code 31, config 11, doc 3, memo 1,
  prompt 7, schema 2, spec 7, spec_translation 7, test 3; 13 flagged `generated`.
- **Dismissals 79**, all of the list `data`: 23 names in `agent/tools/access.py`; 43 in the three test files
  (`test_case_server.py` 23, `test_codex.py` 10, `test_orchestrate.py` 10); 13 in six other files (`orchestrate.py` 4,
  `case_server.py` 2, `panel.py` 2, `render_pdf.py` 2, `sections.py` 2, `impact.py` 1).
- **Build** (`python sysgraph/tools/build.py --check --block A --candidates`, writes nothing): block A errors 0,
  warnings 0, open candidates 0, unverified 0, cut edges to sign 164. The whole graph at the last run, after `NOTES.md`
  and this report were written:
  `nodes=5233 edges=21768 errors=50 warnings=0 open_candidates=59 uncountersigned=602 unverified=3 hash=0ab23136960cced4`
  (the 50 errors and 59 candidates are in block T, the 3 unverified in block L). The hash moves while builders write:
  the run before the last edit of `NOTES.md` gave 5,234 nodes and `b97f4e8628beb6f1`.
- **Cut edges** (`build.py --check --block X --cut` for the five blocks, 602 rows in all). Written by A and waiting for a
  signature, 196: R 159 (`reads` 88, `offers` 48, `documents` 17, `served_by` 4, `imports` 2), L 34 (`reads` 21, `offers`
  12, `served_by` 1), W 3 (`reads` of `file:.env`). For A to sign, 164: W 148 (`governs` 42, `realised_by` 31,
  `documents` 21, `writes` 19, `reads` 17, `runs` 5, `depends_on` 4, `invokes` 2, `specifies` 2, `serves` 2,
  `prompted_by` 1, `expects` 1, `configures` 1), L 8, R 8.

## 3. Method

1. **Inventory.** `git -c core.quotepath=off ls-files -- agent .claude .codex .mcp.json cases`: 72 files, none under
   `cases/`. `git ls-files -o --exclude-standard` on the same paths: nothing. `git status --short --ignored` on them:
   `.codex/runtime/`, `agent/tools/.pytest_cache/`, `agent/tools/__pycache__/`, `cases/`.
2. **File by file, code first**: the 33 Python files of `agent/tools` (11,486 lines, `wc -l`), then the configurations,
   the seven English specs (1,610 lines) and the documents. Each relation was written when it was read, in 15 batch
   scripts, through one helper that takes the quote from the file itself: it finds the line that holds an anchor and
   stores the stripped line, or a 240-character window of it around the anchor; an anchor that is missing, ambiguous
   or far from the expected line stops the batch; `.env` and `key.md` are refused as evidence files. No quote was typed.
3. **Ids** were formed from the originals: a `sym:` only for a definition found in the file, a `sec:` only for a heading
   the program finds, a tool id only for a registered tool name. Ids of other blocks (R's 23 product patterns and 31
   tools, L's 12 tools, W's keys and externals) were taken from their `nodes.jsonl`: every end of my edges is a program
   node (`file` 80, `sym` 242, `sec` 51, `dir` 2) or is declared by A, L, R or W; none by nobody (script over the five
   `nodes.jsonl`).
4. **Candidates** of the build were reconciled until none was open: an edge where the occurrence is a relation, a
   dismissal with what it is otherwise.
5. **Self-checks**, section 7.

## 4. Decisions, each with the condition checked

1. **No sets, no local-only files.** Condition: the untracked listing above is empty; the ignored entries are runtime
   data and caches, not parts of the system (`.gitignore:64` `/cases/`). Nothing in the block is a homogeneous bulk.
2. **The case folder is described from the code and `agent/case_mcp_spec.md`, never from the folder.** One pattern per
   kind of file with the fixed placeholders; a folder pattern where the code takes the folder as a whole
   (`pat:cases/<case>/`, `report/<run>/`, `report/<run>/sections/`, `log/reviewed/<node>/`).
3. **Products of a run are R's patterns**, used under R's ids. The two files that code of block A writes into the
   products folder (`index/records.sqlite` by `read_index.py`, `update.json` by `impact.py`) are A's patterns.
4. **14 `mcp` nodes**: the 13 servers of `.mcp.json` (5 modules) and `tax-files`, which exists only in the Codex
   configuration written per call (`agent/tools/codex_adapter.py:127` `for server in (*SERVERS[role], "tax-files"):`).
   On the Codex path every mounted server is also `served_by` the wrapper `agent/tools/codex_mcp.py`, which runs the
   `.mcp.json` definition in process (line 162 `runpy.run_path(...)`): hence 24 `served_by` and 4 dynamic `imports`.
5. **Three agents, no `agent:polish`.** Condition: `agent/tools/make_agents.py:19` (`SPECS`, "2026-11-06: no polish
   agent") and `agent/tools/harness.py:8` (`ROLES`, "no polish role"). The polish identity's two servers stay `mcp`
   nodes without `uses`; its tools stay `mcptool` nodes, because the code still registers them (`case_server.py:1777`).
6. **One flow for both executors.** `orchestrate_codex.py` imports `orchestrate` and replaces three of its functions at
   run time (line 63 `orch.claude_env, orch.call_agent, orch.log_row = claude_env, call, log_row`), so the graph has one
   set of flow nodes: the six LangGraph nodes of `build_graph` (`orchestrate.py:926-937`), the legal lane (runs inside
   `review_draft`, not a LangGraph node) and the command-line front loop of `orchestrate_codex.py`. `flows_to` = the 12
   pairs of the table `LEGAL` (lines 104-111) plus front loop → dispatch, each with its condition. Which executor and
   model a node gets is `configures` from `agent/harness.json`.
7. **`prompted_by`** (22): the spec section that holds the prompt block (front §8, analysis §8, review §7), the
   generated definitions, the two generators (they add text of their own: the saving rule, the Codex bridge) and the
   code that contributes task text (`orchestrate.py`, `orchestrate_codex.py`, `codex_adapter.py`).
8. **`generates` only where one code file writes the whole artefact**; a caller that triggers the write keeps a
   `writes` with a note (for `briefing.pdf`: generator `render_pdf.py`, `writes` from `Case.render_pdf` and
   `render_node`).
9. **`invokes` with `attrs.via`** for a launch that a configuration declares and the host performs (four edges: the two
   hooks of `.claude/settings.json`, the hook and the server wrapper of the Codex configuration). Condition: the type's
   own definition names "npm script", a launch through a configuration.
10. **A CSV or sqlite file is addressed by its `file:` node** (the supervisor's S27 confirms it).
11. **House rules**: 32 `conv` nodes for the standing rules the block's specs state (O12), 80 `governs`, 33 `checks`
    from the code that enforces them; 15 rules have no enforcing code that I found and carry no `checks`. Rules that W
    declared from `AGENTS.md` are not declared a second time (S17: `mirrors` in phase 2).
12. **Environment**: `env` nodes for the 12 keys the block's code reads. Keys the code only sets for a child process
    (`ANTHROPIC_*`, `CODEX_HOME`, `CLAUDE_CONFIG_DIR` and others) have no node yet: `writes → env` is S4, in force from
    the phase boundary. `.env` is W's `file:.env` (three `reads` from my code, cut edges); `.env.codex` is a pattern
    node and does not exist on this machine (`ls`).
13. **Roles worth a word**: `agent/tools/read_eval.py` is code and the generator of `agent/retrieval_eval.md` and
    `agent/retrieval_settings.json` (which `read_core.py:78` reads); `agent/polish_agent_spec.md` is a spec, superseded
    (`supersedes` from the orchestration spec's §13); `agent/orchestration_graph.mmd` is a generated document;
    `agent/备忘.md` is a memo.
14. **The English files are the masters.** Condition: each of the seven specs says so in its header ("is the master
    (since 2026-11-25)", lines 3 to 7), and `AGENTS.md:60` says the same. The seven `translates` edges are the
    program's (master → `.zh.md`, in the snapshot).

## 5. What the graph says about the block

- **Agents and what they are given** (`make_agents.py:19-30`; both executors take the same table:
  `codex_adapter.py:14, 127`, `codex_mcp.py:15, 94`). front: `tax-case-front`, `tax-read-front`, `tax-rule`,
  `tax-opt-front`, and `Bash` among the host tools; analysis: `tax-case-analysis`, `tax-read-analysis`, `tax-rule`,
  `tax-opt-calc`; review: `tax-case-review`, `tax-read-review`, `tax-rule`, `tax-opt-calc`; neither of the two has
  `Bash`. On Codex each also gets `tax-files`, and the shell and the image viewer are off
  (`codex_adapter.py:117`). 16 `uses`: 15 from the agents, one from `flow:orchestrate.run` to `tax-opt-front`.
  **No agent is given `tax-db`** (section 9).
- **Flow** (15 `runs`, 13 `flows_to`): `dispatch` decides from the case files alone → `review_intake` (review agent)
  → `run` (program: the optimizer through `mcp_call.py`, `tax-opt-front`) → `analysis` (analysis agent, repeated while
  the draft's self-check has problems) → `review_draft` (review agent, the legal lane beside it) → `render` (program:
  replacements, client copy, PDF) → delivered; a `REVISE` checklist returns to `analysis`, a failed check after render
  too. Entry points: `orchestrate.py run`, `orchestrate_codex.py run` (the web host starts one of them: W's edges from
  `apps/api/server.py::start_run`), `orchestrate_codex.py front|call`, `orchestrate.py front`.
- **Servers and tools**: `case_server.py` registers 25 tools by identity (44 `offers`: front 15, analysis 13, polish 9,
  review 7); `read_server.py` 8 tools for each of four identities (32 `offers`); `codex_files.py` 4. With the 60
  `offers` to R's and L's tools: 140. Every one of the 37 tools of the block reaches code through `exposes` and the
  program's `calls`, and from there data through `reads` and `writes` (script; `case_new` alone only writes).
- **Case files**: 74 patterns, 61 of them inside `cases/<case>/` (with R's 29 and W's 3 there are 93). The busiest,
  counting A's edges: `report/<run>/briefing.md` (9 writing and 16 reading), `intake/facts.json` (1 and 11),
  `rounds.json` (8 and 6).
  15 patterns have no reading code in any block: logs (`log/calls.jsonl`, `cases/_log/*.jsonl`,
  `log/word_counts.jsonl`, `log/codex-tools/…`, the `mcp-stderr` logs), three folders, `update.json`, `intake/prompt.md`
  and the four files written for an agent to read (three packs, the change file; proposal 5).
- **Report chain** (a directed walk over the curated edges finds it): products → `read_index.py`, `sections.py`,
  `panel.py` (frame, figures, skeleton) → the analysis agent's `write_block` → `blocks/<name>.<ext>` →
  `Case.after_block` → `briefing.md`, `panel.json` → review → `Case.client_copy` → `briefing.polished.md` →
  `render_pdf.py` (xelatex) → `briefing.pdf`.
- **Generated** (13 files, 26 patterns, one generator each): `make_agents.py` → `.claude/agents/*.md`,
  `.claude/agents.json`, `.claude/mcp/*.json`; `make_codex.py` → `.codex/agents/*.md`; `orchestrate.py` (`graph`) →
  `agent/orchestration_graph.mmd`; `read_eval.py` → two files; the patterns by `orchestrate.py`, `codex_adapter.py`,
  `law_index.py`, `read_index.py`, `doc_parse.py`, `pack.py`, `sections.py`, `panel.py`, `impact.py`, `reasons.py`,
  `render_pdf.py`.
- **Externals** (12): Claude Code CLI, Codex CLI, three model endpoints (Token Plan Anthropic-compatible and
  OpenAI-compatible, OpenAI API), three local models (BGE-M3, Qwen3-Reranker, Qwen3-VL), xelatex, `taskkill`,
  `tasklist`, the remote library on Supabase. 11 of the `env` and `ext` nodes are also declared by W (and one by L); the
  build merges them (charter §5).
- **Tests** (84 `tests`): `test_case_server.py` 30, `test_codex.py` 31, `test_orchestrate.py` 20, `read_eval.py` 3.

## 6. Files read

Source of this section: a parse of my own session transcript (every line of a file returned at least once by a read),
plus what I printed on the day of writing; not memory.

- **In full, 55 of the 72 files**: all 33 Python files of `agent/tools`; `agent/run_codex.ps1`; the seven English specs;
  `.codex/README.md`, `agent/备忘.md`, `agent/retrieval_eval.md`, `agent/orchestration_graph.mmd`; `.mcp.json`,
  `.claude/settings.json`, `agent/harness.json`, `agent/harness.gpt-luna.json`, `agent/retrieval_settings.json`,
  `agent/codex_model_catalog.json`, `agent/tools/report_limits.json`, `agent/tools/report_words.json`; the two schemas
  in `agent/schemas/`. Caveat: long lines (the specs, one line of the model catalog) were at times shown cut at 150 to
  330 characters; every quote used as evidence was matched by program against the whole line.
- **Not read line by line, compared instead, 10 files**: the generated definitions and configurations
  (`.claude/agents/*.md`, `.claude/agents.json`, `.claude/mcp/*.json`, `.codex/agents/*.md`). A read-only script built
  in memory what `make_agents.main` and `make_codex.generate` would write and compared it with the files: all ten equal.
- **Not read, 7 files**: the Chinese translations `agent/*_spec.zh.md`. A structural comparison only: each pair has the
  same number of headings, code fences and table rows (front 11/2/19, analysis 11/2/24, review 12/6/29, polish 11/2/5,
  case 12/4/60, orchestration 32/4/217, retrieval 30/2/132) and the same last commit date.
- **Outside the block**: `sysgraph/process/CHARTER.md`, `LEDGER.md`, the six schema files, `blocks/T/NOTES.md`,
  `blocks/R/NOTES.md`, `round-1/build/T.md`, `sysgraph/STATUS.md` (the snapshot's), `sysgraph/tools/build.py`,
  `sg_base.py`, `sg_cand.py`, `sg_curated.py`, `sg_universe.py`, `.gitignore` in full; `sysgraph/tools/query.py`,
  `sg_python.py`, `sg_text.py`, the reports of R, W
  and L, `database/tools/dbsource.py` in part; single lines of `apps/api/server.py`, `database/tools/build.py`,
  `optimization/optimization_mcp_spec.md`, `optimization/optimization_layer_spec.md`, `AGENTS.md` by `grep`; the other
  blocks' `nodes.jsonl` and `edges.jsonl` and the snapshot `sysgraph/out/edges.csv` by script.

## 7. Checks run and their results

| Check | Result |
|---|---|
| `build.py --check --block A --candidates` | 0 errors, 0 warnings, 0 open candidates, 0 unverified |
| My evidence check (every quote inside one line of its file, length, no secret file, ends declared) | 0 problems, 0 vague quotes (a quote found on more than 3 lines), 0 nodes without an edge |
| Symbol span (evidence of a `sym:` source inside the symbol's lines) | 38 outside, all `exposes` edges whose quote is the registration line in the server builder or `main`: intended |
| Section span (evidence of a `sec:` end inside that section) | 238 checked, 1 outside: a `supersedes` edge, whose quote is in the superseding section and not in the superseded one, intended |
| Generated files against their generators | all ten equal |
| Directed walk of the charter's paths (below) | paths 1, 2 and 3 exist through block A; path 5 does not as worded (section 9) |
| `git status --short` | only `?? sysgraph/` |

The directed walk: my own script over all blocks' curated edges, the snapshot's mechanical `calls` and the step from a
symbol to its file; each step taken in the direction of the flow of control or data.

- Path 1: `api:POST /api/cases/{case_id}/messages` → `apps/api/server.py::send_message` → `start_run` →
  `cmd:agent/tools/orchestrate.py run` (or `orchestrate_codex.py run`, the default: W's two `invokes`) →
  `flow:orchestrate.dispatch`; `send_message` → `agent:front` → `mcp:tax-case-front` → `write_intake` →
  `Case.write_intake` → `pat:cases/<case>/intake/facts.json`.
- Path 2: `flow:orchestrate.run` → `mcp:tax-opt-front` → R's tool and code → `…/products/<run>/ranking.json`.
- Path 3: `agent:analysis` → `mcp:tax-case-analysis` → `write_block` → `Case.write_block` → `blocks/<name>.<ext>` →
  `Case.after_block` → `briefing.md` → `Case.client_copy` → `briefing.polished.md` → `render_pdf.py::main` → its file →
  `briefing.pdf`; and `flow:orchestrate.render` → `cmd:agent/tools/render_pdf.py` → the same file → the PDF.

## 8. Unverified, and the limits of what is delivered

- Nothing is marked `unverified`.
- **Nothing was run.** Behaviour (which node follows which, what a tool writes) is what the code says when read.
- **The translations were not read**; their `translates` edges are the program's, by file name.
- **An agent's own reads of case files are not edges.** On Claude Code the agents read with the host's Read, Glob and
  Grep under `guard_hook.py`; the graph shows that only as `conv:case-read-allowlist` governing the case folder and as
  the `tax-files` tools on Codex. Which identity may read which file lives in `agent/tools/access.py` (proposal 5).
- **A flow node has no edge to the function behind it** (only `attrs.impl`), so a walk from `flow:orchestrate.dispatch`
  reaches no code (proposal 1).
- The 23 names of `access.py` are dismissed, not modelled: they are path parts the allowlist compares.
- Seen item 11 below rests on an inference I could not test.

## 9. Open, and what I need from others

**For the supervisor: charter §9.1 path 5 does not exist as worded** ("the library build → `database/clause.csv` → the
`tax-db` MCP server → an agent"). No agent is given `tax-db`: `make_agents.SERVERS` (`agent/tools/make_agents.py:26-30`)
lists four servers per agent and `tax-db` is not among them; both executors use that table; `git grep "tax-db"` over
`.claude` and `.codex` finds nothing, over the code only `.mcp.json:3`, `agent/tools/mcp_call.py:7, 23` and the
library's own files. In the graph `mcp:tax-db` has `configures`, `served_by`, 12 `offers`, a test and its specs, and no
`uses`. `database/clause.csv` reaches the agents another way: through `tax-read-*` (`law_index.py` builds
`database/index/law.sqlite` from it, `read_core.py` serves that), in process through `case_server.py::Case._lib` (lines
1451-1457, which loads the `Library` of `database/tools/mcp_server.py`; the program has that import), through
`panel.py::clause_labels` and `sections.py::appendix_b` into the report, and on R's side through
`rule/tools/common.py::Library` (R's edges; whether a `tax-rule` tool returns clause text is R's to say). The path
needs an amendment like S26 before auditor AC tests it. A walk with `query.py path` would still join the two ends,
because it follows edges in either direction.

**Cut edges.** R: 159 to countersign; L: 34; W: 3. I owe 164 signatures (W 148, L 8, R 8) in phase 2.

**Phase 2, once the schema is amended.** S4: `writes → env` for the 10 assigning lines (`codex_mcp.py:91`;
`harness.py:58, 60, 65, 67`; `orchestrate.py:29, 157`; `orchestrate_codex.py:26, 30, 33`); the five `setdefault` lines
(`doc_parse.py:97`, `law_index.py:289`, `read_core.py:480`, `read_server.py:90`, `rerank.py:20`) are now eight `reads`
with a note. S15: the three `depends_on ext:supabase` may become `reads`. S16: the replacement at
`orchestrate_codex.py:63` as curated `calls` with `dynamic=yes`. S17: `mirrors` from my rules to W's house rules that
the specs restate. W asks whether its four `depends_on ext:huggingface` edges stand beside my `ext:bge-m3`,
`ext:qwen3-reranker`, `ext:qwen3-vl`: to settle with W.

**Harmonising.** My generators are `file:` nodes; R writes some `generates` from `cmd:` nodes. Both are allowed; one
convention would make `brief` read the same everywhere. For T or the supervisor to say.

## 10. Disclosures (charter §11, ruling S24)

Found by scanning my own transcript, not from memory.

- **Searches whose pathspec also covered tracked files of the closed folders** `database/raw/`, `text/`, `ocr/` (656
  tracked files there by `git ls-files`: txt 337, pdf 154, html 114, do 12, json 11, rtf 9, xml 7, htm 7, aspx 3, xls 1,
  doc 1). Seven `git grep` commands: two with `-- . ':!sysgraph'` (for `gpt-luna|HARNESS_CONFIG|harness\.json` and for
  `test_codex`) searched all of them; five with a `'*.json'` glob (for `TAX_HARNESS` twice, `TAX_NODE` twice,
  `law_index`) searched the 11 JSON files. All read-only; the output held no line from those folders and nothing from
  them was used. Later searches named explicit paths.
- **Names only**: `git status --short --ignored` on the block's paths and `ls -d` / `ls -ld` on `.codex/runtime`,
  `.codex/claude-runtime`, `cases`, `agent/tools/__pycache__`, `agent/tools/.pytest_cache` (existence and date of the
  folder, contents not listed); two `find … -name "*.pyc" -newer …` under `agent/` to confirm that no bytecode was
  written (they walk the two cache folders; both printed nothing). A scan of all my tool results finds no line that
  lists a file of `cases/`, `.codex/runtime/` or the library's bulk folders.
- **Project code imported**: only `make_agents` and `make_codex`, at module level, for the comparison of section 6;
  `main()` and `generate()` were not called, `PYTHONDONTWRITEBYTECODE=1` was set, `git status` did not change.
- `.env`, `key.md` and `.env.codex` (absent) were not opened. No orchestrator, agent, test, optimizer, model or network
  call. The MCP servers and agent types that the session offered were not used. Nothing outside `sysgraph/blocks/A/`,
  this file and my scratch folder was written; no file of another block or of the tools was changed.

## Seen in the system

By reading only; nothing was run to confirm. Items 1, 9 and 10 concern what the system does; item 4 is stale text
inside a prompt; item 11 is unverified; the rest is drift between documents, configuration and code.

1. **A case delivered by the current flow is not recognised as a delivered edition.** `impact.baseline`
   (`agent/tools/impact.py:64-73`) takes as the last delivered edition an earlier round whose
   `report/<run>/review_final.md` ends with the line `DELIVERABLE` (line 71). That file is the checklist of the final
   comparison, removed on 2026-11-06 (`agent/tools/case_server.py:35` "the polish stage, removed 2026-11-06 (old cases
   only)"; `agent/review_agent_spec.md:25`). Its only writer is `write_review(which="final")`
   (`case_server.py:45, 1133`), which no node asks for (`orchestrate.py`: `TASKS` 56-61, `LANES` 72, `LEGAL` 104-111;
   `git grep review_final` over `agent/tools` and `apps/api`). `Case.status` meanwhile derives `delivered` from
   `briefing.pdf` (`case_server.py:430-434`; `agent/orchestration_cli_spec.md:428`). Consequences in the callers:
   `orchestrate.preview` answers "no delivered report yet" (1007-1008), so the web host's preview relay
   (`apps/api/server.py:836`) gets no card; `impact.impact` returns level `full`, "no
   delivered edition to revise" (`impact.py:274, 284-285`); `light_intake` returns None (`orchestrate.py:465`);
   `pack.build` and `sectioned_analysis` get no last edition, so `panel.copy_baseline` is not reached (`pack.py:100-104`,
   `orchestrate.py:321`). So the preview card and the revised edition of spec §9 cannot start for a case delivered since
   2026-11-06, while spec §17 (line 480) expects a revised edition to start from the last edition's blocks.
   `test_orchestrate.py` has no line on impact, preview or baseline. Also: the comparison is exact, where `verdict_of`
   (`case_server.py:93-101`) accepts a line that ends with the token; and `impact.SPECS` (`impact.py:11, 93`) still
   hashes `agent/polish_agent_spec.md` into the spec signature.
2. **Leftovers of the removed stage and unused servers in the configuration.** `.mcp.json` configures
   `tax-case-polish` (line 75), `tax-read-polish` (137), `tax-db` (3) and `tax-opt` (39), which no agent is given.
   `agent/harness.json:18, 20, 21` and `agent/harness.gpt-luna.json:9, 11, 12` carry `review_final`,
   `review_final_legal`, `polish`. `agent/tools/mcp_call.py:7` lists eight servers and its `build()` (22-40) knows
   neither `tax-read-*` nor `tax-opt-calc`. `agent/tools/read_server.py:74` names a `review_final` node. The polish
   tools are still registered (`case_server.py:1777-1791`).
3. **`agent/orchestration_graph.mmd` is stale**: it shows `polish` and `review_final` (lines 13-14, 21-40) and no
   `render`, though `orchestrate.py graph` would rewrite it (`orchestrate.py:1036-1038`).
4. **Stale text reaches the front agent on both executors.** The prompt block of `agent/front_agent_spec.md` (lines
   102-136) says on lines 115, 116 and 121 that the run includes polish and that the client gets "the polished report"
   ("you → review → optimization layer → analysis → review → polish → review → client"); the generated
   `.claude/agents/front.md` (lines 21, 22, 27) and `.codex/agents/front.md` (27, 28, 33) carry it.
5. **The specs are layered histories and their older layers were not rewritten.** `agent/case_mcp_spec.md`: §2 to §4
   still describe polish, `POLISHABLE` and `review_final.md` (lines 32, 46-49, 66, 101-103); line 131 has review read
   `log/calls.jsonl`, against lines 82 and 191; §7 line 146 gives every agent `tax-db`, analysis and review `tax-opt`
   and names a polish agent, and its JSON block (150-161) lists eight servers, without `tax-read-*` and
   `tax-opt-calc`; line 183 ("open to the analysis identity") against line 193 ("refused for the analysis identity";
   the code: `case_server.py:1061`). `agent/front_agent_spec.md:9, 71` (polish in the round). `tax-db` and `tax-opt` in
   §4 of the front spec (line 52) and of the review spec (78), `tax-db` in §4 of the analysis spec (71).
   `agent/orchestration_cli_spec.md` §2 and
   §3 (lines 25, 35-36, 44, 55, 65, 69, 108, 142-143) against its §13. `agent/retrieval_spec.md:52, 178, 181`.
6. **`agent/retrieval_spec.md:49`** says the law index is built "at the end of database/tools/build.py" into
   `index.sqlite` (also line 243). The code writes `database/index/law.sqlite` (`agent/tools/law_index.py:200`) from
   its own command or on first use (`agent/tools/read_core.py:137-145`); `database/tools/build.py` holds none of
   `law_index`, `agent/tools`, `database/index`, `index.sqlite`, `law.sqlite` (`grep -c`: 0 each).
7. **`.codex/README.md` contradicts itself**: line 6 "The web host starts on this harness unless `TAX_HARNESS=claude`"
   (the code agrees: `apps/api/server.py:42`), lines 111-112 "The existing web host still launches its original Claude
   entry point". Line 49 uses `--node review_final=…`.
8. **`agent/polish_agent_spec.md:41, 88`** name `agent/templates/flowchart.example.json`; `agent/templates/` does not
   exist (`ls`, `git ls-files`).
9. **A test leaves a case among the client cases.** `agent/tools/test_codex.py`,
   `NativeTests.test_stdio_role_write_and_read_denial` (lines 139-192), creates `CASE-CODEX-NATIVE-<hex>` with
   `case_new` through `codex_mcp.py`, which works in the project's own `cases/` (`codex_mcp.py:154`
   `os.chdir(PROJECT)`, the `.mcp.json` argument `--root cases`, the log folder of line 120, the stderr log of line
   97). The class has no tearDown, addCleanup or rmtree; line 192 prints "Native temporary case:". Each run leaves a
   case folder and logs under `.codex/runtime/<case>/`. `cases/` was not inspected.
10. **The per-node read rules hold only on the Codex path.** `TAX_NODE` is set only by `agent/tools/codex_mcp.py:91`
    (and by hand in `test_case_server.py:266, 277`). On the Claude path `claude_env` (`orchestrate.py:155-161`) sets
    none and `guard_hook.py:83` calls `access.denied(agent, rel, cases_root)` without a node, so the two review lanes
    are not told apart (`access.py:41-48`: "a review without a known node is any review lane") and the legal lane
    writes its bugs into the main lane's file (`case_server.py:1321`). `access.py:5-6` and the case spec (line 191) say
    the node comes from the Codex server wrapper; neither says what then holds on the Claude path.
11. **Two readers bypass the remote library switch.** `sections.py:684-685` (`appendix_b`) and `panel.py:969-975`
    (`clause_labels`) open `database/doc.csv` and `clause.csv` from the folder, not through `dbsource` as
    `read_core.py:150` and `law_index.py:61-62` do. Whether it matters with `tax_db=supabase` is unverified: it depends
    on whether the folder then holds current tables.
12. **`orchestrate.SECTIONED = False`** (`orchestrate.py:83`, used at 812): the drafting in parts of spec §10 is off;
    `write_section` and `edit_section` stay registered (`case_server.py:1761, 1768`).
13. **A safeguard two specs name does not exist.** `optimization/optimization_mcp_spec.md:57` and
    `agent/case_mcp_spec.md:146` say `Bash(*optimize.py run*)` is on a deny list of analysis and review "as a second
    safeguard" and that both mount `tax-opt`. They mount `tax-opt-calc` (`make_agents.py:28-29`) and have no `Bash`
    (lines 23-24); no deny list exists: `git grep -i "deny\|disallow\|permission"` over the generators, the
    orchestrators, the adapter, the hooks, `.claude/` and `.codex/agents` finds only the hooks' own answers, and
    `.claude/settings.json` holds `hooks` only.
14. **Tracked configurations are bound to one machine**: the 13 servers of `.mcp.json`, the three `.claude/mcp/*.json`,
    the hooks of `.claude/settings.json` name `C:/Coding/Anaconda/envs/tax/python.exe` (`grep -c`: 13, 4 each, 2), and
    so does the front agent's prompt (`agent/front_agent_spec.md:115`, hence the three generated front definitions).
    The Codex path uses `sys.executable` for the servers (`codex_adapter.py:129`).
15. **`agent/备忘.md:35`** "Codex 集成已删" (a memo line of 2026-11-01, overtaken on 2026-11-07).
16. **`harness.openai_key`** (`harness.py:46-50`) needs `OPENAI_API_KEY` or `.env.codex`; only a harness file without
    `provider.key_from` reaches it (`agent/harness.gpt-luna.json`), and `.env.codex` is absent here. An observation.
17. **Logs that no code reads**: `cases/<case>/log/calls.jsonl`, `cases/_log/calls.jsonl`, `cases/_log/read.jsonl`,
    `log/word_counts.jsonl`, `log/codex-tools/…` (no `reads` edge in any block). They may be meant for people.
18. **On items others reported.** W's `HF_HUB_OFFLINE` item: confirmed, and two more places set it:
    `read_server.py:89-90` (setdefault) and `harness.py:58` (always 1 for a child process). R's item on the `card`
    subcommand (`agent/orchestration_cli_spec.md:234`): that line is the design of 2026-11-02, and the same spec records
    the difference at line 358 ("It comes from `agent/tools/impact.py`"); line 352 still lists the subcommand among the
    files to change. T's unresolved citation `agent/tools/test_case_server.py:97` (`§4.7a`) is a section of
    `optimization/optimization_layer_spec.md` (line 295), in a file whose header names the case spec.
19. **Ignored caches in the block**, for the cleaning at the boundary: `agent/tools/__pycache__/` (folder dated
    2026-12-20) and `agent/tools/.pytest_cache/` (2026-11-03). Not opened.

## Schema proposals

The same five as in `sysgraph/blocks/A/NOTES.md`.

1. **`exposes` may end on `flow`**: the code behind a flow node. Why: a walk from a flow node reaches no code and no
   data; today the tie is only `attrs.impl`, which no query follows. Examples, `agent/tools/orchestrate.py`: line 929
   `g.add_node("dispatch", dispatch_node)`, 930 `g.add_node("run", run_node)`, 931 `g.add_node("render", render_node)`.
2. **Containment among `pat` nodes by path prefix**, written by the program, with the folder rule of S18. Why: an edge
   that ends on a folder pattern does not reach the patterns inside it. Examples: `pat:cases/<case>/` holds 93 declared
   patterns (A 61, R 29, W 3) and carries three `governs` (two of A, W's `conv:cases-never-committed`);
   `agent/tools/sections.py:167` `cb = jload(sub / "brief.json")` reads inside R's `conduct/<name>/`;
   `agent/tools/orchestrate.py:435` writes `documents.txt` inside `log/reviewed/<node>/`.
3. **`tests` may end on `pat`**, with `fixture=yes`: a test builds a stand-in of a runtime file and must follow its
   format when the format changes. Why: nine dismissed fixtures, four of them R's products, leave no trace in the graph.
   Examples: `agent/tools/test_case_server.py:99` `(prev / "brief.json").write_text(`, line 144
   `(pd / "ranking.json").write_text(`; `agent/tools/test_orchestrate.py:88` `(products / "version.json").write_text(`.
4. **To confirm: `documents` from code.** 27 of my `documents` edges leave `agent/tools/read_core.py` (17 of them end
   on R's products): its table `WHAT` (from line 33) is the description of each case file that the `map` tool returns to
   an agent, e.g. line 34 `"intake/facts.json": "facts recorded by the front agent (the optimizer's input format)"`,
   44 `"brief.json"`, 45 `"ranking.json": "every candidate's rank"`. A changed product makes the description wrong, which
   is what `documents` is for; but the source is code. If the type is meant for documents only, I drop the 27.
5. **`reads` may start at an `agent`**: a case file the agent reads itself, under the allowlist. Why: 15 of my 74
   patterns have no reading code in any block, and four of them are written for an agent (three packs, the change
   file), so "who reads this case file" has no answer for them. Examples, `agent/tools/access.py`: line 132
   `return None if len(rest) == 1 or rest[1] in packs_of(agent, node) else no` (the node's own pack), line 143
   `re.fullmatch(r"review_changes-[\w-]+\.md", p[1])` (review reads the change file), line 126
   `return None if rest == ["briefing.polished.md"] else no` (the front agent reads the client copy).

## Cache hygiene

My scratch folder (`…\scratchpad\sysgraph\A\`: the helper, 15 batch scripts, the check scripts and their outputs, 42
files) is deleted at the end of this phase; the supervisor's file one level up is not mine and stays. Python ran with
`PYTHONDONTWRITEBYTECODE=1` throughout; there is no `__pycache__` under `sysgraph/`; `git status --short` shows only
`?? sysgraph/`.

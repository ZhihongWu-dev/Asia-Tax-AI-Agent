> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder A, round 1, phase 2 (CONVERT)". It records the state of the graph and the repository on 2026-12-25, the day
> it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 |
> MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current
> instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder A, round 1, phase 2 (CONVERT)

2026-12-25. Repository `Asia-Tax-AI-Agent`, branch `ui-shell`, HEAD `6231c76` (`git rev-parse`, `git branch
--show-current`, 10:22 and 10:40). Block A: `agent/`, `.claude/`, `.codex/`, `.mcp.json`, the case folder `cases/`.

Rule 2 as applied here: every line quoted below was opened in this phase; my phase 1 report, the notes, T's tables and
the build's lists were leads. A number is followed by what it counts and where it comes from. Nothing was run but the
sysgraph tools and read-only scripts; what the system does is stated from reading its code.

## 1. Delivered

- `sysgraph/blocks/A/nodes.jsonl` 238 rows (phase 1: 221), `edges.jsonl` 1,745 (1,361), `dismissed.jsonl` 73 (79),
  `file_attrs.jsonl` 72 (unchanged), `NOTES.md` rewritten, 60 lines. No `sets.jsonl`, no `local_files.jsonl`.
- This report. No other file was written; nothing outside `sysgraph/blocks/A/` and this file was touched.
- Done criterion: `python sysgraph/tools/build.py --check --block A --candidates`, last run 10:58, after the last edit
  of the sources (10:50) and of `NOTES.md` (10:58, one figure): block A errors 0, warnings 0, open candidates 0,
  unverified 0, 206 cut edges of other blocks to countersign (phase 3). The whole graph at that minute: `nodes=5366
  edges=23771 errors=52 warnings=0 open_candidates=64 uncountersigned=762 unverified=0 hash=8f7ac6621e973e14` (the 52
  errors and 64 candidates are block T's; the hash moves while the others write: 10:50 gave 23,752 edges and
  `75068c3d713defff`).

## 2. Counts

Definition: rows of the JSON Lines files of `sysgraph/blocks/A/`, counted by a script after the last edit; the phase 1
figures are those of `process/round-1/construct/A.md` §2.

| Type | Phase 1 | Now | | Type | Phase 1 | Now |
|---|---|---|---|---|---|---|
| `reads` | 366 | 419 | | `configures` | 34 | 62 |
| `specifies` | 221 | 221 | | `generates` | 39 | 39 |
| `writes` | 116 | 187 | | `checks` | 33 | 33 |
| `offers` | 140 | 140 | | `served_by` | 24 | 24 |
| `calls` | 0 | 105 | | `prompted_by` | 22 | 22 |
| `governs` | 80 | 103 | | `invokes` | 19 | 19 |
| `documents` | 52 | 85 | | `runs` | 15 | 16 |
| `tests` | 84 | 84 | | `uses` | 16 | 16 |
| `exposes` | 66 | 75 | | `flows_to` | 13 | 12 |
| `mirrors` | 0 | 65 | | `depends_on` | 14 | 11 |
| `imports` | 4 | 4 | | `supersedes` | 3 | 3 |

- **Edges 1,745** (+384). By source kind: `sym` 805, `sec` 274, `file` 239, `mcp` 164, `conv` 120, `agent` 87, `env` 28,
  `flow` 21, `cmd` 7. By destination kind: `pat` 628, `file` 259, `mcptool` 253, `sym` 179, `env` 76, `agent` 71,
  `cmd` 62, `flow` 58, `mcp` 58, `conv` 43, `ext` 35, `sec` 18, `dir` 5.
- **Nodes 238** (+17): `pat` 74 (26 generated), `mcptool` 37, `conv` 37 (+5), `cmd` 29, `env` 24 (+12), `mcp` 14,
  `ext` 12, `flow` 8, `agent` 3.
- **Dismissals 73**: list `data` 68 (was 79: eleven fixtures became `mirrors`), `env` 3, `stale` 2.
- **Evidence**: 3,225 quotes (415 on nodes, 2,810 on edges) from 58 files, eight of them outside the block (`AGENTS.md`,
  `README.md`, `goals.en.md`, `apps/api/server.py`, `database/jurisdiction.csv`, the three `mcp_server.py`); 1,047 edges
  carry a note; status `verified` on all 1,983 rows.
- **Cut edges** (test build of 10:54 in my scratch folder, hash `8f7ac6621e973e14`; rows of its `cut.csv` by the
  columns `writer` and `signers`; its `STATUS.md` prints the same figures). Written by A: 240, to R 172, L 40, W 28; by
  type `reads` 117, `offers` 60, `mirrors` 32, `documents` 19, `served_by` 5, `calls` 5, `imports` 2. Written by others
  on my nodes: 206 (W 177, R 16, L 13); the build of 10:40 had 203 (W 174): W's count rose by three while I worked.

## 3. What was converted

**1. S4, the 30 candidates `env:<file>:<NAME>:set`.** 37 `writes` edges from the symbol that sets a key to the `env`
node, over 19 keys; 12 `env` nodes are new. The three computed keys are dismissed, each reason naming the keys:
`codex_mcp.py:99-101` (a class by prefix: `OPENAI_`, `ANTHROPIC_`, `QWEN_`), `harness.py:65` (the name the harness file
gives: `QWEN_API_KEY` at `agent/harness.json:5`, else `OPENAI_API_KEY`), `orchestrate_codex.py:26-28` (seven literal
keys). The 19 `reads` on keys stay, the `setdefault` lines among them (a `setdefault` reads and may write: both edges).
New in addition: 28 `configures` from a key to the agents whose CLI it sets up, with the attribute `harness`
(`claude` or `codex`), so that a key the code only sets is tied to what it changes.

**2. S15.** No `depends_on ext:supabase` is left; four `reads ext:supabase` stand where the code reads the store:
`orchestrate.library_stamp`, `law_index.read_csv`, `law_index.fingerprint`, `read_core.Reader.lib`.

**3. S16 and charter §7 (last paragraph): 105 `calls` with `dynamic=yes`.**
- 8 for the three functions `orchestrate_codex.py:63` replaces (`orch.claude_env, orch.call_agent, orch.log_row =
  claude_env, call, log_row`): their six callers in `orchestrate.py` call into `install`, and `install` calls the two
  originals it keeps (`:18-19`).
- 7 from `codex_adapter.py` through the `orch` module it is handed (phase 2 start), 1 from `orchestrate_codex.front`
  to `install` (the function `main` hands it, `:119-121`, called at `:87`).
- 84 found late in this phase, when I asked the test build whether the extractor sees the calls my "through" edges
  rest on. It does not: it types a receiver that is a module, a class, `self` or a local built from a class
  (`sysgraph/tools/sg_python.py:618-651`), not what a function returns as a module or keeps in a table. Receivers, each
  read in the code: `form()` → module `report_form` (`case_server.py:315-320`); `Case.sections_mod()` → `sections`
  (`:792-796`); `Case.panel_mod()` → `panel` (`:798-802`); `orchestrate.case()` → a `Case` (`orchestrate.py:367-369`);
  `imp()` → `impact` (`:305-308`); `secs()` → `sections` (`:311-314`); `orch.case()`; the `reader` handed to `pack.build`
  (`read_core.py:909`), to `pack.inventory` (`orchestrate.py:625, 629`), to three functions of `read_eval.py` (`:199,
  207-215`); `r` in `reasons.build` (`:218`); `super()` in the reader subclass of `codex_mcp.py:134-151`; the `Case`
  objects of `test_orchestrate.py:39`; `read_core.dbsource.Remote().meta()` (`orchestrate.py:968`, one cut edge to L).
  A script derived the 91 call sites (84 caller and callee pairs) by `ast` from these receivers, never from a name
  alone, kept only targets that are symbols of the graph and pairs the graph did not hold, and took each quote from the
  call line; every note says what the receiver is and where the callee is defined.
- 1 for the class `codex_mcp.py:153` replaces (`read_core.Reader = BoundReader`): `read_server.build_server` (`:25`)
  then makes that class; attribute `when`: the server is started through `codex_mcp.py`.
- 4 to block R: the run step names the optimizer's tools as literals, `optimizer_tool("validate_input", …)`
  (`orchestrate.py:574`), `"run"` (`:577`, and `:1019` in `preview`), `"diff"` (`:594`); `optimizer_tool` starts
  `mcp_call.py tax-opt-front <tool>` in its own process (`:499`), which calls the tool by name (`mcp_call.py`, `r =
  await s.call_tool(tool, args)`); the code behind the three tools is `State.validate_input`, `State.run`, `State.diff`
  (`optimization/tools/mcp_server.py:354, 344, 349`). See decision D6.

**4. S29, S33, S31, S32.** 9 `exposes` from the function behind a flow node to the node (`dispatch_node`, `run_node`,
`render_node`, `agent_node` for the three agent nodes and the lane, `lane_prepare`, `orchestrate_codex.front`). 50
`reads` from an agent to a case file it reads itself (front 12, analysis 15, review 23; 6 of them on R's product
patterns), each resting on the allowlist line that admits the file and on the prompt or task that names it. 15 `mirrors`
from a test to the pattern whose stand-in it builds (4 of them R's products). The 27 `documents` edges from
`read_core.py` stay (its `WHAT` table describes each case file for the `map` tool). 39 symbol-level `writes` were added
beside the file-level `generates`, so a walk passes the writing function (S34: both forms stand).

**5. S17 and O13: 50 `mirrors` besides the tests' 15.**
- 10 to W's house rules, from five new `conv` nodes of mine and three existing ones: the agent definitions are not
  edited by hand (`make_agents.py:79`, `.codex/README.md:124-125`); the English spec is the master (line 3 of the seven
  specs); the agent layer writes English and quotes originals; nothing from Baidu (`retrieval_spec.md:149, 274`); no
  "verified true", no scores (`analysis_agent_spec.md:91`, `review_agent_spec.md:54`, `retrieval_spec.md:30, 256`); the
  front does not verify documents (`front_agent_spec.md:78-79`); a key lives only in the child environment
  (`orchestration_cli_spec.md:128`, `.codex/README.md:78`). The five new rules carry 23 `governs`.
- 13 to sections of `goals.en.md`: W's goal items are `req` nodes, which `mirrors` cannot reach (proposal 2), so §14 of
  the retrieval spec, §9.13 of the orchestration spec and six rules are joined to the section that holds the item.
- 5 lists of jurisdictions (`sections.py:24-25`, `read_index.py:68-69`, three agent specs) to
  `file:database/jurisdiction.csv` (cut, L).
- 22 values and lists copied by hand inside the block. T's lead is confirmed: `orchestrate_codex.py:27-28` copies seven
  of the eight keys `orchestrate.py:157-159` sets; the eighth, `LANGSMITH_TRACING`, comes from `harness.py:58`. Others:
  the identities and file names of `access.py`, `guard_hook.py`, `log_hook.py` against `case_server.py`; `harness.ROLES`
  against `make_agents.SPECS`; the node labels of `harness.json` and `access.py` against `orchestrate.py`; the verdict and
  return words of `schemas/review_reply.json` against `case_server.py`; `mcp_call.build` against `.mcp.json`; the tool
  names of `make_codex.py` and `codex_adapter.tool_names` against `codex_files.py`; the interpreter path of
  `.claude/settings.json` and of the front prompt against `.mcp.json`; `harness.gpt-luna.json` against `harness.json`.
- 31 `documents` from spec sections to keys and externals, because `specifies` cannot end there (S20).

**6. S43, `flow:orchestrate_codex.front`.** It is the front loop of the terminal, not a node of the flow.
`orchestrate_codex.py:67-101`: `front(case_id, message, call)` reads the client's lines (`input("Client> ")`, `:76`),
records each (`orch.case().client_said`, `:81`), calls the front agent (`:87`) and, when the reply holds
`[[START_RUN]]`, runs the orchestration itself (`orch.run_case(case_id)`, `:93`) and has the front explain the result
(`:94`). It is reached only by the command `orchestrate_codex.py front` (`main`, `:120-121`); the web host starts the
front agent itself (`apps/api/server.py:773`), so no walk from an endpoint reaches the node, and that is true. In the
sources: `cmd:agent/tools/orchestrate_codex.py front --runs--> flow:orchestrate_codex.front`, `exposes` from the
function, and from the node `runs` to `agent:front` and, with the condition, to `flow:orchestrate.dispatch` (a start, so
`runs` and no longer `flows_to`: 13 → 12, 15 → 16). The label says what it is.

**7.** For W: §7 below. **8.** The legs: §5 below.

**Removed (6).** A test walk printed `law.sqlite → pack.build → frame.md → agent:analysis`, though the provisions go
into the pack and not into the frame. The cause was mine: phase 1 gave a caller the write of its callee with the call
line as the only evidence. Removed where the mechanical layer resolves the call exactly, the callee holds the same edge
and the caller hands over no content: `pack.build` → `frame.md`, `panel.json`, the blocks; `index_products` →
`records.sqlite` and its read of R's products folder (one cut edge less); `index_case` → `case.sqlite`. The same query
now prints the true chain through the pack (§5).

## 4. Decisions, each with the condition checked

- **D1. No `configures` for `env:ANTHROPIC_API_KEY` and `env:PYTHONIOENCODING`.** Checked: the first is removed from
  the child environment (`orchestrate.py:160` `env.pop("ANTHROPIC_API_KEY", None)`), the second is read by the Python of
  processes the CLIs start, which no repository line shows. Both stay "set by the code".
- **D2. No `mirrors` to W's `conv:law-content-is-not-code`.** Checked: my rule "agents report defects, never fix"
  binds the agents at run time, W's binds developers who would change a table to pass a test: not the same statement.
- **D3. No `mirrors` between `make_agents.py` and `.mcp.json`.** Checked: the generator reads the file (a `reads`
  edge), it copies nothing by hand.
- **D4. The other edges that put a callee's read or write on the caller stay.** Checked for those I examined (the
  `rounds.json` group of `Case`, `Case.part_check` and `report_check` → `log/word_counts.jsonl`, `lane_prepare` →
  `pack/legal_<name>.md`, `codex_hook.post`, `sectioned_analysis`, `Case.after_block`): the caller hands over the
  content or names the file, or its callee is reached only through one of the 84 calls above. I did not go through
  every such edge: a script over the test build counts 99 `reads` and `writes` of mine (55 and 44; 14 of them cut) that
  a direct callee of the same symbol also holds, an upper bound, since a caller may open the file itself as well. Each
  is true of the function, by its callee; whether a caller may repeat its callee's edge is a rule to set (§8).
- **D5. `S18`: no `dir` destination is needed.** Checked: `git grep` for `.glob(`, `.rglob(`, `iterdir()`, `os.walk(`,
  `listdir(`, `scandir(` in `agent/tools` (`git grep -n -F`: 33 lines in 12 files; my working log of the first pass
  said 35, which I cannot reproduce): every folder taken as a whole is a case or runtime folder that is a pattern
  already, or an install folder outside the repository.
- **D6. The four `calls` to R's `State.*` cross a process.** Checked: the tool name is a literal at the call; the
  process and the call by name are in my files; R's own `exposes` edges put `State.<name>` behind the tool. S16 reads
  "a call the extractor cannot see"; whether a call through a child process is one is the supervisor's to say
  (proposal 3). R countersigns or disputes; the `invokes` edge to `cmd:agent/tools/mcp_call.py` stands either way.
- **D7. `MCPServer.call_tool = guarded` (`codex_mcp.py:129`) is not a `calls` edge.** Checked: the method replaced
  belongs to the MCP library; its callers are not in the repository. The guard's effects are edges of `codex_mcp.main`.

## 5. The legs of charter §9.1 on my turf

`query.py --snapshot <test build> path … --flow | --carry`, asked on the build of 10:40 and again, leg by leg, on the
last one (10:54; the other blocks' edge files then dated W 10:53, L 10:51, R 10:32, and the check of 10:58 printed the
same hash): the same walks, steps and lines. Every evidence line below was opened. No leg lacked a direct edge.

**Path 1.**
- chat endpoint → front agent, flow, 2 steps: `api:POST /api/cases/{case_id}/messages` → `send_message`
  (`apps/api/server.py:762`) → `agent:front` (`:773`, W's cut edge).
- front agent → intake files, flow, 4 steps: `agent:front` → `mcp:tax-case-front` (`make_agents.py:27`) → tool
  `write_intake` (`case_server.py:1693`) → `Case.write_intake` (`:1717`) → `intake/facts.json` (`:622`). The carry walk of
  this leg is a detour through W's code, because `uses` and `offers` carry the other way: the flow walk is the mechanism.
- chat endpoint with a start, or run endpoint → orchestrator command, flow, 3 steps each: `send_message` →
  `start_run` (`:840`) and `resume_run` (`:914`) → `start_run` (`:919`) → `cmd:agent/tools/orchestrate_codex.py run`
  (`:491`, W's cut edge, attribute `when: TAX_HARNESS=codex (default)`).
- command → its flow, 1 step (`orchestrate_codex.py:127`); flow → analysis agent, 2 steps:
  `flow:orchestrate.dispatch` → `flow:orchestrate.analysis` (`orchestrate.py:735`, the condition on the edge) →
  `agent:analysis` (`:55`).

**Path 3.**
- products → analysis agent, flow and carry, 1 step: `agent:analysis --reads-->` `…/products/<run>/hops/<id>.json`
  (`analysis_agent_spec.md:21`, cut, R). The two prepared routes also hold: products → `sections.build_frame`
  (`sections.py:339`) → `frame.md` (`:526`) → agent (`analysis_agent_spec.md:124`); products index → `pack.build`
  (`pack.py:94`) → `pack/<node>.md` (`:235`) → agent (`:144` of the spec).
- analysis agent → report blocks, flow, 4 steps: `mcp:tax-case-analysis` (`make_agents.py:28`) → tool `edit_block`
  (`case_server.py:1740`) → `Case.edit_block` (`:1758`) → `blocks/<name>.<ext>` (`:844`).
- blocks → PDF renderer, flow, 4 steps: `Case.after_block` reads the block (`:852`) and builds `briefing.md` (`:851`),
  `Case.render_pdf` requires it (`:1074`) and starts `cmd:agent/tools/render_pdf.py` (`:1088`). The carry walk has 6
  steps and passes the client copy: `Case.client_copy` (`:1054-1055`) → `briefing.polished.md` → `render_pdf.main`
  (`render_pdf.py:361`). Both are the mechanism: `render_pdf` makes the client copy and hands that file to the renderer
  (`case_server.py:1082-1088`).
- renderer → PDF, flow, 2 steps: `render_pdf.main` (`render_pdf.py:352`) → `briefing.pdf` (`:374`). From the flow:
  `flow:orchestrate.render --runs--> cmd:agent/tools/render_pdf.py` (`orchestrate.py:909`).

**Path 5.**
- `database/clause.csv` → law index, flow, 1 step to `law_index.build` (`law_index.py:213`, cut, L) and 2 to
  `pat:database/index/law.sqlite` (`:200`).
- law index → `tax-read-*` servers: carry. The shortest, 3 steps, passes `Reader.map` (`read_core.py:252`, a test
  that the file exists) → tool `map` (`read_server.py:32`) → `mcp:tax-read-analysis` (`:28`). The substantive chain,
  asked with stations, holds step by step: `law.sqlite` → `Reader.law` (`:139`) → `Reader.law_search` (`:592`) →
  `Reader.search_one` (`:291`) → `Reader.search` (`:270`) → tool `search` (`read_server.py:41`) → server (`:34`). The
  flow walk of this leg is a 4-step detour (`exposes` and `offers` flow the other way): carry is the mechanism.
- server → agent, carry, 1 step: `agent:analysis --uses--> mcp:tax-read-analysis` (`make_agents.py:28`).

**Seen while asking, for R and T.**
1. `path flow:orchestrate.run …/products/<run>/index/records.sqlite --flow` ends with the folder rule: R's
   `State.evaluate --writes--> pat:cases/<case>/intake/products/<run>/` "applies to what it contains", so the graph says
   the optimizer writes my records index. The writer is `read_index.build_products` (`agent/tools/read_index.py:199`),
   and of `update.json` `impact.card` (`agent/tools/impact.py:173`). Two patterns of mine lie inside R's folder
   (proposal 4).
2. A walk through `uses` and `offers` passes whichever tool of the server comes first: the same query reaches the
   products through `evaluate`, which the run step does not call (it calls `validate_input`, `run`, `diff`).
3. Walks chain a function's read with its unrelated write (function granularity): the false chain of §3 was of that
   kind, and a large function such as `codex_mcp.main` or R's `build_server` will produce more.

## 6. Scope (S40)

No node of block A exists only for the cloud deployment or for accounts. Checked: `git grep -i` over `agent .codex
.claude .mcp.json` for cloud, render, sign-in, login, password, `site_url`, deploy, account: the hits are the login walls
of web sources in the prompts, the Codex CLI's `forced_login_method = "api"` (`codex_adapter.py:109`),
`.codex/README.md:92`, and `orchestration_cli_spec.md:195` ("one user, no real sign-in … it cannot sit on stateless
hosting"). The test build's `STATUS.md` binds no node of block A to a scope rule. Nothing was removed or dismissed
for scope; the leftovers of the polish stage are listed under "Seen in the system".

## 7. For W: `ext:huggingface` and my three model nodes

- `ext:bge-m3`, `ext:qwen3-reranker`, `ext:qwen3-vl` are model weights that my code loads and runs inside its own
  process: `read_core.py:480-483`, `law_index.py:285-296`, `rerank.py:17-25`, `doc_parse.py:92-105`. `ext:huggingface`
  is the hub the weights come from when the local cache lacks them (`requirements.txt:22`).
- At run time no loader calls the hub unless told to: each sets `HF_HUB_OFFLINE` to 1 when the environment holds no
  value (`doc_parse.py:97`, `rerank.py:20`, `read_core.py:480`, `law_index.py:289`, `read_server.py:89-90`), and
  `harness.py:58` sets it to 1 for every child of the Codex path without asking. So the download is a set-up step.
- The schema has no edge between two `ext` nodes. W's four `depends_on ext:huggingface` from the loader symbols
  (`ocr_engine`, `build_vectors`, `Reader.dense_law`, `_load`; attributes `when: set-up: the weights come from Hugging
  Face once, then the local cache is used` and `offline_default: HF_HUB_OFFLINE=1 (setdefault)`; read in
  `blocks/W/edges.jsonl` at 10:55) are the right form and stay W's: their first evidence is `requirements.txt:22`. I
  confirm the four sources and sign them in phase 3.
- Two additions. `doc_parse.py:19, 103-104` loads a fourth model, `Qwen/Qwen3-VL-2B-Instruct`, when the GPU lacks room;
  `requirements.txt:22` does not name it. And `HF_HUB_OFFLINE` stands in no document: `git grep -c` over `agent/*.md`,
  `.codex/README.md`, `README.md`, `AGENTS.md`, `requirements.txt`, `.env.example` gave no hit.

## 8. Open, and what I need from others

- **Phase 3, mine:** 206 cut edges of W (177), R (16), L (13) to countersign; the ring review of W; the mechanical
  review, where I shall file for T that the extractor cannot type a module or object a function returns (the 84 calls).
- **R:** countersign 172, new among them the 6 agent `reads` on product patterns, the 4 stand-ins of products in the
  tests, the 4 `calls` to `State.*` (D6); one cut edge is gone (`index_products --reads-->` the products folder). Decide
  with T on the folder rule over the two patterns of mine inside the products folder (§5, 1).
- **L:** countersign 40, new among them the five `mirrors` to `database/jurisdiction.csv` and `library_stamp --calls-->
  Remote.meta`. Note that `read_index.JUR` lacks `ae` (item 24 below).
- **W:** countersign 28: 10 `mirrors` to house rules, 13 to sections of `goals.en.md`, the `documents` onto
  `env:TAX_HARNESS`, three `reads` of `file:.env` from phase 1.
- **T:** §5 points 1 to 3; a quote that stands on several lines is shown at its first (I put a quote unique to the
  symbol first where it mattered, e.g. `preview`); if the extractor later resolves a call I curated, the pair will
  stand twice and I remove mine.
- **Supervisor:** D4 (may a caller repeat its callee's `reads` or `writes`: up to 99 edges of mine do) and D6 (is a
  tool call through a child process a `calls` edge).
- **Open in the sources:** `env:ANTHROPIC_API_KEY` and `env:PYTHONIOENCODING` have no reader in the repository (D1);
  ten more keys are read only by an external CLI (proposal 1). The tests' own calls into the case server through the MCP
  client are `tests` edges, not `calls`. Not read: the seven `.zh.md` translations.
- **Unverified:** nothing is marked `unverified`. Items 21 and 33 below say what the code shows and what was not run.

## 9. Files read in this phase

In part, at the lines cited in this report or in an edge: `agent/tools/` `access.py`, `case_server.py`,
`codex_adapter.py`, `codex_files.py`, `codex_mcp.py`, `doc_parse.py`, `harness.py`, `impact.py`, `law_index.py`,
`log_hook.py`, `make_agents.py`, `mcp_call.py`, `orchestrate.py`, `orchestrate_codex.py`, `pack.py`, `panel.py`,
`read_core.py`, `read_eval.py`, `read_index.py`, `read_server.py`, `reasons.py`, `render_pdf.py`, `rerank.py`,
`sections.py`, `test_codex.py`, `test_orchestrate.py`; the specs `analysis`, `front`, `review`, `polish`, `case_mcp`,
`orchestration_cli`, `retrieval`; `.codex/README.md`; `agent/harness.json`, `harness.gpt-luna.json`,
`codex_model_catalog.json`, `schemas/*.json`; of other blocks `AGENTS.md`, `README.md`, `goals.en.md`, `目标.md`
(headings), `requirements.txt`, `apps/api/server.py`, `database/jurisdiction.csv`, `optimization/tools/mcp_server.py`
(three lines). In full: `agent/tools/make_codex.py`. Of sysgraph: `CHARTER.md`, `LEDGER.md` (S1 to S51), the schema
tables, `blocks/T/NOTES.md`, `construct/T-1b.md` §4 and §5, `construct/A.md`, `construct/W.md` (two passages),
`tools/sg_python.py:618-662`, and by script the `nodes.jsonl` and `edges.jsonl` of W, R and L. Never opened: `.env`,
`key.md`, `cases/`, `.codex/runtime/`.

## 10. Checks run

- `build.py --check --block A --candidates`: after every batch. The last eight runs (the first at 10:22, the last at
  10:58) printed for A errors 0, warnings 0, open candidates 0, unverified 0, and cut edges to sign 190, 201, 203, 203,
  203, 203, 206, 206 (the others were writing). Earlier runs of the phase are in my working log only.
- A script recounted the rows of the four files after the last edit: every figure of §2 and of `NOTES.md` is from it.
- Test builds with `build.py --out <scratch>` (ten in all; the one of 10:40, hash `cdf9574a742c84cc`, gave the walks of
  §5 first; the one of 10:49 showed that the rewritten `NOTES.md` raises no defect; the last, 10:54, hash
  `8f7ac6621e973e14`, gave the cut counts of §2 and the same walks again), and on them `query.py --snapshot … path`,
  `neighbors`.
- A script compared my 84 pairs with the test build: none existed as an edge, every target is a `sym` node.
- A script looked where the build will show the first quote of each edge that starts at a symbol (it shows a quote at
  its first occurrence in the file). Of the 105 `calls`, three were shown outside the calling symbol; a quote that lies
  inside it now comes first. The 45 other cases are 42 `exposes`, whose evidence is the registration line by nature,
  and 3 `reads` that rest on a module constant or on the calling line.
- `git status --short`: `?? sysgraph/` only. No `__pycache__` under `sysgraph/`. The four JSON Lines files and
  `NOTES.md` have LF line ends and a final newline.

## 11. Disclosures (charter §11, S24)

- Searches: `git grep` with explicit paths (`agent/tools/*.py`, `agent/*.md`, single files, `agent .codex .claude
  .mcp.json`, `agent .claude .codex apps/api`). `.codex` as a pathspec covers tracked files only (`README.md`,
  `agents/*.md`), not `.codex/runtime/`. Two were broad: one with `agent .codex .claude .mcp.json apps README.md
  AGENTS.md '*.ps1' requirements.txt`, one with `agent apps/api .claude .codex '*.md'` (all tracked Markdown). Checked
  after the second: the closed folders hold no tracked `.md` (`git ls-files <folder> | grep -c "\.md$"`: 0 for
  `database/text`, `raw`, `ocr`, `samples`, `index`, `cases`, `.codex/runtime`, `export/out`); its hits lay in `agent/`
  and `deploy_guide.en.md`.
- `.env.example` was named in one `git grep -c` (key names only; no hit). `.env`, `key.md` were never named or opened.
- Other blocks' sources were read, not written. The session offered MCP tools, agent types and skills of the backup
  copy; none was used.

## Seen in the system

By reading only. Items 1 to 19 are in `construct/A.md`; these are new.

20. **A draft checklist can return the case to the front, who may not read it.** `case_server.py:131` accepts `RETURN:
    front` in any checklist and `:460-467` takes it from the draft checklists; `orchestrate.py:724-725` then stops with
    `need_front` and the checklist's path; the host passes that detail on (`apps/api/server.py:328-330`); the front
    prompt says "on need_front, read the checklist or problems in detail" (`front_agent_spec.md:115`). The allowlist
    gives the front one file of a report, `briefing.polished.md` (`access.py:125-126`), and `review_status` returns
    verdict, target, last line and path, no text (`case_server.py:595-597`).
21. **The analysis agent may not read its own blocks.** The revise task says they "are copied into
    report/{run_id}/blocks/" (`orchestrate.py:63-64`); under `report/<run>/` the allowlist admits `briefing.md`,
    `briefing.sources.json`, `impact.json`, `frame`, `sections`, `pack` and the checklists (`access.py:127-133`), not
    `blocks`; `edit_block` needs each old passage exactly once (`case_server.py:1757`, `panel.py:881-882`). The agent can
    take the passage from the rendered `briefing.md`; whether that always matches the raw block was not tried.
22. **The spec sends the agent to a folder the allowlist refuses.** `analysis_agent_spec.md:21`: "when a number needs
    tracing, read hops/, edges/"; `access.py:15, 93-94` refuses `edges` (and `index`) of the products.
23. **The front's pack moves out of the front's reach.** `pack.py:56` writes a pack under `report/<run>/pack/` once the
    round has a run; `access.py:125-126` refuses the front that folder, `:85` admits only `intake/index/pack/`.
24. **`read_index.JUR` has ten jurisdictions** (`read_index.py:68-69`, no `ae`), `sections.JUR` eleven
    (`sections.py:24-25`), as `database/jurisdiction.csv` (line 9: `ae`).
25. **`.codex/README.md`:** line 124 "Edit the authoritative Chinese" spec, against line 3 of the specs (English is the
    master since 2026-11-25); line 109 "Each call is fresh", against lines 135-141 (resume and fork); line 89 still
    speaks of polish.
26. **Stale statements on language:** `polish_agent_spec.md:9`, `orchestration_cli_spec.md:7`, `retrieval_spec.md:261`
    ("Specs in Chinese with an English copy").
27. **`orchestration_cli_spec.md:367`** (§9.13) quotes the old item 6 of goals §4.2 and argues for changing it;
    `goals.en.md:52` carries the amended item.
28. **More leftovers of polish in code:** `case_server.py:1819` (docstring, `review_final.md`), `codex_files.py:94` and
    `codex_adapter.py:113` (`role != "polish"`, `role == "polish"`), `case_server.py:131` (`RETURN: polish`).
29. **`update.json` has a writer and no reader:** `impact.py:173` writes it into the products folder; no code reads it
    (no `reads` edge in any block); `orchestration_cli_spec.md:217` places the card at
    `intake/preview/<run_id>/update.json`.
30. **Keys:** the copy of seven of eight gateway keys (§3, 5); `codex_mcp.py:99-101` removes `ANTHROPIC_*` keys that
    `harness.process_env` has already left out of a child's environment (`harness.py:57`).
31. **`render_pdf.py --preview`** (`:4, :17, :352`) is passed by no caller: `case_server.py:1088` and
    `test_case_server.py:356, 360` give two arguments.
32. **18 code files of the block have no test or check of their own** (the test build's list "Code without a test or
    check"): `run_codex.ps1`, `access.py`, `codex_hook.py`, `doc_parse.py`, `guard_hook.py`, `impact.py`, `law_index.py`,
    `make_agents.py`, `make_codex.py`, `mcp_call.py`, `pack.py`, `panel.py`, `read_eval.py`, `read_index.py`,
    `reasons.py`, `sections.py`, `textutil.py`, `words.py`. Checked: the three test files name none of them; they are
    exercised only through the case server and the orchestrator.
33. **The reader is bound to one case only under Codex.** "record belongs to another case" is raised by `BoundReader`
    (`codex_mcp.py:134-143`), put in place at `:153`; `read_server.py:91-96` takes no case. Whether another rule keeps an
    agent of the Claude path inside its case was not checked. Related to item 10 of phase 1.

## Schema proposals

In `blocks/A/NOTES.md`, each with three examples; in short:

1. A key that only an external program reads has no reader: `reads` cannot start at an `ext`, `configures` cannot end
   on one. Twelve keys of mine stand under "Environment keys without a reader".
2. `mirrors` cannot end on a `req` or a `table`: a goal item a spec restates is joined to the goals' section, a copied
   list of jurisdictions to the `file:` node.
3. A step that calls an MCP tool by its literal name has no edge to the tool: `uses` ends on `mcp` only. I wrote four
   `calls` to the code behind the tools (D6); a `uses` from a `sym` to an `mcptool` would say it directly.
4. The folder rule should stop at a pattern inside the folder that another block produces (§5, 1).

## Cache hygiene

Scratch folder `…\scratchpad\sysgraph\A\`: one helper, eleven batch and survey scripts, one JSON list and the test
builds; all deleted at the end of the phase, the folder left empty. Python ran with `PYTHONDONTWRITEBYTECODE=1`; no
`__pycache__` under `sysgraph/`. The ignored caches in the block named in phase 1 (item 19) were not touched.

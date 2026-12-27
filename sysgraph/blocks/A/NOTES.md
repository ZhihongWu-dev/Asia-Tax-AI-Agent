# Block A: `agent/`, `.claude/`, `.codex/`, `.mcp.json`, the case folder `cases/`

Builder A, round 1, after step 4a of phase 4 (rulings to S126), 2026-12-25, HEAD `6231c76`. Rows of the files here: 68 file roles, 237
nodes, 1,907 edges, 92 dismissals (2026-12-27, after campaign round 1: env:TAX_CASE, defects 25-62). Last `build.py --check --block A --candidates`: errors 0, open candidates 0, unverified 0; 3 warnings, the stale signatures of W's three FRONT_JARGON edges, to re-sign once W requotes them. No
`sets.jsonl`, no `local_files.jsonl` (no untracked system file). Every check: `process/round-1/convert/A.md`, `A-2b.md`, `A-2b-close.md`.

## What it is
- **Three agents** (`front`, `analysis`, `review`; polish was removed on 2026-11-06). A prompt is the ```text block of the agent's spec
  (`prompted_by`) plus texts in code. `make_agents.py` writes `.claude/agents/*.md`, `.claude/agents.json`, `.claude/mcp/*.json`,
  (7 tracked files); `make_codex.instruction` builds the Codex instructions at run time and writes no file (2026-12-27). `make_agents.SERVERS` gives each agent four servers on both
  executors and Codex adds `tax-files`; `tax-db`, `tax-opt` of `.mcp.json` reach no agent (the polish servers were removed on 2026-12-27).
- **One flow, two executors.** `orchestrate.py::build_graph`: six LangGraph nodes (dispatch, review_intake, run, analysis,
  review_draft, render) and the legal lane inside review_draft, 12 `flows_to` with conditions, `exposes` from the function behind
  each node. No front node: the web host (block W) starts the front agent itself, then `orchestrate_codex.py run` (or
  `orchestrate.py run`); `flow:orchestrate_codex.front` is the terminal's loop of `orchestrate_codex.py front`. Line 63 of
  `orchestrate_codex.py` replaces `claude_env`, `call_agent`, `log_row` at run time; `agent/harness.json` chooses the CLI per node.
- **Case server** `case_server.py`: 22 tools by identity (`offers`: front 15, analysis 13, review 7); `render_pdf` is no tool, the render node calls the method, the only write path
  into a case. `access.py` is the read allowlist of `guard_hook.py`, `codex_files.py` (so of `codex_hook.py`), `read_core.py`, `read_index.py`.
- **Retrieval** `read_server.py`: 8 tools over `read_core.py`; indexes by `law_index.py`, `read_index.py`, `doc_parse.py`; `pack.py`.
- **Report**: products (block R) → `sections.py` frame and `pack.py` pack → the analysis agent's blocks → `panel.py` builds
  `briefing.md` → review → `report_form.py` client copy → `render_pdf.py` (xelatex) → `briefing.pdf`.

## Entry points and stores
- 28 `cmd`; 12 `mcp` (the 11 servers of `.mcp.json`, `served_by` with arguments, and `tax-files`); 34 `mcptool` of this block's three
  modules; 123 `offers` (63 to them, 48 to R's tools, 12 to L's). A hook or server named in a configuration is `invokes` with `via`.
- 78 `pat` (25 generated, one generator each; 10 tracked files are generated too): `cases/<case>/…`, `cases/_log/`,
  `.codex/runtime/<case>/…`, `database/index/`, one per kind of file, from the code and `agent/case_mcp_spec.md` (`cases/`, `.codex/runtime/`
  never opened). A run's products are R's patterns; one of mine lies inside R's folder (the records index; the preview card's update.json is no longer written, 2026-12-27). Four are the `<file>.prev` copies, one per folder (S102).
- 25 `env` (names from the code; `.env`, `key.md` never opened), 11 `ext`, 37 `conv` with 104 `governs` and 33 `checks`. Dismissed: 75
  file names that are no data file (22 compared by `access.py`, 37 in the tests, 16 others), 3 keys, 2 citations of an archived note, 10 `nocaller` (the test methods the unittest runner calls; the two dead functions `reasons.unchanged_from` and `sections.scenario_words` were removed on 2026-12-27).

## How these sources are written
- **Agents and keys**: 54 `reads` from an agent to a file the allowlist admits and a prompt or task names (S33). `writes` from the
  symbol that sets a key (37), `reads` where code reads one (19), `configures` from a key to the agents whose CLI it sets up (28).
- **Calls the extractor cannot type** (charter §7): 107 `calls` with `dynamic=yes`: the functions replaced at
  `orchestrate_codex.py:63`, the reader class replaced at `codex_mcp.py:153`, calls through what a function returns or is handed
  (`form()`, `Case.panel_mod()`, `Case.sections_mod()`, `orchestrate.case()`, `imp()`, `secs()`, the `orch` module, a `Reader`), a
  bound method of L's remote (`Reader.lib`), and three stand-ins that `test_orchestrate.py` puts under a name of the orchestrator
  (`when`: under the test only). Derived from receivers read in the code, never from a name alone; each note says what it is.
- **Code that calls an MCP tool by name** (S53): 9 `uses`: 4 from `optimizer_run` and `preview` onto R's `validate_input`, `run`,
  `diff` through `mcp_call.py`, 5 from the native test of `test_codex.py` onto this block's tools. 15 more give an agent its servers.
- **Where a `reads` or `writes` sits** (charter §7; S52, S79 to S85, S95, S102, S106): at the body that performs the access (presence test, stat,
  own statement on an index, path handed to a helper, loaded content of an object; the copy `<file>.prev` at the body that names it); that builds
  the path of the file a callee opens (2 "Builds the path"; a base folder is a switch); that builds, changes or brings in what a callee stores or
  selects by (54 "Hands down the content"); or at the class that holds the data (3, `panel.Parts`). A relay, a locating id: none. Nor an access
  that only serves the write of the same file (its presence before, the comparison, the kept copy, its stat after; S106). Remote: L (S82).
- **`mirrors`** (O13, S17, S31): 117 (2 the start marker of `make_codex.py`; 32 spec sections restating others, AC-R1-04; 7 spec sections
  restating the read allowlist that `access.py::denied` decides, AC-R2-01; 6 copies of the report's part names and the
  checklist fields, AC-R4-01; analysis §2 on edges/, 2026-12-26). 23 to W's house rules and goals sections, 5 lists of jurisdictions to
  `database/jurisdiction.csv`, 15 stand-ins the tests build (4 of R's products), 23 values and lists copied by hand inside the
  block, 2 copies of the optimizer's constraint keys (R), `textutil.cn2int` (L's `build.cn2int`). What is mirrored: the note; the
  four of step 2b carry `what` as well (S58). **`documents`**: 27 from `read_core.py` (its `WHAT` table, S32); sections to keys (S20).

- **Sections without a section-level edge** (O9, S132; each judged from the section's text):
  - `orchestration_cli_spec.md` §9.1 sets the principles of the edition loop. The subsections 9.3 to 9.12a carry them onto, among others, `impact.py`,
    `orchestrate.py`, `access.py`, `panel.py`, `sections.py` and `apps/api/server.py`. No single thing.
  - `retrieval_spec.md` §15 records the user's decisions on four different things: the encoder, the reranker, OCR and the mounts.
    It has `documents` to `ext:bge-m3`, `ext:qwen3-reranker` and `ext:qwen3-vl`. No single thing.
  - Section-level `specifies` added: `analysis_agent_spec.md` §5 to the blocks pattern, `orchestration_cli_spec.md` §1 to
    `orchestrate.py`, `retrieval_spec.md` §1 to `read_core.py`.
  - S135, one agent is one identifiable thing: every level-2 section of the front, analysis and review specs that had no
    `specifies` now `specifies` its agent. That covers the role, inputs, tools, procedure, does-not, self-check and prompt
    sections, 19 rows. The three role rows were the file rows: their quotes stand at line 15, inside §1 (S116). The
    does-not sections keep their `mirrors` of `access.py::denied` for the read clauses.

## Unverified, open
- Nothing is marked `unverified`. Nothing was run: every statement on behaviour is from reading code. Not read: the seven `.zh.md`.
- `exposes` by S115: from the function that declares the entry (`main`'s parser, a `build_server` with its 33 nested tool wrappers, a
  file's `__main__` block) and from what it calls itself. Phase 3: 215 signed; phase 4a: `process/round-1/fix/A.md`. Sections 9.6 and 9.8 of the orchestration spec: 21 `specifies`, row by row (S103, S108).

## Schema proposals of phase 2: ruled in LEDGER set 3
1 (a key only an external program reads) declined, S56. 2 (`mirrors` to a `req` or a `table`) declined, S57. 3 (a step that calls
an MCP tool by name) accepted, S53, applied. 4 (the folder rule) accepted as S54, replaced by S78 (nearest producer), T's.

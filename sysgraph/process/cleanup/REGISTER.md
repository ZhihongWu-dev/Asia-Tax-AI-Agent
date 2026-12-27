# Register of unused parts

The owner's rule (2026-12-27): a part that does no harm but serves no one is not left in place. It is recorded here with
the evidence, then removed or archived, so that nobody has to maintain it or investigate it again. A part that looks
unused but has a consumer outside the code (a person, an external program) is recorded too, with that consumer, and kept.

How a part is found: the system graph lists what is written and never read (`writes` / `generates` with no `reads`), what
nothing calls (candidate list `nocaller`, dismissed as `dead:`), and files with no relation but containment; pyflakes lists
unused imports and variables. Each finding is then checked against the original code or text (supreme rule 2), and the
column Evidence says how. A finding is only a lead until then.

## Removed

| # | Part | Where | Evidence (2026-12-27 unless dated) | Done |
|---|---|---|---|---|
| U1 | `rule.sqlite`, a copy of the five rule tables with the derived columns | `rule/rule.sqlite`, `write_sqlite` and `GENERATED` in `rule/tools/build.py` / `common.py`, the spec §1, §2, §10 (en + zh), the sqlite section of `rule/STATUS.md` | `git grep "rule\.sqlite"` finds only the spec and the build that writes it; the evaluator, `query.py`, `rule_tool.py` and the MCP server read the csv files and compute requires / predicates in memory (`query.py:106`, `rule_tool.py:129`). Defect 18 asked whether a failed build may overwrite it: it may, nobody reads it, so it was dropped instead | 2026-12-27 |
| U2 | `update.json`, a stored copy of the preview card | `agent/tools/impact.py` `card`; `agent/orchestration_cli_spec.md` §9 table and §9.3 (en + zh) | `git grep update.json`: the writer and the spec only; the card is used in memory by the host (`orchestrate.py`, `apps/api/server.py`; defect 33); the spec placed it under `intake/preview/`, the code under `intake/products/` | 2026-12-27 |
| U3 | `unchanged_from` (the final check of the removed polish stage) | `agent/tools/reasons.py` | name occurs only on its definition line (defect 49) | 2026-12-27 |
| U4 | `scenario_words` | `agent/tools/sections.py` | same (defect 49) | 2026-12-27 |
| U5 | `Parts.inp` (parsed `input.json` for nothing); `fd` in `build` | `agent/tools/panel.py` | `\.inp\b` matches only its assignment (defect 49); pyflakes: `fd` assigned, never used | 2026-12-27 |
| U6 | `Checker.chain` | `optimization/tools/check.py` | only the definition; no `getattr` by name in the module (defect 47) | 2026-12-27 |
| U7 | `Optimizer.inserts`, `Optimizer.role_label`; `edge_by_id` in `labels`, `firsts` in the ranking summary | `optimization/tools/optimize.py` | only the definitions; the module's `getattr` calls name attributes, not these (defect 47); pyflakes for the two variables | 2026-12-27 |
| U8 | `Library.clause_label`, `NUMBER_UNITS` | `rule/tools/common.py` | only the definitions (defects 47, 36) | 2026-12-27 |
| U9 | `docs` in `case_sets` | `agent/tools/read_eval.py` | pyflakes; a SELECT with no side effect | 2026-12-27 |
| U10 | Unused imports | `law_index.py` json; `read_core.py` os, time; `guard_hook.py` re; `make_codex.py` Path; `orchestrate.py` report_files; `test_orchestrate.py` subprocess; `test_codex.py` asyncio; `optimization/tools/mcp_server.py` date; `optimize.py` cells_for_flow; `check.py` math; `rule/tools/query.py` Library; `eval.py` listed_prefixes; `build.py` json, sqlite3; `database/tools/test_mcp_server.py` read_csv (defect 9) | pyflakes, then a search for `<module>.<name>` and `from <module> import <name>` in the other files: none is passed on | 2026-12-27 |

## Kept, with the consumer that is not code

| Part | Consumer | Evidence |
|---|---|---|
| `render_pdf.py --preview` | people checking the layout by hand: one PNG per page | docstring of `agent/tools/render_pdf.py`; no code passes it (defect 33), which is expected for a manual option |
| `database/tools/slicers/_template.py` `slice_doc` | the form a collector copies for a new slicer | its first line says it is an example and not loaded |
| Environment variables set for child processes (`ANTHROPIC_*`, `CODEX_HOME`, `CLAUDE_CONFIG_DIR`, `ENABLE_TOOL_SEARCH`, `MCP_SERVER_CONNECTION_BATCH_SIZE`, `LANGSMITH_TRACING`, `PYTHONIOENCODING`, `QWEN_API_KEY`) | the Claude Code CLI, the Codex CLI, Python, LangSmith | written in `orchestrate.py`, `orchestrate_codex.py`, `codex_adapter.py`, `harness.py`, `codex_mcp.py` for the process they start |
| Reports for people: `rule/STATUS.md`, `sysgraph/STATUS.md`, `sysgraph/MAP.md`, `database/coverage/*`, `validation/hand_calculation.xlsx`, `agent/orchestration_graph.mmd`, `agent/retrieval_eval.md`, `case_end2end/expected/*`, `export/out/*` | people, and outside parties for `export/out` | the STATUS, MAP, watch and retrieval-evaluation files say in their first lines which program writes them; `case_end2end/README.md` and `export/README.md` state their purpose; `orchestration_graph.mmd` is a Mermaid drawing the orchestrator writes, referred to by the orchestration docs |
| Logs: `cases/<case>/log/*`, `cases/_log/*` | the audit trail for people | specified in `agent/case_mcp_spec.md:129` (calls), `agent/orchestration_cli_spec.md:444` (word counts), `database/database_mcp_spec.en.md:19` (find), `agent/retrieval_spec.md:199` (read), `.codex/README.md:99` (Codex tool calls); `orchestrate.<ext>` is the host's run log (`apps/api/server.py` `start_run`) |
| `.prev` copies of blocks and sections | recovery by people; agents are refused them on purpose | `access.py` "earlier versions are not read"; `case_server.py` docstring |
| `report/<run>/frame/` | read: `case_server.py` (figures.json, blocks), `pack.py` (frame.md), `orchestrate.py` | the graph's folder node has no read edge, its files do |
| `apps/web/src/chat-polish.css` | the chat UI's styles; the name means styling, not the removed polish stage | its rules style `.markdown-answer` |

## Candidates not yet removed

| Part | Why not yet | Evidence |
|---|---|---|
| `Owners.groups` | `database/tools/owner.py` is a kit file outside git (`.gitignore:84`), shipped to the collectors through the bucket; a change reaches them only with an approved kit upload | only the definition (defect 46) |
| `.codex/agents/*.md` and `make_codex.generate` | nothing in the repo reads the files: the adapter builds each node's instructions with `make_codex.instruction` and writes the copy it uses into the node's runtime folder. Not verified: whether the Codex CLI, run by hand in the repo, loads this folder | `codex_adapter.py:15`, `:100`; `git grep codex/agents` finds only `make_codex.py`, `README.md`, `.codex/README.md`, `AGENTS.md` |
| Leftovers of the polish stage (removed 2026-11-06) | larger than a cleanup: two MCP servers in `.mcp.json` (`tax-case-polish`, `tax-read-polish`), `agent/polish_agent_spec.md` (en + zh), 62 mentions in `case_server.py` and some in 20 other files, a stale flow in `orchestration_cli_spec.md` §9.3 | defect 34; `git grep -c -i polish` |
| `used` in `check.py` (`... and False ...  # placeholder`) | not dead code but a check that can never fail: defect 17, a fix of the check, not a removal | `optimization/tools/check.py` |

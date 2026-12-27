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
| P1 | The polish identity in the case server: tools `write_polished`, `edit_polished`, its `render_pdf` branch, its notebooks, its RETURN targets of the final stage, the writing of `final` / `legal_final` checklists | `agent/tools/case_server.py`, `agent/tools/test_case_server.py` | the polish stage left the flow on 2026-11-06 (`6b07c54`): no node of `orchestrate.py` (`NODE_AGENT`, `LEGAL`) starts it, `make_agents.SPECS` has no polish, `harness.ROLES` says "no polish role" | 2026-12-27 |
| P2 | MCP servers `tax-case-polish`, `tax-read-polish` | `.mcp.json` | no agent mounts them: `make_agents.SERVERS` lists front, analysis, review only | 2026-12-27 |
| P3 | Polish rules in access and hooks, the Codex polish branches (no web search, no image tool) | `access.py`, `guard_hook.py`, `log_hook.py`, `codex_adapter.py`, `codex_files.py` | no session runs under the polish identity (P1) | 2026-12-27 |
| P4 | Harness entries of the nodes `review_final`, `review_final_legal`, `polish` | `agent/harness.json`, `agent/harness.gpt-luna.json` | no node of that name in `orchestrate.py` | 2026-12-27 |
| P5 | The polish spec in the hash of the revision check | `agent/tools/impact.py` `SPECS` | the spec is archived (P6). Effect: the next revised edition of a case is rewritten in full once, because the hash changes | 2026-12-27 |
| P6 | `agent/polish_agent_spec.md` (+ zh): **archived** to `archive/polish-stage-2026-11-06/` with a README; the polish stage and the final review taken out of the current description of the front, review, case MCP, orchestration and retrieval specs (en + zh), `README.md`, `.codex/README.md`; a leftover sentence in review spec §5 step 7 ("the draft's prose need not be final", dropped from the prompt by `6b07c54` but not from §5); the §9.11 estimate; agent definitions and `orchestration_graph.mmd` regenerated | specs, READMEs, `.claude/`, `.codex/agents/`, `agent/orchestration_graph.mmd` | each passage checked against the code (`orchestrate.py`, `case_server.py`, `make_agents.py`, `access.py`); dated history notes kept | 2026-12-27 |
| P7 | Agent label `polish: "Polish agent"` and its Chinese string | `apps/web/src/components/RunPanel.tsx` `AGENT_LABEL`, `apps/web/src/locales/zh.ts` | never looked up: the host names a turn's agent by `NODE_AGENT` / `LANE_AGENT` (`apps/api/server.py`), which have no polish since 2026-11-06, so an old polish turn falls back to `program`; the web build passes | 2026-12-27 |
| C1 | Generated Codex role files `.codex/agents/analysis.md`, `front.md`, `review.md`; their generator `make_codex.generate` and the command `python agent/tools/make_codex.py` | `.codex/agents/`, `agent/tools/make_codex.py`; mentions in `README.md`, `AGENTS.md`, `.codex/README.md` | nothing in the repo read the files: `codex_adapter.prepare` builds each node's instructions with `make_codex.instruction` and stores its own copy in the node's runtime folder (`codex_adapter.py:95-100`); `git grep codex/agents` found only docs. The Codex CLI does not read them either: Codex 0.167, run with an empty CODEX_HOME in a temporary git project marked trusted, with `multi_agent` on, listed a probe `.codex/agents/probe.toml` role in `codex debug prompt-input` (also from a subfolder) and ignored a copy of `front.md` with no warning; it loads TOML role files only. Our nodes also run with `multi_agent = false`. `instruction()` kept | 2026-12-27 |
| U11 | `used = ... and False ...  # placeholder` | `optimization/tools/check.py` `Checker.assumptions` | `used` was never read; the check of §7 item 6 runs on `listed` and `read`, unchanged. Removed with the fix of defect 17, which also made the penalty comparison in `rerun_hops` able to fail | 2026-12-27 |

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
| Reading of cases made before 2026-11-06 in `case_server.py`: `VERDICTS` final entries, `LEGACY_PASS` (`POLISHABLE`), the old rule of `delivered()`, `polish` in `return_of` and the return order; `review_status(final)` | such a case is still on disk (`cases/CASE-20261102-a032c0`, with `review_final.md`), shown by the web host and used by `read_eval.py` | `delivered()` docstring; `ls cases/CASE-20261102-a032c0/report/*/review_final.md` |
| File name `briefing.polished.md` and `report_check(target=polished)` | the client copy the render step writes (`case_server.client_copy`), read by the web host (`apps/api/server.py` `polished`) and the front agent | `case_server.py` `client_copy`, `render_pdf` |
| Step labels `polish`, `review_final`, `review_final_legal` (`STEP_LABEL`, with their Chinese strings) | the conversation view of an old case titles each agent turn by its node (`apps/web/src/components/Conversation.tsx:67`, the node from the log file name in `apps/api/server.py`); `cases/CASE-20261102-a032c0/log/runs/` holds 26 logs of those nodes | `STEP_LABEL` in `RunPanel.tsx`; the run panel itself shows only the nodes of `PIPELINE` |

## Candidates not yet removed

| Part | Why not yet | Evidence |
|---|---|---|
| `Owners.groups` | `database/tools/owner.py` is a kit file outside git (`.gitignore:84`), shipped to the collectors through the bucket; a change reaches them only with an approved kit upload | only the definition (defect 46) |

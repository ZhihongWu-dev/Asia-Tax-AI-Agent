# agent

The case agents and what runs them: the specifications and prompts of the three agents (front, analysis, review; the
polish stage was removed on 2026-11-06, its spec is in `archive/polish-stage-2026-11-06/`), the case server, the
retrieval service, the orchestrator with its two executors (the Codex CLI with qwen by default, Claude Code as the earlier
path), and the program side of the client report.

## Specifications

The English file is the master; its Chinese translation `<name>_spec.zh.md` stands beside it. Change both together.

| Spec | Governs |
|---|---|
| `front_agent_spec.md` | the front agent: the client dialogue and the intake; its `text` block is the agent's prompt |
| `analysis_agent_spec.md` | the analysis agent: its blocks of the client report (the program renders the rest) |
| `review_agent_spec.md` | the review agent: the intake check, the draft check and the legal-reasoning lane |
| `case_mcp_spec.md` | the case server `tax-case`: the case folder, permissions, tools, hooks |
| `orchestration_cli_spec.md` | the orchestrator and its CLI: the flow, records, the web host (§8), previews and editions, the report panel |
| `retrieval_spec.md` | the retrieval service `tax-read`: indexes, tools, packs, evaluation |

`备忘.md` is the agent layer's design memo of 2026-10-31 in Chinese: not a specification, kept as it is by the owner's
decision.

## Configuration and records

- `harness.json`: the default harness (backend, model, reasoning and timeout per node); `TAX_HARNESS_CONFIG` names
  another, such as `harness.gpt-luna.json`, the GPT alternative. `codex_model_catalog.json`: the qwen models' context
  window and reasoning levels for Codex (see `.codex/README.md`).
- `schemas/`: the structured replies Codex asks of the analysis and review nodes.
- `retrieval_settings.json`, `retrieval_eval.md`: the retrieval switches the evaluation adopted and its result, both
  written by `tools/read_eval.py`.
- `orchestration_graph.mmd`: the flow graph as Mermaid, written by `python agent/tools/orchestrate.py graph`.
- `run_codex.ps1`: a PowerShell shortcut for `tools/orchestrate_codex.py` with `--harness codex`.

## tools/

| Part | Files |
|---|---|
| Orchestration | `orchestrate.py` (the LangGraph flow; runs the agents on Claude Code), `orchestrate_codex.py` (the same flow on the Codex CLI, which the web host starts), with `harness.py`, `codex_adapter.py`, `codex_mcp.py`, `codex_files.py`, `codex_hook.py`, `make_codex.py`; `make_agents.py` (regenerates `.claude/agents/`, `.claude/agents.json`, `.claude/mcp/`); `mcp_call.py` (one MCP tool called in-process, for development) |
| Case server | `case_server.py` (`tax-case`, the agents' only write path into `cases/<case_id>/`), `access.py` (who may read what), `guard_hook.py`, `log_hook.py` (the Claude Code hooks of `.claude/settings.json`) |
| Retrieval | `read_server.py` (`tax-read`), `read_core.py`, `law_index.py` (the law index in `database/index/`), `read_index.py` (product and case indexes), `doc_parse.py` (case documents; OCR with Qwen3-VL), `rerank.py`, `textutil.py`, `hf_cache.py`, `pack.py` (prefetch packs), `read_eval.py` (the evaluation) |
| Report | `sections.py` (drafting in parts), `report_form.py`, `panel.py` (the report panel), `reasons.py` (the legal-reasoning extract), `impact.py` (previews and editions), `render_pdf.py` (the PDF, with xelatex), `words.py`, `report_limits.json`, `report_words.json` |
| Checks | `test_case_server.py`, `test_orchestrate.py`, `test_codex.py` |

## Checks

```
python agent/tools/test_case_server.py
python agent/tools/test_orchestrate.py
python agent/tools/test_codex.py
```

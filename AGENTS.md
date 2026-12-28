# AGENTS.md

## The project

Cross-border dividend tax planning for companies and individuals in Asia (TUM project study). A client describes a
transaction in a chat; agents take the intake, a deterministic program computes every candidate structure from the law,
and the agents write and review a report, which the program typesets. The project goals are in `goals.en.md` (Chinese translation `目标.md`).

## Layout

| Path | What it is |
|---|---|
| `database/` | The law library: official texts, clauses, parameters with verbatim quotes, absence records, and its reader (`tools/dbsource.py`, `tools/find.py`, the MCP server `tools/mcp_server.py`, spec `database_mcp_spec.en.md`). The collector side (build and collection tools, the spec `database_spec.en.md`, the task sheet, samples, viewer, `scope.csv`, `leads.csv`) is not in git: collectors pull it from the collector kit on Supabase (`kit/` in the bucket) |
| `rule/` | The rule layer: the law as structured, evaluable rules over the library (`rule.csv`, `variable.csv`, `decision.csv`, golden tests in `rule_test.csv`). Spec: `rule/rule_layer_spec.md` |
| `optimization/` | The optimizer: enumerates structures, evaluates each hop through the rule layer, ranks by tax per payment. Spec: `optimization/optimization_layer_spec.md` |
| `agent/` | The three agents (front, analysis, review; the polish stage was removed on 2026-11-06), their specs and prompts, the case MCP server, the orchestrator (LangGraph flow; `agent/tools/orchestrate_codex.py` runs the agents on the Codex CLI with qwen by default, `agent/tools/orchestrate.py` on Claude Code), retrieval, PDF rendering |
| `apps/api/` | The web host (FastAPI) behind the chat UI; `python apps/api/server.py` |
| `apps/web/` | The chat UI (React + Vite); `npm ci && npm run build` writes `apps/web/dist`, which the host serves |
| `export/` | The export of the library and rule tables as CSV and JSON, apart from the system: `python export/export.py`; `mapping.csv` maps our concepts to an outside format (TaxSailor, draft). See `export/README.md` |
| `case_end2end/` | One fictitious end-to-end case with its documents and expected results |
| `case_end2end_jp/` | A second fictitious case (Japan to a Singapore individual): the client's background and the facts the simulated client answers from; no documents, no expected results |
| `validation/` | The Excel hand calculation: four cases recomputed with formulas from the law and set against the program's figures (`hand_calculation.xlsx`, built by `python validation/build_hand_calculation.py` from `program_results.json`, which `python validation/program_results.py --commit <hash>` writes) |
| `ui/` | Only the UI design memo of 2026-10-31 (`备忘.md`, kept by the owner's decision); the UI itself is `apps/web/` |
| `cases/` | Runtime case files with client documents. Git-ignored; never commit them |
| `archive/` | Removed parts kept for history, one folder each with a README (the polish stage's spec, removed 2026-11-06; the two brand-mark SVGs, out of the UI since 2026-12-27); nothing in the system reads it |
| `sysgraph/` | The system graph: every file, symbol, spec section, artefact, service and rule of this repository and how they relate (who generates, specifies, tests, reads, calls, governs). Start at `sysgraph/MAP.md`; ask it with `python sysgraph/tools/query.py brief|impact|path <node>` (e.g. what to run after changing a file). Spec: `sysgraph/sysgraph_spec.md`; record of its construction: `sysgraph/process/` |
| `.mcp.json`, `.claude/`, `.codex/` | MCP servers and generated agent definitions (`agent/tools/make_agents.py` regenerates `.claude/agents` and `.claude/mcp`; the Codex nodes build their instructions from the same specs at run time, `agent/tools/make_codex.py`) |

## Environment

- Python 3.11 (conda env `tax`): `pip install -r requirements.txt`. Node.js for `apps/web`.
- Outside Python: xelatex with ctex (report PDF), Codex CLI (runs the agents by default since 2026-11-07, driving qwen3.8-flash through Token Plan's OpenAI-compatible endpoint; `TAX_CODEX_BIN` or the app-bundled `codex.exe`; config `agent/harness.json`, see `.codex/README.md`), Claude Code CLI (the earlier path, `agent/tools/orchestrate.py`; `CLAUDE_BIN` or `claude` on PATH), LibreOffice (old Office originals in `database/`, and a client's `.doc` / `.xls` in a case).
- Keys are not in git (since 2026-11-20): `.env` at the root is read by the code and `key.md` is the owner's list; both are git-ignored and their earlier commits were removed from the history. Create `.env` from `.env.example` with the values the project lead gives you. Never commit either file, and never print a value in logs or reports.

## Checks

```
python rule/tools/build.py --root rule --db database           # builds the rule layer and runs the golden tests
python rule/tools/test_mcp_server.py
python optimization/tools/test_mcp_server.py
python optimization/tools/check.py --products <products dir> --tests
python optimization/tools/test_check.py                         # tampered-copy tests of four checks of check.py
python agent/tools/test_case_server.py
python agent/tools/test_orchestrate.py
python agent/tools/test_codex.py                                # the Codex path: credentials, routing, role isolation; no model calls
python database/tools/test_mcp_server.py --root database
python export/test_export.py                                    # the export's manifest and files
python apps/api/test_server.py                                  # the web host: README's API table, request guards, one turn or run per case; no model, no case written
python sysgraph/tools/build.py --check                          # the system graph against the working tree; after a change, fix what it reports (sysgraph_spec.md §5)
python sysgraph/tools/selftest.py
cd apps/web && npm ci && npm run build
```

## Conventions

- **Specs.** English is the master of every specification and task sheet (since 2026-11-20, the owner's decision for the handover). They keep a Chinese translation: change the English text first and its translation in the same change; if the two differ, the English one applies. In `database/` (2026-11-20) the masters are `*.en.md` and the translations keep their Chinese names; in `agent/`, `rule/` and `optimization/` (2026-11-25), and in `sysgraph/`, the master is `<name>_spec.md` and the translation `<name>_spec.zh.md`. The goals (`goals.en.md`, `目标.md`) are the owner's and change only with the owner's consent (`goals.en.md` §7); their current-state statements were updated on 2026-12-27 by the owner's delegated decision (`sysgraph/process/campaign/OWNER.md` row 1). The memos (`agent/备忘.md`, `ui/备忘.md`) stay as they are, by the owner's decision: bodies unchanged, under a dated "historical in part" header (2026-12-27, `OWNER.md` row 9).
- **Language.** Text you author (code comments, docs, UI strings, agent prompts, outputs) is English. The UI is English with a 中文 switch. Quotes from the law stay verbatim in their original language.
- **Law content is not code.** `rule/*.csv`, `database/*.csv`, `optimization/*.csv` (moves and expected test results), `export/mapping.csv` and the specs encode legal positions with citations. Do not "fix" a number, a rate, a condition or a citation to make a test pass; report it instead.
- **database/.** `clause.csv`, `files.csv`, `text/`, `database.sqlite` and `STATUS.md` are generated by `build.py`; never edit them by hand. `database.sqlite` is local only (git-ignored since 2026-12-28); without it the rule layer reads `clause.csv`. `database/tools/upload.py` overwrites the shared remote database; never run it unless asked. The split by audience is intended (owner, 2026-12-27): the collectors upload their own work with the kit (its `AGENTS.md` and task sheet step 10), agents in this repository do not.
- **No Baidu components** (PaddleOCR, PaddlePaddle, MinerU, RapidOCR). OCR uses Qwen3-VL.
- Keep changes in the style of the surrounding code: standard library first, short functions, comments only where the reason is not obvious.

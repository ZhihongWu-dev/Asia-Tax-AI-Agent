# Taxrora

Cross-border dividend tax planning. A client states the background in a chat; three agents and an optimizer produce a recommendation report. The full product runs on this machine; a light edition runs on the cloud (see below).

| Folder | What it is |
|---|---|
| `database/` | Income-tax law of CN, HK, SG, JP, TH, AE, ID, IN, KR, MY and VN, with the MCP server `tax-db` |
| `rule/` | Structured rules and evaluation, with `tax-rule` |
| `optimization/` | Candidate structures, tax table and ranking, with `tax-opt` |
| `agent/` | The three agents (front, analysis, review), the case server `tax-case`, the LangGraph orchestrator and the Codex harness that runs the agents |
| `apps/api/` | The web host |
| `apps/web/` | The chat interface and the progress panel |
| `export/` | The library and rule tables exported as CSV and JSON, apart from the system (`python export/export.py`; see `export/README.md`) |
| `case_end2end/` | A fictitious test case |
| `case_end2end_jp/` | A second fictitious case (Japan to a Singapore individual), background and ground truth only |
| `validation/` | The Excel hand calculation that recomputes four cases from the law against the program's figures (`python validation/build_hand_calculation.py`; the figures are written by `python validation/program_results.py --commit <hash>`) |
| `sysgraph/` | The system graph: what each file is and how the parts relate (`python sysgraph/tools/query.py brief <path>`; start at `sysgraph/MAP.md`) |
| `archive/` | Removed parts kept for history; nothing reads them |
| `ui/` | The UI layer's design memo of 2026-10-31 (Chinese), not a spec |
| `cases/` | Runtime data, not in git |

## Run

Requirements: the conda environment `tax` (`pip install -r requirements.txt`), the Codex CLI (the agents' executor, driving qwen; see `.codex/README.md`), xelatex, Node.js 20.19+ or 22.12+ (`.node-version` names 22.23.3 for a Node version manager), and a `.env` in the project root (see "Keys and .env" below). Claude Code is needed only to run the earlier path (`TAX_HARNESS=claude`).

```sh
cd apps/web
npm ci
npm run build
cd ../..
C:/Coding/Anaconda/envs/tax/python.exe apps/api/server.py
```

Open <http://127.0.0.1:8000>. To work on the page itself, keep the server running and use `npm run dev` in `apps/web`, then open <http://127.0.0.1:5173>. The dev server sends `/api` to `http://127.0.0.1:8000`; set `TAXRORA_API_URL` (in the shell or in `apps/web/.env.local`) to send it to another host.

The interpreter path `C:/Coding/Anaconda/envs/tax/python.exe` is written into `.mcp.json`, `.claude/settings.json` (the hooks), `.claude/mcp/*.json` and the front agent's prompt in `agent/front_agent_spec.md` (and `.zh.md`); the scope is this machine plus Supabase (2026-12-25). On another machine change it in `.mcp.json`, `.claude/settings.json` and the spec, then run `python agent/tools/make_agents.py`, which regenerates `.claude/mcp/*.json`, `.claude/agents/` and `.claude/agents.json` from them.

## How a case runs

1. Each client message is one turn of the front agent. Its thinking and tool calls appear in the chat.
2. When the intake is ready, the front agent hands over and the orchestrator starts. The progress panel opens on the right.
3. The chat shows each agent's process as it works; the panel shows the graph nodes, retries and revisions.
4. The front agent reports back in the chat, with the PDF on delivery.

Runs can take hours. They are separate processes: closing the page or restarting the server does not stop them. A run stopped by a usage limit resumes from the panel without redoing finished steps.

The design is in `agent/orchestration_cli_spec.md`, section 8 for the web host.

## Keys and .env

Keys live in `.env` at the project root. `qwen_key` is read only from there; the library settings are read from the process environment first, then `.env`. `.env` is not in git: copy `.env.example` to `.env` and fill in the values the project lead gives you (or your own). Never commit it.

| Name | Needed for | Service |
|---|---|---|
| `qwen_key` | Always: every agent call | Alibaba Cloud Model Studio, Token Plan (qwen3.8-flash and qwen3.8-max). Codex uses the OpenAI-compatible endpoint set in `agent/harness.json`; the Claude Code path uses the Anthropic-compatible one in `agent/tools/orchestrate.py` |
| `tax_db` | Optional | `supabase` reads the law library from the shared remote; anything else, or no entry, reads the local `database/` folder |
| `database_url`, `supabase_url`, `supabase_key` | `tax_db=supabase`, and `database/tools/upload.py` | Supabase: Postgres connection string, project URL and key. `upload.py` overwrites the shared remote; run it only on purpose |
| `bot_api_key` | Optional: Thai exchange rates | Bank of Thailand API key for the daily reference rate (`optimization/tools/fx.py`); read from `.env` only. Without it the market rate is used and labelled as a substitute |
| `site_url` | The cloud only | The deployment's public address (`render.yaml` sets it there) |

Settings read from the process environment only (not from `.env`):

| Name | Default | Meaning |
|---|---|---|
| `TAX_HARNESS` | `codex` | `claude` runs the agents on Claude Code instead |
| `TAX_HARNESS_CONFIG` | `agent/harness.json` | Another harness file (models and reasoning per node) |
| `TAX_CODEX_BIN` | the Codex app's bundled `codex.exe` | Path of the Codex CLI |
| `CLAUDE_BIN` | `claude` on PATH | Path of Claude Code, for `TAX_HARNESS=claude` |
| `TAXRORA_PORT` | `8000` | Port of the web host |

`OPENAI_API_KEY` in a separate `.env.codex` is needed only for the alternative harness `agent/harness.gpt-luna.json`. The retrieval and OCR models (BGE-M3, Qwen3-Reranker, Qwen3-VL) run locally and need no key.

## Agents and their prompts

Each agent's prompt is the `text` block in section "The prompt handed over" of its spec. Edit the English spec (the master) and its Chinese translation `*.zh.md` together, then regenerate the definitions Claude Code loads (the Codex nodes build theirs from the specs at run time, `agent/tools/make_codex.py`):

```sh
python agent/tools/make_agents.py    # .claude/agents/*.md and .claude/agents.json, from the English specs
```

Do not edit `.claude/agents/` by hand.

| Agent | Where it runs, model and reasoning (`agent/harness.json`) | Prompt | Spec (English master) |
|---|---|---|---|
| Front | each chat turn (`front`): qwen3.8-flash, medium | one block, §8 | `agent/front_agent_spec.md`, `agent/front_agent_spec.zh.md` |
| Analysis | graph node `analysis`: qwen3.8-max, high | one block, §8 | `agent/analysis_agent_spec.md`, `agent/analysis_agent_spec.zh.md` |
| Review | graph node `review_intake` (stage 1, intake package) and `review_draft` (stage 2, report draft): qwen3.8-flash, high; the lane `review_legal` beside `review_draft` (stage 3, legal reasoning): qwen3.8-max, xhigh | three blocks, §7 | `agent/review_agent_spec.md`, `agent/review_agent_spec.zh.md` |

The web host adds short notes of its own to the front agent's turns (the web procedure, the cover note on delivery and its 200-word limit, the rewrite request); they are the `*_NOTE` and `RELAY_*` strings near the top of `apps/api/server.py`. The polish agent was removed on 2026-11-06; its spec is archived in `archive/polish-stage-2026-11-06/`.

## Local and cloud editions

The full product runs locally only. The cloud deployment (Render) runs a light edition:

| | Local | Cloud |
|---|---|---|
| Law retrieval | keyword, graph and dense search (BGE-M3), reranking (Qwen3-Reranker) | keyword and graph search only |
| Scanned uploads | OCR with Qwen3-VL | not read (marked "needs OCR"); text PDFs are read |
| Long runs | keep going when the page is closed | the free plan sleeps after 15 minutes without requests: keep the page open during a run |
| Sign-in | one local user | Supabase email accounts, cases kept per user |

The tax computation (library, rules, optimizer) and the three agents are the same in both; both run the agents on the Codex CLI with qwen, which on the cloud means a Linux Codex CLI installed by the build. The full product on the cloud
needs a larger Render plan.

## API

| Method | Path | Purpose |
|---|---|---|
| GET | `/api/auth/session` | `{ configured, user }`: the one local user |
| POST | `/api/auth/login`, `/api/auth/logout` | Local sign-in of that user (accounts are not maintained) |
| GET, POST | `/api/cases` | List or create cases |
| GET, DELETE | `/api/cases/{case_id}` | One case; delete it (`?revision=`) |
| PATCH | `/api/cases/{case_id}/organization` | Rename or archive |
| POST | `/api/cases/{case_id}/messages` | One front turn; server-sent events `delta`, `reset`, `activity`, `error`, `done` |
| POST | `/api/attachments?filename=` | Upload a file |
| DELETE | `/api/cases/{case_id}/documents/{name}` | Take a wrong upload out of the case (kept in `intake/withdrawn/`) |
| GET | `/api/cases/{case_id}/run?after=` | Node states, new process entries, stop |
| POST | `/api/cases/{case_id}/run`, `/api/cases/{case_id}/run/stop` | Resume or stop a run (resume: 409 `run_active` while a run or a front turn has the case) |
| GET | `/api/cases/{case_id}/search` | The optimizer's search of the current run, for the search view |
| GET | `/api/cases/{case_id}/panel` | The report panel: the blocks in report order with their state, the export link once delivered |
| GET | `/api/cases/{case_id}/report/{run_id}/briefing.pdf?round=<n>` | The report PDF of round n; the links the host writes carry the round, so an old message's link keeps its round's PDF. A link without it, to a run a later round registered again, answers 410 `report_link_outdated`; a link whose run no round holds any more (its round ran again) is served from `report/<run_id>` |
| GET | `/api/atlas/map?date=`, `/api/atlas/country/{code}?date=` | Tax graph: the map of the library's jurisdictions; one jurisdiction's page |
| GET | `/api/atlas/glossary`, `/api/atlas/clause?cite_id=` | Tax graph: the glossary; one provision's text |

`apps/api/test_server.py` checks this table against the routes the host declares.

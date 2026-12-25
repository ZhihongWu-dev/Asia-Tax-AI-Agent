# System graph: map

Written by `python sysgraph/tools/build.py` with `STATUS.md`; every build overwrites it, and every number here is
counted by that build from the working tree. How to ask the graph and how to keep it: `sysgraph/sysgraph_spec.md`
(Chinese: `sysgraph/sysgraph_spec.zh.md`). Gates, coverage and the defects the graph shows: `STATUS.md`.

```
nodes=5516 edges=25395 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=0cb5d8522f239cb9
```

## Blocks and their sources

Each block owns its folders and writes its curated sources under `sysgraph/blocks/<block>/`:
`sets.jsonl`, `local_files.jsonl`, `file_attrs.jsonl`, `nodes.jsonl`, `edges.jsonl`, `dismissed.jsonl`, `countersign.jsonl`, and `NOTES.md`.
Everything else is extracted by the program on every build. `*` is every path no other block claims. Curated nodes
and edges: those the block declared (a node several blocks declare counts for each; an edge the program also
extracts counts here too).

| block | name | folders | file nodes | curated nodes | curated edges |
|---|---|---|---|---|---|
| T | graph tools | `sysgraph/` | 65 | 12 | 285 |
| L | library and export | `database/` `export/` `.cache/` | 60 | 130 | 888 |
| R | rule, optimization, validation | `rule/` `optimization/` `validation/` | 51 | 124 | 945 |
| A | agents and orchestration | `agent/` `.claude/` `.codex/` `.mcp.json` `cases/` | 72 | 242 | 1969 |
| W | web apps and project level | `apps/` `case_end2end/` `case_end2end_jp/` `ui/` `*` | 84 | 158 | 1058 |

## Node kinds and edge types in use

What each kind and type means: `sysgraph/schema/node_kinds.csv`, `edge_types.csv`, `dims.csv`.

- nodes by kind: agent 3, api 32, block 5, cmd 90, conv 121, dec 6, dir 52, env 36, ext 24, file 332, flow 8, jur 11, lawdec 106, lawdoc 319, mcp 14, mcptool 80, param 991, pat 134, pred 11, repo 1, req 60, rule 453, sec 682, set 6, slot 9, sym 1785, table 51, var 94

Edges by dimension and type:

- D1 structure: contains 5069
- D2 code: calls 4005, exposes 288, imports 321, invokes 31
- D3 data: configures 83, generates 122, reads 1090, serves 4, writes 490
- D4 governance: decides 36, documents 306, governs 420, implements 182, mirrors 363, realised_by 152, refers_to 2431, specifies 588, supersedes 3, translates 18
- D5 verification: checks 155, expects 21, tests 631
- D6 runtime: calls_api 57, depends_on 44, flows_to 12, handled_by 41, offers 140, prompted_by 23, runs 21, served_by 24, uses 24
- D7 law content: cites 1743, in_jur 2198, in_slot 1444, interpreted_by 289, overrides 7, stored_as 656, uses_param 630, uses_pred 213, uses_var 680
- D8 history: cochanges 340

## Entry points

Commands (`cmd`): 90; by block: A 29, L 18, R 27, T 10, W 6. `query.py brief <file>` names a file's commands.

HTTP endpoints (`api`) and the code that handles each (32):

- `api:DELETE /api/cases/{case_id}` -> `sym:apps/api/server.py::delete_case`, `sym:apps/api/server.py::own_page_only`
- `api:DELETE /api/cases/{case_id}/documents/{name}` -> `sym:apps/api/server.py::own_page_only`, `sym:apps/api/server.py::remove_document`
- `api:GET /api/atlas/clause` -> `sym:apps/api/server.py::atlas_clause`
- `api:GET /api/atlas/country/{code}` -> `sym:apps/api/server.py::atlas_country`
- `api:GET /api/atlas/glossary` -> `sym:apps/api/server.py::atlas_glossary`
- `api:GET /api/atlas/map` -> `sym:apps/api/server.py::atlas_map`
- `api:GET /api/auth/session` -> `sym:apps/api/server.py::session`
- `api:GET /api/cases` -> `sym:apps/api/server.py::list_cases`
- `api:GET /api/cases/{case_id}` -> `sym:apps/api/server.py::get_case`
- `api:GET /api/cases/{case_id}/panel` -> `sym:apps/api/server.py::panel_state`
- `api:GET /api/cases/{case_id}/report/{run_id}/briefing.pdf` -> `sym:apps/api/server.py::report`
- `api:GET /api/cases/{case_id}/run` -> `sym:apps/api/server.py::run_state`
- `api:GET /api/cases/{case_id}/search` -> `sym:apps/api/server.py::search_state`
- `api:GET /api/clause/` -> `sym:database/viewer/server.py::Handler.do_GET`, `sym:database/viewer/server.py::clause`
- `api:GET /api/graph` -> `sym:database/viewer/server.py::Handler.do_GET`, `sym:database/viewer/server.py::graph`
- `api:GET /api/jur/` -> `sym:database/viewer/server.py::Handler.do_GET`, `sym:database/viewer/server.py::jurisdiction`
- `api:GET /api/pair/` -> `sym:database/viewer/server.py::Handler.do_GET`, `sym:database/viewer/server.py::pair`
- `api:GET /api/search` -> `sym:database/viewer/server.py::Handler.do_GET`, `sym:database/viewer/server.py::search`
- `api:MOUNT /` -> serves `pat:apps/web/dist/`
- `api:PATCH /api/cases/{case_id}/organization` -> `sym:apps/api/server.py::organize`, `sym:apps/api/server.py::own_page_only`
- `api:POST /api/attachments` -> `sym:apps/api/server.py::attachment`, `sym:apps/api/server.py::own_page_only`
- `api:POST /api/auth/callback` -> no server of the system declares it (a route a client calls)
- `api:POST /api/auth/login` -> `sym:apps/api/server.py::login`, `sym:apps/api/server.py::own_page_only`
- `api:POST /api/auth/logout` -> `sym:apps/api/server.py::logout`, `sym:apps/api/server.py::own_page_only`
- `api:POST /api/auth/password` -> no server of the system declares it (a route a client calls)
- `api:POST /api/auth/recover` -> no server of the system declares it (a route a client calls)
- `api:POST /api/auth/resend` -> no server of the system declares it (a route a client calls)
- `api:POST /api/auth/signup` -> no server of the system declares it (a route a client calls)
- `api:POST /api/cases` -> `sym:apps/api/server.py::create_case`, `sym:apps/api/server.py::own_page_only`
- `api:POST /api/cases/{case_id}/messages` -> `sym:apps/api/server.py::own_page_only`, `sym:apps/api/server.py::send_message`
- `api:POST /api/cases/{case_id}/run` -> `sym:apps/api/server.py::own_page_only`, `sym:apps/api/server.py::resume_run`
- `api:POST /api/cases/{case_id}/run/stop` -> `sym:apps/api/server.py::own_page_only`, `sym:apps/api/server.py::stop_run`

MCP servers (`mcp`, 14): served by, tools offered, the agents given the server:

- `mcp:tax-case-analysis`: `file:agent/tools/case_server.py`, `file:agent/tools/codex_mcp.py`; 13 tools; `agent:analysis`
- `mcp:tax-case-front`: `file:agent/tools/case_server.py`, `file:agent/tools/codex_mcp.py`; 15 tools; `agent:front`
- `mcp:tax-case-polish`: `file:agent/tools/case_server.py`; 9 tools; no agent
- `mcp:tax-case-review`: `file:agent/tools/case_server.py`, `file:agent/tools/codex_mcp.py`; 7 tools; `agent:review`
- `mcp:tax-db`: `file:database/tools/mcp_server.py`; 12 tools; no agent
- `mcp:tax-files`: `file:agent/tools/codex_files.py`, `file:agent/tools/codex_mcp.py`; 4 tools; `agent:analysis`, `agent:front`, `agent:review`
- `mcp:tax-opt`: `file:optimization/tools/mcp_server.py`; 15 tools; no agent
- `mcp:tax-opt-calc`: `file:agent/tools/codex_mcp.py`, `file:optimization/tools/mcp_server.py`; 2 tools; `agent:analysis`, `agent:review`
- `mcp:tax-opt-front`: `file:agent/tools/codex_mcp.py`, `file:optimization/tools/mcp_server.py`; 17 tools; `agent:front`
- `mcp:tax-read-analysis`: `file:agent/tools/codex_mcp.py`, `file:agent/tools/read_server.py`; 8 tools; `agent:analysis`
- `mcp:tax-read-front`: `file:agent/tools/codex_mcp.py`, `file:agent/tools/read_server.py`; 8 tools; `agent:front`
- `mcp:tax-read-polish`: `file:agent/tools/read_server.py`; 8 tools; no agent
- `mcp:tax-read-review`: `file:agent/tools/codex_mcp.py`, `file:agent/tools/read_server.py`; 8 tools; `agent:review`
- `mcp:tax-rule`: `file:agent/tools/codex_mcp.py`, `file:rule/tools/mcp_server.py`; 14 tools; `agent:analysis`, `agent:front`, `agent:review`

Agents and their servers; flow nodes and what each starts:

- `agent:analysis` uses `mcp:tax-case-analysis`, `mcp:tax-files`, `mcp:tax-opt-calc`, `mcp:tax-read-analysis`, `mcp:tax-rule`
- `agent:front` uses `mcp:tax-case-front`, `mcp:tax-files`, `mcp:tax-opt-front`, `mcp:tax-read-front`, `mcp:tax-rule`
- `agent:review` uses `mcp:tax-case-review`, `mcp:tax-files`, `mcp:tax-opt-calc`, `mcp:tax-read-review`, `mcp:tax-rule`
- `flow:orchestrate.analysis` runs `agent:analysis`
- `flow:orchestrate.dispatch` runs no agent
- `flow:orchestrate.render` runs `cmd:agent/tools/render_pdf.py`
- `flow:orchestrate.review_draft` runs `agent:review`, `flow:orchestrate.review_legal`
- `flow:orchestrate.review_intake` runs `agent:review`
- `flow:orchestrate.review_legal` runs `agent:review`
- `flow:orchestrate.run` runs no agent
- `flow:orchestrate_codex.front` runs `agent:front`, `flow:orchestrate.dispatch`

## Questions and the invocation that answers each

Each type of question of charter §9.2 and the invocation that answers it (prefix `python sysgraph/tools/query.py`; every query takes
`--snapshot DIR` to read a test build instead of `sysgraph/out`):

| question | invocation | read |
|---|---|---|
| Who generates this file, and may it be edited by hand | `brief <path>` | the first line (role, `generated`) and "generated by": a generated file is changed through its generator |
| Which tests and checks to run after changing this symbol | `impact <sym id>` | "to run or re-read" beside the start and beside each layer |
| Which code implements this spec section, and which translation must follow | `brief sec:<path>#<anchor>` | "specifies", "implemented by", "translations" |
| A library document is cut anew: which parameters, rules, decisions and tests are affected | `impact lawdoc:<id> --depth 4` | the layers (parameters and rules that cite it, rules that read those) and "to run or re-read" (the tests) |
| Who reads and who writes this case file | `brief pat:cases/<case>/<...>` | "read by", "written by", "generated by" and the producers of the folders around it |
| Which house rules govern this path | `brief <path\|id>` | "house rules that govern it" (a rule on a folder applies inside; one out of maintenance is marked) |
| What the report PDF depends on, upstream | `impact pat:cases/<case>/report/<run>/briefing.pdf --up` | the layers upstream, nearest first (--depth N, --all for every layer) |
| Which environment keys and externals this component needs | `impact <path\|id> --up --kinds env,ext --all` | the env and ext nodes by distance |
| What realises this requirement | `brief req:<path>#<item>` | "realised by", each line with the state of that part and of the requirement |
| Which MCP tools this agent can call and which code serves them | `brief agent:<name>`, then `brief mcp:<server> --all` | "uses" (its servers); then "runtime wiring (out)": the tools offered and the file the server is served by |

A path: `query.py path <a> <b> [<c> ...] --flow` follows calls, flows, tools and writer -> artefact -> reader;
`--carry` follows how a change is carried, also back through a return. Give stations (symbols and artefacts, not
`cmd` nodes) for a long chain: each leg is then walked on its own.


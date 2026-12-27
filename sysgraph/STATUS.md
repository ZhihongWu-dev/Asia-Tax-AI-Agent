# System graph: status

Written by `python sysgraph/tools/build.py`; every build overwrites it. Every number here is counted by the build
from the working tree at the time of the run (HEAD `ce1dc4b`, branch `ui-shell`); each table says what it counts.

```
nodes=5503 edges=25511 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=75e8c8810e71b3be
```

`nodes`, `edges`: rows of `out/nodes.csv`, `out/edges.csv`. `errors`, `warnings`: rows of `out/violations.csv` by severity.
`open_candidates`: rows of `out/candidates.csv` with state `open`. `uncountersigned`: rows of `out/cut.csv` whose state is
not `confirmed`. `unverified`: nodes and edges with status `unverified` that `schema/waivers.csv` does not name.
`hash`: first 16 hex digits of the SHA-256 of `out/nodes.csv` followed by `out/edges.csv`.

## Gates the build checks

`errors` = rows of `out/violations.csv` with severity `error` and that gate. G0 and G8 to G11 are judged by the auditors.

| gate | what | state | errors | also |
|---|---|---|---|---|
| G1 | schema, ids, ends, duplicates | pass | 0 |  |
| G2 | coverage and roles | pass | 0 |  |
| G3 | evidence, nothing unverified | pass | 0 | unverified: 0 |
| G4 | tree, generators, translations | pass | 0 |  |
| G5 | candidates reconciled | pass | 0 | open candidates: 0 |
| G6 | tests and specs have targets | pass | 0 |  |
| G7 | cut edges countersigned | pass | 0 | cut edges not confirmed: 0 |

## Universe and coverage (G2)

| what | count |
|---|---|
| files of the universe (`git ls-files -co --exclude-standard` without `sysgraph/process/`; the 7 outputs of the build count whether written yet or not) | 978 |
| of them tracked by git | 978 |
| file nodes: tracked / new and not ignored / local-only (declared in `local_files.jsonl`) | 297 / 0 / 33 |
| sets (declared in `sets.jsonl`) and the universe files they cover | 6 / 681 |
| file nodes without a role | 0 |
| roles stated ahead in `file_attrs.jsonl` for source files of the blocks that are not written yet | 6 |
| patterns / folder patterns among them / patterns outside every folder pattern that hang under a directory node / roots (under neither) | 133 / 18 / 18 / 7 |
| requirements (`req`) / of them under a section of their file, the rest under the file (S123) | 60 / 60 |

| set | block | members | extensions |
|---|---|---|---|
| set:apps/web/public/brand/* | W | 4 | png:1 svg:3 |
| set:case_end2end/documents/S* | W | 16 | pdf:9 png:7 |
| set:case_end2end/documents/real/* | W | 5 | html:1 pdf:3 xls:1 |
| set:database/ocr/** | L | 18 | txt:18 |
| set:database/raw/** | L | 319 | aspx:3 do:12 doc:1 htm:7 html:114 json:11 pdf:154 rtf:9 xls:1 xml:7 |
| set:database/text/** | L | 319 | txt:319 |

## Nodes by kind and block

Rows of `out/nodes.csv`. `shared`: an `env` or `ext` node several blocks declare; `none`: the repository root.

| kind | T | L | R | A | W | shared | none | all |
|---|---|---|---|---|---|---|---|---|
| agent |  |  |  | 3 |  |  |  | 3 |
| api |  | 5 |  |  | 27 |  |  | 32 |
| block | 1 | 1 | 1 | 1 | 1 |  |  | 5 |
| cmd | 10 | 18 | 27 | 28 | 6 |  |  | 89 |
| conv | 3 | 27 | 28 | 37 | 26 |  |  | 121 |
| dec |  | 6 |  |  |  |  |  | 6 |
| dir | 10 | 12 | 6 | 7 | 18 |  |  | 53 |
| env |  | 1 | 1 | 21 | 5 | 9 |  | 37 |
| ext |  | 3 | 5 | 2 | 2 | 12 |  | 24 |
| file | 65 | 60 | 50 | 68 | 87 |  |  | 330 |
| flow |  |  |  | 8 |  |  |  | 8 |
| jur |  | 11 |  |  |  |  |  | 11 |
| lawdec |  |  | 106 |  |  |  |  | 106 |
| lawdoc |  | 319 |  |  |  |  |  | 319 |
| mcp |  |  |  | 12 |  |  |  | 12 |
| mcptool |  | 12 | 31 | 34 |  |  |  | 77 |
| param |  | 991 |  |  |  |  |  | 991 |
| pat |  | 16 | 32 | 78 | 7 |  |  | 133 |
| pred |  |  | 11 |  |  |  |  | 11 |
| repo |  |  |  |  |  |  | 1 | 1 |
| req |  |  |  |  | 60 |  |  | 60 |
| rule |  |  | 453 |  |  |  |  | 453 |
| sec | 86 | 136 | 142 | 233 | 85 |  |  | 682 |
| set |  | 3 |  |  | 3 |  |  | 6 |
| slot |  |  | 9 |  |  |  |  | 9 |
| sym | 456 | 293 | 342 | 515 | 178 |  |  | 1784 |
| table | 12 | 25 | 8 |  | 1 |  |  | 46 |
| var |  |  | 94 |  |  |  |  | 94 |

## Edges by dimension, type and source

Rows of `out/edges.csv`. `mech+curated`: a curated row the program also extracts.

| dimension and type | mech | curated | mech+curated | all |
|---|---|---|---|---|
| D1 contains | 5061 |  |  | 5061 |
| D2 calls | 3621 | 393 |  | 4014 |
| D2 exposes |  | 280 |  | 280 |
| D2 imports | 316 | 12 |  | 328 |
| D2 invokes |  | 32 |  | 32 |
| D3 configures |  | 81 |  | 81 |
| D3 generates |  | 117 |  | 117 |
| D3 reads |  | 1085 |  | 1085 |
| D3 serves |  | 4 |  | 4 |
| D3 writes |  | 472 |  | 472 |
| D4 decides |  | 36 |  | 36 |
| D4 documents |  | 303 |  | 303 |
| D4 governs | 10 | 401 |  | 411 |
| D4 implements | 184 |  |  | 184 |
| D4 mirrors |  | 364 |  | 364 |
| D4 realised_by |  | 152 |  | 152 |
| D4 refers_to | 2439 |  |  | 2439 |
| D4 specifies |  | 580 |  | 580 |
| D4 supersedes |  | 2 |  | 2 |
| D4 translates | 10 | 7 |  | 17 |
| D5 checks |  | 157 |  | 157 |
| D5 expects |  | 21 |  | 21 |
| D5 tests | 426 | 202 |  | 628 |
| D6 calls_api |  | 57 |  | 57 |
| D6 depends_on |  | 45 |  | 45 |
| D6 flows_to |  | 12 |  | 12 |
| D6 handled_by |  | 41 |  | 41 |
| D6 offers |  | 123 |  | 123 |
| D6 prompted_by |  | 23 |  | 23 |
| D6 runs |  | 21 |  | 21 |
| D6 served_by |  | 22 |  | 22 |
| D6 uses |  | 24 |  | 24 |
| D7 cites | 1743 |  |  | 1743 |
| D7 in_jur | 2198 |  |  | 2198 |
| D7 in_slot | 1444 |  |  | 1444 |
| D7 interpreted_by | 289 |  |  | 289 |
| D7 overrides | 7 |  |  | 7 |
| D7 stored_as | 656 |  |  | 656 |
| D7 uses_param | 630 |  |  | 630 |
| D7 uses_pred | 213 |  |  | 213 |
| D7 uses_var | 680 |  |  | 680 |
| D8 cochanges | 515 |  |  | 515 |

## Candidates (G5)

Rows of `out/candidates.csv` by list and state; then the open ones by block. A candidate is accounted for by:

- `cli`: a cmd node of that script (the node of that very subcommand when the key names one) with an exposes edge into it
- `env`: a reads edge from a node of that file to env:<NAME>; a key that ends in :set (an assignment, setdefault, update or removal): a writes edge
- `data`: a curated edge (or a mechanical imports edge) between a node of that file and a node whose path, or whose pattern, ends in that name
- `proc`: an invokes edge whose source is the symbol around the launch; or the file or a cmd of the file, with an evidence quote inside that symbol (anywhere in the file for a launch at module level)
- `dynload`: a curated imports edge (dynamic=yes) from the file with an evidence quote inside the symbol around the call (anywhere in the file at module level)
- `mcptool`: the mcptool node of that id with an exposes edge and at least one offers edge into it
- `mcpserver`: the node mcp:<name> with a served_by edge
- `route`: the node api:<METHOD> <route> with a handled_by edge (a mount: an api node of that path with handled_by or serves)
- `call`: a calls_api edge from a node of that file to an api node of that method and route (a parameter {...} of the route matches a computed part ${...} of the call, nothing else does), also when the node is a route no server declares (attrs declared=no)
- `nocaller`: a curated calls edge (dynamic=yes) into that function or method: a call the program cannot see (TypeScript: an exported function or class used by name)

| list | open | accounted | dismissed | all |
|---|---|---|---|---|
| call |  | 23 | 3 | 26 |
| cli |  | 85 |  | 85 |
| data |  | 447 | 142 | 589 |
| dynload |  | 3 |  | 3 |
| env |  | 45 | 3 | 48 |
| mcpserver |  | 23 |  | 23 |
| mcptool |  | 77 |  | 77 |
| nocaller |  | 123 | 13 | 136 |
| proc |  | 26 |  | 26 |
| route |  | 22 |  | 22 |

## Cut edges (G7)

Rows of `out/cut.csv`: curated edges whose ends share no block, by writer and the blocks that must confirm.
A signature counts when it carries the edge's current `sig` (a digest of its ends, type and evidence); `unsigned` includes
the edges whose signature went stale: 0.

| writer -> signers | unsigned | disputed | confirmed | all |
|---|---|---|---|---|
| A -> L |  |  | 42 | 42 |
| A -> L\|W |  |  | 2 | 2 |
| A -> R |  |  | 176 | 176 |
| A -> W |  |  | 51 | 51 |
| L -> A |  |  | 14 | 14 |
| L -> A\|W |  |  | 1 | 1 |
| L -> R |  |  | 8 | 8 |
| L -> W |  |  | 21 | 21 |
| R -> A |  |  | 16 | 16 |
| R -> L |  |  | 77 | 77 |
| R -> L\|W |  |  | 6 | 6 |
| R -> W |  |  | 12 | 12 |
| T -> A |  |  | 4 | 4 |
| T -> L |  |  | 4 | 4 |
| T -> R |  |  | 5 | 5 |
| T -> W |  |  | 7 | 7 |
| W -> A |  |  | 182 | 182 |
| W -> L |  |  | 100 | 100 |
| W -> R |  |  | 148 | 148 |
| W -> T |  |  | 6 | 6 |

## Violations by code and block

Rows of `out/violations.csv`; the last block column holds rows without a block.

| severity, gate, code | T | L | R | A | W | - | all |
|---|---|---|---|---|---|---|---|

## The mechanical layer

- `imports` by resolution: inherited 2, relative 123, sibling 168, syspath 23.
- `calls` by resolution: exact 3125, name 496.
- `implements` by resolution: file-unique 5, home 81, list 22, named 60, same-comment 5, words 11.
- `refers_to` by resolution: basename 701, path 1134, relative 604.
- `.env.example` keys (names only): database_url, qwen_key, site_url, supabase_key, supabase_url, tax_db, tax_db_cache.
- UI fetch wrappers: request in apps/web/src/api.ts prefixes /api.
- Section citations that name a working paper under `sysgraph/process/` (outside the graph: no edge, no defect): 39 in 15 files.

### sys.path statements whose folder the program cannot compute (1)

- `agent/tools/codex_mcp.py` · 161 · str((PROJECT / script).parent)

### Imports of a repository module name that no path statement decides (0)


### TypeScript relative imports without a target (0)


### Tables not opened (1)

- `database/clause.csv` · header not read: the file is larger than 16777216 bytes

### Law content (D7)

- `in_jur: scope 'intl' is not made of jurisdiction codes`: 8
- `overrides: a class of rules (cap), not one rule: no edge`: 77
- `overrides: a class of rules (exclude), not one rule: no edge`: 1
- `overrides: a class of rules (exempt), not one rule: no edge`: 10
- `overrides: a class of rules (share), not one rule: no edge`: 1
- `tests: rules without a test that read no variable and no predicate (no defect)`: 27

### History (D8)

- commits read (`git log --no-merges`): 120
- commits that changed 2 to 25 file nodes (they create pairs): 52; more than 25 (they only add to the count of a pair): 10
- pairs changed together in at least 2 of the small commits (the `cochanges` edges): 515 of 2167 pairs seen

## Scope: what the owner no longer maintains

`sysgraph/schema/scope.csv`, the supervisor's table: a row without `target` states a rule (a `conv:scope.<name>` node), a row with a `target`
binds that node (a `governs` edge from the rule). A bound part stays in the graph and is marked: `query.py brief` says so
first, and its defects are listed apart below. `inside`: the nodes a rule with state `not_maintained` binds, the targets and
everything they contain.

| rule | state | since | bindings | inside |
|---|---|---|---|---|
| conv:scope.accounts | not_maintained | 2026-12-25 | 8 | 9 |
| conv:scope.cloud-deployment | not_maintained | 2026-12-25 | 2 | 2 |

- `conv:scope.accounts`: Accounts are not maintained: the sign-in page, sign-up, password recovery and e-mail confirmation. The local host has one local user and starts signed in. The owner, 2026-12-25: 现在不用维护上云，及登陆、注册之类了，只需要维护本地和supabase数据库
  - `api:POST /api/auth/callback` (sysgraph/schema/scope.csv:7): Called by the gate when an e-mail link returns (apps/web/src/auth.tsx); no server of the system declares it
  - `api:POST /api/auth/login` (sysgraph/schema/scope.csv:12): The stub behind the sign-in page: its only caller is that page, it takes no credential, and the local host starts signed in
  - `api:POST /api/auth/logout` (sysgraph/schema/scope.csv:13): The stub behind the sign-out entry of the sidebar's account row: the local run reaches it only when the user signs out by hand
  - `api:POST /api/auth/password` (sysgraph/schema/scope.csv:9): Called by the sign-in page to set a new password; no server of the system declares it
  - `api:POST /api/auth/recover` (sysgraph/schema/scope.csv:11): Called by the sign-in page in recovery mode; no server of the system declares it
  - `api:POST /api/auth/resend` (sysgraph/schema/scope.csv:8): Called by the sign-in page to resend the confirmation e-mail; no server of the system declares it
  - `api:POST /api/auth/signup` (sysgraph/schema/scope.csv:10): Called by the sign-in page in sign-up mode; no server of the system declares it
  - `file:apps/web/src/components/AuthPage.tsx` (sysgraph/schema/scope.csv:6): The page for sign-in, sign-up, recovery and resend; the local host starts signed in (apps/api/server.py: signed_in = True), so it shows only after signing out
- `conv:scope.cloud-deployment`: The cloud deployment is not maintained: the system is kept for the local run and the Supabase library. The owner, 2026-12-25: 现在不用维护上云，及登陆、注册之类了，只需要维护本地和supabase数据库
  - `env:site_url` (sysgraph/schema/scope.csv:4): The key of the environment template that holds the public address of the cloud edition (.env.example: Cloud only); no code reads it
  - `sec:README.md#local-and-cloud-editions` (sysgraph/schema/scope.csv:3): The section that describes the cloud edition (Render) beside the local one

## Defects the graph shows

A report, not a gate. What is listed here is a property of the system or of its documents as the graph records it:
a relation that exists and that no block has curated shows up here as well. Each list states what it counts.
An item that lies in a part the owner no longer maintains (the section above: its node, a container of it, or for a line of a
file the section or symbol around it is bound) is counted apart and listed last: it is not to be fixed.

| defect | to act on | in parts no longer maintained |
|---|---|---|
| Stale path mentions, not explained | 15 | 0 |
| Stale path mentions, explained by their block | 6 | 0 |
| Section citations that do not resolve | 1 | 0 |
| Section citations the program cannot resolve, explained by a `specifies` edge | 2 | 0 |
| Section citations that name no spec, explained by their block | 4 | 0 |
| Environment keys nothing reads or sets | 1 | 1 |
| Environment keys the code sets and nothing in the repository reads | 12 | 0 |
| Keys of the environment template without a node | 0 | 0 |
| Calls without an endpoint | 0 | 5 |
| Rules without a golden test | 0 | 0 |
| Functions and methods that nothing calls | 2 | 0 |
| Code without a test or check | 51 | 0 |
| Code without a spec | 52 | 1 |

### Stale path mentions, not explained (15)

A path written in a text file that is neither a node nor on disk nor ignored by git. Its owner explains one in `dismissed.jsonl` with the key shown and a reason; that closes no gate.

- `agent/retrieval_spec.md:63` · archive/old-model-2026-10-31/official/tools/graph.py · key `stale:agent/retrieval_spec.md:archive/old-model-2026-10-31/official/tools/graph.py`
- `agent/retrieval_spec.md:297` · archive/old-model-2026-10-31/literature/notes/ · key `stale:agent/retrieval_spec.md:archive/old-model-2026-10-31/literature/notes/`
- `agent/retrieval_spec.zh.md:61` · archive/old-model-2026-10-31/official/tools/graph.py · key `stale:agent/retrieval_spec.zh.md:archive/old-model-2026-10-31/official/tools/graph.py`
- `agent/retrieval_spec.zh.md:295` · archive/old-model-2026-10-31/literature/notes/ · key `stale:agent/retrieval_spec.zh.md:archive/old-model-2026-10-31/literature/notes/`
- `agent/tools/textutil.py:2` · archive/old-model-2026-10-31/official/tools/graph.py · key `stale:agent/tools/textutil.py:archive/old-model-2026-10-31/official/tools/graph.py`
- `agent/备忘.md:78` · agent/polish_agent_spec.zh.md · key `stale:agent/备忘.md:agent/polish_agent_spec.zh.md`
- `archive/polish-stage-2026-11-06/polish_agent_spec.md:5` · agent/polish_agent_spec.zh.md · key `stale:archive/polish-stage-2026-11-06/polish_agent_spec.md:agent/polish_agent_spec.zh.md`
- `archive/polish-stage-2026-11-06/polish_agent_spec.md:41` · agent/templates/flowchart.example.json · key `stale:archive/polish-stage-2026-11-06/polish_agent_spec.md:agent/templates/flowchart.example.json`
- `archive/polish-stage-2026-11-06/polish_agent_spec.md:88` · agent/templates/flowchart.example.json · key `stale:archive/polish-stage-2026-11-06/polish_agent_spec.md:agent/templates/flowchart.example.json`
- `archive/polish-stage-2026-11-06/polish_agent_spec.zh.md:7` · agent/polish_agent_spec.md · key `stale:archive/polish-stage-2026-11-06/polish_agent_spec.zh.md:agent/polish_agent_spec.md`
- `archive/polish-stage-2026-11-06/polish_agent_spec.zh.md:39` · agent/templates/flowchart.example.json · key `stale:archive/polish-stage-2026-11-06/polish_agent_spec.zh.md:agent/templates/flowchart.example.json`
- `archive/polish-stage-2026-11-06/polish_agent_spec.zh.md:86` · agent/templates/flowchart.example.json · key `stale:archive/polish-stage-2026-11-06/polish_agent_spec.zh.md:agent/templates/flowchart.example.json`
- `database/session_log.md:148` · archive/before-cloud-merge-2026-11-07/ · key `stale:database/session_log.md:archive/before-cloud-merge-2026-11-07/`
- `database/session_log.md:169` · archive/before-cloud-merge-2026-11-07/merge_changes.csv · key `stale:database/session_log.md:archive/before-cloud-merge-2026-11-07/merge_changes.csv`
- `database/session_log.md:197` · archive/before-cloud-merge-2026-11-07/clause.csv · key `stale:database/session_log.md:archive/before-cloud-merge-2026-11-07/clause.csv`

### Stale path mentions, explained by their block (6)

- `stale:database/database_mcp_spec.en.md:agent/案卷MCP规范.md` · sysgraph/blocks/L/dismissed.jsonl:35: The library's MCP spec still names this file by the Chinese name it had until commit 47b7d29 (2026-11-26, 'English masters'), which renamed it to agent/case_mcp_spec.zh.md; the master is agent/case_mc
- `stale:database/database_mcp_spec.en.md:optimization/优化层MCP规范.md` · sysgraph/blocks/L/dismissed.jsonl:34: The library's MCP spec still names this file by the Chinese name it had until commit 47b7d29 (2026-11-26, 'English masters'), which renamed it to optimization/optimization_mcp_spec.zh.md; the master i
- `stale:database/database_mcp_spec.en.md:rule/规则层MCP规范.md` · sysgraph/blocks/L/dismissed.jsonl:33: The library's MCP spec still names this file by the Chinese name it had until commit 47b7d29 (2026-11-26, 'English masters'), which renamed it to rule/rule_mcp_spec.zh.md; the master is rule/rule_mcp_
- `stale:database/数据库MCP规范.md:agent/案卷MCP规范.md` · sysgraph/blocks/L/dismissed.jsonl:38: The translation of the library's MCP spec still names this file by the Chinese name it had until commit 47b7d29 (2026-11-26, 'English masters'), which renamed it to agent/case_mcp_spec.zh.md; the mast
- `stale:database/数据库MCP规范.md:optimization/优化层MCP规范.md` · sysgraph/blocks/L/dismissed.jsonl:37: The translation of the library's MCP spec still names this file by the Chinese name it had until commit 47b7d29 (2026-11-26, 'English masters'), which renamed it to optimization/optimization_mcp_spec.
- `stale:database/数据库MCP规范.md:rule/规则层MCP规范.md` · sysgraph/blocks/L/dismissed.jsonl:36: The translation of the library's MCP spec still names this file by the Chinese name it had until commit 47b7d29 (2026-11-26, 'English masters'), which renamed it to rule/rule_mcp_spec.zh.md; the maste

### Section citations that do not resolve (1)

A `§n` in a comment or docstring for which the program finds no section (the reason is given; citations of the working papers under `sysgraph/process/` are not counted). Its owner explains one that means a spec section with a `specifies` edge from the section meant onto the citing file, the citing line as evidence; one that names no spec of the repository (a statute, a law a slicer cuts: the key is shown) in `dismissed.jsonl` with that key and a reason (S117), which closes no gate.

- `agent/tools/test_case_server.py` · 96 · §4.7a · no section 4.7a in the spec the file names (agent/case_mcp_spec.md) · preview whose first structure turns on a choice (§4.7a) · explain with a `specifies` edge

### Section citations the program cannot resolve, explained by a `specifies` edge (2)

- `apps/web/src/components/SearchView.tsx` · 10 · §4.3 · explained by sec:optimization/optimization_layer_spec.md#4.3 --specifies--> file:apps/web/src/components/SearchView.tsx
- `apps/web/src/components/SearchView.tsx` · 14 · §4.2 · explained by sec:optimization/optimization_layer_spec.md#4.2 --specifies--> file:apps/web/src/components/SearchView.tsx

### Section citations that name no spec, explained by their block (4)

- `cite:agent/tools/textutil.py:3:§4` · sysgraph/blocks/A/dismissed.jsonl:82: §4 of line 3. The citation names a section of the 'round-I synthesis', a literature note of the archived knowledge layer that line 2 names (archive/old-model-2026-10-31/...); neither that note nor arc
- `cite:agent/tools/textutil.py:3:§6` · sysgraph/blocks/A/dismissed.jsonl:83: §6 of line 3. The citation names a section of the 'round-I synthesis', a literature note of the archived knowledge layer that line 2 names (archive/old-model-2026-10-31/...); neither that note nor arc
- `cite:database/tools/build.py:1456:§55` · sysgraph/blocks/L/dismissed.jsonl:42: Both §55 of database/tools/build.py line 1456 (the docstring of slice_kr_pdf: 'the rate tables of 소득세법 §55, 법인세법 §55') name article 55 of the Korean Income Tax Act and Corporate Tax Act, laws the slic
- `cite:database/tools/build.py:1456:§55` · sysgraph/blocks/L/dismissed.jsonl:42: Both §55 of database/tools/build.py line 1456 (the docstring of slice_kr_pdf: 'the rate tables of 소득세법 §55, 법인세법 §55') name article 55 of the Korean Income Tax Act and Corporate Tax Act, laws the slic

### Environment keys nothing reads or sets (1)

`env` nodes that neither a `reads` nor a `writes` edge enters (beside each what else the graph knows of the key).

- `env:HF_HUB_OFFLINE` · block A · named, never read

### Environment keys the code sets and nothing in the repository reads (12)

`env` nodes that a `writes` edge enters and no `reads` edge: the code sets or removes the key for a process it starts, whose reader lies outside the repository. Listed apart from the keys above: to act on only when the key is set in vain.

- `env:ANTHROPIC_API_KEY` · block A · set by sym:agent/tools/orchestrate.py::claude_env
- `env:ANTHROPIC_AUTH_TOKEN` · block A · set by sym:agent/tools/orchestrate.py::claude_env, sym:agent/tools/orchestrate_codex.py::install; configures agent:analysis; configures agent:front; configures agent:review
- `env:ANTHROPIC_BASE_URL` · block A · set by sym:agent/tools/orchestrate.py::claude_env, sym:agent/tools/orchestrate_codex.py::install; configures agent:analysis; configures agent:front; configures agent:review
- `env:ANTHROPIC_MODEL` · block A · set by sym:agent/tools/orchestrate.py::claude_env, sym:agent/tools/orchestrate_codex.py::install; configures agent:analysis; configures agent:front; configures agent:review
- `env:ANTHROPIC_SMALL_FAST_MODEL` · block A · set by sym:agent/tools/orchestrate.py::claude_env, sym:agent/tools/orchestrate_codex.py::install; configures agent:analysis; configures agent:front; configures agent:review
- `env:CLAUDE_CONFIG_DIR` · block A · set by sym:agent/tools/orchestrate_codex.py::install; configures agent:analysis; configures agent:front; configures agent:review
- `env:CODEX_HOME` · block A · set by sym:agent/tools/codex_adapter.py::plan, sym:agent/tools/codex_adapter.py::prepare, sym:agent/tools/harness.py::process_env; configures agent:analysis; configures agent:front; configures agent:review
- `env:ENABLE_TOOL_SEARCH` · block A · set by sym:agent/tools/orchestrate.py::claude_env, sym:agent/tools/orchestrate_codex.py::install; configures agent:analysis; configures agent:front; configures agent:review
- `env:LANGSMITH_TRACING` · block A · set by file:agent/tools/orchestrate.py, sym:agent/tools/harness.py::process_env, sym:agent/tools/orchestrate.py::claude_env; configures file:agent/tools/orchestrate.py
- `env:MCP_SERVER_CONNECTION_BATCH_SIZE` · block A · set by sym:agent/tools/orchestrate.py::claude_env, sym:agent/tools/orchestrate_codex.py::install; configures agent:analysis; configures agent:front; configures agent:review
- `env:PYTHONIOENCODING` · block A · set by sym:agent/tools/harness.py::process_env
- `env:QWEN_API_KEY` · block A · set by sym:agent/tools/codex_mcp.py::main, sym:agent/tools/harness.py::process_env; configures agent:analysis; configures agent:front; configures agent:review

### Functions and methods that nothing calls (2)

Functions and methods (Python; exported TypeScript functions and classes, S134) their block dismissed from the candidate list `nocaller` with a reason that begins `dead:`: the block looked for a caller and found none (the reason says how).

- `sym:database/tools/owner.py::Owners.groups` · block L · sysgraph/blocks/L/dismissed.jsonl:39: dead: nothing calls it. Owners.groups(table, rows) (owner.py line 62) would give the owners of a list of rows; the code that holds an Owners object asks .of, .rows, .doc and .path only (upload.py, pul
- `sym:database/tools/slicers/_template.py::slice_doc` · block L · sysgraph/blocks/L/dismissed.jsonl:40: dead: nothing calls it, and by design: the file is the form a new slicer is copied from ('This file is an example and is not loaded', _template.py line 1; 'Copy it to <code>.py', line 3). build.load_s

### Code without a test or check (51)

Files with role `code` that no `tests`, `checks` or `expects` edge reaches directly: on the file, on a node inside it, or on a runtime node bound to it by `served_by`, `handled_by` or `exposes`. A file that only an edge on a directory above it covers is listed with that edge.

- `agent/run_codex.ps1` · nothing
- `agent/tools/access.py` · nothing
- `agent/tools/codex_hook.py` · nothing
- `agent/tools/doc_parse.py` · nothing
- `agent/tools/guard_hook.py` · nothing
- `agent/tools/hf_cache.py` · nothing
- `agent/tools/impact.py` · nothing
- `agent/tools/law_index.py` · nothing
- `agent/tools/make_agents.py` · nothing
- `agent/tools/make_codex.py` · nothing
- `agent/tools/mcp_call.py` · nothing
- `agent/tools/pack.py` · nothing
- `agent/tools/panel.py` · nothing
- `agent/tools/read_eval.py` · nothing
- `agent/tools/read_index.py` · nothing
- `agent/tools/reasons.py` · nothing
- `agent/tools/sections.py` · nothing
- `agent/tools/textutil.py` · nothing
- `agent/tools/words.py` · nothing
- `apps/api/atlas.py` · nothing
- `apps/api/feed.py` · nothing
- `apps/api/server.py` · nothing
- `apps/web/index.html` · nothing
- `apps/web/src/atlas.css` · nothing
- `apps/web/src/auth.css` · nothing
- `apps/web/src/chat-polish.css` · nothing
- `apps/web/src/components/BrandLoader.css` · nothing
- `apps/web/src/report-panel.css` · nothing
- `apps/web/src/run-panel.css` · nothing
- `apps/web/src/styles.css` · nothing
- `database/tools/coverage.py` · nothing
- `database/tools/dbsource.py` · nothing
- `database/tools/fetch.py` · nothing
- `database/tools/find.py` · nothing
- `database/tools/merge.py` · nothing
- `database/tools/ocr.py` · nothing
- `database/tools/owner.py` · nothing
- `database/tools/pairs.py` · nothing
- `database/tools/pull.py` · nothing
- `database/tools/recite.py` · nothing
- `database/tools/upload.py` · nothing
- `database/tools/watch.py` · nothing
- `database/tools/xfa_text.py` · nothing
- `database/viewer/index.html` · nothing
- `database/viewer/server.py` · nothing
- `export/export.py` · nothing
- `optimization/tools/fx.py` · nothing
- `optimization/tools/lever_audit.py` · nothing
- `optimization/tools/savings_map.py` · nothing
- `rule/tools/build.py` · nothing
- `rule/tools/common.py` · nothing

### Code without a spec (52)

Files with role `code` that no `specifies` edge reaches directly (same sense) and that name no spec section themselves (no `implements` edge). A file that only an edge on a directory above it covers is listed with that edge.

- `export/export.py` · nothing
- `agent/run_codex.ps1` · only through its folder: file:goals.en.md on dir:agent/
- `agent/tools/hf_cache.py` · only through its folder: file:goals.en.md on dir:agent/
- `agent/tools/make_codex.py` · only through its folder: file:goals.en.md on dir:agent/
- `agent/tools/words.py` · only through its folder: file:goals.en.md on dir:agent/
- `apps/api/atlas.py` · only through its folder: file:goals.en.md on dir:apps/api/
- `apps/api/feed.py` · only through its folder: file:goals.en.md on dir:apps/api/
- `apps/web/index.html` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/App.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/api.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/atlas.css` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/attachments.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/auth.css` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/auth.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/chat-polish.css` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/AnswerText.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/Brand.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/BrandLoader.css` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/BrandLoader.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/ChatMenu.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/ClauseDialog.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/Composer.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/Conversation.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/CountryPage.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/DetailsPanel.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/FileWindow.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/Glossary.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/HintButton.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/ReportPanel.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/RunGraph.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/RunPanel.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/Sidebar.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/TaxAtlas.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/ThoughtBlock.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/Welcome.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/atlasFormat.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/atlasMap.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/components/worldMap.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/hooks/useOverlayFocus.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/hooks/useRun.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/hooks/useWorkspace.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/locale.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/locales/errors.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/locales/zh.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/main.tsx` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/report-panel.css` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/run-panel.css` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/styles.css` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/vite-env.d.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `apps/web/src/workspace.ts` · only through its folder: file:goals.en.md on dir:apps/web/
- `database/tools/xfa_text.py` · only through its folder: file:goals.en.md on dir:database/, sec:database/database_spec.en.md#4.9 on dir:database/tools/
- `database/viewer/index.html` · only through its folder: file:goals.en.md on dir:database/

### In parts the owner no longer maintains: not to be fixed (7)

The last cell of a line names the rule that binds the place.

Environment keys nothing reads or sets (1):

- `env:site_url` · block W · named, never read · conv:scope.cloud-deployment

Calls without an endpoint (5):

- `api:POST /api/auth/callback` · block W · called by sym:apps/web/src/auth.tsx::AuthGate · conv:scope.accounts
- `api:POST /api/auth/password` · block W · called by sym:apps/web/src/components/AuthPage.tsx::AuthPage · conv:scope.accounts
- `api:POST /api/auth/recover` · block W · called by sym:apps/web/src/components/AuthPage.tsx::AuthPage · conv:scope.accounts
- `api:POST /api/auth/resend` · block W · called by sym:apps/web/src/components/AuthPage.tsx::AuthPage · conv:scope.accounts
- `api:POST /api/auth/signup` · block W · called by sym:apps/web/src/components/AuthPage.tsx::AuthPage · conv:scope.accounts

Code without a spec (1):

- `apps/web/src/components/AuthPage.tsx` · only through its folder: file:goals.en.md on dir:apps/web/ · conv:scope.accounts

## The carrying relation and its core

An arc a -> b: a change of a is carried to b by one edge of a carrying type (`schema/edge_types.csv`, column `impact`: calls, calls_api, cites, configures, depends_on, exposes, generates, handled_by, imports, interpreted_by, invokes, offers, prompted_by, reads, runs, served_by, serves, uses, uses_param, uses_pred, uses_var, writes),
an edge that ends on a directory, a set or a folder pattern counting for the files, sets and patterns inside it (a `generates` or
`writes` edge only for those without such an edge of their own and outside every folder between that has one: the nearest producer),
a `reads` or `writes` edge at a class for its methods. 11530 arcs; 4301 of the 5503 nodes
have one. A strongly connected component is a set of nodes each of which is carried to every other by a walk as `query.py impact`
takes it: a code file that the change reached as code does not pass it to the readers of its bytes (charter §4.1). Inside one, the
closure of every node is the same set, which is why `impact` lists layers by distance and not the closure.

Components of more than one node: 11, holding 899 nodes; the largest has 867.

### Component 1: 867 nodes

- by kind: agent 1, cmd 10, dir 5, env 16, ext 1, file 90, flow 1, mcp 5, mcptool 58, pat 111, set 3, sym 566
- by block: A 382, A+W 1, L 149, L+W 1, R 288, W 46
- the 12 nodes with the most arcs inside it (arcs in and out): `ext:supabase` 172, `sym:database/tools/pull.py::update` 126, `sym:agent/tools/read_core.py::Reader.map` 107, `sym:agent/tools/read_core.py::Reader.get` 106, `sym:agent/tools/codex_files.py::Files.list_files` 98, `sym:agent/tools/codex_files.py::Files.search` 98, `sym:agent/tools/read_core.py::Reader.ref_texts` 98, `sym:agent/tools/codex_files.py::Files.read_file` 97, `sym:agent/tools/codex_files.py::Files.read_image` 97, `sym:optimization/tools/optimize.py::Optimizer.products` 51, `sym:database/tools/upload.py::lead_files` 43, `file:optimization/tools/optimize.py` 42

### Component 2: 10 nodes

- by kind: file 1, pat 8, sym 1
- by block: L 10
- its nodes: `sym:export/export.py::main` 17, `file:export/export.py` 9, `pat:export/out/` 3, `pat:export/out/jurisdictions/<id>.json` 3, `pat:export/out/manifest.json` 3, `pat:export/out/mapping.csv` 3, `pat:export/out/summary.csv` 3, `pat:export/out/tables/<name>.<ext>` 3, `pat:export/out/treaties.csv` 3, `pat:export/out/treaties.json` 3

### Component 3: 4 nodes

- by kind: sym 4
- by block: T 4
- its nodes: `sym:sysgraph/tools/sg_python.py::Resolver.class_of` 3, `sym:sysgraph/tools/sg_python.py::Resolver.lookup` 3, `sym:sysgraph/tools/sg_python.py::Resolver.module_at` 2, `sym:sysgraph/tools/sg_python.py::Resolver.stated` 2

### Component 4: 3 nodes

- by kind: file 1, pat 1, sym 1
- by block: L 3
- its nodes: `pat:database/.clause_before.csv` 3, `sym:database/tools/clause_diff.py::main` 3, `file:database/tools/clause_diff.py` 2

### Component 5: 3 nodes

- by kind: sym 3
- by block: T 3
- its nodes: `sym:sysgraph/tools/sg_python.py::PyMod.visit` 4, `sym:sysgraph/tools/sg_python.py::PyMod.visit_class` 2, `sym:sysgraph/tools/sg_python.py::PyMod.visit_def` 2

### Component 6: 3 nodes

- by kind: sym 3
- by block: T 3
- its nodes: `sym:sysgraph/tools/sg_python.py::Resolver.find` 2, `sym:sysgraph/tools/sg_python.py::Resolver.module` 2, `sym:sysgraph/tools/sg_python.py::Resolver.walk_paths` 2

### Component 7: 2 nodes

- by kind: file 2
- by block: W 2
- its nodes: `file:apps/web/src/auth.tsx` 2, `file:apps/web/src/components/AuthPage.tsx` 2

### Component 8: 2 nodes

- by kind: file 2
- by block: W 2
- its nodes: `file:apps/web/src/components/RunGraph.tsx` 2, `file:apps/web/src/components/RunPanel.tsx` 2

3 smaller components (sizes 2, 2, 2) are not listed.

## Graph metrics

### Curated edges by type and by the block that wrote them

Rows of `out/edges.csv` with source `curated` or `mech+curated`; the block is the writer (the block of the first evidence file).

| type | T | L | R | A | W | all |
|---|---|---|---|---|---|---|
| calls | 50 | 46 | 55 | 68 | 174 | 393 |
| calls_api |  | 5 |  |  | 52 | 57 |
| checks | 41 | 33 | 45 | 33 | 5 | 157 |
| configures | 2 | 5 |  | 60 | 14 | 81 |
| decides |  | 36 |  |  |  | 36 |
| depends_on | 2 | 12 | 5 | 12 | 14 | 45 |
| documents | 10 | 57 | 8 | 83 | 145 | 303 |
| expects |  | 1 | 7 |  | 13 | 21 |
| exposes | 18 | 42 | 113 | 103 | 4 | 280 |
| flows_to |  |  |  | 12 |  | 12 |
| generates | 7 | 24 | 34 | 35 | 17 | 117 |
| governs | 1 | 70 | 67 | 103 | 160 | 401 |
| handled_by |  | 10 |  |  | 31 | 41 |
| imports |  | 5 | 1 | 4 | 2 | 12 |
| invokes | 2 | 5 |  | 20 | 5 | 32 |
| mirrors | 11 | 77 | 42 | 117 | 117 | 364 |
| offers |  |  |  | 123 |  | 123 |
| prompted_by |  |  |  | 22 | 1 | 23 |
| reads | 92 | 242 | 222 | 478 | 51 | 1085 |
| realised_by |  |  |  |  | 152 | 152 |
| runs |  |  |  | 16 | 5 | 21 |
| served_by |  |  |  | 22 |  | 22 |
| serves |  | 1 |  |  | 3 | 4 |
| specifies | 26 | 84 | 177 | 284 | 9 | 580 |
| supersedes |  |  |  | 2 |  | 2 |
| tests | 14 | 23 | 46 | 81 | 38 | 202 |
| translates | 1 | 4 |  |  | 2 | 7 |
| uses |  |  |  | 24 |  | 24 |
| writes | 8 | 106 | 120 | 200 | 38 | 472 |

### Where the curated `reads` and `writes` edges sit

By the kind of their source (charter §7: at the symbol that does the access, builds the path or hands down the content;
at a class whose instances hold the data; from a `cmd` what the command declares; from an agent the case files it reads itself).

| type and holder | T | L | R | A | W | all |
|---|---|---|---|---|---|---|
| reads, held by: agent |  |  |  | 54 |  | 54 |
| reads, held by: class |  | 1 | 29 | 3 |  | 33 |
| reads, held by: cmd |  |  | 11 |  | 6 | 17 |
| reads, held by: file |  | 1 | 1 | 2 | 7 | 11 |
| reads, held by: function | 72 | 200 | 64 | 293 | 31 | 660 |
| reads, held by: method | 20 | 40 | 117 | 126 | 7 | 310 |
| writes, held by: cmd |  |  | 1 |  |  | 1 |
| writes, held by: file |  |  |  | 1 |  | 1 |
| writes, held by: function | 8 | 99 | 15 | 134 | 22 | 278 |
| writes, held by: method |  | 7 | 104 | 65 | 16 | 192 |

### Producing edges that end on a folder

`generates` and `writes` edges that end on a directory, a set or a folder pattern: 58, on 25 folders. By the nearest producer
(charter §4.1) such an edge stands for a node inside only when the node has no producing edge of its own and no folder between
has one; one that stands for none is written for the folder as a whole or for files inside that have no node. By what they stand
for: no node inside 31, stands for every node inside 3, stands for none of the nodes inside 23, stands for some of the nodes inside 1.

| folder | nodes inside | the edges stand for | edges by type and writer |
|---|---|---|---|
| dir:database/samples/ | 4 | 4 | writes L 1 |
| dir:database/tools/ | 23 | 23 | writes L 1 |
| dir:database/viewer/ | 2 | 2 | writes L 1 |
| dir:sysgraph/out/ | 5 | 0 | writes T 1 |
| pat:.cache/remote/<id>/ | 0 | 0 | generates L 1, writes L 3 |
| pat:.codex/claude-runtime/<id>/ | 0 | 0 | writes A 1 |
| pat:.codex/runtime/<case>/<agent>-<id>/ | 2 | 0 | writes A 1 |
| pat:apps/web/dist/ | 0 | 0 | generates W 1 |
| pat:apps/web/node_modules/ | 0 | 0 | generates W 1 |
| pat:cases/<case>/ | 97 | 0 | writes A 1, writes W 1 |
| pat:cases/<case>/intake/products/<run>/ | 29 | 0 | generates R 1, writes R 2 |
| pat:cases/<case>/intake/products/<run>/conduct/<name>/ | 0 | 0 | generates R 1, writes R 2 |
| pat:cases/<case>/intake/products/<run>/relocation/<id>/ | 0 | 0 | generates R 1, writes R 2 |
| pat:cases/<case>/log/reviewed/<node>/ | 0 | 0 | writes A 2 |
| pat:cases/<case>/report/<run>/ | 28 | 2 | writes A 1 |
| pat:cases/<case>/report/<run>/frame/ | 8 | 0 | writes A 1 |
| pat:cases/<case>/report/<run>/sections/ | 1 | 0 | writes A 5 |
| pat:database/.pulled/ | 1 | 0 | writes L 5 |
| pat:database/ocr/.parts/<id>/ | 0 | 0 | generates L 1, writes L 1 |
| pat:export/out/ | 7 | 0 | generates L 1, writes L 1 |
| pat:optimization/products/<case>/ | 1 | 0 | generates R 1, writes R 2 |
| pat:optimization/products/test-<id>/ | 0 | 0 | generates R 1, writes R 1 |
| set:database/ocr/** | 0 | 0 | generates L 1, writes L 3 |
| set:database/raw/** | 0 | 0 | writes L 4 |
| set:database/text/** | 0 | 0 | generates L 1, writes L 3 |

### The widest first layers

A step is one arc of the carrying relation (the section above): the nodes a change of a node reaches at distance 1 of
`query.py impact`, members of a folder and methods of a class included, without the rule of the code file reached as code.

The 10 nodes whose change is carried to the most nodes in one step: `var:payee_resident` 221, `ext:supabase` 167, `lawdoc:my.ita1967.updated2026.en` 109, `pred:bo` 104, `lawdoc:sg.ita1947` 77, `lawdoc:id.tax-law-compilation-2022` 73, `lawdoc:in.law.ita2025.fa2026.en` 69, `pred:ppt` 69, `lawdoc:kr.income-tax-act.20260701.ko` 68, `sym:database/tools/pull.py::update` 67.

The 10 nodes that the most nodes carry a change to in one step: `sym:agent/tools/read_core.py::Reader.get` 108, `sym:agent/tools/read_core.py::Reader.map` 106, `sym:agent/tools/read_core.py::Reader.ref_texts` 102, `sym:agent/tools/codex_files.py::Files.search` 100, `sym:agent/tools/codex_files.py::Files.list_files` 99, `sym:agent/tools/codex_files.py::Files.read_file` 99, `sym:agent/tools/codex_files.py::Files.read_image` 99, `sym:database/tools/pull.py::update` 75, `sym:sysgraph/tools/selftest.py::World.__init__` 48, `agent:review` 46.

### Nodes that no edge but `contains` touches

Rows of `out/nodes.csv` that are the end of no edge of another type, by kind: block 5, dir 10, file 8, sec 199, sym 21, table 45, var 3; 291 in all.


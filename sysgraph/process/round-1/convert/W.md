> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder W, round 1, phase 2 (CONVERT): report". It records the state of the graph and the repository on 2026-12-25,
> the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row
> "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day.
> Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`,
> `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder W, round 1, phase 2 (CONVERT): report

2026-12-25. Block W: `apps/`, `case_end2end/`, `case_end2end_jp/`, `ui/`, the repository root. HEAD `6231c76`, branch
`ui-shell` (head of the test build's STATUS.md).

Every number is counted by a program over the file named beside it; the scripts were scratch files and are deleted, so
each definition says how to recount. "Test build" is `build.py --out <scratch>` of 11:45:22, made after the last
change of another block's sources that I saw (T, 11:34 to 11:37):
`nodes=5389 edges=24059 errors=0 warnings=0 open_candidates=0 uncountersigned=785 unverified=0 hash=a4bccc7becc8981e`.
Every line number of an original in this report was printed from the file in a last pass before writing (section 9).

## 1. Delivered

| File in `sysgraph/blocks/W/` | Rows | In this phase |
|---|---|---|
| `nodes.jsonl` | 153 | +9, none dropped, none changed |
| `edges.jsonl` | 929 | +396, -136, 533 kept (1 of them changed) |
| `dismissed.jsonl` | 3 | 6 before: three became nodes and edges (S22) |
| `NOTES.md` | 60 lines | rewritten: the block after the conversion |
| `sets.jsonl`, `local_files.jsonl`, `file_attrs.jsonl` | 3, 2, 85 | byte-identical to phase 1 |

No `countersign.jsonl` (phase 3). Done criterion, `python sysgraph/tools/build.py --check --block W --candidates`,
11:45:02: block W errors 0, warnings 0, open candidates 0, cut edges to sign 68, unverified 0 (whole graph as above);
the same line and hash again at 11:55:02, after the report was written and the scratch folder deleted.

## 2. Counts

| What | Number | Definition and source |
|---|---|---|
| Curated nodes | 153 | rows of `nodes.jsonl`: req 60, api 27 (5 with `attrs.declared=no`), conv 26, env 14, ext 13, pat 7, cmd 6; all `verified` |
| Curated edges | 929 | rows of `edges.jsonl`: governs 162, documents 152, realised_by 143, mirrors 121, calls 60, reads 52, calls_api 52, tests 38, handled_by 31, writes 25, generates 17, depends_on 14, configures 14, expects 12, specifies 9, checks 5, runs 5, invokes 5, exposes 4, serves 3, imports 2, translates 2, prompted_by 1; all `verified`; 929 of 929 carry a `note` |
| Against phase 1 | +396, -136 | by key (src, type, dst) against my copy of the phase-1 files (144 nodes, 669 edges). Added: documents 147, mirrors 121, calls 60, calls_api 52, reads 8, checks 4, governs 3, translates 1. Dropped: documents 85 and calls_api 39 (file-level rows, written anew from a section or a symbol), reads 8 (file-level reads of `atlas.py`), handled_by 4 (second handlers of the atlas routes) |
| New nodes | 9 | the five undeclared routes (4.1), `env:site_url`, `ext:bge-m3`, `ext:qwen3-reranker`, `ext:qwen3-vl` (the three models README.md:62 and requirements.txt:22 name; A declares them too, shared kind) |
| Evidence | 1,975 quotes, 114 files | `ev` items of the 929 rows; files by block: W 70, A 19, R 17, L 8. The 397 new or changed rows: 882 quotes from 74 files (W 52, A 12, R 6, L 4) |
| W in the test build | 491 nodes, 1,969 edges | `nodes.csv` rows with block W: 138 curated (133 of the kinds above, 3 sets, 2 local files; the other 20 `env`/`ext` rows are shared nodes labelled with several blocks, such as `A+W`) and 353 mechanical; `edges.csv` rows with block W: 929 curated, 1,040 mechanical |
| Cut edges W wrote | 420 | `cut.csv` rows with writer W; to sign: A 178, R 147, L 95; by type governs 122, realised_by 103, documents 44, reads 32, mirrors 31, calls 20, writes 19, expects 12, generates 9, specifies 7, checks 5, runs 5, depends_on 4, serves 2, invokes 2, prompted_by 1, configures 1, imports 1 |
| Cut edges W signs | 68 | `cut.csv` rows with W among the signers: 67 for W alone, 1 shared with A; writers A 28, L 22, R 12, T 6; mirrors 54, reads 9, documents 3, configures 2 |
| Tracked files of the block | 108 | `git ls-files -z`: `apps/web/` 55, `case_end2end/` 34, root 11, `apps/api/` 4, `case_end2end_jp/` 3, `ui/` 1; 83 are file nodes with a role, 25 members of three sets; none in neither or in both |

## 3. Method

1. Read first, from the files: `LEDGER.md` (Scope; S1 to S51; later the draft S52 to S63), `CHARTER.md` (§13 and what it
   names), `schema/scope.csv`, `blocks/T/NOTES.md`, `construct/T-1b.md` §4, my `construct/W.md`.
2. Six scripted parts on a scratch copy of the phase-1 files (UI calls; host calls and atlas; project documents;
   mirrors; two sweeps of what was left). An operation takes each quote from the original, opened by the script, by line
   number or by a needle that must stand on exactly one line, and fails otherwise. Replayed in memory at the end of the
   phase, the six parts reproduce 927 of the 929 edges row for row, the 153 nodes and the 3 dismissals; the two other
   edges were added singly (4.4). 20 quotes stand on more than one line of their file (the tools allow three).
3. Whole classes, not samples: every `fetch` and `request` of the UI; every call in `server.py` and `atlas.py` that the
   program does not resolve; every label table, type, constant and text of W that restates what another place defines;
   every key, external, command and folder the project documents name.
4. Twelve test builds into the scratch folder with `--out`, the questions with `query.py --snapshot`; never the plain
   build. The check was green at each step; the last runs are in the header and section 1.

## 4. The conversions

### 4.1 S22: calls without an endpoint

| Node (`attrs.declared=no`) | Called at | `calls_api` from |
|---|---|---|
| `api:POST /api/auth/callback` | `apps/web/src/auth.tsx:27` | `sym:apps/web/src/auth.tsx::AuthGate` |
| `api:POST /api/auth/resend` | `apps/web/src/components/AuthPage.tsx:36` | `sym:apps/web/src/components/AuthPage.tsx::AuthPage` |
| `api:POST /api/auth/password` | `AuthPage.tsx:63` | the same symbol |
| `api:POST /api/auth/signup` | `AuthPage.tsx:68` (template) | the same symbol |
| `api:POST /api/auth/recover` | `AuthPage.tsx:68` (template) | the same symbol |

The ids are exactly the requested ones. Check: `git grep` for `auth/(callback|resend|password|signup|recover|login|
logout|session)` and `/api/auth` over the tracked tree (without `sysgraph` and the closed library folders) finds
declarations only at `apps/api/server.py:631, 636, 643` (session, login, logout); the library viewer's two local files
hold no "auth". The dismissal of the template call stays and names both routes; its check: `mode` is one of login,
signup, recover, resend (`AuthPage.tsx:14`), resend returns at line 59, the recovery branch posts the password route at
63, login is posted at 65, so line 68 is reached with signup or recover only. The two other dismissals (the bundled
map file fetched by `atlasMap.ts` and `worldMap.ts`) stand as in phase 1.

### 4.2 S20: `env:site_url`

Declared with `reader: none`; three `documents` edges: `file:.env.example` (line 20, comment at 19),
`sec:README.md#keys-and-env` (line 50), `sec:deploy_guide.en.md#4` (line 99). Check: `git grep -i site_url` finds
these three lines and nothing else; `render.yaml`, which both comments name, is neither tracked nor on disk.

### 4.3 S25: stale mentions

`--check --block W --stale`: 5, all in `deploy_guide.en.md` (lines 11, 12, 45, 81, 102: `apps/api/main.py`,
`apps/knowledge_api/` twice, `apps/api/auth.py` twice). The file is bound by the scope table, the build lists them
under "In parts the owner no longer maintains": no `stale:` row written. W has no other stale mention.

### 4.4 O13: 121 `mirrors`

Rule (in NOTES.md): written where W's side declares or lists what another place defines; not for a single value tested
in passing, the keys of a request body, or `KEYS` of `feed.py`; an edge about one program ends on the program. Each
carries `attrs.what`. From a file 54, a symbol 44, a section 23; onto a file 55, a symbol 42, a house rule 20, a section
4; 90 inside W, 31 cut (A 15, L 8, R 8).

- 20 end on a house rule that a document restates (among them six from the deploy guide, section 5).
- 22 start at `sym:apps/web/src/locales/zh.ts::zh`: the Chinese of the UI strings of each file (304 of the 304 string
  literals of `zh.ts` are keyed to their 21 files, by program) and of the error table.
- 79 single places: 19 TypeScript types against the host function that builds the dictionary (`api.ts` 9 atlas types,
  `workspace.ts` 8, `attachments.ts` 1, `auth.tsx` 1), and 60 others, for example:
  `RunPanel.tsx`, `RunGraph.tsx` and `steps_of` against the nodes of the flow (`orchestrate.py::build_graph`);
  the stop codes; the form of a case id and of a run id; the start marker `[[START_RUN]]`; the attachment marker and
  the request header; `ISO` and `ANCHOR`, each written twice; the jurisdictions of the maps against
  `database/jurisdiction.csv`; `SearchView.tsx` against `Optimizer.labels`, `node_id` and `optimization/move.csv`; the
  word counter `note_words` against `report_form.py::counted_words`; README's folder table against AGENTS.md's.
- Added singly after the six parts, each checked in the originals by program before saving:
  `sym:apps/web/src/locales/errors.ts::errors --mirrors--> sym:agent/tools/orchestrate.py::classify` (the failure codes
  of a turn: `errors.ts:14-15`, `orchestrate.py:228`, `server.py:805`, `api.ts:72`), and
  `file:requirements.txt --mirrors--> file:database/requirements.txt` (L's lead: `requirements.txt:24` "same pins as
  database/requirements.txt"; lines 25 to 30 equal lines 8 to 13 of L's local file, six pins).

### 4.5 What phase 1 left open and the rulings now allow

- **S16, 60 curated `calls`, all `dynamic=yes`.** UI 17 (14 JSX renders, 3 hook calls: the chain from `main.tsx` to
  every calling component; the program extracts imports and no calls from TypeScript). Host 43: 18 methods of the object
  the factory `Turn()` returns, 13 from `atlas.py` through loaded objects (11 kept in its state dictionary, 2 classes of
  the module loaded with importlib), 5 methods of the object `orch.case()` returns, 4 functions handed to `atlas_call`,
  1 handed to `asyncio.to_thread`, 1 thread target, 1 function of the module `orch.imp()` returns. 23 of the 43 stay
  inside W, 7 go to A, 7 to R, 6 to L.
- **52 `calls_api`, all from the symbol that holds the calling line** (39 moved from the file, 13 new): 16 symbols onto
  26 endpoints, every one of mine but the mount; 25 carry `attrs.through` (the call passes the `api` object, a hook or
  a callback prop).
- **152 `documents`**: 118 from the innermost section that says it, 34 from a file: five files that have no sections
  (`requirements.txt` 14, `.env.example` 11, `RunGraph.tsx` 5, `manifest.csv` 2, `.gitattributes` 1) and the memo
  `ui/备忘.md` (1, its quotes stand in several sections). 28 end on an `env` and 29 on an `ext` (S20): 13 of my 14 keys
  and 12 of my 13 externals have such an edge of mine. The two without: `env:TAXRORA_API_URL`, named by no document
  ("Seen in the system" 13), and `ext:taskkill`, named only by A's orchestration spec (line 149). 17 end on an `api`:
  README's API table 13, the deploy guide 4.
- **Atlas.** The 8 file-level `reads` of `atlas.py` became 7 at the function that takes the table and 1 on the folder
  `dir:apps/api/locales/` (S18: the module loads every `*.json` there); the tables `atlas.py` reaches only through L's
  and R's readers (`clause.csv`, `treaty.csv`, `variable.csv`, `predicate.csv`) now hang on those readers and my `calls`.
  The four second `handled_by` of the atlas routes are gone (S19: the handler is the route function, which calls the
  atlas function). One `translates`: `atlas.py` is the English master of `locales/zh.json` (its line 2 says so).
- **4 `checks`, 3 `governs`.** `feed.py::client_text`, `send_message`, `card_turn` and `relay` check A's rule
  `conv:no-system-identifiers-in-client-text`; A's `conv:client-words-recorded-by-host` governs `send_message`
  (`server.py:772`); `conv:never-print-key-values` governs the two places that redact a turn's files
  (`CodexTurn.payload`, `server.py:214`; `ClaudeTurn.outcome`, `:269-270`).

### 4.6 The legs of charter §9.1 on W's turf (test build; mechanism read in the originals)

| Leg | `query.py path A B --flow` | The walk is the mechanism |
|---|---|---|
| chat endpoint → front agent | 2 steps | `handled_by` `send_message` (`server.py:762`), `runs agent:front` (`:773`, cut) |
| chat endpoint → orchestrator command | 3 steps, to each command | `send_message` calls `start_run` (`:840`, when the front's reply, or the reply of the card turn, holds the start marker: `:807`, `:835-838`), which `invokes` `cmd:agent/tools/orchestrate_codex.py run` (`:491`, default) or `cmd:agent/tools/orchestrate.py run` (`:489`); `Popen` at `:493` |
| run endpoint → orchestrator command | 3 steps, to each command | `handled_by` `resume_run` (`:914`), call of `start_run` (`:919`), then as above |
| front agent → intake files (A's leg) | 4 steps | `agent:front` uses `mcp:tax-case-front`, which offers `write_intake`, exposed by `Case.write_intake`, which writes `facts.json` |
| UI component → endpoint → handler (path 6) | 26 of my 27 endpoints from `file:apps/web/src/main.tsx`: 3 in 2 steps (session, callback, logout), 19 in 3, 4 in 4 (atlas clause, country, glossary; case search) | each of the 21 declared routes reaches its handler in 1 step; examples read: `TaxAtlas` (`:29`) → map → `atlas_map` (`:1006`) → `map_data` (`:1008`); `ReportPanel` (`:211`) → panel → `panel_state` (`:963`) → `agent/tools/panel.py::view` (`:977`); `main.tsx` → `App` → `ReportPanel` → `ClauseDialog` (`:17`) → clause → `atlas_clause` → `atlas.clause` |

- **The mount.** The graph has no flow walk from `main.tsx` to `api:MOUNT /` (a browser calls it, no UI code). A
  change of `main.tsx` is carried to it in 4 steps: `index.html` imports it (`apps/web/index.html:14`),
  `cmd:npm:build@apps/web` reads `index.html` and generates `pat:apps/web/dist/` (`apps/web/package.json:8`), which the
  mount serves (`server.py:1033`).
- **No direct edge was missing on my side.** The one detour: the shortest flow walk from the chat endpoint to
  `intake/facts.json` has 5 steps and avoids the front agent: `ClaudeTurn.outcome` rewrites its turn's stream
  (`server.py:269`), A's `codex_adapter.py::call_agent` reads a stream (`:296`) and creates the case folder (`:271`),
  which contains the file. Each edge is true, but the walk joins two different files of one pattern
  (`log/runs/<id>-<node>.jsonl` stands for every turn's stream). The mechanism is the two legs above (2 + 4 steps), so
  the leg has to be asked with the station `agent:front`.
- **Tables to the atlas routes (carry).** `database/clause.csv` → `Library.clause` → `atlas.clause` → `atlas_clause` →
  route, 4 steps; `doc.csv` 3; `param.csv` → country 3; `treaty.csv` 4; `jurisdiction.csv` → map 4; `rule/variable.csv`
  → `Query.variables` → `terms` → glossary 5; `rule/rule.csv` → `atlas.version` → map 4.
- **Limit (R's and T's).** The graph has no carry walk from `file:rule/rule.csv` to `sym:rule/tools/eval.py::eval_cell`
  or to `sym:apps/api/atlas.py::cell`, nor from `file:database/param.csv` to `cell`: R's `reads` of the rule tables
  stand on the class `RuleSet`. The map's cells are computed by `cell` through `eval_cell` (`atlas.py:83-96`), so the
  walk from `rule.csv` to the map route above passes the version stamp, not the evaluation. R reports the same limit;
  the draft S55 answers it. Nothing to add on my side: `atlas.state` only constructs the objects.

## 5. For the supervisor: scope

The five bound targets fit the originals: the guide states its one job in lines 3 to 7; AGENTS.md:3-15 is the section;
`conv:deploy-guide-first` keeps its node, its evidence (AGENTS.md:5, 9, 15) and its two `governs` edges (`repo:.`,
`file:AGENTS.md`), and `brief` prints "NO LONGER IN FORCE (conv:scope.cloud-deployment)" wherever the rule is shown;
README.md:83-95 is the section; `AuthPage.tsx` shows only when the session has no user (`auth.tsx:60`), and the host
starts signed in (`server.py:88, 633`). Nothing was removed or dismissed because of the decision.

**To add**

| Target | Rule | Evidence |
|---|---|---|
| `env:site_url` | `scope.cloud-deployment` | `.env.example:19` "Cloud only: the public address of the deployment (render.yaml sets it there and overrides this file)."; README.md:50 "The cloud only"; no reader (4.2). It would leave "Environment keys without a reader" |
| the five nodes of 4.1 | `scope.accounts` | as you planned; only the sign-in gate's link callback and the bound page call them. "Calls without an endpoint" would show 0 to act on |
| `api:POST /api/auth/login` | `scope.accounts` | its only caller is the bound page (`AuthPage.tsx:65`; no other mention under `apps/web/src`); the handler takes no credential (`server.py:636-640`) |

**For you to decide: `api:POST /api/auth/logout`.** Its callers are maintained code: `AuthGate.logout` (`auth.tsx:54`),
handed through `useAuth()` to the account row of the sidebar (`Sidebar.tsx:45, 142`). After a sign-out the session has
no user and the only way back without restarting the host is the bound page and the login route. So either the local
sign-out belongs to the accounts (bind the route, and say in the rule's text that the account row, a line without a
node, is its entrance), or it belongs to the local run (then the login route and the page's login mode are still
needed, and binding the whole page file is too wide). The owner's words name login ("登陆"); I would bind both routes.

**Rightly unbound**

- `apps/web/src/auth.tsx`: on the start-up path of every page load (`main.tsx:14`); the app renders only inside it
  (`auth.tsx:63`) after the session call (`:41`). Lines 21 to 40 (the e-mail link callback) and 46 to 47 (the
  `taxora:unauthorized` event) serve accounts only, but the file is one function.
- `api:GET /api/auth/session`: that call.
- `apps/web/src/auth.css`: loaded at start-up (`main.tsx:8`); lines 1 to 40, 57, 58, 60 and 61 style the sign-in page
  (classes that only `AuthPage.tsx` uses), 41 the shell the gate wraps the app in (`auth.tsx:63`), 59 and 62 serve both,
  42 and 43 the account row, 44 to 56 restyle the sidebar.

**Nothing to take away.** Three remarks:

1. The deploy guide is bound as a whole while three of its sections restate rules that are in force: my six `mirrors`
   (`#0` → `conv:keys-not-in-git`, `conv:never-print-key-values`; `#3` → `conv:law-content-is-not-code`; `#do-not` →
   `conv:never-print-key-values`, `conv:no-baidu-components`, `conv:upload-only-when-asked`). The rules are AGENTS.md's,
   so nothing is lost; `impact` marks the guide's section NOT MAINTAINED, `brief` of the rule prints the edge without
   a mark (for T). The guide carries 18 edges of mine (12 `documents`, 6 `mirrors`); the bound README section none.
2. Remnants outside the bound parts, lines without a node of their own: README.md:3 and :50; `.env.example:19-20`;
   `.gitignore:60-61` (`.tools/`, "installed during deployment"); `api.ts:27-28, 50` and `attachments.ts:28` (the 401
   handling: `apps/api/*.py` holds no 401); the lines of `auth.tsx` above. Render, the cloud host, is named in
   README.md:85, :95 and in 12 lines of the guide and has no node; `render.yaml`, `scripts/` and `.github/` are neither
   tracked nor on disk.
3. No requirement concerns only those parts: a search of `goals.en.md`, `目标.md` and `临时方向.md` for cloud, deploy,
   Render, sign-in, sign-up, login, account, register, password, e-mail and their Chinese words finds four other
   matters (goals.en.md:9 the supervisor's email, :60 logins of source sites; 临时方向.md:7 an export "that does not
   depend on a private Supabase account", :53 the supervisor's drive link). All 60 `req` nodes keep their state.

## 6. Decisions and the condition checked

Each edge's `note` and each dismissal's `reason` carries its own check; the classes:

| Decision | Condition, checked how |
|---|---|
| A node with `declared=no` | no server declares the route: the `git grep` of 4.1 |
| The template dismissal stays | it stands for two fixed routes that have their nodes: the five lines of 4.1 |
| `env:site_url` has no reader | the `git grep` of 4.2 |
| No `stale:` row | all five mentions lie in the bound file (4.3) |
| A curated `calls` | the program does not resolve the call, and the line shows the object, the factory or the handed function. By program over the test build: 0 of the 60 has a mechanical `calls` edge with the same ends; all 60 callees, the 52 calling symbols of `calls_api` and the 31 handlers are symbols the program extracted, so each `def` exists |
| A `calls_api` from a symbol with `through` | the chain is read link by link in the files (prop, hook, `api` method, `fetch`), and the route is the one `server.py` declares or one of 4.1 |
| A `mirrors` | both places hold the thing, read in both files; the edge starts on the side that names, restates or derives from the other |
| A `documents` from a section | the quote stands inside that section's lines and names the target |
| File-level row dropped | the same relation is written from the section or symbol that holds the line |
| The mount gets no `calls_api` | which address Vite gives the bundled map file is stated by no file of the repository and `dist/` is closed: unverified, so no edge |
| Scope proposals (section 5) | the lines quoted there |

Two things I first wrote and took back after re-reading the ledger: a proposal that an `api` id name its server (my
phase-1 proposal 4, declined in S21), and a snapshot hash inside NOTES.md (the file is part of the universe, so the
hash would name a build that the file itself changes).

## 7. Open, and what I need from others

- **A, 178 to countersign** (governs 43, realised_by 31, documents 24, writes 19, reads 17, mirrors 15, calls 7, runs
  5, depends_on 4, checks 4, serves 2, specifies 2, invokes 2, prompted_by 1, configures 1, expects 1). **A lead for A:**
  twelve sections of `agent/orchestration_cli_spec.md` beside §8 state what the host does (9.3 line 246, 9.4 line 250,
  9.7 line 302, 9.9 line 330, 9.10 line 339, 9.12 line 352, 9.12a lines 360 and 363, 13 lines 427 and 429, 14 line
  435, 15 line 450, 16 line 462, 17 line 482), and the only `specifies` edge onto `apps/api/` code is mine from §8
  (the host's line 2 names that section). The evidence is the spec's text, so the edges are A's; I countersign. Until
  then a change of §15's 200-word rule reaches `note_words` through no edge.
- **R, 147** (realised_by 59, governs 24, documents 14, expects 11, reads 10, generates 9, mirrors 8, calls 7,
  specifies 4, checks 1); the `RuleSet` limit of 4.6.
- **L, 95** (governs 55, realised_by 13, mirrors 8, documents 6, calls 6, reads 5, imports 1, specifies 1), among them
  the `mirrors` onto L's local `database/requirements.txt`.
- **W owes 68** in phase 3 (A 28, L 22, R 12, T 6; one shared with A: L's
  `sec:database/database_spec.en.md#4.1 --documents--> ext:qwen3-vl`).
- **T, no blocker, five observations.** (1) No calls are extracted from TypeScript (mechanical edges from `apps/web`:
  contains 142, imports 123, cochanges 60, refers_to 19), so 17 `calls` and 52 `calls_api` are curated. (2) "Section
  citations that do not resolve" still lists `SearchView.tsx:10` (§4.3) and `:14` (§4.2), though two curated `specifies`
  edges from those sections of the optimizer spec end on the file with the citing lines as evidence; a citation has
  no explanation key. (3) `brief` prints an edge whose other end is no longer maintained without a mark (remark 1 of
  section 5). (4) Rules bound to `repo:.` or a folder are shown for generated and third-party patterns: nine house
  rules on `pat:apps/web/node_modules/`, among them "authored text English". (5) The graph gives a flow walk of 16 steps
  from `main.tsx` to each of the five endpoints of L's viewer, through `ext:supabase`, `upload.py` and
  `pull.py --update`: every step a true edge, the walk no mechanism of the system.
- **Properties of the system the build lists for W** (not gaps of the graph): 45 code files under "Code without a spec"
  (the UI sources with `index.html`, and `atlas.py`, `feed.py`: reached only through the folder edge from
  `goals.en.md`) and 11 under "Code without a test or check" (the three host modules, `index.html`, seven style sheets).

## 8. Lead for step 2b (draft S52; not in force, nothing acted on)

Of my 77 curated `reads` and `writes` (64 start at a symbol), 19 are also held by a function the same symbol calls (15
cut), by program over the test build; a build of 11:27 gave 20, the supervisor's number. My first reading of each line:

| Edge (symbols of `apps/api/`) | Line | The symbol's own body | First reading |
|---|---|---|---|
| `atlas.clause` reads `doc.csv`; `atlas.country` reads `doc.csv`, `param.csv` | `atlas.py:252`; `:165, 180`; `:176` | reads `.docs` or `.params` of the loaded `Library` | the access is mine, the load is the class's: S55 decides |
| `ClaudeTurn.__init__`, `blocks_of` read `env:qwen_key` | `server.py:251`, `:594` | call `orch.qwen_key()` | trigger only: would go |
| `CodexTurn.outcome`, `stop_run` write `log/runs.jsonl` | `:224`, `:938` | hand the row's content to `orch.log_row` | stays (3) |
| `CodexTurn.payload` reads the turn's stream | `:215` | `self.out.read_text` | stays (1) |
| `client_prompt` writes `intake/documents/<name>`, `log/replaced/…` | `:717, 722`; `:719-721` | builds both paths, copies, hands the source to `put_document` | stays (1, 2) |
| `create_case` writes `pat:cases/<case>/` | `:659, 663` | calls `case_new`; hands the chat document to `save` | the folder edge would go; `chat.json` by (3) |
| `panel_state` reads `panel.json` | `:977` | calls `panel.view` | would go (the route's `serves` stays) |
| `remove_document` writes `documents/<name>`, `withdrawn/<name>` | `:949` | calls the case server's `remove_document` | would go |
| `send_message` writes `dialogue.md`; `log/replaced/…` | `:772`; `:829` | hands the client's words to `client_said`; deletes the copy itself | stays (3); stays (1) |
| `settle` reads `log/runs.jsonl` | `:402` | calls `orch.last_stop` | would go |
| `withdraw` writes `documents/<name>`; `withdrawn/<name>` | `:736-738`; `:740` | copies the backup back itself; calls `remove_document` | stays (1); would go |

So 8 stay, 7 would go, 1 is re-aimed, 3 wait for S55. The method finds only an edge that a direct callee holds as
well; an edge whose callee holds none in the graph needs the reading, which I do when the brief of step 2b names S52.

## 9. Files read

- **Last pass, lines printed from the originals.** `apps/api/server.py` (32, 46, 48, 50-60, 68-69, 85-97, 108-109,
  111-135, 149-151, 154-232, 236-282, 291, 310-313, 398-404, 484-494, 590-596, 631-647, 650-668, 704-740, 762-848,
  851-863, 914-920, 934-940, 943-951, 963-977, 1006-1008, 1011-1015, 1018-1020, 1023-1027, 1030-1036 of 1,036),
  `apps/api/atlas.py` (83-96, 163-181, 246-254); of `apps/web/src/`: `auth.tsx` and `locales/errors.ts` whole,
  `main.tsx` 1-16, `components/AuthPage.tsx` 6-22, 30-40, 57-73, `api.ts` 7-10, 17-29, 34-56, 70-78, `attachments.ts`
  1-3, 26-65, `locale.tsx` 8-37, `auth.css` 1-4, 36-62, `App.tsx` 93, 196-206, 214, 238, `hooks/useWorkspace.ts` 58-72,
  98-146, `components/Composer.tsx` 96-121, single lines of `Sidebar.tsx`, `TaxAtlas.tsx`, `ReportPanel.tsx`,
  `ClauseDialog.tsx`, `SearchView.tsx`; `README.md` 1-14, 45-51, 60-63, 75-110, `.env.example` whole, `.gitignore`
  54-62, 88-92, `AGENTS.md` 1-16, 25-38, `deploy_guide.en.md` 1-12, 44-45, 64-68, 81, 90, 98-108, 119-131,
  `requirements.txt` 20-30, the cited lines of `goals.en.md`, `目标.md`, `临时方向.md`, `case_end2end/README.md` and
  `case_end2end/expected/eval_cn-hk_as_is.txt`.
- **Other blocks, read-only.** `agent/tools/orchestrate.py` 227-238, 826-849; `agent/tools/doc_parse.py` 19, 81, 97,
  103-104, 171-173; `agent/tools/report_form.py` 64-71; `agent/tools/codex_adapter.py` 262-300;
  `agent/front_agent_spec.md` 21, 71, 115;
  `agent/orchestration_cli_spec.md`, the 15 lines outside §8 that name the host, and 427-429;
  `optimization/examples/case_jp_sg_individual.json` 2; `database/requirements.txt` whole (13 lines).
- **Through the scripts.** Every evidence file is opened and every quote asserted on its line: 114 files for the 929
  rows (section 2), again in the replay.
- **Process files.** At the start of the phase the six of the brief; in the last pass the ledger's rulings S16 to S63
  and its table "Seen in the system", charter §9.1, `scope.csv` whole, my NOTES.md whole, `convert/A.md` where it
  names W. Earlier in the phase also `convert/R.md` and `convert/L.md` for what they ask of W.

## 10. Unverified

- Nothing was run, so every statement about behaviour is read from the code: what the host answers to the five
  undeclared routes; the two error codes of "Seen in the system" item 1.
- Which address Vite gives the bundled map file inside the build (`dist/` is closed): no edge, two dismissals.
- The contents of `.env` and `key.md` (never opened): key names come from `.env.example` and the code.
- The 25 set members (PDF, PNG, SVG, XLS, HTML) were not opened.
- No node or edge of W has status `unverified`.

## 11. Disclosures and cache hygiene

- Nothing outside `sysgraph/` was changed: `git status --short` shows only `?? sysgraph/` (11:45). I wrote only in
  `sysgraph/blocks/W/` and this file. No git write.
- `.env` and `key.md` were never opened; no credential is printed. No closed folder was searched; every repository-wide
  `git grep` excluded `sysgraph` and `database/raw`, `text`, `ocr`.
- Nothing was run but read-only `git`, scripts that read, `build.py --check`, `build.py --out <scratch>` and
  `query.py --snapshot`: no server, npm, model, test, orchestrator, upload or fetch.
- Two local, git-ignored files of L (`.gitignore:90-91`; not closed folders): I listed `database/viewer/` and counted
  the word "auth" in its two files (0 and 0), and read `database/requirements.txt` to verify L's lead.
- The draft set 3 (S52 to S63) is not in force and I acted on none of it; the edge of L's lead rests on S17.
- The scratch folder `scratchpad/sysgraph/W/` (phase-1 copy, the test builds, the scripts) was deleted at 11:54; what
  is left beside it (`A`, `S`, `T`, `roster.txt`) is not mine and was not touched. `find sysgraph -name __pycache__`
  finds nothing (`PYTHONDONTWRITEBYTECODE=1` throughout); `git status --short` shows only `?? sysgraph/` (11:55).

## Seen in the system

New in this phase; read from the originals, nothing run. The nine items of phase 1 stand in `construct/W.md`.

1. **Two error codes of the chat endpoint have no text in the UI.** `network`: the classifier returns it
   (`agent/tools/orchestrate.py:236-237`), the host passes a turn's code on unchanged (`apps/api/server.py:217, 273`,
   `:227, 280`, `:800-806`), the client throws it (`api.ts:72`), stores it (`hooks/useWorkspace.ts:71`) and shows
   `t("error:" + code)` (`App.tsx:203`); the table has `network_error` and no `network` (`locales/errors.ts:3-15`, 13
   codes), `translate` returns a key it does not know (`locale.tsx:33-35`), so the page shows "error:network", and
   `isRetryable` (`api.ts:9`) offers no Retry. The orchestrator retries such a failure once and then reports
   `agent_failed` (`orchestrate.py:835-836, 848-849`); the host does neither. `attachment_invalid`: raised inside the
   chat endpoint (`server.py:715, 724`, reached from `:771`); its text stands only in `pdfErrors`
   (`attachments.ts:55`), which only the upload line of `Composer.tsx:120` consults.
2. `locales/errors.ts:10` `case_limit` is raised nowhere in the tracked tree (`git grep`: that line only).
3. 13 of the 16 codes of `pdfErrors` (`attachments.ts:34-41, 53-60`) and the three of `attachmentWarnings` (`:48-50`)
   are never produced by the local host: it raises `attachment_type`, `pdf_too_large` and `attachment_invalid`
   (`server.py:856, 859, 715`) and answers every upload with one empty page and no warning (`:863`).
4. The host and the file picker accept `.doc`, `.docx`, `.xls`, `.xlsx` (`server.py:50`, `Composer.tsx:117`), while
   `agent/tools/doc_parse.py` reads PDFs and images only (`:81, 171, 173`). The one tracked document that says so is
   the deploy guide (lines 66 to 68; `git grep` over `*.md`), now out of maintenance.
5. The type `Attachment` (`attachments.ts:2`) declares no `id`; the host returns one (`server.py:863`) and reads it
   back from the message (`:713`).
6. README's folder table (lines 7 to 14) lacks `export/` and `validation/`, which AGENTS.md lists (lines 33, 35); no
   table names `case_end2end_jp/` (outside its folder only `optimization/examples/case_jp_sg_individual.json:2`).
7. `case_end2end/README.md:29` gives the pending group as `{bo}`; the expected file has `DISCRETION:bo` and
   `DISCRETION:parent_bo` (`expected/eval_cn-hk_as_is.txt:17`). Lines 40 and 42 of the README tell of the two later
   additions; the table row was not brought along. Law content: reported, not touched.
8. `FRONT_JARGON` (`server.py:48`, 15 alternatives) against the list of the front spec (`agent/front_agent_spec.md:21`,
   9 names): 7 in both; "Appendix A of the report" and "products" only in the spec; return list, preview run, open
   items, changes_rank, intake_check, facts.json, answers.json, unknown_not_asked only in the host.
9. `WEB_NOTE` still tells the front agent of "the polished report" (`server.py:59`) though the polish stage is gone
   (`AGENTS.md:30`, `server.py:55`). The file `briefing.polished.md` is still written for the host
   (`agent/orchestration_cli_spec.md:427-429`), so the read at `server.py:291` is live.
10. The host's word counter says it counts "as in the report's part limits" (`server.py:311`) and differs in three
    details: its CJK range starts at U+3400 (`:69, 313`), the report form's at U+4E00
    (`agent/tools/report_form.py:70`); a slash continues a word only there (`:69`); the host rounds the sum (`:313`),
    the report form halves the CJK count downwards (`:71`).
11. `agent/front_agent_spec.md:71` and `:115`: "they go to the report's Appendix A of the report" (A's file).
12. Beyond item 5 of phase 1: `requirements.txt:22` names three models; the code loads a fourth when the GPU is short
    (`agent/tools/doc_parse.py:19, 103-104`), and `HF_HUB_OFFLINE` is set at six places of `agent/tools/`
    (`doc_parse.py:97`, `harness.py:58`, `law_index.py:289`, `read_core.py:480`, `read_server.py:89`, `rerank.py:20`)
    and named by no project document (README, AGENTS.md, `requirements.txt`, `.env.example`, the goals: no hit).
13. `TAXRORA_API_URL` (read at `apps/web/vite.config.ts:6`) is named by no document; README.md:60 names only
    `TAXRORA_PORT`, so with another port the dev server still sends `/api` to 8000 unless the second is set.
14. In the unmaintained guide, not to be fixed: `deploy_guide.en.md:102-103` says the lowercase Supabase keys are used
    only by `upload.py`; README.md:49 and `.env.example:14` say also for `tax_db=supabase`.

## Schema proposals

None. The six of phase 1 are ruled (S16, S17, S20 to S23). What else came up the schema already expresses: the event
format of an external CLI that the host parses is a `depends_on`; a flow drawn by hand in the UI is a `mirrors` to the
code that builds it; a class that holds loaded data is S44, S45 and the draft S55; a route and the command that
serves it are joined through `exposes` and `handled_by`; the cloud host needs no kind once the scope table binds
what names it.

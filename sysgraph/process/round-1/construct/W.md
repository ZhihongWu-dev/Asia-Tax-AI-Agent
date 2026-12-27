> **Historical record.** A working paper of the system graph's construction, round 1, phase 1 (build): "Round 1, phase
> 1 (BUILD): builder W". It records the state of the graph and the repository on 2026-12-25, the day it was written;
> the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Round 1, phase 1 (BUILD): builder W

Block W: `apps/`, `case_end2end/`, `case_end2end_jp/`, `ui/` and the repository root: the web host and UI, the two
end-to-end cases, and the project level (goals, requirements, house rules, environment).

## Delivered

`sysgraph/blocks/W/`: `sets.jsonl`, `local_files.jsonl`, `file_attrs.jsonl`, `nodes.jsonl`, `edges.jsonl`,
`dismissed.jsonl`, `NOTES.md` (60 lines, six schema proposals); this report. No `countersign.jsonl` (phase 2).

## Method

1. Inventory from `git ls-files -co --exclude-standard`: every file of the block got a role or a place in a set.
2. File by file: the host (`apps/api/server.py`, `atlas.py`, `feed.py`) read in full, then the UI, the cases and the
   root documents. An edge was written when the file itself shows the relation, with the line as evidence.
3. The sources were not typed by hand. A scratch program (deleted at the end) held every node and edge as a call
   with its quotes and checked, before writing: the quote stands in one line of the file and on at most 3 lines; the
   file is no secret, bulk path or binary; both ends exist (file, `def`, heading); the kinds fit the schema; the first
   evidence lies in block W; every file of the block is covered once. JSON Lines came from `json.dumps`.
4. R1.1: every one of the 669 edges carries its check in `note`. Where a program could run the check, the note says
   so: the route of a `handled_by` is read from the decorator by `ast`; the quote of an edge whose source is a symbol
   lies inside that symbol's span (`ast`, all such edges); the route and method of a `calls_api` are parsed from the
   quoted call; a `documents` line holds the target's name. The other notes were written edge by edge from the text.
5. Ids of other blocks' nodes follow the charter's rules (`cmd:<script>`, `pat:cases/<case>/...`). When block R had
   delivered, all of them resolved: no dangling end is left.
6. The toolsmith's check was run after each change (`build.py --check --block W --candidates --cut`).

## Counts

Sources: rows of the files in `sysgraph/blocks/W/` (counted by program, 2026-12-25) and the toolsmith's build in
check mode at 2026-12-25 05:42, which printed
`nodes=5226 edges=21644 errors=49 warnings=0 open_candidates=59 uncountersigned=602 unverified=3 hash=a2a9488237fa5626`
and for block W: errors 0, warnings 0, open candidates 0, cut edges to sign 7, unverified 0. The hash moves with every
file added under `sysgraph/`, this report included.

| what | count | definition and source |
|---|---|---|
| files of the block | 108, all tracked | universe files outside the paths of blocks T, L, R, A: `apps/api/` 4, `apps/web/` 55, `case_end2end/` 34, `case_end2end_jp/` 3, `ui/` 1, root 11 |
| file nodes with a role | 85 | rows of `file_attrs.jsonl`: 83 tracked + 2 local-only (`.env`, `key.md`). Roles: code 48, expected 10, config 8, doc 6, example 4, lockfile 2, memo 2, secret 2, spec 1, spec_translation 1, table 1. Generated 10: `apps/web/package-lock.json` and the nine files of `case_end2end/expected/` |
| sets | 3, covering 25 files | `apps/web/public/brand/*` 4 (asset), `case_end2end/documents/S*` 16 (example), `case_end2end/documents/real/*` 5 (asset) |
| nodes declared | 144 | rows of `nodes.jsonl`: req 60, conv 26, api 22, env 13, ext 10, pat 7, cmd 6; all `verified` |
| edges written | 669 | rows of `edges.jsonl`: governs 159, realised_by 143, documents 90, reads 52, calls_api 39, tests 38, handled_by 35, writes 25, generates 17, configures 14, depends_on 14, expects 12, specifies 9, invokes 5, runs 5, exposes 4, serves 3, imports 2, checks 1, prompted_by 1, translates 1; all `verified`, 669 with a note |
| by dimension | D2 11, D3 111, D4 402, D5 51, D6 94 | the build's dimension of each of the 669 rows |
| evidence quotes | 214 on nodes, 1,284 on edges | `ev` entries; they quote 90 files: W 53, A 15, R 14, L 8 |
| cut edges written by W | 360 | of the 669, those whose ends share no block (the build's cut list): to be signed by A 148, L 81, R 131 |
| cut edges W must sign | 7 | written by A 3, L 3, R 1; all `reads file:.env` |
| candidates of the block | 78 | the build's lists: accounted 72 (route 22, call 20, data 17, cli 4, env 4, proc 4, dynload 1), dismissed 6 (call), open 0 |
| routes | 22 `api` nodes | 21 decorators of `apps/api/server.py` (read by `ast`) + the static mount `api:MOUNT /`; `handled_by` 35 = 21 route functions + 4 (an atlas route also points to the `atlas.py` function it passes to `atlas_call`) + 10 (the middleware `own_page_only` in front of every route that is not GET) |
| UI calls | 39 `calls_api` | from 14 files of `apps/web/src` to 21 endpoints: every route has a caller; the mount has none |
| requirements | 60 `req` | goals.en.md 34 (section 1.1 5, 1.2 4, 2 1, 3 4, 4 16, 6 4) + 临时方向.md 26 (the letter 4, status rows 13, steps 7, awaited inputs 2). State of the node: done 49, partial 9, open 2. All 60 have a `realised_by` |
| realisations | 143 `realised_by` | targets: file 51, req 27, sec 25, cmd 9, dir 9, rule 8, agent 3, conv 3, sym 3, api 2, lawdec 2, pat 1; edge state: done 131, partial 9, open 3 |
| house rules | 26 `conv`, 159 `governs` | first evidence in AGENTS.md 17, goals.en.md 7, README.md 1, .gitattributes 1; targets: file 131, dir 8, repo 8, ext 4, pat 3, sec 3, agent 1, cmd 1; every rule has a target |

Completeness checks run by program: every `api.<member>(`, `request(`, `fetch(` and `uploadAttachment(` call site and
every `href` and `window.open` of `apps/web/src` was compared with the edges and dismissals (the remaining links are
addresses of official sources); the four environment accesses of `apps/` (`git grep` for `os.environ`, `os.getenv`,
`import.meta.env`, `loadEnv`, `process.env`) all have a `reads` edge.

## Files read

Taken from my own transcript (its Read calls and its `cat`, `sed`, `head`, `grep` commands). Lines of files with very
long lines were cut at 220 to 330 characters in the listing; where that happened the file counts as read in part.

- **In full:** AGENTS.md, README.md, goals.en.md, 目标.md, 临时方向.md, deploy_guide.en.md, ui/备忘.md, requirements.txt,
  .env.example, .gitignore, .gitattributes, .node-version, apps/web/.gitignore; apps/api/server.py (three ranges that
  cover it; fourteen of its functions and classes re-read on 2026-12-25 for the notes), apps/api/atlas.py, apps/api/feed.py;
  apps/web: package.json, vite.config.ts, tsconfig.json, index.html, src/vite-env.d.ts, api.ts, attachments.ts,
  auth.tsx, main.tsx, App.tsx, workspace.ts, locale.tsx, locales/errors.ts, hooks/useWorkspace.ts, hooks/useRun.ts,
  components/AuthPage.tsx, Composer.tsx, Conversation.tsx, atlasMap.ts, worldMap.ts;
  case_end2end/README.md, prompt.md, documents/manifest.csv; case_end2end_jp/README.md.
- **In part:** components/ReportPanel.tsx, RunPanel.tsx, atlasFormat.ts, AnswerText, Brand, BrandLoader, ChatMenu,
  DetailsPanel, FileWindow, HintButton, ThoughtBlock, Welcome (whole files, long lines cut); SearchView.tsx (lines
  1-140 and searches), TaxAtlas.tsx (1-80), CountryPage, Glossary, ClauseDialog, Sidebar, RunGraph (1-45 each),
  hooks/useOverlayFocus.ts (12 of 45 lines);
  locales/zh.ts, apps/api/locales/zh.json, THIRD_PARTY_NOTICES.txt, package-lock.json (heads); the seven CSS files
  (three lines each); both facts.json (head, keys by program); case_end2end_jp/prompt.md (head); the nine expected
  files (first lines, structure by program).
- **Not opened:** the 25 members of the three sets (PDF, PNG, SVG, XLS, HTML); `.env`, `key.md` (existence only).
- **Other blocks, in part, for the second quote of a cut edge or to form an id:** agent: orchestrate.py, harness.py,
  codex_adapter.py, case_server.py, panel.py, render_pdf.py, impact.py, words.py, doc_parse.py, rerank.py,
  read_core.py, law_index.py, the agent specs, orchestration_cli_spec.md, case_mcp_spec.md, `.mcp.json`,
  `.claude/mcp/front.json`, `.claude/settings.json`; rule/tools build.py, eval.py, query.py, trace.py, rule.csv,
  decision.csv, rule/STATUS.md; optimization: optimize.py, check.py, relocate.py, the spec (headings and sections 4.2,
  4.3), move.csv, counterfactual_test.csv (row count), three example inputs (first lines); validation/
  build_hand_calculation.py; database/STATUS.md, jurisdiction.csv, param.csv (header), export/README.md, export.py,
  mapping.csv. sysgraph: CHARTER.md, the six schema files, STATUS.md, LEDGER.md, blocks/T/NOTES.md, tools/build.py,
  sg_universe.py, sg_cand.py, sg_curated.py (full), sg_base.py (part), the other blocks' `nodes.jsonl` (by program).
- **Outside the repository:** npm's own documentation on this machine (three pages under
  `C:/Program Files/nodejs/node_modules/npm/docs/content`, npm 11.12.1) for what `npm ci` and `npm install` read and
  write; two lines of the installed `huggingface_hub` 1.33.0 (below); my transcript, to make this list.

## Unverified and open

- No node or edge of the block has status `unverified`.
- `done` on a requirement means: the document says so in its own words (quoted), or the artefact that realises it was
  opened. No behaviour was run: no server, no npm, no model, no test.
- Nothing was run to see what a route really writes; the data edges of the host are read from the code.
- The 360 cut edges are unsigned (phase 2); so are the 7 that W owes.
- The reads of `apps/api/atlas.py` (five library tables, three rule tables, its locale file) and its dynamic import
  have the file as source: `state()` loads everything once for all four atlas routes (lines 47-61). A walk from an
  atlas route therefore reaches the tables through the file node, not through a symbol. Checked in the build's graph
  in memory: every other route reaches its files, patterns, commands and agents through `handled_by` and `calls`;
  the three sign-in routes reach none (they keep a flag in memory).
- `apps/web/dist/`, `apps/web/node_modules/` and `apps/web/tsconfig.tsbuildinfo` are on disk (a top-level `ls`); their
  contents were not read. That `npm ci` writes `node_modules` and `npm install` writes `package-lock.json` rests on
  npm's documentation, not on a run.

## Disclosures

- **One breach of charter §11, early in the session.** A `git grep -E "logo-mark|favicon|apple-touch|THIRD_PARTY"`
  excluded only `sysgraph` and the lock file and therefore searched inside `database/raw/`, `database/text/` and
  `database/ocr/`. Its output was not used; the search was repeated with those three paths excluded, and every
  repository-wide `git grep` since carries the exclusions.
- `database/tools/fetch.py` (block L, local-only) was searched (`grep`) for a few lines; it was not run.
- No file outside `sysgraph/` was changed (`git status --short` shows only `?? sysgraph/`, 2026-12-25 05:45). My
  scratch folder is deleted. No `__pycache__` was written: every run had `PYTHONDONTWRITEBYTECODE=1`, none exists
  under `sysgraph/`, and the five cache folders beside the code are dated 2026-12-20 or earlier (`stat`, not opened).

## Where the charter is silent, and what I did

| point | what I did | why |
|---|---|---|
| npm built-ins have no script line | `cmd:npm:ci@apps/web`, `cmd:npm:install@apps/web` with `attrs.builtin=yes`; no `exposes` | AGENTS.md's check list runs `npm ci`; `package-lock.json` is generated and needs exactly one generator |
| a static mount | `api:MOUNT /` with `serves pat:apps/web/dist/` | the route list names `route:MOUNT <path>`; server.py mounts dist only `if DIST.exists()` |
| a middleware | a second `handled_by` from the 10 routes that are not GET to `sym:apps/api/server.py::own_page_only`, `attrs.stage=middleware` | server.py:95 answers 403 to such a request without the header `x-taxrora-request`; the UI sends it from api.ts:23, :47 and attachments.ts:26. No type names a middleware |
| a rule that names no path | `governs repo:.` (8 edges, 8 rules) | e.g. the language rule of AGENTS.md:61 ("Text you author (...) is English"): every path is under it |
| state of a requirement | `attrs.state` on the `req` node (the document's verdict on the item) besides the state of each `realised_by` | one item can be realised in several places with different states |
| requirements that hang on one another | `realised_by` from req to req, 27 edges: an item of the letter to its status rows (13), a status row to the step that closed it (12), two more between the goals and the memo | 临时方向.md quotes the letter, then lists the state, then the steps; the steps carry the completion notes |
| a section citation the program cannot resolve | two curated `specifies` from the optimizer spec (4.2, 4.3) to `SearchView.tsx` | the comment cites the sections beside `optimize.py labels()` and names no spec |
| items of goals.en.md that forbid or bind (section 5 "Not done", section 7 "Change rules", the note on the supervisor's European version) | 7 `conv` nodes | they are rules, not things to realise |

## Seen in the system

Each item was checked again in the originals on 2026-12-25 before it was written here.

1. **The UI calls five routes the host does not declare.** `apps/web/src/auth.tsx:27` posts to `/auth/callback`;
   `components/AuthPage.tsx:36` to `/auth/resend`, `:63` to `/auth/password`, `:68` to `/auth/${mode}` (signup,
   recover). `apps/api/server.py` declares session, login and logout only (lines 631, 636, 643). The four call
   candidates behind them are dismissed with that reason; the other two dismissals are the fetch of a bundled map file
   (`atlasMap.ts:30`, `worldMap.ts:33`). (T reported the same four lines.)
2. **README's API table is behind the code.** Lines 101-110 list 13 method-route pairs; the host has 21. Missing:
   `DELETE /api/cases/{case_id}`, `DELETE .../documents/{name}`, `GET .../panel`, `GET .../search` and the four
   `/api/atlas/...` routes. The table writes `{id}` where the code declares `{case_id}`.
3. **`site_url` is a dead key.** `.env.example:20` and `README.md:50` ("`render.yaml` sets it there"); no code reads
   it (`git grep`) and `render.yaml` is not in this branch (`git ls-files render.yaml`: nothing).
4. **`bot_api_key` is undocumented.** `optimization/tools/fx.py:175` reads it; `.env.example` and README.md do not
   name it. (R declares the node.)
5. **Model download.** `requirements.txt:22` says the models "are downloaded from Hugging Face on first use". The four
   loaders set `HF_HUB_OFFLINE` to 1 unless it is already set (`agent/tools/doc_parse.py:97`, `rerank.py:20`,
   `read_core.py:480`, `law_index.py:289`), and no document mentions the variable. With it set, the installed library
   refuses the request (`huggingface_hub/utils/_http.py:284`: "offline mode is enabled"). So a first use without cached
   weights needs `HF_HUB_OFFLINE=0`. Read from the code, not tried.
6. **goals.en.md disagrees with itself and with AGENTS.md.** Line 83: "The rule layer covers 5 jurisdictions"; line 37
   lists eleven as built, and `rule/rule.csv` has rules of eleven. Line 58: "the front, analysis, polish and review
   agents"; AGENTS.md:30: "the polish stage was removed on 2026-11-06". Line 84 (relocation) still reads "In progress,
   decided by the user on 2026-11-04", while 临时方向.md:47 records the company relocation as built on 2026-12-19;
   line 91 of the goals says a gap row is updated when the gap is closed. Whether it is closed is the owner's call.
7. **No test in the block.** `git ls-files apps case_end2end case_end2end_jp ui` holds no test file; AGENTS.md's check
   list has none for `apps/api`. The UI's only check is `npm run build`.
8. **Unreferenced files.** `apps/web/public/brand/logo-mark.svg`, `logo-mark-light.svg` and
   `apps/web/public/THIRD_PARTY_NOTICES.txt` are named by no tracked text file; neither is `.node-version` (version
   managers read that name by convention: not checked here).
9. **"Law content is not code" names two globs.** AGENTS.md names `rule/*.csv`, `database/*.csv` and the specs. The
   three tables of `optimization/` (`move.csv`, `optimization_test.csv`, `counterfactual_test.csv`) and
   `export/mapping.csv` are outside its letter. R declares a rule of the optimizer spec to the same effect
   (`conv:law-tables-not-changed-to-pass-a-test`).

Checked and **not** a defect, so not reported as one: the host reads `briefing.polished.md` and `RunPanel.tsx` keeps
labels for `polish` and `review_final`; `agent/orchestration_cli_spec.md:427-429` says the render step still writes
that file "for the host and old readers" and that old cases are read by the old rule.

## For the toolsmith

1. **A class instantiation stops at the class.** `sym:apps/api/server.py::Turn` calls `::CodexTurn`, but no `calls`
   edge enters `::CodexTurn.__init__`, and the method is contained by the file, not by its class (checked in the
   build's graph in memory). A walk from a route therefore misses what constructors do: here `__init__` calls
   `start()`, which launches the Codex CLI. For my block I closed it with `depends_on` and `runs` on the class symbols.
2. **Five "stale" mentions of STATUS.md are not stale.** `deploy_guide.en.md` lines 11, 12, 45, 81, 102 name
   `apps/api/main.py`, `apps/knowledge_api/` and `apps/api/auth.py` as files of `origin/main` (line 11: "`origin/main`
   holds three things at once: the old Taxrora production app ..."). They exist on another branch.
3. **The two unresolved citations of `SearchView.tsx`** (lines 10 and 14) are now curated `specifies` edges.
4. `build.py --out DIR` (ruling S12) does not exist yet; I counted from the graph in memory, writing nothing.

## Schema proposals

The six proposals stand in `sysgraph/blocks/W/NOTES.md` with three real examples each:

1. curated `calls` with `dynamic=yes` (server.py:1008, :836, :772);
2. `restates` between `conv` nodes, or `conv` as a shared kind (three W/L/R pairs of the same rule);
3. `documents` to `env` and `ext` (`.env.example:12`, `README.md:62`, `.env.example:20`);
4. a host on `api` ids (W's 22 routes and L's 5 of `database/viewer/server.py` share one id space);
5. an `api` node for a call without an endpoint (`attrs.declared=no`; the five auth calls);
6. `derived_from`, file to file (the three optimizer example inputs built from the two cases).

## What I need from other blocks

- **A (148 cut edges):** the host's launches of the two orchestrator commands, its turns of `agent:front`, its reads
  and writes of case files (run log, turn streams, lock, panel, PDF, intake documents, dialogue), and the house rules
  and requirements that point at agent files. Four `depends_on ext:huggingface` edges leave A's symbols and were
  written by W because their first evidence is `requirements.txt`: confirm them or take them over, and say how
  `ext:huggingface` stands to A's `ext:bge-m3`, `ext:qwen3-reranker`, `ext:qwen3-vl`.
- **L (81):** `atlas.py`'s dynamic load of `database/tools/mcp_server.py` and its reads of five library tables; the
  house rules on `database/` files; the requirements realised in the library. The restated rules (proposal 2).
- **R (131):** the nine expected files and the commands that generate them; the eight product files `search_of`
  reads; the two `specifies` edges from the optimizer spec to `SearchView.tsx`; requirements realised by rules,
  decisions and optimizer files. The three example inputs derived from the cases (proposal 6) would be R's edges.
- **T:** the four points above.

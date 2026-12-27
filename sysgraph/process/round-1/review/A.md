> **Historical record.** A working paper of the system graph's construction, round 1, phase 3 (cross-review and
> countersigning): "Builder A, round 1, phase 3 (CROSS): report". It records the state of the graph and the repository
> on 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder A, round 1, phase 3 (CROSS): report

Builder A (the agent block: `agent/`, `.claude/`, `.codex/`, `.mcp.json`, `cases/` patterns). **Taken over** on
2026-12-25 evening from the previous builder A, who stopped on an API limit (`review/TAKEOVER-3.md`). I read the charter
to the end (amendment 4), `review/BRIEF-3.md`, `blocks/A/NOTES.md`, the countersigning and query parts of
`blocks/T/NOTES.md`, and the predecessor's scratch folder (`WORKLOG.md`, `sample_W.txt`, `governs.txt`, `mk_findings.py`,
the `sign_NN` scripts and the read-only scans `acc.py`, `miss.py`, `handed.py`, `shadow.py`, `shadow2.py`).

State at takeover, from the files: `blocks/A/countersign.jsonl` 215 rows (215 confirm); no `A_on_*.jsonl`; no `A.md`.
The worklog showed (b) steps 1 to 5 done with two candidate findings, and four findings drafted in `mk_findings.py`
(not written). Part (c) had no trace in the worklog beyond the draft of A-R1-03: I did (c) again with the brief's seeds.

Snapshot read: `sysgraph/out/` of the boundary (`hash=ca8d9b42f0667023`) for the samples, as the brief says; my own test
build `build.py --out <scratch>/snap` at the takeover printed
`nodes=5452 edges=24893 errors=0 warnings=0 open_candidates=0 uncountersigned=6 unverified=0 hash=35f300dc49f8154f`
(the line of the supervisor's check at 21:13). Nothing outside `sysgraph/` was changed; no secret and no closed folder
was opened; nothing was run but the sysgraph tools, read-only `git grep`/`git ls-files` and read-only Python scans.

## (a) Countersigning

**Signed by the predecessor, not redone:** 215 rows, all `confirm`, all current (the test build lists none of them
as stale or missing: `query.py --snapshot <scratch>/snap cut --block A` prints "0 cut edges ... lack its
countersignature"). By writer and type (from the rows, writer = block column of the test build's `edges.csv`):

| Writer | Rows | Types |
|---|---|---|
| W | 181 | governs 43, realised_by 31, documents 24, writes 22, reads 17, mirrors 15, calls 7, runs 5, checks 4, depends_on 4, invokes 2, serves 2, specifies 2, configures 1, expects 1, prompted_by 1 |
| R | 16 | specifies 5, mirrors 4, reads 4, governs 2, expects 1 |
| L | 14 | specifies 4, mirrors 3, documents 2, reads 2, governs 1, tests 1, writes 1 |
| T | 4 | reads 4 |

The worklog says all 215 were opened by hand, kind by kind, with the files and lines it opened. I re-opened three
myself and found each true: `agent:front --prompted_by--> file:apps/api/server.py` (server.py:164 hands
`WEB_NOTE + CODEX_WEB_NOTE` into the front's plan, :241 `--append-system-prompt WEB_NOTE`);
`api:GET /api/cases/{case_id}/panel --serves--> pat:.../panel.json` (server.py:977 calls `panel_mod.view`, which opens
`rd_of(...) / "panel.json"`, panel.py:1102-1105); `conv:agent-definitions-not-by-hand --governs--> dir:.claude/agents/`
(README.md:73).

**The six edges "waiting for A".** They are not cut edges A owes a signature on: the build's column `cut_to_sign` for
block A counts its **own** edges that another block disputed (`build.py --check --block A --cut`). A writer cannot sign
its own edge, so nothing was added to `countersign.jsonl`. I verified each dispute from the originals; all six are right
and the edges are to be fixed in phase 4 (my own sources do not change in this phase):

| Edge (writer A) | Disputed by | Verified |
|---|---|---|
| `sec:agent/orchestration_cli_spec.md#9.10 --specifies--> sym:apps/api/server.py::relay` | W | Item 3 of §9.10 (spec :339) is replaced by the row of §9.12a at :360 ("The host refuses client messages while a run is active (409)"); server.py:769-770 refuses. S108: a replaced row gets no edge. Remove |
| `sec:agent/orchestration_cli_spec.md#9.7 --specifies--> sym:apps/api/server.py::send_message` | W | The first bullet of §9.7 (:302) is replaced by the same row :360; `#9.12a --> send_message` exists. Remove |
| `sym:agent/tools/read_index.py::product_files --reads-->` `branches.json`, `gap.json`, `variants.json`, `version.json` (products of a run) | R | `product_files` (read_index.py:187-193) only builds the list of paths and returns it upward; the stat is taken in `fingerprint` (:160-167, `st = p.stat()` :165), which `build_products` calls with that list (:200 `fp = fingerprint(product_files(pd))`). Clause 2 needs a callee of the builder that accesses; clause 1 holds at `build_products` (hands the paths to a helper that takes them). Move the four edges to `build_products`, note "stat only (size and mtime) for the fingerprint" |

## (b) Ring review of block W

Findings: `review/A_on_W.jsonl`, 2 (both minor). Steps 1 to 5 were done by the predecessor (worklog with the files
and lines per item); I took them over after re-checking a sample of each step, and verified the condition of both
findings myself before filing.

1. **Curated sample** (`sample --block W --source curated --n 30 --seed 3101`): 30 read, 0 wrong. I re-drew it: byte
   for byte the predecessor's `sample_W.txt`. Re-checked myself: #2 `stop_run --writes--> runs.jsonl` (server.py:938
   builds the row `event="stop", detail=...` and hands it to `orch.log_row`, orchestrate.py:480-485: clause 3); #7
   `req:临时方向.md#原文-4 --realised_by--> req:...#现状-7` (the status table decomposes the letter's item 4, lines 13
   and 30; state from step 3, line 44); #19 `file:apps/api/server.py --generates--> pat:cases/<case>/chat.json`
   (server.py:127-130; the only `generates` onto it in all five blocks); #29 `polished --reads--> briefing.polished.md`
   (server.py:291-292). All true.
2. **S52-W, rows 1-10**: 10 read, 0 wrong (clause per row in the predecessor's worklog: 1, 4, 5, 7, 8, 9 clause 3;
   2, 3, 6, 10 clause 1). Re-checked row 1 (`card_turn` appends the front's reply to the chat document and hands it to
   `save`, server.py:431-468: clause 3, its note says so) and row 9.
3. **Dismissals** (W has 3, all read) and **roles** (10 of 85, seed 3103): 0 unsound, 0 wrong.
4. **Five files**, read to the end by the predecessor: `apps/api/server.py` (1,036 lines), `apps/api/feed.py`,
   `apps/api/atlas.py`, `goals.en.md`, `apps/web/src/api.ts`. Why: the three Python files are the whole host, the
   border of W with A (front turns, orchestrator starts, case files, the case server, the panel); `goals.en.md` is the
   master of the requirements; `api.ts` is the UI's one client of the routes (O6). Relations the graph lacks: two, both
   filed after I re-read the code:
   - **A-R1-01** `ClaudeTurn.outcome` takes the result event and the session id by attribute from its `feed.Tail`
     (server.py:271, 275, 278; loaded in `Tail.read`, feed.py:63-80) and uses them for the reply, the failure code and
     the rewrite of chat.json: clause 1 owes `reads` onto `pat:cases/<case>/log/runs/<id>-<node>.jsonl`; the node holds
     `reads` onto the `.err` only (out/edges.csv). The sibling `CodexTurn.payload` and `blocks_of` hold theirs.
   - **A-R1-02** `case_end2end/facts.json` states per value the source document and passage (line 3, line 9; README
     line 13), which is the content of `intake/sources.json` (front spec :37); its `expects` names only
     `intake/facts.json`. The predicate answers onto `answers.json` are not claimed (unverified, front spec :38).
5. **Curated `calls`** met in 1 to 4: 46 distinct, 0 against S93 (functions handed to `asyncio.to_thread`,
   `threading.Thread` and `atlas_call` are written from the function that hands them over).

## (c) Mechanical review of block A

Findings: `review/A_on_T.jsonl`, 2 (both minor).

1. **Mechanical sample** (`sample --block A --source mech --n 20 --seed 3102`): 20 read, 0 wrong. Contains (6):
   `Files.read_image` in `Files` (codex_files.py:9, 79), `Case._lib` in `Case` (case_server.py:371, 1451),
   `name_structures` and `scenario_words` in sections.py (:121, :72), `.codex/agents/analysis.md` (tracked), the
   spec's `## 13.` under its title (retrieval_spec.md:1, :240), the title section of analysis_agent_spec.md, a pattern
   under `report/<run>/`. Calls (11): each enclosing symbol checked with an ast scan (read_core.py:200
   `Reader.casefile` -> `read_index.build_case`; :855 `Reader.card_of` -> `self.rules()`; orchestrate.py:844 in the
   nested `run` of `agent_node` -> `said`, nested functions count to their symbol; :469 `light_intake` -> `say`; :281
   `call_agent` -> `agent_flags`; impact.py:346 and :34; panel.py:987 `build` -> class `Render`; doc_parse.py:82
   `page_images` -> `pymupdf`; test_case_server.py:368 module -> `main`). Imports (1): test_case_server.py:21 after
   the `sys.path` insert of :20. Implements (1): log_hook.py:2 cites `agent/case_mcp_spec.md §5`, which is
   `## 5. Logging (host hook, not in the service)` (:127).
2. **BYNAME-A, rows 1-20**: 20 read, 0 wrong. `panel.build`: `parts = Parts(case_id, run_id)` (panel.py:985), the
   four methods at :407, 613, 631, 636. `read_index.build_products`/`build_case`: `w = Writer(...)` (:204, :517),
   `Writer.add`/`close` at :123, :140. `law_index.build`: `R = Resolver(docs, frags)` (:224), not bound again before
   :226 and :251. `read_server.build_server`: `r = RC.Reader(...)` (:25), `import read_core as RC` (:16); the calls sit
   in the tool wrappers, which do not bind `r`; `Reader.map/list/ground/pack/cite_check` at read_core.py:219, 623, 888,
   905, 967. `case_server.build_server`: `case = Case(root, agent)` (:1688), not rebound in the function; the seven
   methods of `Case` at :501, 518, 653, 686, 780, 939, 1060.
3. **What the extractor misses on my turf**: **A-R1-03**, calls on the result of the accessors `imp()`, `secs()`,
   `case()` of orchestrate.py (also as `orch.<accessor>()` from apps/api): 32 sites (26 in agent/tools, 6 in
   apps/api; 22 onto `Case`, 8 onto impact.py, 2 onto sections.py), 0 mechanical, 32 curated (re-counted with `acc.py`
   on the snapshot); not resolved and not listed under "Not resolved" for the module form, and no candidate asks for
   such a call. The predecessor's other scans, re-run: `shadow.py`, `shadow2.py` 0 hits; `miss.py` 7 hits, none a
   missing edge (two `super()` calls of the nested class in `codex_mcp.main` are curated, `fingerprint` -> `Remote.digest`
   is mechanical, the rest are name clashes, and test_codex.py:125 calls through `orch.claude_env` after
   `orchestrate_codex.install` replaced it, so it lands in `install`, onto which the test's mechanical edge exists);
   `handed.py` 5 hits: three node functions of `build_graph` (`exposes` to the flow nodes, not calls), `view` at
   panel.py:1005 is a local variable, `fake_optimizer` a stand-in installed by the test.
   **A-R1-04** (seen in the ring review, filed with T since it is the tools' or the schema's): the 60 `req` nodes have
   no container, so `impact`/`brief` of `goals.en.md` and `临时方向.md` reach none of their 143 `realised_by` edges
   (re-run on the snapshot: `impact file:临时方向.md` lists one line; 0 lines with `req:` or `realised_by` for
   `goals.en.md` in `impact` and `brief`).
4. **Scope rows**: no row of `schema/scope.csv` binds a node of block A (rows 2-16 bind W's nodes only). Missing node of
   mine: none found; `git grep -i` over `agent`, `.claude`, `.codex/agents`, `.codex/README.md`, `.mcp.json` for cloud
   hosting, deployment, sign-in, sign-up, password, `site_url`, `/api/auth` gives no hit that is about the two rules
   (only "Alibaba Cloud" as the model vendor and the word `password` in the secret pattern of harness.py:9). No
   `A_on_S.jsonl`.

## Counts (definitions)

Signatures 215 confirm, 0 dispute (rows of `blocks/A/countersign.jsonl`). Own edges disputed by others: 6, all six
disputes verified right. Ring review: 30 + 10 + 3 + 10 items read, 0 wrong; 5 files; 2 relations lacking. Mechanical:
20 + 20 edges read, 0 wrong; 2 findings on the tools. Findings filed: A_on_W 2, A_on_T 2, A_on_S 0.

## Found in my own block (for phase 4)

- The six disputed edges above (remove two, move four).
- `agent/tools/make_codex.py:13` types the start marker into the Codex preamble ("Front returns [[START_RUN]] when
  intake is ready"); the same literal is `START` at apps/api/server.py:47 and is tested at orchestrate_codex.py:92. The
  graph has W's `file:apps/api/server.py --mirrors--> file:agent/tools/orchestrate_codex.py` (what: the start marker),
  and no `mirrors` from make_codex.py (O13). To add.

## Rulings unclear

- The supervisor's reading "six cut edges now wait for A" (TAKEOVER-3) counts the build's `cut_to_sign`, which for a
  block also counts its own disputed edges. A sentence in the spec of phase 4 (T) on what the column holds would avoid
  the misreading.

## Seen in the system

- `goals.en.md:58` names "the front, analysis, polish and review agents"; the polish stage was removed on 2026-11-06
  (AGENTS.md:30).
- `goals.en.md:83` "The rule layer covers 5 jurisdictions" beside line 37, which lists eleven as built.
- `orchestrate.classify` can return `"network"` (orchestrate.py:237); the host passes the code to the page
  (server.py:805, `sse(type="error", code=code)`), which shows `t(\`error:${error}\`)` (App.tsx:93, 203);
  `apps/web/src/locales/errors.ts` has `error:network_error` and no `error:network`. What `t` shows for a missing key:
  not verified.
- For R, a lead not reviewed by me: `conv:tax-opt-run-and-diff-in-front-role-only` governs `mcp:tax-opt`; the entry
  `tax-opt-calc` of `.mcp.json` (:151-167) runs the same module with `--role reader` too (and `--only evaluate,fx`).

## Schema proposals

- A container for `req` nodes (A-R1-04): let `contains` end on `req` and hang each item under the section or file its
  evidence names; three examples: `req:goals.en.md#4-7`, `req:临时方向.md#做法-5`, `req:临时方向.md#现状-7`
  (nodes in `blocks/W/nodes.jsonl`, each with its quote from the file). Or T takes the `req` nodes of a file as inside
  it in `impact` and `brief`. The supervisor decides.

## Files read

In full: `process/CHARTER.md`, `review/BRIEF-3.md`, `review/TAKEOVER-3.md`, `blocks/A/NOTES.md`, `临时方向.md`,
`sysgraph/schema/scope.csv`, the predecessor's worklog and scripts. In part: `blocks/T/NOTES.md` (countersigning, calls,
run), `apps/api/server.py` (119-131, 151-166, 212-282, 286-296, 431-470, 765-773, 800-808, 932-940, 970-980),
`apps/api/feed.py` 50-90, `agent/tools/read_index.py` 155-240, 596-603, `agent/tools/orchestrate.py` 476-490,
`agent/tools/orchestrate_codex.py` 1-92, `agent/tools/test_codex.py` 118-136, `agent/tools/panel.py` 980-992, 1096-1110,
`agent/tools/law_index.py` 198-260, `agent/tools/read_server.py` 1-84, `agent/tools/case_server.py` 1686-1800,
`agent/orchestration_cli_spec.md` 295-362, `case_end2end/facts.json` 1-52, `case_end2end/README.md` 9-16,
`agent/front_agent_spec.md` 34-39, `goals.en.md` 37, 58, 83, `.mcp.json` 39-56, 151-167, `apps/web/src/locales/errors.ts`.

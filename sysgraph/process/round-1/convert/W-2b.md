> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder W, round 1, step 2b: block W brought to amendment 3". It records the state of the graph and the repository
> on 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder W, round 1, step 2b: block W brought to amendment 3

2026-12-25, started 12:24, closed after the last check of 13:15. Brief: `process/round-1/convert/BRIEF-2b.md` ("For
everyone" and "W"), read to the end; then the charter in full (521 lines; amendment 3 in §4.1, §4.3, §7, §8, §9.1,
§11, §13), the ledger's set 3 (S52 to S76), `schema/edge_types.csv` (rows `contains`, `calls`, `reads`, `writes`,
`generates`, `serves`, `uses`), `schema/scope.csv`, `S52-W.tsv`. Nothing was countersigned. Nothing outside
`sysgraph/blocks/W/` and this file was written.

## 1. Delivered

| File | What changed |
|---|---|
| `blocks/W/edges.jsonl` | 929 → 942 rows: 8 removed, 21 added, 9 notes reworded (§2, §3) |
| `blocks/W/NOTES.md` | the new counts; a paragraph on where a `reads` or `writes` edge sits; 60 lines |
| the other five source files | unchanged (153 nodes, 3 dismissals, 3 sets, 2 local files, 85 file attributes) |

Final checks (`build.py --check --block W --candidates`): 13:06:25, after the last change of my sources (13:05), and
13:15:28, after A had changed its edges (13:15). W both times: errors 0, warnings 0, open candidates 0, unverified 0,
68 cut edges to sign. Whole graph at 13:15:28, the other blocks still writing: `nodes=5391 edges=24118 errors=0
warnings=7 open_candidates=1 uncountersigned=819 unverified=0 hash=015b80aee8c13603` (the warnings: L 3, R 4, all
`dismiss.stale`; the open candidate is A's).

Every count below was taken after the last change of my sources, by my scripts over the files of `blocks/W/` and over
two test builds in my scratch folder: 13:06:35 (`hash=1f464ac2952560ed`) and 13:16:07, after A's change (the line
above). W's counts and the walks are the same on both, except where §5 and §8 say otherwise. "Before" is the
supervisor's snapshot `sysgraph/out/` of 12:20 (5,391 nodes and 24,078 edges by my count of its rows).

## 2. S52: the 20 rows of `S52-W.tsv`

Method: for each row I opened the body of the source symbol (`apps/api/server.py`, `apps/api/atlas.py` and
`apps/api/feed.py` were read again in full for this step) and the callee in A's or L's file, and decided by charter
§7. Before a removal I looked for the `calls` edge to the callee that holds the edge, in the supervisor's snapshot and
again on my test builds.

| Row (source symbol, type, artefact) | The symbol's own body | Decision |
|---|---|---|
| `atlas.clause` reads `database/doc.csv` | `atlas.py:252` `st["lib"].docs.get(...)` | stays, clause 1 (loaded content) |
| `atlas.country` reads `database/doc.csv` | `:165`, `:180` `lib.docs` | stays, clause 1 (loaded content) |
| `atlas.country` reads `database/param.csv` | `:176` `lib.params.values()` | stays, clause 1 (loaded content) |
| `CodexTurn.payload` reads the stream `log/runs/<id>-<node>.jsonl` | `server.py:215` `self.out.read_text` | stays, clause 1 |
| `client_prompt` writes `log/replaced/<id>-<name>` | `:719-721` builds the path, `shutil.copyfile(dest, backup)` | stays, clause 1 |
| `send_message` writes `log/replaced/<id>-<name>` | `:829` `backup.unlink(missing_ok=True)` | stays, clause 1 (deletes) |
| `snapshot` reads `report/<run>/panel.json` | `:626` `.exists()` on the path it builds | stays, clause 1 (existence only) |
| `withdraw` writes `intake/documents/<name>` | `:736-738` `shutil.copyfile(backup, dest)` | stays, clause 1 |
| `CodexTurn.outcome` writes `log/runs.jsonl` | `:224-226` gives the row's fields (from the payload) to `orch.log_row` | stays, clause 3 |
| `stop_run` writes `log/runs.jsonl` | `:938` gives the stop row's fields to `orch.log_row` | stays, clause 3 |
| `send_message` writes `intake/dialogue.md` | `:772` gives the client's words to `Case.client_said` | stays, clause 3 |
| `client_prompt` writes `intake/documents/<name>` | `:722` gives the uploaded file by its path (`src_path`) to `Case.put_document`; `:717` builds the same path for the backup | stays, clause 3 |
| `ClaudeTurn.__init__` reads `env:qwen_key` | `:251` receives the key from `orch.qwen_key()` | removed; `calls` mech `:251` |
| `blocks_of` reads `env:qwen_key` | `:594` the same | removed; `calls` mech `:594` |
| `panel_state` reads `panel.json` | `:977` `panel_mod.view(case_id, run_id, status, running)`: ids and switches in, the document back | removed; `calls` mech `:977`. The route's `serves` stays |
| `settle` reads `log/runs.jsonl` | `:402` receives the row from `orch.last_stop(case_id)` | removed; `calls` mech `:402` |
| `remove_document` writes `intake/documents/<name>` | `:949` `orch.case().remove_document(case_id, name)`: the id and a bare name | removed; curated `calls` `:949` (phase 2) |
| `remove_document` writes `intake/withdrawn/<name>` | the same line | removed; the same `calls` |
| `withdraw` writes `intake/withdrawn/<name>` | `:740` the same call | removed; curated `calls` `:740` (phase 2) |
| `create_case` writes `pat:cases/<case>/` | `:659` `orch.case().case_new(case_id)`: the id it has just made; `:662-663` builds the first chat document and gives it to `save()` | re-aimed: `writes pat:cases/<case>/chat.json`, clause 3; curated `calls` to `Case.case_new` `:659` (phase 2) |

Result: **12 stay** (5 by clause 1, own access; 3 by clause 1, loaded content; 4 by clause 3), **7 removed**,
**1 re-aimed**; **no `calls` written for a removal**: the seven carrying edges were there, four mechanical and three
curated in phase 2 (my script over the test build: for each removed edge the `calls` edge from its source to a symbol
that holds the same type onto the same artefact). The notes of the four clause-3 rows now begin "hands down the
content". A case id is an identifier, so `create_case` only triggers `case_new` although it mints the id (the id's
form is joined by my `mirrors` edges).

## 3. S52 beyond the list

**(a) The same criterion on the other 57 `reads` and `writes`** (77 before, less the 20 rows): no further edge of
the trigger kind. Each sits where the body opens, lists, tests or deletes the file, hands its path to a helper
(`orch.scrub(self.out)`, `server.py:269-270`; `src_path` at `:722`) or takes rows from a loaded object (four more
edges of `atlas.py`: `juris`, `pair_params`, `rule_vars`, `version`).

**(b) Edges that §7 places at a symbol of W and that phase 2 had left to the callee: 19 written.** Two kinds of body
hold an edge that the callee's edge does not replace, and a carry walk needs them, because a change travels from a
callee up to its caller and not down: a body that hands down the content a callee writes (clause 3), and a body that
hands a path to a helper which takes it as a parameter and holds no edge itself (clause 1). I went through every call
of the host into `save()`, the orchestrator module, the case server, `codex_adapter`, `harness` and `panel` (`grep` of
`apps/api/server.py`, every line read) and wrote:

| Group | Edges | The body, read 2026-12-25 |
|---|---|---|
| G1 | 10 × `writes pat:cases/<case>/chat.json` (clause 3) from `create_case` (the re-aimed edge), `organize`, `start_run`, `stopped_turn`, `remove_document`, `settle`, `relay`, `card_turn`, `send_message`, `ClaudeTurn.outcome` | each changes or builds the chat document and gives it to `save(doc)` (`server.py:663, 700, 482, 755, 959, 410/418, 393, 468, 832, 279`): all eleven call sites of `save`. `save` keeps its edge (clause 1) |
| G2 | `send_message writes pat:cases/<case>/intake/prompt.md` (clause 3) | `Case.client_said` keeps the first message of a case verbatim as the intake page (`agent/tools/case_server.py:717-719`); A holds the edge at the callee |
| G3 | `CodexTurn.outcome writes pat:cases/<case>/log/sessions/<name>/<node>.json` (clause 3); `CodexTurn.done writes` the same (clause 1, path handed over) | `server.py:222` gives the payload to `codex_adapter.settle`, which keeps its session id through `remember` (`agent/tools/codex_adapter.py:250-251`); `:197` gives the record's path to `codex_adapter.forget(record)` (`:199-202`) |
| G4 | `CodexTurn.__init__` and `CodexTurn.done` `write` `pat:.codex/runtime/<case>/<agent>-<id>/instructions.md` and `config.toml` (4 edges, clause 3) | `server.py:164, 198` give the web note and the chosen harness settings to `codex_adapter.plan`, whose `prepare()` writes both files of a fresh runtime home (`codex_adapter.py:226, 100, 106-111, 140`). No file of the closed folder was opened: the evidence is the writing code |
| G5 | `CodexTurn.start` and `ClaudeTurn.__init__` `read` the stream pattern, names only (2 edges, clause 1) | `server.py:171, 237` give the folder `log/runs/` to `orch.next_output_number(folder)`, which counts `*.json*` in it (`agent/tools/orchestrate.py:257-258`): the name of a new stream depends on the streams kept there. A's helper holds no edge |

G1 is why: on the supervisor's snapshot the graph did not show the host's main flow. The shortest carry walk from an
agent's stream to `chat.json` ran through A's folder edge at `codex_adapter.py::call_agent` (2 steps); with the
station `send_message` the last leg took six steps through the replaced uploads; from the run log to `chat.json` six
steps through file-level `imports` and `generates` (`query.py path … --carry`, run on `sysgraph/out/`). A reads
clause 3 the same way: in its sources of 13:15 the seven callers of `save_ledger` hold `writes rounds.json`, each note
beginning "Hands down the content". G4 and G5 are the thinnest: true by the lines quoted, small in use. **If the
supervisor reads clause 3 or clause 1 more narrowly, the groups can be struck one by one**; nine of the 19 are cut
edges for A (G2 to G5).

Judged the other way, no edge: `stopped_turn` and `send_message` pass the list `put` on to `withdraw`, which builds
and uses the paths itself; `CodexTurn.__init__` gives `HARNESS_CONFIG or None` to `harness.settings`: with the default
the callee builds the path, and a path from the environment key names no file of the graph (my edge
`file:apps/api/server.py reads env:TAX_HARNESS_CONFIG` says it); `atlas.state` gives `ROOT / "database"` to L's
`Library` (`apps/api/atlas.py:59`), see §8 point 2.

**(c) Two `calls` written, `dynamic=yes`**, both met while checking the walks: `blocks_of` → `feed.Tail.read`
(`server.py:600`, `tail.read()` on the Tail objects of a dictionary: the extractor cannot resolve the loop variable)
and `ClaudeTurn.stop` → `ClaudeTurn.done` (`:263`, a property read). Neither duplicates a mechanical edge (`query.py
neighbors … --type calls --out` on the test build).

**(d) Nine notes reworded** so that each says which part of §7 holds: the four clause-3 rows of §2, `client_prompt
reads` the upload and the two `ClaudeTurn.outcome writes` (path handed to a helper), `blocks_of reads` the streams
(lists them and builds the paths `Tail.read` opens), `withdraw writes` the document (what is its own, what the
callee's). Evidence unchanged in all nine (diff script: the nine rows differ in `note` only).

## 4. Counts

| What | Before | Now | Source |
|---|---|---|---|
| Rows of `edges.jsonl` | 929 | 942 | diff of the file against my copy of the phase-2 file: 8 keys gone (4 `reads`, 4 `writes`), 21 new (17 `writes`, 2 `reads`, 2 `calls`), 9 changed in the note only |
| Curated `reads` / `writes` / `calls` | 52 / 25 / 60 | 50 / 38 / 62 | rows of block W with source `curated` in `edges.csv`: the supervisor's snapshot, my test build |
| `writes` whose note begins "hands down the content" | 0 | 20 | count over `edges.jsonl` (4 of §2, 16 of §3b) |
| Cut edges written by W | 420 (A 178, R 147, L 95) | 423 (A 181, R 147, L 95) | `cut.csv`, rows with writer W by signer: 6 removed and 9 added, all towards A |
| Cut edges W must sign | 68 | 68 (A 28, L 22, R 12, T 6) | `cut.csv`, rows of other writers with signer W |
| W's `reads`/`writes` at a symbol that a callee holds too | 20, 16 cut (the supervisor's list; my script gives the same on the snapshot) | 30, 18 cut | breadth-first over `calls` from the source to the first symbol with the same type and artefact. 3 loaded content, 6 own access, 1 path handed over, 20 "hands down the content": the next list will show them, each by a clause |
| Block W in the build | 491 nodes (138 curated), 1,969 edges | 491 nodes (138 curated), 1,982 edges (942 curated, 1,040 mechanical) | `nodes.csv`, `edges.csv` |

The 21 new rows carry 36 evidence entries; each quote stands on exactly one line of its file (my script; 25 in
`apps/api/server.py`, 8 in `agent/tools/codex_adapter.py`, 2 in `agent/tools/orchestrate.py`, 1 in
`agent/tools/case_server.py`). All 942 rows are `verified` and have a note; the file is sorted and has no double key.

## 5. Walks, asked on the test builds of 13:06:35 and 13:16:07 (`query.py --snapshot`)

- Each removal is carried by its `calls` edge: `path "pat:cases/<case>/log/runs.jsonl" sym:apps/api/server.py::settle
  --carry` 2 steps (`last_stop`, then `settle` `@402`); `env:qwen_key` → `blocks_of` 2 steps (`@594`) and →
  `ClaudeTurn.__init__` 2 steps (`@251`); `panel.json` → `panel_state` 2 steps (`@977`); `api:DELETE
  /api/cases/{case_id}/documents/{name}` → `intake/withdrawn/<name>` `--flow` 3 steps (handler `@942`,
  `Case.remove_document` `@949`, its `writes`); `api:POST /api/cases` → `Case.case_new` → `pat:cases/<case>/` `--flow`
  2 + 1 steps (`@656`, `@659`).
- The new mechanism, with stations (S62): stream → `send_message` → `chat.json` `--carry`: `Tail.read` (`feed.py:63`),
  `ClaudeTurn.outcome` (`@268`), `send_message` (`@773`), then its `writes` (`@830`). Run log → `chat.json`: 3 steps
  through `last_stop` and `settle` (`@402`, `@409`), no station needed. Stream → `CodexTurn.outcome` → session
  record: `CodexTurn.payload` (`@215`), `outcome` (`@221`), its `writes` (`@222`). `agent/harness.json` →
  `CodexTurn.__init__` → runtime `config.toml`: `harness.settings` (`harness.py:13`), `__init__` (`@162`), its
  `writes` (`@164`).
- Without stations: at 13:06 the shortest carry walk from the stream to `chat.json` and to the session record still
  passed A's folder edge `codex_adapter.py::call_agent --writes--> pat:cases/<case>/`. A's sources of 13:15 no longer
  hold that edge, and at 13:16 both shortest walks are the mechanism: stream → `Tail.read` → `ClaudeTurn.outcome` →
  `chat.json` (3 steps, `@268`, `@278`), and stream → `CodexTurn.payload` → `CodexTurn.done` → session record (3
  steps, `@194`, `@197`).
- Path 1 unchanged: chat endpoint → `agent:front` 2 steps (`@762`, `@773`); chat endpoint and run endpoint → each
  orchestrator command 3 steps (`@840` or `@919`, then `@491` / `@489`); chat endpoint → `Case.client_said` →
  `dialogue.md` 2 + 1 steps (`@772`, `case_server.py:715`).

## 6. S66: sections above the ends of my `realised_by` edges

25 of my 143 `realised_by` edges end on 15 sections; 7 sections stand above them (script over the test build:
`contains` from section to section). I read `query.py brief` of four: `sec:optimization/optimization_layer_spec.md#4`
(1 edge on itself, 9 inside), `sec:rule/rule_layer_spec.md#2` (1 inside),
`sec:agent/front_agent_spec.md#front-agent-specification-minimal-set` (5 inside) and
`sec:agent/orchestration_cli_spec.md#9` (2 on itself, none of mine on its 14 subsections).

**No line reads wrongly because of the containment**: each line under "requirements and decisions" prints the edge
with its real end (`… --realised_by--> sec:…#4.7a`) and the mark `[inside]`; the nine lines of §4 name 4.6, 4.7,
4.7a, 4.8 and 4.11, as the sources have them. Two remarks, neither caused by S66:

1. The line prints the edge's attribute `state`, which in my sources is the state of that realising part, not of the
   requirement. `req:goals.en.md#6-2` and `req:临时方向.md#做法-6` are `partial` at the node (`goals.en.md:84` "In
   progress"), and their lines onto §4.11 print `{"state":"done"}`. 23 of the 143 edges differ from their node (8
   requirements; count over my sources). For T: print the requirement's own state beside the line; or I rename the
   edge attribute in phase 4, if the supervisor prefers. `NOTES.md` now says what the edge attribute means.
2. `req:goals.en.md#4-8` (the four layers) is realised by six folders, so by the folder rule it stands in the brief
   of every section of every spec inside them, marked `[through dir:…]`: true, and the mark says why.

## 7. The other points of the brief

- **S71**: nothing to do. The supervisor's lists have none for W; my own count on the test build: 97 Python
  functions, methods and classes of W, none without an incoming `calls` that is not a handler or a method the
  language calls. The tools have no `nocaller` list yet (nine lists in `candidates.csv`; tools last changed 11:58).
- **S64**: nothing changed in my sources; `schema/scope.csv` read (13 target rows, the eight of S64 among them).
- **S65** (T's): the test build's `STATUS.md` still lists `SearchView.tsx` lines 10 and 14 under the citations that
  do not resolve.
- **The orchestration spec** (A writes, W countersigns in phase 3): at 13:16 the graph holds one `specifies` edge from
  that spec onto `apps/api/`, mine from §8 to `file:apps/api/server.py`; none of A's yet.
- **Ledger, row of step 2b** (changed 13:06, read 13:08): W is planned to review block T in phase 3. Noted; nothing
  done for it in this step.

## 8. What I could not settle

1. **How far clause 3 and the helper part of clause 1 reach** is my reading (§3b); the supervisor may strike G4, G5
   or more. Until then the next S52 list shows 30 rows of W (§4).
2. **Clause 2 at the caller of a loader.** `atlas.state` builds `ROOT / "database"` and hands it to L's `Library`
   (`apps/api/atlas.py:59`), whose constructor reads the tables under that folder
   (`database/tools/mcp_server.py:51-59`): by its letter clause 2. I wrote no edge. One onto `dir:database/` would, by
   the folder rule, make the function a reader of every file of the library; eight onto the tables would repeat the
   constructor's eight, which my curated `calls` reaches (`@59`), so the walk is carried. A's `Case._lib` has the
   same shape (`agent/tools/case_server.py:1455`) and no edge either; no block has a `reads` onto `dir:database/`
   (test build). If clause 2 wants them: eight cut edges for L here.
3. **S54 and `delete_case`.** The ruling's own example, `delete_case` removing the whole case folder with
   `chat.json`, is a `writes` edge on the folder `pat:cases/<case>/`, and `chat.json` has a generator of its own. By
   the rule as written (charter §4.1, "not passed down to a node inside that has a generator of its own") the edge is
   then no longer shown for `chat.json`, nor for any generated file of A or R inside the folder, though the line is
   true. Today's tools still show it (`brief "pat:cases/<case>/chat.json"` at 13:16: "written by (14)", three of them
   through the folder, `delete_case` among them). I did not write per-file edges for a deletion of the folder: that
   would be one edge for every generated pattern inside. For the supervisor and T.
4. **S55** waits for T. On the supervisor's snapshot the three questions answered "is not carried". On the test
   build `file:database/param.csv` → `sym:apps/api/atlas.py::cell` is carried in 3 steps by the mechanism (R's new
   edge at `RuleSet.pvalue`, `rule/tools/eval.py:83`; `eval_cell` `@428`; `cell` `@92`). `file:rule/rule.csv` →
   `eval_cell` answers with 13 steps and → `cell` with 14, a walk that is not the mechanism (A's law index, then
   `env:HF_HUB_OFFLINE` written by one function and read by another, L's OCR and build, `param.csv`). With the class
   as a station the mechanism holds leg by leg: `rule.csv` → `RuleSet` (`eval.py:48`) → `eval_cell` (`@423`, through
   `RuleSet.candidates`) → `cell` (`@92`).
5. **Nothing is asked of A beyond the signatures.** The three leads I had noted for A fell away when I checked them:
   A removed the folder edge at `codex_adapter.py::call_agent` itself (§5); A's two `call_agent` functions hold a
   `reads` onto the stream pattern already, so the count of names (`agent/tools/orchestrate.py:278`,
   `agent/tools/codex_adapter.py:280`) has its key; `harness.py::settings` opens the path it is given
   (`agent/tools/harness.py:13-14`), so A's edge onto `agent/harness.gpt-luna.json` sits where clause 1 puts it.

## 9. Files read, disclosures, unverified

In full: `apps/api/server.py` (1,036 lines), `apps/api/atlas.py` (254), `apps/api/feed.py` (113), `CHARTER.md` (521),
`BRIEF-2b.md` (187), `S52-W.tsv`, `schema/scope.csv`, `blocks/W/NOTES.md`. In part: `LEDGER.md` (lines 53 to 72 and
171 to 261), `schema/edge_types.csv` (7 rows), `agent/tools/orchestrate.py` (137-153, 192-222, 255-283, 305-312,
367-380, 418-433, 480-496, 950-960), `agent/tools/case_server.py` (501-520, 632-668, 700-730),
`agent/tools/codex_adapter.py` (86-283), `agent/tools/orchestrate_codex.py` (40-50), `agent/tools/panel.py`
(1099-1112), `agent/tools/harness.py` (10-24), `agent/tools/sections.py` (328-338), `database/tools/mcp_server.py`
(44-68), `goals.en.md` (lines 42-47, 51-54, 58, 84). Other blocks' `edges.jsonl`: looked up by script, not read
through.

Run: `build.py --check --block W --candidates` five times (12:43, 12:47, 12:48, 13:06, 13:15), `build.py --out` four
times into my scratch folder (12:43, 12:51, 13:06, 13:16), `query.py` on the supervisor's snapshot and on my test
builds, `git grep` over `agent/tools` and `apps/api` (once over all Python files outside them, for the name of the
stream folder), `grep`, `sed` and `awk` on named files, my own scripts over the CSV and JSONL files, and one script
over my own session transcript, which is where the lists of this section come from. No server, no npm, no model, no
network, no git write. `.env`, `key.md` and the two runtime folders were not opened. The scratch folder is empty at
the end.

Unverified: nothing in the sources. Read from the code only, not run: everything the edges say, as before.

## Seen in the system

- The host takes the number of a new stream file with `orch.next_output_number(folder)` outside the lock `NUMBERING`
  and without the `touch()` that the two `call_agent` functions use: `apps/api/server.py:171, 237` against
  `agent/tools/orchestrate.py:277-279` and `agent/tools/codex_adapter.py:279-281`. The lock is a thread lock
  (`orchestrate.py:261`) and the orchestrator is another process. Whether two starts can number the same folder at
  once I did not establish: the host refuses a client message while a run is active (`server.py:769-770`), and its
  relay turn starts in a thread (`:412`, registered at `:333`). The labels differ, so a shared number would not
  overwrite a file.
- Two comments guard against a stream that was "archived" (`apps/api/feed.py:61`, `apps/api/server.py:597`). No code
  of `agent/tools` or `apps/api` outside the tests moves or deletes a file of `log/runs/`, apart from the removal of
  a whole case (`server.py:684`): `git grep` of `shutil.move`, `.rename(`, `.unlink(` gives 14 lines, of
  `os.replace(` and `rmtree(` 7, none on that folder; no Python file elsewhere names the folder. The numbering above
  counts the files of the folder and so relies on that.

## Schema proposals

None.

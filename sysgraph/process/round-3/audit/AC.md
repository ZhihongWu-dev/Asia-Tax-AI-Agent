verdict: PASS
hash: 9fa944807dea5213

> **Historical record.** A working paper of the system graph's construction, the audit of round 3: "Audit round 3: AC
> (completeness)". It records the state of the graph and the repository on 2026-12-25, the day it was written; the
> construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction
> of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead: the graph as the
> build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`),
> its specification `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record:
> do not cite as the current design.

# Audit round 3: AC (completeness)

Auditor AC, seed 4301. I judged the build on disk against `sysgraph/process/CHARTER.md` and the rulings of
`sysgraph/process/LEDGER.md` (through S132). My brief was `process/round-3/audit/BRIEF-AUDIT-3.md`, with the rules of
`round-1/audit/BRIEF-AUDIT.md` and `round-2/audit/BRIEF-AUDIT-2.md`. I ran no program of the system. I used
`build.py --check`, `query.py` (candidates, sample, path, neighbors) and read-only scripts of my own in my scratch folder.

`build.py --check`, at the start and at the end, printed:
`nodes=5526 edges=25303 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=9fa944807dea5213`.

## Earlier findings

| id | state | evidence |
|---|---|---|
| AC-R2-01 (front §4 restates the read allowlist, no `mirrors`) | closed | `out/edges.csv`: `sec:agent/front_agent_spec.md#4 --mirrors--> sym:agent/tools/access.py::denied` (ev `front_agent_spec.md:52`). Review §4 and §4a have the same edge (ev `review_agent_spec.md:78` and `:90`). Analysis §4 (`analysis_agent_spec.md:71`) only points to the allowlist ("only where the allowlist of `agent/tools/access.py` lets the analysis read"). It has `refers_to file:agent/tools/access.py` and `mirrors sec:agent/front_agent_spec.md#4`, so nothing is owed there. |
| AC-R2-02 (`pull.py::get` has no `depends_on ext:supabase`) | closed | `sym:database/tools/pull.py::get --depends_on--> ext:supabase` (ev `pull.py:75`, `urllib.request.Request("%s/storage/v1/object/...`). There is also `sym:database/tools/dbsource.py::Remote.object --depends_on--> ext:supabase` (ev `dbsource.py:207`). That settles my round-2 suggestion. |
| AC-R2-03 (spec §6 item 15 omits the viewer's `libmap-lang`) | closed | `sysgraph_spec.md:465-469` now names `database/viewer/index.html` and the key `libmap-lang`. The page uses the key at `database/viewer/index.html:89` (read) and `:107` (write). The master `sysgraph_spec.zh.md:397-400` says the same. `git grep -l localStorage` outside `sysgraph/` finds only the three pages listed and the viewer (the other hits are law originals under `database/raw/`). |
| Round 1 (AC-R1-01..04) | stay closed | `conv:collector-side-not-in-git --governs-->` `dir:database/kit_root/`, `dir:database/samples/`, `dir:database/tools/slicers/`, `dir:database/viewer/`. `sec:agent/analysis_agent_spec.md#3 --mirrors-->` orchestration §15 and §17. The `localStorage` limit stands as above. |

**S132 dismissals in NOTES (judged by O9 like a dismissal).** These NOTES lines name a section and say why it governs
no single thing: A `NOTES.md:54-63`, L `NOTES.md:32`, R `NOTES.md:53-56`, T `NOTES.md:44-45`, W `NOTES.md:43-45`.
Together they are 22 items, counting T's §5.1-5.4 as one. I drew 7 with `random.Random(4301).sample(...)` and read
each section:
- L, `database_spec.en.md` §4.8 (lines 427-452): the seven cases handed to a person, a procedure of people written into
  the session record. No program or file is governed by it alone. Sound.
- L, `database_spec.en.md` §4.7 (lines 400-425): a person's manual download. The program part is the command
  `fetch.py --register-file`. §4.2 (line 265) states it and holds `specifies file:database/tools/fetch.py`; `fetch.py:316,361`
  implements it. Sound.
- T, `sysgraph_spec.md` §5.1-5.4 (lines 333-364): what to do after a change. The messages of §5.4 are emitted by
  several modules (`sg_curated.py:104` for G3 `evidence.bad`, `sg_curated.py:290` for `edge.dangling`, the G2 and G7
  checks elsewhere). No single program. Sound.
- T, §6 (limits of many files) and §7 (lines 471-479: constants named in `sg_history.py`, `sg_curated.py`,
  `sg_base.py`, `query.py`, `sg_map.py`, `build.py`, `sg_out.py`). Sound.
- A, `orchestration_cli_spec.md` §9.1: principles that §9.3-9.12a carry onto six files. Sound.
- W, `goals.en.md` §7 (lines 88-92): three change rules, on designs, on §6's rows and on the goals file itself. Sound.

Wrong: 0 of 7. S131 holds: §3 of each MCP spec has its section-level `specifies`. They are
`sec:database/database_mcp_spec.en.md#3`, `sec:rule/rule_mcp_spec.md#3` and `sec:optimization/optimization_mcp_spec.md#3`,
each onto its `tools/mcp_server.py`, and `sec:agent/case_mcp_spec.md#3` onto `guard_hook.py`, `Case.need`,
`Case.write_with_prev` and the `.prev` patterns.

## Gates

| gate | result | in short |
|---|---|---|
| G0 (my lens) | pass | `git status --short` = `?? sysgraph/` (start and end); HEAD `6231c76` |
| G2 | pass | 981 universe files, 0 uncovered, 0 covered twice; file nodes 235/65/33; 6 sets, 681 members; 0 without role |
| G5 | pass | 0 open of 996; 20 new dismissals (seed 4301) all sound; 7 S132 NOTES dismissals sound |
| G6 | pass | build check holds; 6 files' `tests`/`expects`/`specifies` targets opened, all true |
| G9 files | pass | 28/30 = 93.3 % lack nothing (≥ 90 %); none lacks `generates`/`tests`/file-level `specifies`; 2 minor (AC-R3-01, -02) |
| G9 paths | pass | all 7 paths of charter §9.1 hold leg by leg; every cited line opened |
| G11 (my lens) | pass | STATUS numbers match my recount |

## G2: coverage

`git -c core.quotepath=off ls-files -co --exclude-standard`, less `sysgraph/process/`, gives 981 files. My script matched
them against the file nodes and the set globs of `out/nodes.csv`:
- uncovered 0, covered twice 0;
- file nodes 333 (tracked yes 235, new 65, local-only no 33), 0 without a role;
- set members 681 (brand 4, `documents/S*` 16, `documents/real/*` 5, `ocr` 18, `raw` 319, `text` 319);
- all 33 local files exist (`.env` and `key.md` were checked for existence only), and none of them is in the universe.

This matches `STATUS.md:33-37` and `:44-49`.

## G5: reconciliation

`out/candidates.csv` has 996 rows: 835 accounted, 161 dismissed, 0 open (`STATUS.md:150-161`). The 172 lines of the five
`dismissed.jsonl` are these 161 plus the 11 stale-path and citation keys of `STATUS.md:289-314`.

`query.py sample --what dismissals --n 40 --seed 4301 --spread` returned 40 items. I skipped the 20 of round 1 and the 20
of round 2 and kept the first 20 new ones. W has only three dismissals, and all three were judged in earlier rounds.

A:6, L:2, T:15, L:32, R:3, T:10, A:39, A:74, L:25, R:13, T:11, A:40, A:83, L:11, T:3, A:47, L:26, R:1, T:13, A:24.

I opened the code at each:
- `access.py:119` (a name compared with a path part);
- `run_slicers.py:11,104,121` (sample originals in the script's own folder, a member of `pat:database/samples/<name>/<id>.<ext>`);
- `sg_base.py:25,36-39,380` (declarations and a violation code; the real writes are `sg_out.py::write --writes-->` the
  seven outputs, the reads are `sg_cand.py::settle` and `sg_curated.py::load_edges`);
- `upload.py:70-71` (a bucket name);
- `rule/tools/test_mcp_server.py:132` with `rule/tools/mcp_server.py:139-145` (refused before opening);
- `test_case_server.py:36,271,294-295,358-360` (a `tempfile.mkdtemp` root);
- `test_codex.py:109,140,195-196` (unittest);
- `build.py:236-238` (a member inside a .docx zip);
- `optimization/tools/test_mcp_server.py:24,35,44,79-80` (a work root outside the checkout);
- `dbsource.py:96-98` (a bucket object; `Remote.object --reads--> ext:supabase` exists);
- `case_server.py:939,958` (inside `sections/`, which `Case.write_report` writes).

Wrong: 0 of 20.

## G6: tests and specs

The build check holds. By hand:
- `agent/tools/test_case_server.py` tests `case_server.py`, `log_hook.py` (`:294`), `render_pdf.py` (`:233-238`),
  `report_limits.json` (`:340`, the 500-word limit of Part 2) and the four `tax-case-*` servers.
- `database/tools/test_mcp_server.py` tests the twelve tools of `tax-db` (`:43-44`) and `checks database/STATUS.md`.
- `optimization/tools/test_mcp_server.py` tests the optimizer's tools.
- `rule/rule_test.csv` `expects`/`tests` `eval_cell` and the rules; `rule/tools/build.py:317-321` runs its rows.
- `agent/case_mcp_spec.md` §3 (line 53ff, write permissions and `.prev`) specifies `Case.write_with_prev` and the `.prev`
  patterns.
- `rule/rule_layer_spec.md` specifies the rule tables and tools.

Every target I opened is true.

## G9 files

**Sample.** My script `pick.py` (deleted at the end) works as in rounds 1 and 2:
- `random.Random(4301)`, weighted sampling without replacement, key `-u**(1/w)`;
- weights: code 3, spec 3, test 2; config, prompt, table, doc, schema, expected, example and memo 1; the rest 0;
- the 62 files of rounds 1 and 2 excluded; 4 per block first, then filled to 30.

| # | File | Block | How read |
|---|---|---|---|
| 1 | agent/tools/read_core.py | A | AST scan of I/O lines (1016 lines), compared with 70 reads/writes/depends_on edges |
| 2 | rule/tools/common.py | R | AST scan; `Library` (330-380) read |
| 3 | agent/tools/harness.py | A | in full |
| 4 | rule/tools/query.py | R | AST scan, constructor, `version`, `main` read |
| 5 | apps/web/src/components/TaxAtlas.tsx | W | imports, API calls, renders by grep |
| 6 | agent/tools/law_index.py | A | AST scan, compared with every reads/writes/generates/depends_on edge |
| 7 | sysgraph/tools/build.py | T | grep for I/O (it hands the writing to `sg_out.write`) |
| 8 | apps/web/src/components/Conversation.tsx | W | imports, API calls; the `onRemove` site (86-93) |
| 9 | sysgraph/out/nodes.csv | T | its writer, readers and generator |
| 10 | README.md | W | in full, section by section against its edges |
| 11 | optimization/examples/fx_case001.json | R | head, its readers by `git grep` |
| 12 | apps/web/src/main.tsx | W | in full |
| 13 | agent/tools/report_form.py | A | AST scan |
| 14 | optimization/examples/case_exit_jp.json | R | head, references by `git grep` |
| 15 | sysgraph/tools/sg_python.py | T | AST scan |
| 16 | sysgraph/blocks/R/nodes.jsonl | T | its readers and checks |
| 17 | database/blocked.csv | L | header, readers and writers by `git grep` |
| 18 | database/treaty.csv | L | header, readers and writers by `git grep` |
| 19 | database/tools/test_mcp_server.py | L | AST scan, grep |
| 20 | database/tools/mcp_server.py | L | AST scan, compared with 28 reads edges |
| 21 | apps/web/src/components/BrandLoader.css | W | in full |
| 22 | apps/web/public/THIRD_PARTY_NOTICES.txt | W | headings; compared with `apps/web/package.json` |
| 23 | agent/tools/orchestrate.py | A | AST scan of 66 I/O lines (1054 lines), compared with every reads/writes/invokes/depends_on edge |
| 24 | apps/web/src/components/Glossary.tsx | W | imports, API call, KINDS (line 9) against `rule/variable.csv` |
| 25 | apps/web/src/auth.tsx | W | in full (64 lines) |
| 26 | agent/review_agent_spec.md | A | headings, §4-§7 read, every section edge |
| 27 | optimization/optimization_test.csv | R | in full; `check.py:307-330` |
| 28 | apps/web/src/components/CountryPage.tsx | W | imports, API call, links by grep |
| 29 | rule/rule.csv | R | readers by `git grep` against its 31 reads edges |
| 30 | case_end2end/facts.json | W | head, references by `git grep` |

For each file my script `at.py` listed every edge that touches the file or its symbols, sections and tables. I compared
that list with what the file does, by O1 to O14 of charter §7, clauses 1 to 4 of "Where a reads or writes edge sits",
and the rulings.

**Result.** 28 files lack nothing. 2 files lack a `mirrors` edge (O13):
- #10 `README.md`, section "How a case runs" (`README.md:30-38`), restates rules of `orchestration_cli_spec.md` §8: a
  client message is one front turn (§8, line 185), and a run is its own process, so a page reload or a server restart
  does not stop it (line 187). The section has only `refers_to file:agent/orchestration_cli_spec.md`. The README's
  other sections carry 11 `mirrors` edges for the same kind of restatement (AC-R3-01).
- #22 `apps/web/public/THIRD_PARTY_NOTICES.txt` copies the pinned versions `lucide-react 1.48.0` (line 3),
  `React 19.3.0` (49) and `React DOM 19.3.0` (73) from `apps/web/package.json:16-18`. Those versions are kept in step by
  hand. The file's only edge is `cmd:npm:build@apps/web --reads-->` it (AC-R3-02).

28/30 = 93.3 %, at least the 90 % the gate needs. None of the 30 lacks a `generates`, `tests` or file-level `specifies`.

Checked and not counted:
- JSX renders without a `calls` edge (TaxAtlas renders `BrandLoader` and `HintButton`; main renders `LocaleProvider`).
  This is a limit the spec states (§6).
- Links that open official sites in the user's browser (`CountryPage.tsx:73,145`) are not calling code (O8).
- `rule/tools/common.py::Library.clause` calls `Remote.clause` and holds no `reads ext:supabase`. Content returned by a
  call needs no edge (clause 1), and `Remote.clause --reads--> ext:supabase` exists.
- `report_form.py::rows_in` (line 93) opens a path it is given (S118).
- `sysgraph/out/nodes.csv` has no `specifies` of its own. §3.4 (`sysgraph_spec.md:262-270`) governs the outputs as a
  whole, onto their writer `sg_out.py`.

## G9 paths (charter §9.1)

I re-ran every station query of rounds 1 and 2 on this build. For path 6, the seed drew Glossary and Composer. Every leg
holds. I opened every cited line:

1. Chat → front → intake.
   - `server.py:762` → `send_message --runs--> agent:front` (`:773`, `Turn(case_id, prompt, "front")`) → `uses`
     `tax-case-front` (`make_agents.py:27`) → `write_intake` (`case_server.py:1693`) → `facts.json`.
   - Orchestrator start: `send_message` → `start_run` (`server.py:840`) → `cmd orchestrate_codex.py run`
     → `flow:orchestrate.dispatch` (`orchestrate_codex.py:127`) → `analysis` (`orchestrate.py:735`) → `agent:analysis`
     (`:55`).
   - Resume: `server.py:914,919,489` → `cmd orchestrate.py run` (`:1049`).
2. `facts.json` → `run_input` (`orchestrate.py:551`) → `run_input.json` (`:567`) → `State.run` (`mcp_server.py:141`)
   → `ranking.json` (`:156`). `flow:orchestrate.run` → `run_node` (`:930`) → `optimizer_run` (`:880`) → `mcptool run`
   (`:577`).
3. Products → `agent:analysis` (`analysis_agent_spec.md:21`) → `write_block` (`make_agents.py:28`,
   `case_server.py:1740,1753,829`, `panel.py:877`) → `read_block` (`panel.py:761`) → `build` (`:988`) → `briefing.md`
   (`:1001`) → `client_copy` (`case_server.py:1054-1055`) → `render_pdf.py::main` (`:361`) → `briefing.pdf` (`:374`);
   `flow:orchestrate.render` → `cmd render_pdf.py` (`orchestrate.py:909`).
4. `param.csv` → `Context.eval` (`eval.py:212`) → `eval_cell` (`:424`) → `eval_flow` (`:634`) → `Optimizer.eval_hop`
   (`optimize.py:479`) → `build_graph` → `run` → `tax.json` (`:2409`). `rule.csv` → `apply_anti_abuse` (`eval.py:551`) →
   `eval_flow` (`:645`). `rule.csv` → `rule/tools/build.py::main` (`:441`) → `rule.sqlite` and `STATUS.md`.
5. `cmd database/tools/build.py` → `main` (`:2221`) → `clause.csv` (`:2282`) → `law_index.build` (`law_index.py:213`)
   → `law.sqlite` (`:200`) → `Reader.get` (`read_core.py:773`) → `mcptool get` (`read_server.py:57`) →
   `tax-read-analysis` (`:52`) → `agent:analysis` (`make_agents.py:28`).
6. `Glossary` → `GET /api/atlas/glossary` (`Glossary.tsx:20`, through `api.atlasGlossary`) → `server.py::atlas_glossary`
   (`server.py:1018`). `Composer` → `POST /api/cases/{case_id}/messages` (`Composer.tsx:106`, through
   `onSend -> App.send`) → `send_message` (`server.py:762`).
7. `param.csv` → `upload.py::local_tables` (`:123`) → `main` (`:396`) → `ext:supabase` (`:408`; clause 3, ev also at
   `:458,460`). `ext:supabase` → `Remote.rows` (`dbsource.py:95`) → `law_index.read_csv` (`:62`) → `build` (`:211`) →
   `law.sqlite` (`:200`). `ext:supabase` → `common.py::Library` (`:336`) → `RuleSet.__init__` (`eval.py:43`).
   `ext:supabase` → `pull.py::get` (`:75`) → `update` (`:215`) → `param.csv` (`:286`).

## G11 (my lens)

The STATUS numbers I recounted all match:
- the summary line (`STATUS.md:7`);
- the universe 981, tracked 916, file nodes 235/65/33, 0 without a role, 6 sets with 681 members (`:33-37`, `:44-49`);
- candidates 996, of them 835 accounted, 161 dismissed and 0 open (`:150-161`);
- `git -c core.quotepath=off ls-files` less `sysgraph/process/` = 916.

## Seen in the system

- `apps/web/public/THIRD_PARTY_NOTICES.txt` lists lucide-react, React, React DOM and scheduler (lines 3, 49, 73, 97).
  `apps/web/package.json:15-22` also has `d3-geo`, `topojson-client`, `world-atlas`, `react-markdown` and `remark-gfm`.
  The source imports all of them (`atlasMap.ts:1-5`, `AnswerText.tsx:1-2`), and the notices name none of them. Not
  verified: whether the build bundles their texts, and what their licences require.
- `optimization/tools/test_mcp_server.py:24`: `DEFAULT_WORK` is an absolute path into another session's scratchpad
  (`C:/Users/L8770/AppData/Local/Temp/claude/.../scratchpad/optmcp`). The test depends on that folder when `--work` is
  not given.

## Suggestions

- Add `sec:README.md#how-a-case-runs --mirrors--> sec:agent/orchestration_cli_spec.md#8` (AC-R3-01).
- Add `file:apps/web/public/THIRD_PARTY_NOTICES.txt --mirrors--> file:apps/web/package.json` (AC-R3-02).

## Files read

- Charter, ledger and briefs: CHARTER.md, LEDGER.md (330-336), BRIEF-AUDIT-3.md.
- My round-1 and round-2 AC files.
- Block NOTES: A 54-63, L 32, R 49-56, T 44, W 43-48. Block files: W `edges.jsonl` 40, W `file_attrs.jsonl` 16.
- Graph outputs: `out/edges.csv`, `out/nodes.csv`, `out/candidates.csv`, `STATUS.md`.
- The 30 sample files above, the code at the 20 dismissals, and the spec sections named above.
- Scratch is emptied.

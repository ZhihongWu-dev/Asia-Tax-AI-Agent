verdict: PASS
hash: aebb9beff7d34962

> **Historical record.** A working paper of the system graph's construction, the audit of round 4: "Audit round 4: AC
> (completeness)". It records the state of the graph and the repository on 2026-12-25, the day it was written; the
> construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction
> of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead: the graph as the
> build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`),
> its specification `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record:
> do not cite as the current design.

# Audit round 4: AC (completeness)

Auditor AC, seed 4401. I judged the build on disk against `sysgraph/process/CHARTER.md` and the rulings of
`process/LEDGER.md` (through S136). My brief was `process/round-4/audit/BRIEF-AUDIT-4.md`, with the rules of the briefs
of rounds 1 to 3.

I ran no program of the system. I used `build.py --check`, `query.py` (sample, path, neighbors) and read-only scripts of
my own in my scratch folder.

`build.py --check`, at the start and at the end, printed:
`nodes=5529 edges=25454 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=aebb9beff7d34962`.

`git status --short` gave `?? sysgraph/` and HEAD is `6231c76`. No file of the system changed since round 3, so the
code lines cited in earlier rounds still stand.

## Earlier findings

| id | state | evidence |
|---|---|---|
| AC-R3-01 (README "How a case runs" restates orchestration §8) | closed | `out/edges.csv`: `sec:README.md#how-a-case-runs --mirrors--> sec:agent/orchestration_cli_spec.md#8`. Its evidence is `README.md:32` and `:37` ("They are separate processes: closing the page or restarting the server does not stop them."), and `orchestration_cli_spec.md:185` and `:187`. I opened each line. |
| AC-R3-02 (notices copy pinned versions) | closed | `file:apps/web/public/THIRD_PARTY_NOTICES.txt --mirrors--> file:apps/web/package.json`. Its evidence is notices lines 3 and 73 and `package.json:16` and `:18`; `attrs.what` names lucide-react, React and React DOM. |
| AC-R2-01..03 | stay closed | `sec:agent/front_agent_spec.md#4` and `sec:agent/review_agent_spec.md#4` each `--mirrors--> sym:agent/tools/access.py::denied` (2 rows). `pull.py::get` and `dbsource.py::Remote.object` each `--depends_on--> ext:supabase` (2 rows). `libmap-lang` is in `sysgraph_spec.md` and `.zh.md`. |
| AC-R1-01..04 | stay closed | `conv:collector-side-not-in-git` governs the 4 folders (4 rows). `sec:agent/analysis_agent_spec.md#3` mirrors orchestration §15 and §17 (2 rows). |

The round-3 fixes in my lens:
- **S135.** Each "Does not" §6 of the agent specs has its `specifies` onto its agent: front `front_agent_spec.md:77`,
  analysis `:99`, review `review_agent_spec.md:112`. I opened all three.
- **S136.** Spec §5.4 now `specifies` `sg_curated.py`, `sg_universe.py` and `sg_cand.py`. Those are where the messages
  are raised:
  - `evidence.bad` at `sg_curated.py:104`;
  - `edge.dangling` at `sg_curated.py:290`;
  - `sign.stale` in `sg_curated.py`;
  - `attrs.missing` at `sg_universe.py:166`;
  - `attrs.nofile` at `sg_universe.py:184`;
  - the open candidates by `sg_cand.py`.

  T's S132 line now names §5.1 to §5.3 only (`blocks/T/NOTES.md:45`). In round 3 I judged §5.1-5.4 sound as one
  dismissal; S136 settles §5.4 the other way, and the edges that follow are complete.
- **S133/S134 (TypeScript `calls`).** There are 57 TypeScript `nocaller` candidates, all accounted, and 130 curated
  TypeScript `calls`. I drew 6 candidates (seed 4401) and opened the evidence of each:
  - `whoRuns` (`RunGraph.tsx:127`, `RunPanel.tsx:148`);
  - `translate` (`locale.tsx:68`);
  - `useAuth` (`Sidebar.tsx:45`);
  - `splitAttachments` (`Composer.tsx:26`, `Conversation.tsx:74`);
  - `places` (`SearchView.tsx:124`);
  - `Conversation` (`App.tsx:196`).

  Each call is real. The renders I found missing in round 3 now have edges: `TaxAtlas --calls--> BrandLoader`, and
  `file:TaxAtlas.tsx --calls-->` `HintButton`, `loadWorld`, `zoomAt` and the other helpers that its non-exported
  `MapHome` and `WorldMap` use (spec §6 item 9).

## Gates

| gate | result | in short |
|---|---|---|
| G0 (my lens) | pass | `?? sysgraph/` only, start and end |
| G2 | pass | 981 universe files, 0 uncovered, 0 covered twice; file nodes 235/65/33; 6 sets, 681 members; 0 without role |
| G5 | pass | 0 open of 1053; 22 new dismissals (seed 4401) all sound |
| G6 | pass | build check holds; 5 test or spec files' targets opened, all true |
| G9 files | pass | 29/30 = 96.7 % lack nothing; none lacks `generates`/`tests`/file-level `specifies`; 1 minor (AC-R4-01) |
| G9 paths | pass | all 7 paths of charter §9.1 hold leg by leg |
| G11 (my lens) | pass | STATUS numbers match my recount |

## G2: coverage

`git -c core.quotepath=off ls-files -co --exclude-standard`, less `sysgraph/process/`, gives 981 files, 916 of them
tracked. My script matched them against the file nodes and set globs of `out/nodes.csv`:
- uncovered 0, covered twice 0;
- file nodes 333 (235 tracked, 65 new, 33 local-only), 0 without a role;
- 6 sets with 681 members;
- all 33 local files exist and none is in the universe.

This matches `STATUS.md:33-37`.

## G5: reconciliation

`out/candidates.csv` has 1053 rows: 892 accounted, 161 dismissed, 0 open. The `nocaller` list grew from 85 to 142, all
accounted (`STATUS.md` table). The 172 dismissal lines are unchanged.

`query.py sample --what dismissals --n 60 --seed 4401 --spread` returned 60 items. I skipped the 60 judged in rounds 1 to
3 and kept the first 20 new ones in order. I added R:2 and R:9 so that block R is in the sample. W's three dismissals
were all judged earlier.

The 22: A:11, L:22, T:14, A:38, A:82, L:3, A:51, A:79, L:27, T:19, A:26, A:76, L:14, T:7, L:17, T:2, A:12, L:21, T:22,
A:15, R:2, R:9.

I opened the code at each:
- `access.py:13,15,51-56,93` (names compared with path parts);
- `run_slicers.py:11` with the lines each reason names (sample originals, pattern edge);
- `sg_base.py:25,39` (declarations; the writers are `sg_out.py::write`);
- `test_case_server.py:36,227,358` (a `tempfile` root);
- `test_codex.py:21,195-196` (unittest);
- `dbsource.py` (a bucket object; `Remote.object --reads--> ext:supabase`);
- `sg_text.py:469` (lock files left out of the scan);
- `impact.py:360,366` (inside the folder pattern `log/reviewed/<node>/`, read by `intake_light`);
- `selftest.py:1738-1752` (the base-world copy at 1750; the real `T/edges.jsonl` at 1742 has its own `reads` edge);
- `rule/tools/test_mcp_server.py` (a path that must not exist);
- `check.py:320,356,417` (the pattern `optimization/products/test-<id>/`).

Wrong: 0 of 22.

## G6: tests and specs

The build check holds. By hand:
- `agent/tools/test_codex.py` `tests`:
  - `codex_adapter.parse_output` (`:26`);
  - `harness.json` (`:38`);
  - the model catalog (`:43`);
  - `codex_files.Files` (`:101`);
  - `orchestrate_codex.install` (`:132`);
  - `codex_mcp.py` as a process (`:148`);
  - `tax-files` (`:170`).
- `sysgraph/tools/selftest.py` `tests` the 14 tool files, among them `build.py` (`:588`), `sg_cand.py` (`:1013`) and
  `sg_walk.py` (`:1401`).
- `case_end2end/expected/*` `expects` `eval.py`, `query.py judgment_points` and `trace.py`.
- The S135 `specifies` (above) and the S136 `specifies` (above).

Every target I opened is true.

## G9 files

**Sample.** My script `pick.py` (deleted at the end) works as in the earlier rounds:
- `random.Random(4401)`, weighted sampling without replacement, key `-u**(1/w)`;
- weights: code 3, spec 3, test 2; config, prompt, table, doc, schema, expected, example and memo 1; the rest 0;
- the 92 files of rounds 1 to 3 excluded; 4 per block first, then filled to 30.

| # | File | Block | How read |
|---|---|---|---|
| 1 | optimization/move.csv | R | header, readers by `git grep` against its 6 reads edges |
| 2 | agent/tools/make_codex.py | A | in full |
| 3 | sysgraph/tools/sg_scope.py | T | AST scan |
| 4 | agent/tools/mcp_call.py | A | in full; `build` (20-38) against its imports and calls |
| 5 | sysgraph/blocks/A/file_attrs.jsonl | T | its reader and check |
| 6 | apps/web/src/components/Sidebar.tsx | W | imports, renders, API calls |
| 7 | agent/tools/codex_hook.py | A | in full |
| 8 | sysgraph/blocks/R/dismissed.jsonl | T | its reader and check |
| 9 | agent/tools/make_agents.py | A | in full |
| 10 | rule/library_gaps.md | R | sections 1-4 read |
| 11 | apps/web/src/api.ts | W | every `request`/`fetch` against its 16 `calls_api` edges |
| 12 | sysgraph/tools/sg_law.py | T | AST scan; `rows`, `Law`, `stored` read |
| 13 | rule/tools/eval.py | R | AST scan; library tables used (none beyond its edges) |
| 14 | apps/web/src/locales/zh.ts | W | its `mirrors` against every file that calls `t(` |
| 15 | database/database_mcp_spec.en.md | L | headings, every section edge |
| 16 | apps/web/src/components/ThoughtBlock.tsx | W | in full |
| 17 | database/coverage/matrix.csv | L | header, generator, folder `specifies` (§4.6) |
| 18 | optimization/optimization_layer_spec.md | R | every section's edges; sections 4.1, 4.5, 4.6, 4.7, 4.10 read |
| 19 | export/README.md | L | headings, edges |
| 20 | database/clause.csv | L | readers by `git grep` against its 22 reads edges |
| 21 | agent/tools/codex_files.py | A | AST scan |
| 22 | agent/tools/report_words.json | A | in full; its users by `git grep` |
| 23 | apps/web/src/components/Composer.tsx | W | imports, renders, API calls |
| 24 | sysgraph/blocks/T/dismissed.jsonl | T | its readers |
| 25 | .claude/mcp/front.json | A | its generator, readers and specs |
| 26 | sysgraph/blocks/L/nodes.jsonl | T | its reader and check |
| 27 | agent/tools/words.py | A | in full |
| 28 | apps/api/server.py | W | AST scan of 39 I/O lines (1036 lines), compared with every reads/writes/invokes/runs/depends_on edge |
| 29 | apps/web/src/components/Brand.tsx | W | in full |
| 30 | agent/tools/test_case_server.py | A | subprocess and path lines against its invokes, reads and tests |

**Result.** 29 files lack nothing. One file lacks a `mirrors` edge (O13):
- #22 `agent/tools/report_words.json` copies two things:
  - the part names of the report (`"parts"`, line 8: strategy, current state, alternatives, optimal, tax comparison,
    requirements, implementation). The table of `analysis_agent_spec.md:52-60` and `sections.py:18` (`TITLES`) state
    them.
  - the five checklist fields (`"checklist"`, line 17: location, category, problem, evidence, suggestion). These are
    `review_agent_spec.md:29` ("each entry `{location, category, problem, evidence, suggestion}`").

  `words.py:20-25` builds the patterns from them, and the programs match reports and checklists with those patterns.
  They are kept in step by hand: renaming a part or a field in the spec breaks the match. The file's edges are
  `configures words.py`, `reads` from `words.py` and mechanical `refers_to` (AC-R4-01).

29/30 = 96.7 %. None of the 30 lacks a `generates`, `tests` or file-level `specifies`.

Checked and not counted:
- Optimization spec sections 4.1, 4.5, 4.6, 4.7 and 4.10 have no `specifies`. Each governs several functions, which
  hold `implements` edges onto it (for example §4.5 from `hop_tax`, `no_law`, `cfc_inclusion`, `retention_hop`,
  `path_weight`), and §4.10's three commands are specified by §6. None governs a single thing (O9).
- `mcp_call.py::main` reads an `@file` argument the user names (S119).
- `server.py` line 829 (`events`, nested in `send_message`) deletes the kept copy. The edge
  `send_message --writes--> log/replaced/<id>-<name>` carries it, and its evidence is line 829.
- `MAX_ATTACHMENTS = 30` (`attachments.ts:5`) has no counterpart in `apps/api/` (`git grep`), so there is no copy to
  mirror.

## G9 paths (charter §9.1)

I re-ran every station query of the earlier rounds. For path 6, the seed drew AuthPage and Conversation. Every leg holds
at the same lines as in round 3. The new legs:
- AuthPage → `POST /api/auth/login` (`AuthPage.tsx:65`) → `server.py::login` (`:636`, out of maintenance by
  `conv:scope.accounts`; the edge is right).
- Conversation → `DELETE /api/cases/{case_id}/documents/{name}` (`Conversation.tsx:91`, through `onRemove`) →
  `remove_document` (`server.py:942`).

The other cited lines are as in my round-3 file. For example:
- path 1: `server.py:762,773,840,491`, `case_server.py:1693,1717,622`, `orchestrate_codex.py:127`, `orchestrate.py:735,55`;
- path 7: `pull.py:75,215,286`.

## G11 (my lens)

The STATUS numbers I recounted all match:
- the summary line (`STATUS.md:7`);
- universe and file-node counts (`:33-37`);
- candidates 1053 = 26 + 86 + 591 + 3 + 53 + 25 + 80 + 142 + 25 + 22, of them 892 accounted and 161 dismissed;
- nodes 5529 and edges 25454 in the `out/` tables.

## Seen in the system

Nothing new. The two items of round 3 (incomplete notices; the hard-coded `DEFAULT_WORK` at
`optimization/tools/test_mcp_server.py:24`) are unchanged.

## Suggestions

- AC-R4-01: add `file:agent/tools/report_words.json --mirrors-->` `sec:agent/analysis_agent_spec.md#3` (the part names)
  and `sec:agent/review_agent_spec.md#3` (the checklist fields). `sections.py` `TITLES` (line 18) restates the same
  part names and has no `mirrors` either; it was not in my sample.
- Four TypeScript `calls` cite only the import line as evidence: Sidebar→Brand at `Sidebar.tsx:14` (the render is at
  `:66`), and ReportPanel/CountryPage→`useLocale`. The edges are true; the evidence line could name the use.

## Files read

- Charter, ledger (set 11) and brief 4.
- My round-1 to round-3 files.
- `blocks/T/NOTES.md:45`.
- Graph outputs: `out/edges.csv`, `out/nodes.csv`, `out/candidates.csv`, `STATUS.md`.
- The 30 sample files, the code at the 22 dismissals and the 6 TypeScript candidates, and the spec sections named above.
- Scratch is emptied.

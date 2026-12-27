verdict: PASS
hash: aebb9beff7d34962

> **Historical record.** A working paper of the system graph's construction, the audit of round 4: "Audit AF
> (faithfulness), round 4". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit AF (faithfulness), round 4

Auditor AF, 2026-12-25. Gates G3, G7, G8 and G11 in the faithfulness lens; seed 4402. The rules are those of
`process/round-1/audit/BRIEF-AUDIT.md`, with the changes of BRIEF-AUDIT-2, BRIEF-AUDIT-3 and
`process/round-4/audit/BRIEF-AUDIT-4.md`. I judged against charter §7 and §9 and the rulings up to S136. The 113 new
TypeScript `calls` and the TypeScript nocaller candidates (S134) are in my sample space.

I confirmed the build before the audit and again after it with `python sysgraph/tools/build.py --check`:
`nodes=5529 edges=25454 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=aebb9beff7d34962`.

## Earlier findings

| Finding | State | Evidence |
|---|---|---|
| AF-R3-01 (T, minor): `blocks/T/NOTES.md:45` dismissed spec §5.4 with a reason that fits only §5.1 to §5.3 | closed, with a residue (AF-R4-01) | NOTES.md:45 now dismisses "§5.1 to §5.3 (what a block does after a change: no single program), §6 and §7". §5.4 has three curated `specifies` (`out/edges.csv:16198-16200`): onto `sg_cand.py` (spec line 363, new entry point), onto `sg_curated.py` (lines 360 evidence.bad and 364 sign.stale) and onto `sg_universe.py` (lines 361 attrs.missing and 362). The codes are raised where the edges say: `sg_curated.py:104` and `:419`, `sg_universe.py:166` and `:184`, the cli candidates in `sg_cand.py`. The residue: line 362 also names `edge.dangling`, which `sg_universe.py` does not raise (only `sg_curated.py:290` does), yet the note on the `sg_universe.py` edge says "this module raises the messages quoted". The dismissal itself is now sound. |
| AF-R1-01 (T, minor): the note on `sg_base.py::git --invokes--> ext:git` | closed | `out/edges.csv:22185` still reads "...except check-ignore, which sg_base.git_ignored launches itself". `grep subprocess sysgraph/tools/*.py`: git is launched only at `sg_base.py:89` and `:95`; `selftest.py:96` lies inside the string `TOOL = '''...` opened at line 70. |
| AF-R1-02 (T, minor): the note on `sg_cand.py::mcp_servers` reads | closed | The note still says "Every .json file node except those named package.json (they go to npm_scripts)"; the dispatch is at `sg_cand.py:68-70` and the function at `:405-415`. The `review.json` edge came up again in my cut sample (cut 4). |

AF had no findings in round 2.

## Gates

| Gate | Result | What holds, and the count it rests on |
|---|---|---|
| G8 | PASS | **Curated:** 187 edges judged, 0 wrong (threshold 2): 150 from new samples, covering all 29 curated types in use and all five blocks, and 37 from the round-3 fixes (16 TypeScript `calls`, 2 new W `mirrors`, 19 S135 `specifies`). **Mechanical:** 60 judged, 0 wrong (threshold 1), 20 of them `calls` with `resolution=name`. **Dismissals:** 28 judged, 0 unsound (threshold 1): 20 from `dismissed.jsonl` and 8 S132 NOTES lines. **Roles:** 30 judged, 0 wrong (threshold 1). No systematic error. |
| G3 | PASS | 0 `unverified`: `out/nodes.csv` 5529 rows and `out/edges.csv` 25454 rows (5151 curated, 20303 mech), all `verified`, counted with the csv module. `schema/waivers.csv` holds only its header. In the 217 curated and cut edges I judged, every quote bears on its edge. |
| G7 | PASS | 30 cut edges judged, one or more from each of the 12 block groups of `out/cut.csv`: 0 wrong. A read-only script of mine over `out/cut.csv` (882 rows, all `confirmed`; 882 edges carry `cut=yes`) and the five `countersign.jsonl` files: every cut edge has a `confirm` with the current `sig` from each non-writing end block, shared ends split on `+`. 0 unsigned, 0 verdicts other than `confirm`: no open dispute. |
| G11 (AF lens) | PASS | In the notes of the sampled edges every universal or hedged claim I checked holds, except one half-claim in a fix edge: AF-R4-01 (minor). |

Findings this round: blocker 0, major 0, minor 1 (AF-R4-01, block T). Earlier findings: 3 closed, 0 open.

**AF-R4-01 (minor, T, G11).** The edge `sec:sysgraph/sysgraph_spec.md#5.4 --specifies--> file:sysgraph/tools/sg_universe.py`
(`out/edges.csv:16200`) quotes spec line 362, "| a declared file removed | `error G2 attrs.nofile` on its row, and
`edge.dangling` on the edges at its node |", and its note says "this module raises the messages quoted".
`sg_universe.py:184` raises `attrs.nofile`; `edge.dangling` is raised only at `sg_curated.py:290`
(`return "edge.dangling", "no node %s (%s)" ...`), and the `sg_curated.py` edge (`:16199`) does not cite line 362.
Fix: add the line-362 quote to the `sg_curated.py` edge and reword the `sg_universe.py` note.

## Method, seeds and counts

All samples were drawn on the snapshot of hash `aebb9beff7d34962` with seed 4402, and all are new. A read-only script
of mine printed, for each sampled edge, its row of `out/edges.csv` (block, cut, attrs, note), the span of a `sym` end
and the lines around every evidence line; I opened the original wherever that did not settle the edge. Ends, type and
direction were judged against `schema/edge_types.csv` and the four clauses of §7 for `reads` and `writes`, with S79,
S82, S99, S115, S116, S126, S127, S131 to S135.

- **Curated, 150 new edges.** `query.py sample --n 110 --seed 4402 --source curated --spread`, then by type
  `reads --n 10`, `writes --n 8`, `calls --n 12`, `specifies --n 6`, `mirrors --n 4`: 150 unique, 29 types, five
  blocks. Note claims verified against the originals, among others:
  - `export.py` is the only writer of `export/out`;
  - `upload.py:407` runs the build before the dry-run test at 532;
  - `Conversation.tsx`: its 11 `t()` literals are all keys of `zh.ts`;
  - `harness.gpt-luna.json` has the same 8 node rows and reasoning levels as `harness.json`;
  - `database/coverage` holds 6 files, all tracked and on disk;
  - `TaxAtlas.tsx` has its own `calls` edge onto `atlasFormat.rate`.
- **Round-3 fix edges, 37.** 16 of the 130 curated TypeScript `calls`, among them those sourced from a file node; the
  non-exported callers they cite exist and are not exported (`Stat` 84, `Dividend` 97, `RateCell` 163, `TreatyChart`
  174, `WorldMap` 124). W's two new `mirrors` (THIRD_PARTY_NOTICES onto `apps/web/package.json:16-18`; README "How a
  case runs" onto orchestration §8, lines 185 and 187). 19 S135 `specifies` from agent-spec sections onto agents; every
  level-2 section of the front, analysis and review specs now has a curated edge.
- **TypeScript nocaller candidates.** 57 in `out/candidates.csv`, all block W, all `accounted`. Spot check:
  `attachments.ts::attachmentText` is used nowhere (`git grep` finds only its definition, line 44).
- **Mechanical, 60.** 40 from `query.py sample --n 40 --seed 4402 --source mech --spread`: every source line and
  enclosing span opened; the D7 rows checked against `database/param.csv`, `database/doc.csv`, `rule/rule.csv` and
  `rule/rule_test.csv` (`cn.cfc.include`: 5 tests); the cochanges recounted from `git log --no-merges --name-only`
  under the rule of `sg_history.py` (panel/sections 3/2, fetch/upload 4/2, opt spec/zh 4/2, as recorded). 20 `calls`
  with `resolution=name`, drawn with `random.Random(4402).sample` over the 496 such rows (of 3612 mechanical `calls`)
  sorted by (src, dst); each receiver binding opened: `Reader`, `Case`, annotations (`Run`, `Snapshot`, `Specs`,
  `Graph`, `Paths`), `self.q = Query` (`optimize.py:248`), `self.lib = Library` (`trace.py:36`), `snap.walk`,
  `form()` returning `report_form`, `sections_mod()`, `RuleTool`.
- **Dismissals, 28.** 20 from `query.py sample --what dismissals --n 20 --seed 4402 --spread` (161 in all), each
  reason checked against what it cites (`test_codex.py:93, 109`; optimization `test_mcp_server.py:24, 35, 79`;
  `AuthPage.tsx:14, 59, 63, 65, 68`; `run_slicers.py:11, 122`; `owner.py:62`; `inserts` only at its definition
  `optimize.py:1041`; the `upload_all` edge onto the task sheet exists). 8 S132 NOTES lines drawn with
  `random.Random(4402)` from the 23 in the space: L task §6, W goals §7, W §1.2, L spec §6, T §5.3, R opt §4.9,
  A orchestration §9.1, T §6. All sound.
- **Roles, 30**, from `query.py sample --what roles --n 30 --seed 4402 --spread`; `tracked` checked with
  `git ls-files` and `git check-ignore`; generators confirmed for `orchestration_graph.mmd` (`orchestrate.py:1037`),
  `watch.md` (`watch.py`), `rule/STATUS.md` (`rule/tools/build.py`), `.claude/agents/analysis.md`
  (`make_agents.py`), `hand_calculation.xlsx` (`build_hand_calculation.py`).
- **Cut edges, 30**, from `out/cut.csv` minus the edges already sampled (857 left), one per block group with
  `random.Random(4402).choice`, the rest with `.sample`. Note claims checked: `req:goals.en.md#4-10 --realised_by-->
  fetch.py` "local-only" (`git ls-files -s` empty, `.gitignore:84 database/tools/*`, `fetch.py` lines 2, 8, 12, 44 as
  cited); "one of the 21 rules of the slot cfc" (21 rows of `rule/rule.csv` with slot `cfc`); `atlas.absences` calls
  `database/tools/mcp_server.py::Library._absent` (`atlas.py:55-60` loads that module and keeps `mod.Library` as
  `st["lib"]`); the `case_server.py:1395-1399` refusal cited on the 4-7a edge; the one-rewrite / two-rewrites reading
  of `server.py:451-462` against orchestration §15 line 450.

## Files read

In full: `process/round-4/audit/BRIEF-AUDIT-4.md`, `process/round-3/fix/BRIEF-AUDIT-FIX-3.md`,
`process/round-3/fix/T.jsonl`. In part: `blocks/T/NOTES.md:40-50`, `sysgraph_spec.md:354-366` and `:431-500`,
`sg_cand.py:634-660`, the S132 lines of the five NOTES files (A 54-64, L 32, R 51-60, T 44-45, W 43-45), and the
evidence places of every sampled item.

I did not open `.env`, `key.md`, `database/.env`, `.codex/runtime/` or `.codex/claude-runtime/`. I ran none of the
system's programs, made no git writes, and wrote nothing outside these two files and my scratch folder, which I
emptied.

## Seen in the system

Defects of the system, not of the graph; they do not touch the verdict.
- Still there: `optimization/tools/test_mcp_server.py:24` hard-codes `DEFAULT_WORK` into another session's scratch
  folder.
- Still there: `database/database_mcp_spec.en.md:40` cites `agent/案卷MCP规范.md`, now `agent/case_mcp_spec.md`.
- Still there (builders' notes, confirmed): `.codex/README.md:124` calls the Chinese spec authoritative; no agent
  definition lists `mcp__tax-db__*` although database_mcp §4 says the server is shared by the three agents.
- New: `apps/web/src/attachments.ts::attachmentText` (line 44) is used nowhere.
- New (W's note, confirmed against `apps/web/package.json`): THIRD_PARTY_NOTICES omits d3-geo, react-markdown,
  remark-gfm, topojson-client and world-atlas.
- The host asks for two length rewrites of the delivered cover note but one of the preview-card note
  (`apps/api/server.py:451-462`), while orchestration §15 (line 450) says up to two for both (A's note).

## Suggestions

- As in earlier rounds: `query.py sample` has no attribute filter, so the name-resolved calls were drawn with a script
  of my own.
- When a section-level `specifies` cites a table row that names several messages, split the row across the edges of
  the modules that raise each message, or say in the note which part this module raises.

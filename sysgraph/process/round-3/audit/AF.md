verdict: PASS
hash: 9fa944807dea5213

> **Historical record.** A working paper of the system graph's construction, the audit of round 3: "Audit AF
> (faithfulness), round 3". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit AF (faithfulness), round 3

Auditor AF, 2026-12-25. Gates G3, G7, G8 and G11 in the faithfulness lens; seed 4302. The rules are those of
`process/round-1/audit/BRIEF-AUDIT.md`, with the changes of BRIEF-AUDIT-2 and `process/round-3/audit/BRIEF-AUDIT-3.md`.
I judged against charter §7 and §9 and the rulings up to S132. Following BRIEF-AUDIT-3, the S132 NOTES lines that
dismiss a section are part of my dismissal sample, judged by O9.

I confirmed the build before the audit and again after it with `python sysgraph/tools/build.py --check`:
`nodes=5526 edges=25303 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=9fa944807dea5213`.

## Earlier findings

AF had no findings in round 2. I checked again that the two round-1 findings stay closed.

| Finding | State | Evidence |
|---|---|---|
| AF-R1-01 (T, minor): the note on `sg_base.py::git --invokes--> ext:git` said every git command goes through `git()` | closed | The note still reads "...except check-ignore, which sg_base.git_ignored launches itself (its own invokes edge): ls-files (sg_universe.py), log (sg_history.py), rev-parse (sg_out.py)". I grepped `subprocess.run` over `sysgraph/tools` again. Git is launched only at `sg_base.py:89` (`git()`) and `sg_base.py:95` (`git_ignored`). `selftest.py:96` is text inside a synthetic module. |
| AF-R1-02 (T, minor): the note on `sg_cand.py::mcp_servers --reads--> .claude/mcp/front.json` said every .json file node is handed to the function | closed | All four `mcp_servers` reads notes still say "Every .json file node except those named package.json (they go to npm_scripts)", which matches `sg_cand.py:65-68`. The `review.json` edge came up again in my cut sample (cut 4) with that wording. |

The round-2 fixes added 26 curated edges, and I judged all of them: 0 wrong.
- The 7 `mirrors` onto `access.py::denied`. Their line references match `access.py:59-146` (notes 101-106, rounds
  107-108, runs 91-92, reports 117-121 with the 119-120 exception, withdrawn 80-81, front 125-126, checklists 133-136,
  lanes 109-111). The reference to `orchestration_cli_spec.md:208` matches too.
- The section-level `specifies` for database_mcp §3 and §4, rule_mcp §1, §3, §4 and §7, opt_mcp §1, §3 and §7,
  analysis §5, orchestration §1, retrieval §1 and sysgraph_spec §1.2, §1.3 and §4.2. Every universal claim in their
  notes holds:
  - "no internal": `database/tools/mcp_server.py` raises only `invalid` ×4 and `not_found` ×5;
  - `--cases` appears only at `rule/tools/mcp_server.py:141`;
  - role front: `optimization/tools/mcp_server.py:340-342`;
  - the error kinds stand at lines 99, 101, 150, 195 and 310.
- `optimize.py --mirrors--> optimization_layer_spec §0`: TERMS at lines 78-84 against the spec table at lines 24-34.
  The seventh word there, "plan", belongs to the report layer, as the note says.
- The two `depends_on ext:supabase` edges, at `pull.py::get` (lines 75 and 80) and at `Remote.object` (lines 207-208).

## Gates

| Gate | Result | What holds, and the count it rests on |
|---|---|---|
| G8 | PASS | **Curated:** 175 edges judged, 0 wrong (threshold 2). That is 149 from new samples and the 26 edges of the round-2 fixes. All 29 curated types in use and all five blocks are represented. **Mechanical:** 60 judged, 0 wrong (threshold 1), 20 of them `calls` with `resolution=name`. **Dismissals:** 28 judged, 1 unsound (threshold 1; AF-R3-01, minor). That is 20 from `dismissed.jsonl` (all sound) and 8 S132 NOTES lines (7 sound). **Roles:** 30 judged, 0 wrong (threshold 1). No error repeats, so there is no systematic error. |
| G3 | PASS | 0 `unverified` in `out/nodes.csv` (5526 rows, all `verified`) and in `out/edges.csv` (25303 rows: 20286 mech and 5017 curated, all `verified`). I counted them with the csv module. `schema/waivers.csv` holds only its header. In the 205 curated and cut edges I judged, every quote bears on its edge. Where a quote is only a constant or a table header (the `sg_law.py` reads, for example), the note says why it is there. |
| G7 | PASS | 30 cut edges judged, covering all 12 block groups of `out/cut.csv`: 0 wrong. I also ran a script of my own over `out/cut.csv` (881 rows, all `confirmed`) and the five `countersign.jsonl` files. Every cut edge has a `confirm` with the current `sig` from every non-writing end block, and each block of a shared end (`A+W`, `L+W`) counts. Results: 0 unsigned and 0 verdicts other than `confirm`, so no dispute is open. |
| G11 (AF lens) | PASS | In the notes of the edges I sampled, every universal or hedged claim I checked against the original holds (list under Method). AF-R3-01 concerns a NOTES dismissal reason, so I count it under G8 dismissals, not as a note of a sampled edge. |

Findings this round: blocker 0, major 0, minor 1 (AF-R3-01, block T). Earlier findings: 2 closed, 0 open.

**AF-R3-01 (minor, T, G8 dismissal by O9).** `blocks/T/NOTES.md:45` dismisses "§5.1 to §5.4 (what a block does after
a change: no single program)". That reason fits §5.1 to §5.3, which are procedures, but not §5.4. §5.4
(`sysgraph_spec.md:356`, "What shows a stale evidence, an uncovered file, a new entry point") is a table of "what the
build prints" (line 358). Its codes are raised at identifiable places:
- `evidence.bad` at `sg_curated.py:104`;
- `edge.dangling` at `sg_curated.py:290`;
- `sign.stale` at `sg_curated.py:419`;
- `attrs.missing` at `sg_universe.py:166`;
- `attrs.nofile` at `sg_universe.py:184`;
- the candidate kinds in `sg_cand.py`.

The only edge on §5.4 is the mechanical `contains` from §5. T writes section-level `specifies` onto several targets for
other sections: §2.2 onto 4, and §1.2, §1.4, §3.4 and §5.6 onto 2 each. So "no single program" is not the standard T
applies elsewhere. The fix is either a section-level `specifies` from §5.4 onto the modules that raise its messages, or
a NOTES line that describes §5.4's own content.

## Method, seeds and counts

All samples were drawn on the snapshot of hash `9fa944807dea5213` with seed 4302, and all are new. I judged each edge
with a read-only script of my own, kept in my scratch folder and deleted at the end. For each sampled edge the script
printed:
- the row of `out/edges.csv`: block, cut, attrs and note;
- the span of a `sym` end;
- ±2 to ±5 lines around every evidence line.

I opened the original wherever that output did not settle the edge. Ends, type and direction were judged against
`schema/edge_types.csv` and the four clauses of §7 for `reads` and `writes`: S79 and S99 for content taken through the
instance, S82 for loader objects, S115 and S127 for `exposes`, S126 for fingerprint reads.

- **Curated, 149 new edges.** I drew 110 with `query.py sample --n 110 --seed 4302 --source curated --spread`. Then 40
  more by type, because the spread draws few of the large types: `--type reads --n 12`, `writes --n 8`,
  `specifies --n 8`, `mirrors --n 6` and `governs --n 4`. Together that is 150 lines, 149 unique, 29 types, all five
  blocks. Notes whose claims I verified:
  - `.codex/README.md:124-125` calls the Chinese spec authoritative (a note of A);
  - the export `TREATY_NAMES` counts 24/19/23/7, recounted from `database/param.csv` (991 rows);
  - `relocate.liquidation`: `opt.convert`, handed over at `optimize.py:2410`;
  - `mcp_call.build` "eight of the thirteen servers": `.mcp.json` has 13 servers, and `mcp_call.py:7` names 8;
  - `slicers/in.py` "319 ids", with `in.law.stamp1899.en` among them: counted in `database/doc.csv`;
  - `ae.py` is the only slicer with `HEADS`/`_Heads`: grep over `database/tools/slicers/`;
  - `case_server.py` CONSTRAINT_KEYS against `optimize.py:257-259`, 106 and 50, with `listed` at 446 and
    `exit_assets_cost` at 721;
  - `Optimizer.candidate_hops` and `open_items` read through `self.lib` (`optimize.py:249`, `common.py:337, 340`);
  - `settle` passes `no_change` to `relay` (`server.py:411-412`, 326).
- **Mechanical, 60 edges**, in two parts:
  - **40 from the spread sample.** Command: `query.py sample --n 40 --seed 4302 --source mech --spread`. I opened every
    source line and checked each enclosing span (`impact` 269-356, `build_frame` 334, `rule_day` 109,
    `rule_edges` 143, `ring_cases` 1490). The D7 rows were checked against `database/param.csv`, `database/doc.csv`
    and `rule/rule.csv` (cite_ids, decision_ids, overrides, conditions, slot keys), and against `rule/rule_test.csv`:
    `in.residence.individual.1-3`, i.e. 3 tests. The three `cochanges` were recounted from
    `git -c core.quotepath=false log --no-merges --no-renames --name-only`, with file nodes only and the rule of
    `sg_history.py` (`MAX_FILES=25`): 4/2, 8/4 and 6/2, as recorded.
  - **20 `calls` with `resolution=name`.** There are 493 such rows among the 3603 mechanical `calls`. I drew 20 with
    `random.Random(4302).sample` over the 493 sorted by (src, dst). For each I opened the call line and the binding of
    its receiver:
    - annotations (`g: Graph`, `g: Snapshot`);
    - constructor assignments (`World`, `Library`, `State`, `Resolver`, `op.Optimizer`, `Walk`);
    - `self.walk = Walk(...)` (`query.py:115`) and `self.opt = op.Optimizer` (`check.py:37`);
    - `self.files = Files()` (`sg_base.py:271`);
    - `self.remote = dbsource.remote()`, which returns a `Remote`;
    - `secs()`, which returns `sections_mod` (`orchestrate.py:37, 311-314`);
    - `panel_mod()`, which returns the module `panel` (`case_server.py:798-802`).
- **Dismissals, 28.**
  - **20 from `query.py sample --what dismissals --n 20 --seed 4302 --spread`** (161 in all). I checked each reason
    against what it cites:
    - `git grep -w clause_label` and the `chain(` pattern each find only the definition;
    - `harness.py:57, 65, 67`, `codex_mcp.py:100-101` and `agent/harness.json:5`;
    - the `writes` edges onto `env:` from `codex_mcp.main`, `harness.process_env` and `orchestrate_codex.install`
      exist as stated;
    - the 21 routes of `apps/api/server.py` all begin with `/api/` (the 22nd decorator is `@app.middleware`), and
      the mount is at line 1033;
    - `check.py:320, 349, 356, 417, 419`;
    - `orchestrate.py:723` inside `decide`, and `case_server.py:431`;
    - `build.py:1627, 1639, 1658`;
    - `viewer/server.py:15, 132, 160, 168`;
    - `test_codex.py:21, 195-196`;
    - `selftest.py:1078`.
  - **8 S132 NOTES lines**, drawn with `random.Random(4302)` from the 25 dismissed sections in the five NOTES files:
    A orchestration §9.1, L spec §4.7, L task sheet §5 and §7, R rule §9, T §5.1, T §5.4 and W goals §1.2. Seven are
    sound. T §5.4 is AF-R3-01.
- **Roles, 30**, from `query.py sample --what roles --n 30 --seed 4302 --spread`. I read the heads of the text files and
  checked `tracked` with `git ls-files` and `git check-ignore`.
  - `generated=yes` items and their generators: `.codex/agents/front.md` (`make_codex.py:30`),
    `validation/hand_calculation.xlsx` (`build_hand_calculation.py:19, 466`) and `sysgraph/STATUS.md`
    (`build.py`).
  - `program_results.json` is `expected` with `generated=no`. `build_hand_calculation.py:18` reads it and nothing
    writes it.
  - `database/requirements.txt` holds exact pins, which is `lockfile` in `schema/roles.csv`.
- **Cut edges, 30**, from `out/cut.csv`, leaving out the 26 cut edges already in the curated sample. One edge per
  block group (12 groups) was drawn with `random.Random(4302).choice`, the rest with `.sample`. Each was judged as in
  G8.
- **G11.** I checked each universal or hedged note claim I met against the original. Besides those listed above:
  - "every identity gets the same eight tools";
  - "only the servers of make_agents.SERVERS reach here" (`codex_mcp.py:94, 155-162`);
  - "existence only" (`server.py:284`, `orchestrate.py:812`);
  - "a full build rewrites STATUS.md (not with --jur)";
  - the S121 log rows.

  All hold.

## Files read

In full: `process/round-3/audit/BRIEF-AUDIT-3.md`, `process/round-1/audit/BRIEF-AUDIT.md`, and
`process/round-2/fix/{A,L,R,T,W}.jsonl`. I also read the LEDGER entries S131 and S132, charter O9 (line 296) and line
619, and the S132 lines of the five NOTES files (A 54-62, L 32, R 53-57, T 44-45, W 43-45).

In part: the evidence places of every sampled item; `sysgraph/sysgraph_spec.md:327-366`; `sg_history.py:1-35`; the
heads of the 30 role files.

I did not open `.env`, `key.md`, `database/.env`, `.codex/runtime/` or `.codex/claude-runtime/`. I ran none of the
system's programs, made no git writes, and wrote nothing outside these two files and my scratch folder.

## Seen in the system

These are defects of the system, not of the graph. They do not touch the verdict.
- Still there: `optimization/tools/test_mcp_server.py:24` hard-codes `DEFAULT_WORK` into another session's scratch
  folder.
- Still there: `database/database_mcp_spec.en.md:40` cites `agent/案卷MCP规范.md`, which is now
  `agent/case_mcp_spec.md` (block L dismissed it as a stale mention).
- The builders recorded these in notes, and I confirmed them:
  - `.codex/README.md:124` calls the Chinese spec authoritative, although English is the master since 2026-11-25.
  - database_mcp §4 says tax-db is "shared by the three agents", but no agent definition lists `mcp__tax-db__*` (A's
    signing note).
  - A's mirrors notes record two differences between the agent specs and `access.py`: analysis §6 against
    `access.py:119-120`, and review §4a against `access.py:101-106`.

## Suggestions

- As in rounds 1 and 2: `query.py sample` has no attribute filter, so the name-resolved calls were drawn with a script
  of my own.
- A NOTES line under S132 that groups several sections under one reason invites a reason that fits only some of them.
  One reason per section, or per group of sections of one kind, would make each dismissal checkable.

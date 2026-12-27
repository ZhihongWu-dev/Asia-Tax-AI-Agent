verdict: PASS
hash: ea100856e680b1da

> **Historical record.** A working paper of the system graph's construction, the audit of round 2: "Audit AF
> (faithfulness), round 2". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit AF (faithfulness), round 2

Auditor AF, 2026-12-25. Gates G3, G7, G8 and G11 in the faithfulness lens; seed 4202. The rules are those of
`process/round-1/audit/BRIEF-AUDIT.md`, as `process/round-2/audit/BRIEF-AUDIT-2.md` says. Judged against charter §9
and the rulings S115 to S130.

I confirmed the build before the audit and again after it with `python sysgraph/tools/build.py --check`:
`nodes=5526 edges=25264 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=ea100856e680b1da`.

## Round-1 findings

| Finding | State | Evidence |
|---|---|---|
| AF-R1-01 (T, minor): the note on `sg_base.py::git --invokes--> ext:git` said every git command goes through `git()` | closed | The note in `blocks/T/edges.jsonl` now names the exception: "except check-ignore, which sg_base.git_ignored launches itself (its own invokes edge)". It also lists the three callers (ls-files, log, rev-parse). I checked this against the current code with a grep of `subprocess.run` and `"git"` over `sysgraph/tools`. Only `sg_base.py:89` (`git()`) and `sg_base.py:95` (`git_ignored`, check-ignore) launch git. `selftest.py:96` is text inside a synthetic module. The callers of `git(` are `sg_history.py:17` (log), `sg_out.py:118-119` (rev-parse) and `sg_universe.py:25-26` (ls-files). The separate edge `git_ignored --invokes--> ext:git` exists, and it was in my sample (curated 66). T's fix log reports no other "every" claims like this one beyond the dispatch notes. In my samples, every T note that states "every" or "only" held (curated 3 and 58 to 72, cut 3, 7, 10 and 12). |
| AF-R1-02 (T, minor): the note on `sg_cand.py::mcp_servers --reads--> .claude/mcp/front.json` said every .json file node is handed to the function | closed | All four `mcp_servers` reads edges now say "Every .json file node except those named package.json (they go to npm_scripts)". Their targets are `.claude/mcp/analysis.json`, `front.json`, `review.json` and `.mcp.json`. `sg_cand.py:65-68` routes `package.json` to `npm_scripts` before the `ext == "json"` branch. The `.mcp.json` edge came up again in my cut sample (cut 3), with the corrected note. |

Builder siblings. A's 31 new `mirrors` between spec sections were all reworded after the supervisor's correction. W's
9 new `realised_by` edges include the 7 clauses the brief names. Both groups were judged in the curated sample:
10 of the 31 mirrors and all 9 realisers, 0 wrong.

## Gates

| Gate | Result | What holds, and the count it rests on |
|---|---|---|
| G8 | PASS | **Curated:** 149 edges judged, 0 wrong (threshold 2). All 29 curated types in use and all five blocks are represented. **Mechanical:** 60 judged, 0 wrong (threshold 1), 20 of them `calls` with `resolution=name`. **Dismissals:** 20 judged, 0 unsound (threshold 1). **Roles:** 30 judged, 0 wrong (threshold 1). No error repeats, so there is no systematic error. |
| G3 | PASS | 0 `unverified` in `out/nodes.csv` (5526 rows, all `verified`) and in `out/edges.csv` (25264 rows: 20272 mech and 4992 curated, all `verified`). I counted them with the csv module. `schema/waivers.csv` holds only its header. In the 179 curated and cut edges I judged, every quote bears on its edge. Some quotes are only a constant or a table header (the `sg_law.py` reads, `optimize.py diff`); there the note says why the quote is there. |
| G7 | PASS | 30 cut edges judged, covering all 12 block pairs of `out/cut.csv`: 0 wrong. I also ran a script of my own over `out/cut.csv` (880 rows, all `confirmed`) and the five `countersign.jsonl` files. Every cut edge has a `confirm` with the current `sig` from every non-writing end block. An end shared by several blocks (`A+W` or `L+W`, from `ext` nodes) counts each of them. Results: 0 unsigned, 0 verdicts other than `confirm`, and all 880 rows marked `cut=yes` in `out/edges.csv`. |
| G11 (AF lens) | PASS | In the notes of the edges I sampled, every universal or hedged claim I checked against the original holds (list under Method). I found no statement stated as fact that the code or the documents contradict. |

Findings this round: blocker 0, major 0, minor 0 (`AF.jsonl` is empty). Round-1 findings: 2 closed, 0 open.

## Method, seeds and counts

All samples were drawn on the snapshot of hash `ea100856e680b1da`, with seed 4202. None of round 1's items was reused,
except the round-1 findings checked again above. I judged each edge with a read-only script of my own, kept in my
scratch folder and deleted at the end. For each sampled edge the script printed:
- the row of `out/edges.csv`: block, cut, attrs and note;
- the span of a `sym` end, from `out/nodes.csv`;
- ±1 to ±5 lines around every evidence line.

I read that output, and opened the original wherever the context did not settle the edge. Ends, type and direction
were judged against `schema/edge_types.csv` and §7. That means the four clauses for `reads` and `writes`, S115 and S127
for `exposes`, S118 to S122 and S121 for the log rows of `Reader.tick`.

- **Curated, 149 edges**, in three parts:
  - **110 edges from the spread sample.** Command: `query.py sample --n 110 --seed 4202 --source curated --spread`. All
    five blocks and all 29 curated types in use appear.
  - **19 edges for the builders' siblings.** Ten of A's 31 new spec `mirrors` (rows 1906-1936 of
    `blocks/A/edges.jsonl`), drawn with `random.Random(4202).sample`. I checked each against both lines with a word
    diff. Each note's wording held: "word for word", "the same words but for three changes" and "the same words up to
    'so they do not clash;'". So did each section of both ends (the heading lines of the five agent and MCP specs).
    Also all 9 of W's new `realised_by` edges: goals items 4-1, 4-5, 4-7a (two), 4-10, 4-12 and 4-15, and 做法-4 (two).
    For these I checked the cited code: `sections.py:256-258, 366-372, 456-480`, `optimize.py:375-390` (where
    `considered` is used), `case_server.py:1395-1399`, `render_pdf.py:11-12`, `panel.py:1049-1060`, and the spec
    lines 38, 41 and 150.
  - **20 edges by type**, because the spread draws few `reads` (1090) and `writes` (490). Commands: `query.py sample
    --seed 4202 --source curated --type reads --n 12 --spread` and `--type writes --n 8 --spread`.
  - **Borderline edges I looked at closely and judged true:**
    - `read_server.py::main --reads--> env:HF_HUB_OFFLINE`: `os.environ.setdefault` (line 90) tests the key and
      keeps a value that is already set, so what the process runs with depends on the key. That is a read.
    - `Reader.expand --writes--> pat:cases/_log/read.jsonl`: this is ruling S121 itself, "the eight edges stand"; I
      counted 8 methods plus `tick`.
    - `CodexTurn.outcome --writes--> sessions/<name>/<node>.json`: clause 3. The payload comes from the child's output
      and is handed to `codex_adapter.settle`, which calls `remember`.
    - `apps/api/feed.py::client_text --checks--> conv:no-system-identifiers-in-client-text`: `checks` allows a `conv`
      destination.
    - `file:sysgraph/tools/sg_curated.py --mirrors--> schema/node_kinds.csv`: `ID_FORM` restates the `id_form` column
      for eight kinds.
    - `run_node --calls--> install` (dynamic): `log_row` is bound by `install` (`orchestrate_codex.py:63`).
- **Mechanical, 60 edges**, in two parts:
  - **40 edges from the spread sample.** Command: `query.py sample --n 40 --seed 4202 --source mech --spread`.
    - Every source line was opened. `implements` counts were checked over the cited section, for example
      `collection_task_sheet.en.md` §2 lines 73, 80 and 81 for `count=3`.
    - The D7 rows were checked against `database/param.csv`, `database/doc.csv`, `rule/rule.csv`, `rule/variable.csv`
      and `rule/rule_test.csv` (4 tests of `kr-id.anti_abuse.ppt`).
    - The three `cochanges` were recounted from `git log --no-merges --no-renames --name-only`, with file nodes only
      and the small-commit rule of `sg_history.py` (`MAX_FILES=25`): 4/2, 4/2 and 3/2, as recorded.
  - **20 `calls` with `resolution=name`.** I counted 493 such rows among the 3603 mechanical `calls`. The 20 were drawn
    with `random.Random(4202).sample` over the 493 rows sorted by (src, dst). For each one I opened the recorded line
    and the statement that gives the receiver its class:
    - constructor assignments: `Writer`, `State`, `World`, `Sheet`;
    - annotations: `Run`, `Graph`, `Specs`, `World`;
    - constructor attributes: `PyFile.mod: PyMod`, `Graph.files = Files()`, `Law.g`, `Optimizer.q`,
      `Query.tool = RuleTool`, `Library.remote = dbsource.remote()`, which returns a `Remote`;
    - a function that returns a `Walk` (`selftest.walk_of`).
- **Dismissals, 20**, from `query.py sample --what dismissals --n 20 --seed 4202 --spread` (161 in all). I checked
  each reason against the code it names:
  - `git grep -w` of `role_label`, `unchanged_from` and `clause_label`: each finds only its definition;
  - the `.groups(` calls of the kit tools, all of them regex match objects;
  - `AuthPage.tsx:14, 59-68`: the template stands for `signup` and `recover`, both with nodes and `calls_api` edges;
  - `orchestrate_codex.py:18, 25-28` (seven literal keys);
  - `codex_mcp.py:99-101`;
  - `worldMap.ts:5`;
  - `_template.py:1`;
  - `agent/harness.json:5`.
- **Roles, 30**, from `query.py sample --what roles --n 30 --seed 4202 --spread`. I read the heads of the text files.
  - For `generated=yes`, the head names the generator: `retrieval_eval.md` (read_eval.py) and `coverage/watch.md`
    (watch.py). The rest were `.codex/agents/front.md`, `rule/STATUS.md` and `hand_calculation.xlsx`.
  - `validation/program_results.json` is `generated=no`. `build_hand_calculation.py:8, 18` reads it and nothing
    writes it.
  - `clause_diff.py` as `test` and `requirements.txt` as `lockfile` agree with `schema/roles.csv`.
- **Cut edges, 30**, from `out/cut.csv`, leaving out the edges already in the curated samples. One edge per block pair
  (12 pairs) was drawn with `random.Random(4202).choice`, the rest with `.sample`. Each was judged as in G8.
- **G11.** I scanned the notes of the 179 sampled curated and cut edges for universal or hedged claims. Each claim
  below was checked against the original, and all of them hold:
  - "only ocr.py writes under ocr/.parts/": `git grep` plus a grep of the kit tools, where only `ocr.py:63` writes
    and `build.py:2286` skips the folder;
  - "its one caller ... is call_agent": `git grep 'run_process('` finds `orchestrate.py:283` and the test;
  - "every identity gets the same eight tools": 8 `@s.tool` in `read_server.py`;
  - "only the servers of make_agents.SERVERS reach here": `codex_mcp.py:94, 155-162`;
  - "git check-ignore names the file and git ls-files does not" (`采集任务单.md`): `.gitignore:95`;
  - "applied to every tracked file named a spec": all 32 spec and translation file nodes are governed except
    `goals.en.md` and `目标.md` (not named a spec) and the two untracked `sysgraph_spec` files. `数据库MCP规范.md` is
    tracked (`git -c core.quotepath=false ls-files`);
  - `retrieval_spec.md:28` names goals §4.3 items 8 and 9.

## Files read

In full: `sysgraph/process/round-2/audit/BRIEF-AUDIT-2.md`, `sysgraph/schema/edge_types.csv` (rows used),
`node_kinds.csv`, `roles.csv`, `waivers.csv`, `process/round-1/fix/{A,T,W}.jsonl` (the entries on mirrors, realisers
and the round-1 findings). The charter and RULINGS-3 were read in round 1. This round I opened again the charter's §7 clauses
(lines 325-350) and the amendment rows on §7 (lines 581, 603, 620).

In part:
- the evidence places of every sampled item;
- `sysgraph/tools/sg_history.py:1-35`, `sg_cand.py:156-162, 402-412`, `sg_base.py:66-79`, `query.py:680-714`;
- `agent/tools/codex_mcp.py:90-166`;
- the heading lines of the five agent and MCP specs;
- the heads of the 30 role files.

I did not open `.env`, `key.md`, `database/.env`, `.codex/runtime/` or `.codex/claude-runtime/`. Three sampled edges
point at `.env`, and they were judged from the code that names it. I ran none of the system's programs. I made no
git writes, and wrote nothing outside these two files and my scratch folder. `git status --short` shows nothing
changed outside `sysgraph/`.

## Seen in the system

These are defects of the system, not of the graph. They do not touch the verdict.
- Still as in round 1: `optimization/tools/test_mcp_server.py:24` hard-codes `DEFAULT_WORK` into another session's
  scratch folder.
- `database/database_mcp_spec.en.md:40` (and its translation) cites `agent/案卷MCP规范.md` §5. That file has been
  `agent/case_mcp_spec.md` since commit 47b7d29. Block L records it as a stale mention (`blocks/L/dismissed.jsonl:35,
  38`).

## Suggestions

- As in round 1: `query.py sample` has no attribute filter, so the name-resolved calls were drawn again with a script
  of my own.

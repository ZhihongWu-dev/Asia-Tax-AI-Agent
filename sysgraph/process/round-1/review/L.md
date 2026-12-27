> **Historical record.** A working paper of the system graph's construction, round 1, phase 3 (cross-review and
> countersigning): "Phase 3 of round 1: report of builder L (the library block: `database/`, `export/`, `.cache/`)".
> It records the state of the graph and the repository on 2026-12-25, the day it was written; the construction closed
> on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1
> closed."). Line numbers, counts and hashes in it are those of that day. Current instead: the graph as the build
> makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its
> specification `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do
> not cite as the current design.

# Phase 3 of round 1: report of builder L (the library block: `database/`, `export/`, `.cache/`)

Written 2026-12-25 by the builder that took block L over (`review/TAKEOVER-3.md`). Every count below is on the
supervisor's snapshot in `sysgraph/out/` (`STATUS.md` line 7: `nodes=5448 edges=24884 ... hash=ca8d9b42f0667023`),
the one BRIEF-3 names; the sources of block L were not changed in this phase.

## 0. The takeover

State I started from (the files at about 21:15): `blocks/L/countersign.jsonl` 230 rows; `review/L_on_R.jsonl` 1
finding (L-R1-01); `review/L_on_T.jsonl` 2 findings (L-R1-02, L-R1-03); no report; the predecessor's scratch folder
with the 30-edge sample of block R (`sampleR.txt`), small reader scripts and `mkfind.py`, the script that wrote the
three findings after checking each quote at its line. The scratch held no record of steps (b) 2 to 5 or of step (c),
so I did those steps again with the seeds of BRIEF-3.

What I verified of the predecessor's work:

- **The three findings.** For each I re-ran the quote check (every evidence quote stands at its line) and read the
  condition in the originals myself. L-R1-01: `optimization/tools/fx.py` lines 270-290 (the `--out` write at 282), the
  edges of the three `main` symbols and the three `cmd` nodes listed from `out/edges.csv` (3, 5 and 3 edges going out,
  none `writes`; the `cmd` nodes none), `schema/waivers.csv` (header only), `LEDGER.md` and the `RULINGS` files searched
  for a ruling on free output paths (none). L-R1-02: `sg_text.py::qualifier` lines 345-369, `STATUS.md` lines 296-306,
  `grep explained tools/*.py` (the only means are a `stale:` dismissal and a `specifies` edge). L-R1-03: `sg_python.py`
  `klass` 615-632 (a `Call`, a `Name`, an `Attribute`, else `None`), `class_of` 730-738, line 790; the six `calls` of
  `database/tools/mcp_server.py::Library` onto `Remote.*` in `out/edges.csv` are all curated, none mechanical. All three
  stand as filed; they are mine now.
- **The countersignatures (step a).** Not redone, as TAKEOVER-3 says. I tabulated the file against `out/cut.csv`
  (230 rows, each matching a cut edge with the current `sig`), read the reasons per writer and type, and re-opened six
  rows by hand, one of each kind of check: W `governs` (`conv:database-generated-files-not-by-hand` onto
  `dir:database/text/`, AGENTS.md:63), R `reads` (`fx.py::fx_rule` onto `param.csv`, fx.py:74-81, 99-106), R `mirrors`
  (`fx.py` onto `jurisdiction.csv`: `JUR_CCY` lines 54-55 equals code to currency of the 11 rows), W `calls`
  (`atlas.py::absences` onto `Library._absent`, atlas.py:55-60, 99-101; mcp_server.py:178), R's class edge
  `eval.py::RuleSet --reads--> ext:supabase` (eval.py:43, 83, 91; common.py:335-336), A `offers` (`mcp:tax-db` onto
  `absent`, registered at mcp_server.py:265 inside `build_server`). All six hold. One of them raises a question of
  placement that the charter does not settle (section 5, question 1).

## 1. (a) Countersign: 230 confirmed, 0 disputed

Counted by a reader script over `blocks/L/countersign.jsonl` joined with `out/cut.csv` (writer and type from the cut
list).

| Writer | Type | Confirmed | How the predecessor verified (from the reasons) |
|---|---|---|---|
| W | `governs` | 55 | each opened; for the 20 targets of the rule on the collector side also by program (`git ls-files` empty, `git check-ignore -v` names the line) and read row by row |
| W | `realised_by` | 13 | each opened (goal line and my side); 2 with a count by program |
| W | `mirrors` | 8 | each opened; the restated values compared by program with my table |
| W | `calls` / `documents` / `reads` / `imports` / `specifies` | 6 / 6 / 5 / 1 / 1 | each opened, both sides |
| R | `reads` | 75 | each opened; 16 with a syntax-tree check of the reading line |
| R | `mirrors` / `calls` / `documents` | 7 / 6 / 1 | each opened; the mirrors compared by program with my tables |
| A | `reads` / `offers` / `mirrors` / `calls` / `served_by` | 21 / 12 / 6 / 2 / 1 | each opened; the 12 tool registrations also counted by syntax tree; the mirrors by program |
| T | `reads` | 4 | each opened |

Hand sample of mine: 6 rows (section 0), 0 wrong.

## 2. (b) Ring review of block R

### Step 1: curated sample, seed 3101 (30 of 978)

Each edge read against its evidence in context (files and lines in section 6). **29 right, 1 wrong.** Wrong: item 22,
`check.py::run_tests --reads--> pat:cases/<case>/intake/products/<run>/sequence.json`: the file read lies under
`optimization/products/test-<id>/` (check.py:320, 417, 419). It is one of eight edges with the same cause:
**L-R1-04** (systematic, blocker by charter §9). Notes on the right ones: items 8, 11, 17, 23, 28 (rows of the tool
table in section 2 of `rule/rule_mcp_spec.md`) are true; that table states parameters the code does not take
(section 7). Items 5 and 27 (`exposes` from `Query.options`, `Query.variables`) are the code behind the entry; T's
item on `exposes` from two levels covers the question whether the registering function should hold it too.

### Step 2: `S52-R.tsv`, rows 1 to 10

| Row | Edge | Clause of §7 the body fulfils | Verdict |
|---|---|---|---|
| 1 | `Optimizer.run --writes--> .../transfers/<id>.json` | 3: computes graph, labels and candidates (optimize.py:2406-2408) and hands them to `products` | right |
| 2 | `Optimizer.evaluate --writes--> .../gap.json` | 3: brings in `graph.json` (2723) into `self.graph`, from which `products` writes the file | right |
| 3 | `Optimizer.evaluate --writes--> .../requirements/<id>.json` | 3: builds the requested candidate (2736-2740) | right |
| 4 | `Optimizer.run --writes--> .../brief.json` | 1: `jdump(brief, out / "brief.json")` (2416) | right |
| 5 | `Optimizer.products --writes--> .../penalty/<id>.json` | 1: `jdump(..., out / ref)` (2489) | right |
| 6 | `mcp_server.py::State.run --writes--> .../gap.json` | 3: reads the run input (141), builds the Optimizer from it (154) | right |
| 7 | `State.run --reads--> database/param.csv` | 1: `q.read_bytes()` (143) | right |
| 8 | `Optimizer.products --writes--> .../hops/<id>.json` | 1 (2489) | right |
| 9 | `savings_map.py::main --reads--> database/jurisdiction.csv` | 1, loaded content by attribute (`q.lib.juris`, line 79) | right |
| 10 | `check.py::run_tests --reads--> .../tax.json` | 1 (324): the holder is right, the destination is not | wrong: L-R1-04 |

### Step 3: dismissals (7 of 7) and roles (10 of 51), seed 3103

Dismissals, all **sound**: the four `nocaller:` rows re-searched with `git grep -n -w` (and the `getattr` calls of
optimize.py, rule/tools, agent/tools, apps/api listed: data attributes and one tool registration in
`agent/tools/codex_files.py:95`, none naming the four methods); the three `data:` rows read at their lines
(rule/tools/test_mcp_server.py:130-133 with `State.load_items` lines 139-146, which refuses the path before opening;
optimization/tools/test_mcp_server.py:38-44). Roles, all **right** by `schema/roles.csv`: two `test`, three `code`, two
`example`, `spec`, `doc` (`rule/library_gaps.md`), `table` (`rule/predicate.csv`).

### Step 4: five files read to the end

Chosen because they are the back ends of MCP tools whose cut edges land on my tables (the first three), the folder
the fewest edges reach (the fourth), and a spec that governs a server with seventeen tools (the fifth).

| File | Relations of §7 seen | The graph lacks |
|---|---|---|
| `rule/tools/trace.py` (192 lines) | class edge onto `rule/decision.csv`, `rule/rule.csv` and the remote; `reads` of `param.csv`, `doc.csv`, `database/decision.csv` at the methods that take them from `self.lib`; `exposes` onto the command and the tool `trace`; `main` reads hops and transfers files; spec §5, §7, §10 | nothing |
| `rule/tools/rule_tool.py` (185) | class edge onto `rule/decision.csv` and the remote; `reads` of `rule.csv`, `variable.csv`, `predicate.csv`, `param.csv`, `doc.csv`, `database/decision.csv` at the five methods; five `exposes` onto `rule_tool`; spec §5 at three methods | nothing |
| `rule/tools/query.py` (255) | 15 `reads` at the methods that read or take rows; the remote at the class; 9 commands and 9 tools exposed; the curated calls onto `Remote.digest`, `Remote.version`; the mechanical calls through `self.tool`, `self.lib` (all 33 listed) | nothing |
| `validation/build_hand_calculation.py` (471; lines 140-395 by their structural lines, the fact and law rows skimmed) | `generates` and `writes` of the workbook; file-level `reads` of `program_results.json` (module level); `mirrors` onto `param.csv`, `rule/decision.csv`, three example inputs and the case facts; `tests` of optimize.py and relocate.py. `openpyxl` is a package: no block makes packages `ext` nodes | nothing |
| `optimization/optimization_mcp_spec.md` (80) | `specifies` onto the server file, the test, the 17 tools, the two `mcp` nodes, the command; `translates`; `mirrors` §3 onto the rule spec's §3; six `conv` nodes of block R from its rules | nothing |

### Step 5: curated `calls` met in steps 1 to 4

Items 12, 14, 15, 18, 30 of the sample and the two curated calls of `Query.version`: all right. Item 18
(`build_server --calls--> Query.gap`, `st.guard(st.q.gap, ...)` at rule/tools/mcp_server.py:231, `guard` calls `fn` at
109) is a function handed over and is written from the function that hands it over, as S93 asks. The others go
through objects (a parameter, a copy, a tuple unpacking), not through a handed function.

### Findings filed on R

`review/L_on_R.jsonl`: L-R1-01 (the predecessor's, verified, minor) and **L-R1-04** (new, blocker: 8 edges, one
cause, listed in the finding).

## 3. (c) Mechanical review of block L

- **Sample, seed 3102 (20 of 7,622):** 20 right. 11 law-table edges checked against the rows of `database/param.csv`
  and `doc.csv` (slot, scope, `cite_id`; a treaty document with `jur=cn-kr` has `in_jur` to both codes, which is how
  the extractor reads a pair); 4 `contains` (two table rows that exist, a function that exists, the pattern
  `database/.env` under `dir:database/` by the containment rule); `slice_doc --calls--> slice_cn` at build.py:1712
  (inside 1647-1737); `build_server --calls--> Library.param_history` (below); `sec:database/采集任务单.md#6
  --refers_to--> database/clause.csv` (line 209 lies in section 6, which starts at 206).
- **`BYNAME-L.tsv`, 12 of 12 rows:** all right. Each is `build_server --calls--> Library.<m>`: `lib = Library(root)`
  at mcp_server.py:235, and each nested tool function of `build_server` returns `lib.<m>(...)` (lines 242-297); the
  nested functions are no nodes, so the call sits at `build_server`.
- **What the extractor misses on my turf:** the two receiver forms of L-R1-03 (verified, stands). Two checks of my own
  found nothing more: every import statement of the 25 Python files of block L that names a module of the repository
  has its `imports` edge (21 of 21; the five edges without a statement are curated dynamic loads), and no `refers_to`
  of block L is resolved by a base name that two files share (0).
- **Scope rows:** none of the 13 targets of `schema/scope.csv` is a node of block L, and none lies inside one (the 25
  nodes inside the targets are all W's; 8 `refers_to` from the deploy guide end on L's nodes, which is right). A
  search of `database/tools`, `export`, the specs and the viewer for the cloud edition and for accounts finds only the
  collectors' rules against login walls: no node of mine is missing from the two rules. No `L_on_S.jsonl`.
- **Findings on T:** `review/L_on_T.jsonl`, L-R1-02 and L-R1-03 (verified, minor). Nothing new.

## 4. What I found in my own block

- **The placement of `reads` at a helper that makes the path from a table's name.** `database/viewer/server.py::table`
  (lines 25-33: `p = ROOT / (name + ".csv")`, opened in the same body) holds its 7 `reads` itself, and its 8 callers
  hold none (`blocks/L/NOTES.md` line 23 states this as the block's rule, S107 for the notes). Blocks R and A place the
  same form the other way: `optimization/tools/fx.py::library_rows(db, name)` (lines 74-81) holds no edge, its callers
  `fx_rule` and `library_currencies` hold them (countersigned by L); `agent/tools/law_index.py::read_csv(name, root)`
  likewise, `build` holds them. Both readings can be argued from §7 (clause 1, "hands its path to a helper that takes
  the path"; clause 2, "builds the path that names the artefact"), so I raise no finding on R or A; the question is in
  section 5. If the supervisor rules for the callers, block L moves 7 edges in phase 4.

## 5. Questions for a ruling

1. A function that makes a csv path from a table name its caller hands it, and opens it: does the edge sit at the
   function (block L, `viewer/server.py::table`) or at each caller that names the table (blocks R and A,
   `fx.py::library_rows`, `law_index.py::read_csv`)? S81 settles it for the remote ("a caller that passes a table's
   name and receives the rows holds none"); nothing settles it for a local file. Nothing waits on it in this phase.
2. From L-R1-01: an output at a path the caller gives with `--out`, which the usage text documents
   (`fx.py`, line 23) or does not (`savings_map.py`, `lever_audit.py`): is it owed a pattern and a `writes` edge, or a
   waiver? Block R treats `optimize.py --out` one way and these three the other.
3. From L-R1-04: R's notes read a file pattern under `cases/` as standing "for the kind of product file wherever a run
   goes". The charter's example (`CHARTER.md:159`) gives a test-products folder its own pattern. If the supervisor
   accepts R's reading, L-R1-04 falls; I hold that a pattern names a place.

## 6. Files read

In full: `rule/tools/trace.py`, `rule/tools/rule_tool.py`, `rule/tools/query.py`,
`optimization/optimization_mcp_spec.md`, `sysgraph/process/round-1/review/BRIEF-3.md`, `TAKEOVER-3.md`,
`sysgraph/process/CHARTER.md`, `sysgraph/blocks/L/NOTES.md`. In part: `validation/build_hand_calculation.py` (as in
step 4), `optimization/tools/check.py` 1-5, 176-182, 255-275, 300-420; `optimization/tools/optimize.py` 1295-1305,
2392-2500, 2645-2654, 2721-2745, 2800-2823; `optimization/tools/mcp_server.py` 30-42, 115-215, 305;
`optimization/tools/fx.py` 54-55, 74-106, 270-290; `optimization/tools/test_mcp_server.py` 24-48;
`optimization/optimization_layer_spec.md` 18-24, 354-383; `rule/tools/build.py` 183-215, 262-285, 430-480;
`rule/tools/common.py` 15-30, 325-360; `rule/tools/eval.py` 36-50, 188, 195-216; `rule/tools/mcp_server.py` 80-112,
139-153, 160-235, 294-297; `rule/tools/test_mcp_server.py` 45-48, 68-71, 118-134; `rule/rule_mcp_spec.md` 15-32;
`optimization/tools/relocate.py` 162-167 (and the lines of `study` and its call, 234 and 273); `database/tools/mcp_server.py` 47, 233-299;
`database/tools/build.py` 1647-1714, 1738; `database/viewer/server.py` 25-33; `database/tools/upload.py` 122-128;
`apps/api/atlas.py` 55-60, 99-101; `goals.en.md` 70-78; `sysgraph/tools/sg_python.py` 585-660, 728-740, 786-792;
`sysgraph/tools/sg_text.py` 345-369; `sysgraph/STATUS.md` 294-306; `sysgraph/blocks/T/NOTES.md` 115-135; the rows of
`blocks/R/edges.jsonl`, `nodes.jsonl`, `dismissed.jsonl` named above; `LEDGER.md` rulings S81, S95, S106, S107 and the
table "Seen in the system".

Unverified: nothing that I state as fact; the predecessor's 224 countersignatures I did not re-open stand on its
reasons and my sample of 6.

## Seen in the system

- `rule/rule_mcp_spec.md` §2 gives `options` the parameters "flow, date, facts{}" (line 25) and `gap` "flow, date,
  facts{}, answers{}" (line 27); the tools take `payer_jur, payee_jur, subject, date` and `payer_jur, payee_jur,
  subject` (`rule/tools/mcp_server.py:212, 229`).
- `optimization/optimization_mcp_spec.md:57` says both processes are written in `.mcp.json`; `.mcp.json:151` has a
  third, `tax-opt-calc`.
- `optimization/tools/test_mcp_server.py:24`: the default work root is a hard-coded path into a temporary folder of
  another session on this machine.
- `optimization/tools/check.py:257`: `used = any(... and False ...)  # placeholder`, an expression that is always
  false and is not used.

## Schema proposals

None.

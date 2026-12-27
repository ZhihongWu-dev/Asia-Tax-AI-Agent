> **Historical record.** A working paper of the system graph's construction, round 1, phase 1 (build): "Round 1, phase
> 1 (BUILD): report of builder T". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Round 1, phase 1 (BUILD): report of builder T

Branch `ui-shell`, HEAD `6231c76`, 2026-12-25. Everything I wrote is under `sysgraph/`; `git status --short` shows
only `?? sysgraph/`. `.env`, `key.md` and `database/clause.csv` were never opened, by me or by the tools.

## Delivered

| Path | What |
|---|---|
| `sysgraph/tools/build.py` | the pipeline; `--check`, `--block B`, `--candidates`, `--cut`, `--max N` |
| `sysgraph/tools/sg_base.py` | schema tables, partition, guarded file reading (no secret, no binary, 8 MB cap), JSON Lines reader, graph container |
| `sysgraph/tools/sg_universe.py` | D1: universe, sets, local-only files, tree, roles, coverage |
| `sysgraph/tools/sg_python.py` | Python by `ast`: symbols, imports (replay of `sys.path`), calls |
| `sysgraph/tools/sg_text.py` | TypeScript (regex), Markdown sections, CSV and sqlite tables, `implements`, `refers_to`, `translates` |
| `sysgraph/tools/sg_law.py`, `sg_history.py` | D7 from six tables, D8 from `git log` |
| `sysgraph/tools/sg_cand.py` | nine candidate lists, the accounting rule of each, dismissals |
| `sysgraph/tools/sg_curated.py` | merge of the five blocks, evidence, cut edges and signatures, gates G1, G3, G4, G6, G7 |
| `sysgraph/tools/sg_out.py` | `out/*.csv`, `STATUS.md`, summary line, hash |
| `sysgraph/tools/query.py` | brief, impact, path, neighbors, sample, candidates, cut, stats |
| `sysgraph/blocks/T/NOTES.md` | the manual for the other builders: id forms, resolution rules and limits, candidate keys, what the build enforces, schema proposals |

Not delivered in this phase: the curated sources of `sysgraph/` itself, `MAP.md`, the durable spec, graph metrics
(phases 2 and 3, as the brief allows).

## The full build on the repository as it was when I finished

```
nodes=5027 edges=20118 errors=334 warnings=11 open_candidates=399 uncountersigned=391 unverified=0 hash=4838ac50e0bc9b23
```

Source: `python -X utf8 sysgraph/tools/build.py`, run time 3.1 s (the build's own clock, printed on stderr). A
`--check` run directly after it printed the same line and hash; so did a run with `PYTHONHASHSEED=7` earlier in the
session. The other four builders were still writing, so these numbers are a snapshot, not a result; this report was
written after that build and adds one file node without a role to block T. Definitions of the fields are at the
top of `sysgraph/STATUS.md`.

| block | errors | warnings | open candidates | cut edges it must still confirm | unverified |
|---|---|---|---|---|---|
| T | 38 | 0 | 59 | 0 | 0 |
| L | 0 | 1 | 39 | 114 | 0 |
| R | 51 | 0 | 145 | 115 | 0 |
| A | 193 | 0 | 141 | 156 | 0 |
| W | 52 | 10 | 15 | 6 | 0 |

Source: the table the build prints (rows of `out/violations.csv` by block and severity; rows of `out/candidates.csv`
with state `open`; rows of `out/cut.csv` per block whose confirmation is missing). By gate at that moment: G1 155
errors (dangling ends of blocks A and W), G2 161 (files without a role: T 38, R 51, A 72), G4 9 and G6 9 (the nine
files of `case_end2end/expected/`), G3 0. Block R had written no source file yet.

## Method

Before writing an extractor I surveyed how the code base really does the thing (rule 1): no packages, no relative
imports, bare module names resolved through `sys.path` statements, three module names that exist in several folders
(`build`, `mcp_server`, `test_mcp_server`), `importlib` in two places and `runpy` in one, argparse subcommands as a
positional with `choices` (no `add_subparsers` anywhere), MCP tools as `@s.tool()` on nested functions plus one
`add_tool` loop, FastAPI decorators plus one `mount`, one fetch wrapper in the UI. The extractors cover those forms
and nothing else; what they cannot see is listed in `blocks/T/NOTES.md` and, per run, in `STATUS.md`.

Decisions I took where the charter leaves the detail open (each is stated in NOTES.md; the supervisor may rule
otherwise):

1. Exit code 0 only when errors, open candidates, unconfirmed cut edges and unverified items are all zero.
2. A node with a path is declared by the block of that path, any other node by the block of its first evidence file;
   a row that breaks this is an error. `env` and `ext` declared by several blocks are one node owned by all of them.
3. Cut edge = curated edge whose ends share no block; every end block that did not write it must confirm.
4. `generated` for sets is a key of the `sets.jsonl` row, for patterns `attrs.generated`; flagged means exactly one
   `generates` edge, unflagged means none. Sets may carry `role` (blocks L and W already use both).
5. Two candidate lists beyond the seven of §7: `dynload` (dynamic loads) and `mcpserver` (O5 names candidates as its check).
6. Coverage holds by construction (every universe file outside a set becomes a file node), so the working part of
   G2 is: a file without a role is reported (`attrs.missing`: "a file of the universe that no source covers"), set
   overlap, code or tables inside a set, a declared local file that is missing or tracked.
7. `impact` follows `schema/edge_types.csv`, with two refinements written in `query.py`: a `both` type has a leading
   end, and the text that mentions or documents a thing is listed "to review" and not followed. Without them the
   impact of one renderer file was 859 nodes, most of them through spec sections.
8. A curated `imports` that the program extracts itself is kept as `mech+curated` and warned (`edge.redundant`).
9. I ran the full build (it writes `sysgraph/out/` and `STATUS.md`) because the brief asks for it.

## What I checked against the originals (rule 2)

| Extractor | Check | Result |
|---|---|---|
| Python imports | opened `rule/tools/build.py:28` with `rule/tools/common.py:14`, `optimization/tools/check.py:20-22`, `agent/tools/mcp_call.py:24-39`, `apps/api/atlas.py:52-55`, `agent/tools/orchestrate.py:522-524`, `agent/tools/case_server.py:1364-1365` and `:1453-1454`, `agent/tools/reasons.py:354`; later a seeded sample of 5 in block L (`mcp_server.py:23`, `test_mcp_server.py:16`, `watch.py:27`, `upload.py:56`, `ocr.py:26/55`) | all true. The first run mislabelled the resolution and inherited a statement under another module's main guard; fixed, re-run |
| Python calls | 7 of a seeded sample of 24 (seed 7), 4 of block L (seed 21): call line and definition line opened | all true |
| `implements` | read the full list of citations not resolved by a file name | 5 were wrong (a bare `§4.7a` bent to section 4 of the wrong spec); rule changed to exact sections only, the 4 that now resolve checked against the headings at `optimization/optimization_layer_spec.md:295` and `:324`, 7 citations stay unresolved and are listed in STATUS.md |
| `refers_to` | seeded sample of 27 (seed 11, 9 per resolution rule); 6 lines opened | all true mentions |
| `translates` | the 11 pairs listed; both files exist | by construction; the convention is AGENTS.md, Conventions |
| sections, tables | anchors compared with the headings of `optimization/optimization_layer_spec.md` (lines 228, 295, 324) and the repeated numbers of `rule/library_gaps.md`; table columns compared with the first line of the law CSVs | agree; `database/clause.csv` is not opened (size check only) |
| D7 | 4 rule rows and the decision table opened; storage rule read at `database/database_spec.en.md:39` and `:273` | 2 defects found and fixed: a decision has one row per clause (205 rows, 106 ids), effects name parameters without `$` (`rate:<param_id>`) |
| D8 | 3 sampled pairs recounted with `git log --no-merges --no-renames --full-history` | first version undercounted (large commits left out of the count); fixed; 3 of 3 agree (4, 8, 7 commits) |
| Candidates | every row of cli, proc, dynload, mcpserver, route and call read with its source line; env and about 90 data rows read; compared with `git grep` lists of `subprocess`, route decorators and tool registrations made before the extractor existed | no false row seen; all 37 tools, 25 server entries, 28 entry points and 12 of 13 launches of block A were accounted for by A's own sources |
| Validation | a file set of deliberately broken rows in `blocks/T/` (half-written line, non-object, wrong types, unknown kinds and types, dangling and misspelt ids, quote too short, absent, spread over two lines, evidence in `.env`, foreign-block rows, bad signatures and dismissals), then removed | one crash found (multi-line quote) and fixed; every row is now reported with file and line, and each row runs under a guard |

## Files read

In full: `sysgraph/process/CHARTER.md`, `LEDGER.md`, the six `sysgraph/schema/*.csv`, `AGENTS.md`, `.gitignore`,
`apps/web/.gitignore`, `.gitattributes`, `.env.example`, `apps/web/src/main.tsx`, `apps/web/index.html`,
`apps/web/vite.config.ts`, `apps/web/package.json`.
In part (the lines named above and their surroundings): `rule/tools/build.py`, `common.py`, `query.py`;
`optimization/tools/optimize.py`, `check.py`, `fx.py`, `mcp_server.py`; `agent/tools/reasons.py`, `render_pdf.py`,
`case_server.py`, `codex_files.py`, `read_server.py`, `mcp_call.py`, `orchestrate.py`, `codex_mcp.py`, `harness.py`,
`panel.py`, `sections.py`, `test_case_server.py`; `apps/api/atlas.py`, `server.py`; `apps/web/src/api.ts`;
`database/tools/dbsource.py` and single lines of seven other kit files; `database/database_spec.en.md`; the heads of
`blocks/A/*.jsonl` and `blocks/W/sets.jsonl`. By program, whole: the six law tables of D7, `rule/predicate.csv`,
`rule/rule_test.csv` (ids only). Everything else I know only through `git grep` listings.

## Unverified

- The data-name and env candidate lists were read in part (about 110 of 599 rows), not row by row.
- TypeScript symbols and imports come from regular expressions; I did not compare them with the files one by one
  (the build reports 0 relative imports without a target).
- `calls` with `resolution=name` rest on an inferred receiver class; 6 of 167 were opened (in the sample of seed 7).
- The `refers_to` rule `basename` (522 edges) was sampled 9 times.
- `query.py` was exercised on about fifteen invocations, not tested systematically; `path` and `impact` have no
  ground-truth comparison yet.

## Seen in the system

- The UI calls four routes the host does not declare: `apps/web/src/auth.tsx:27` `/auth/callback`,
  `apps/web/src/components/AuthPage.tsx:36` `/auth/resend`, `:63` `/auth/password`, `:68` `/auth/${mode}`; the only
  auth routes in `apps/api/server.py` are at lines 631, 636, 643 (`session`, `login`, `logout`).
- Stale paths in text (STATUS.md lists all 22): `agent/templates/flowchart.example.json` in
  `agent/polish_agent_spec.md:41, 88` and its translation; the Chinese names of three MCP specs in
  `database/database_mcp_spec.en.md:5, 40` and `database/数据库MCP规范.md:3, 38`; `apps/api/main.py`,
  `apps/api/auth.py`, `apps/knowledge_api/` in `deploy_guide.en.md:11, 12, 45, 81, 102`.
- `agent/tools/test_case_server.py:97` cites `§4.7a` while the only spec the file names (`agent/case_mcp_spec.md`)
  has no such section; `apps/web/src/components/SearchView.tsx:10, 14` cite `§4.3`, `§4.2` without naming a spec.
- `sysgraph/process/LEDGER.md:31-35` mentions `sysgraph/roster.txt`, which does not exist.
- `AGENTS.md` in the session's working directory (the backup copy) differs from the repository's.

## Schema proposals

In `sysgraph/blocks/T/NOTES.md`, with the evidence: (1) golden tests to rules mechanically (all 1,368 test ids are
`<rule_id>.<n>`); (2) `env` as a destination of `writes`; (3) a kind for the 11 predicates that 196 rules use;
(4) rulings on the format extensions and on the two extra candidate lists. One charter point for the supervisor:
NOTES.md of block T has 127 lines against the 60 of §6, because the brief makes it the tools' manual.

## Cache hygiene

Scratch folder emptied; every Python run used `PYTHONDONTWRITEBYTECODE=1`; no `__pycache__` under `sysgraph/`.

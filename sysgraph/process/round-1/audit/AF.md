verdict: PASS
hash: 9092a0a4e80f5caa

> **Historical record.** A working paper of the system graph's construction, the audit of round 1: "Audit AF
> (faithfulness), round 1". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit AF (faithfulness), round 1

Auditor AF, 2026-12-25. Gates G3, G7, G8 and G11 in the faithfulness lens; seed 4102. Judged against charter §9 as
amended (amendment 5 and the rulings S115 to S127 of `process/round-1/review/RULINGS-3.md`).

Build confirmed before the audit and again after it with `python sysgraph/tools/build.py --check`:
`nodes=5521 edges=25177 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=9092a0a4e80f5caa`.

## Gates

| Gate | Result | What holds, and the count it rests on |
|---|---|---|
| G8 | PASS | Curated: 150 edges judged, 0 wrong (threshold 2). Every one of the 29 curated types in use and all five blocks are represented. Mechanical: 60 judged, 0 wrong (threshold 1), 20 of them `calls` with `resolution=name`. Dismissals: 20 judged, 0 unsound (threshold 1). Roles: 30 judged, 0 wrong (threshold 1). No systematic error. |
| G3 | PASS | 0 `unverified` in `out/nodes.csv` (5521 rows) and `out/edges.csv` (25177 rows), counted with the csv module; `schema/waivers.csv` holds only its header. In all 180 curated and cut edges I judged, every quote bears on its edge: none was only a line of the right file. |
| G7 | PASS | 30 cut edges judged, every one of the 12 block pairs of `out/cut.csv` included: 0 wrong. A script of my own over `out/cut.csv` and the five `countersign.jsonl` files found that all 862 cut edges have a `confirm` with the current `sig` from every end block that did not write the edge. No writer signs its own edge, and there are 0 rows with `dispute`. |
| G11 (AF lens) | PASS, 2 minor | In the notes of the edges I sampled, two universal claims are not true as written (AF-R1-01, AF-R1-02, both block T). Both edges are true. I found no other unverified statement stated as fact in the notes I checked (list below). |

Findings: blocker 0, major 0, minor 2 (`AF.jsonl`).

## Method, seeds and counts

All samples were drawn on the snapshot of hash `9092a0a4e80f5caa`. Each edge was judged with a read-only script of
my own (in my scratch folder, deleted at the end). For each sampled edge the script printed the row of
`out/edges.csv` (attrs, note), the span of a `sym` end from `out/nodes.csv`, and ±4 to ±6 lines around every evidence
line. I read that output and opened the original further wherever the context did not settle the edge. Ends, type and
direction were judged against `schema/edge_types.csv` and §7 (the four clauses for `reads` and `writes`, S115 and S127
for `exposes`, S118 to S122).

- **Curated, 150 edges.** Two parts:
  - 110 edges from `query.py sample --n 110 --seed 4102 --source curated --spread`. All 29 curated types appear (from
    1 to 6 edges each), all five blocks appear, and 21 of the edges are cut edges.
  - 40 more edges by type, because the spread gives the commonest types few rows: `query.py sample --seed 4102
    --source curated --type T` with reads 12, writes 10, specifies 6, governs 6, mirrors 6.
  - Borderline edges I looked at closely and judged true:
    - `api:DELETE /api/cases/{case_id} --handled_by--> own_page_only`, the middleware (`attrs.stage=middleware`). The
      same edge stands on 10 routes, each with a method other than GET, beside its route handler.
    - `file:.gitattributes --documents--> dir:database/`.
    - `file:database/requirements.txt --configures--> file:database/tools/upload.py`.
    - `file:optimization/tools/relocate.py --imports--> file:rule/tools/eval.py` (dynamic, through `from optimize
      import ev`).
    - `sec:agent/orchestration_cli_spec.md#9.6 --specifies--> panel.py::copy_baseline`.
    - `sym:apps/api/server.py::relay --runs--> agent:front`.
- **Mechanical, 60 edges.**
  - 40 edges from `query.py sample --n 40 --seed 4102 --source mech --spread`. They cover all 18 mechanical types.
  - 20 `calls` with `resolution=name`. I counted 491 such rows of the 3584 mechanical `calls` in `out/edges.csv` (the
    other 3093 are `exact`). The 20 were drawn as `random.Random(4102).sample` over the 491 rows sorted by (src, dst).
    For each one I opened the line the extractor recorded and the statement that gives the receiver its class: an
    assignment from a constructor, an annotation, a constructor attribute (`PyFile.mod`, `Graph.files`) or a function
    that returns a module (`orchestrate.imp`).
  - D7 rows were checked against `database/param.csv`, `rule/rule.csv`, `rule/rule_test.csv` and `database/doc.csv`.
    `cochanges` were checked with `git log --format=%H -- <file>` and the intersection of the two lists (5, 3 and 3
    commits, as recorded).
  - `implements` with `resolution=home` to `database/数据库规范.md` is true to the code: the docstring of
    `database/tools/build.py` line 2 names that file as its spec.
- **Dismissals, 20.** From `query.py sample --what dismissals --n 20 --seed 4102 --spread` (159 in all). For each
  reason I checked the code it names. Among the checks: `git grep -w clause_label` and `-w inserts`, each finding only
  the definition; the `.groups(` calls of block L's Python files; `harness.py:63-67` against `agent/harness.json:5`
  and the `writes` edges of `process_env`; `orchestrate_codex.py:24-28` and the eight `writes` of `install`;
  `codex_mcp.py:98-101`; `AuthPage.tsx:14, 57-68`; `worldMap.ts:5`; `render_pdf.py:358-367`; the temporary or
  `--work` roots of three tests. In dismissal 1, the reason lists `build` among the code whose reads go to the blocks
  pattern, and `build` holds no such edge itself. The dismissal is still sound: the candidate is a member name of
  that pattern.
- **Roles, 30.** From `query.py sample --what roles --n 30 --seed 4102 --spread` (333 file nodes), covering 15 roles.
  For each text file I read the head. For the 5 files marked `generated=yes` I checked that a `generates` edge exists
  in `out/edges.csv`. For the translation `database/数据库MCP规范.md` I checked its master's head and the `translates`
  edge.
- **Cut edges, 30.** From `out/cut.csv` (862 rows, all `confirmed`), leaving out the edges already in the curated
  sample. One edge per block pair (12 pairs, including the merged ends `A+W` and `L+W` of `ext` nodes) was drawn with
  `random.Random(4102).choice`, the rest with `.sample`. Each was judged as in G8.
- **G11.** I scanned the notes of the 180 sampled curated and cut edges for universal or hedged claims, and checked
  these against the originals:
  - the `.inp` grep of `panel.py`;
  - the three senders of `X-Taxrora-Request`;
  - `.node-version` = `22.23.3`;
  - the `STAGES` and the three ```` ```text ```` fences of `review_agent_spec.md` §7;
  - the `pull.py::update` writes edge onto `coverage/sources.csv`;
  - the ten constraint keys of `case_server.py:161-163` against `optimize.py:257-259`;
  - the git launches of the tools.
  Two claims fail (AF-R1-01, AF-R1-02). Not verified: the count in the note of `file:validation/build_hand_calculation.py
  --mirrors--> file:database/param.csv` (46 law rows, 41 matched). I did not recount it.

## Files read

In full: `sysgraph/process/CHARTER.md`, `sysgraph/process/round-1/audit/BRIEF-AUDIT.md`,
`sysgraph/process/round-1/review/RULINGS-3.md`, `sysgraph/schema/edge_types.csv`, `node_kinds.csv`, `roles.csv`,
`waivers.csv`.

In part:
- `sysgraph/sysgraph_spec.md` (§2 calls, §6 limits);
- `sysgraph/STATUS.md` (the defects table and the stale mentions);
- the evidence places of every sampled item;
- `sysgraph/tools/sg_text.py` (the home and citation resolution), `sg_cand.py:60-70, 402-412`, `sg_base.py:24-27,
  70-80`;
- `optimization/tools/mcp_server.py` (roles), `.mcp.json`, the heads of the 30 role files.

I did not open `.env`, `key.md`, `database/.env`, `.codex/runtime/` or `.codex/claude-runtime/`. I ran none of the
system's programs. I made no git writes, and wrote nothing outside these two files and my scratch folder.

## Seen in the system

These are defects of the system, not of the graph. They do not touch the verdict.
- `optimization/tools/test_mcp_server.py:24`: `DEFAULT_WORK` is a hard-coded path into another session's scratch
  folder (`C:/Users/L8770/AppData/Local/Temp/claude/c--Coding-Projects-TUM-project-study-self/7d2d869a-.../optmcp`).
- `database/tools/build.py:2` and `database/tools/test_mcp_server.py:2` cite the Chinese translations
  (`数据库规范.md`, `数据库MCP规范.md`) as their spec, although the English files have been the masters since
  2026-11-20 (`database/database_spec.en.md:3`, `database/database_mcp_spec.en.md:3`).
- Dead code that nothing calls (already dismissed as such by the blocks): `rule/tools/common.py::Library.clause_label`,
  `optimization/tools/optimize.py::Optimizer.inserts`, `database/tools/owner.py::Owners.groups`.

## Suggestions

- `query.py sample` cannot filter by an attribute (for example `--attr resolution=name`). The audit drew the
  name-resolved calls with a script of its own. One flag would make that sample reproducible with the tool alone.

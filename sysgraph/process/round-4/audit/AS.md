verdict: PASS
hash: aebb9beff7d34962

> **Historical record.** A working paper of the system graph's construction, the audit of round 4: "Audit round 4, AS
> (soundness and use)". It records the state of the graph and the repository on 2026-12-25, the day it was written;
> the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit round 4, AS (soundness and use)

Brief: `sysgraph/process/round-4/audit/BRIEF-AUDIT-4.md`. The rules of the round-1, round-2 and round-3 briefs and
`CHARTER.md` still hold. Seed 4403.

How I worked:
- Experiments ran with `build.py --check|--out --try` on TRY folders in my scratch folder; the repository was only read.
  `git status --short` shows `?? sysgraph/` only.
- Not opened: `.env`, `key.md`, `database/.env`, `.codex/runtime*/`. None of the system's programs was run.

`build.py --check` printed
`nodes=5529 edges=25454 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=aebb9beff7d34962`,
both at the start and at the end.

Findings: none (0 blocker, 0 major, 0 minor). `AS.jsonl` is empty.

## Earlier findings

| id | state | evidence |
|---|---|---|
| AS-R3-01 (major) | closed | Fix checked from four sides; details below the table. |
| AS-R3-02 (minor) | closed | Front, analysis and review §6 now `specifies` their agent, with evidence at `front_agent_spec.md:77`, `analysis_agent_spec.md:99` and `review_agent_spec.md:112` (19 section rows in all). The old file rows `file:… --specifies--> agent:…` are gone, so there is no twin under S116. `blocks/A/NOTES.md:61-64` gives the reason, which holds under O9 and S135. |
| AS-R2-01 | stays closed | The three convention sections still `specify` their servers (3 rows in `out/edges.csv`). |
| AS-R1-01 to 07 | stay closed | `req:goals.en.md#4-7a` keeps 5 realisers, `REASON_MIN` stands at `sg_base.py:58`, scratch folder `S` holds 0 files, and spec §5.6 works (exercised below). |

**AS-R3-01, the four checks.**

1. **The original item.** `impact sym:apps/web/src/components/RunPanel.tsx::whoRuns` now lists `RunGraph`
   (`RunGraph.tsx:127`) and `RunPanel` (`RunPanel.tsx:148`) at layer 1.
2. **My round-3 scan, repeated.** No TypeScript symbol that the code uses by name is left without an incoming
   `calls`: 57 of 81 symbols are entered, against 16 before.
3. **A per-file scan.** For every file that uses an exported TypeScript name, I looked for a `calls` edge from that
   file or from a symbol in it. Six uses lack one, and all six are exported constants (`MAX_ATTACHMENTS`, `K_MAX`,
   `WORLD`, `languagePreferenceKey`, `languages`, `errors`). Spec §5.5 (`sysgraph_spec.md:387`) says constants are data
   and are not listed.
4. **14 of the 130 curated TypeScript `calls` in `blocks/W/edges.jsonl`, sampled with seed 4403.** All are true.
   - The 4 that start at a file node (`CountryPage.tsx` lines 85 and 219, `TaxAtlas.tsx` lines 200 and 226) have their
     calling line inside a non-exported function (`Stat` at :84, `TreatyChart` at :174, `WorldMap` at :124), as spec
     §6 item 9 asks.
   - The Sidebar→Brand edge (row 973) quotes the import line. Its note gives the reason: the render `<Brand />` at
     `Sidebar.tsx:66` is shorter than `QUOTE_MIN`.

## Gates

### G1

- Two `--out` builds give the hash. All 7 files are byte-identical to each other and to `out/*`, `STATUS.md` and
  `MAP.md`. My own sha256 over `nodes.csv` then `edges.csv` agrees.
- `selftest.py --quiet --scratch` exits 0 with "533 cases, 0 failed" (523 in round 3).
- New failures with seed 4403, through `--check --try`. All exited 1:

| # | change | output |
|---|---|---|
| F1 | quote of `blocks/R/edges.jsonl:573` (`check.py --tests--> relocate.py`) altered | `error G3 evidence.bad` |
| F2 | new file `rule/zz_audit_r4.md` | `error G2 attrs.missing` |
| F3 | second generator `render_pdf.py --generates--> pat:database/index/vec_cache.sqlite` | `error G4 gen.count` |
| F4 | `conv:self-checks-only-report --tests--> lawdoc:treaty.jp-my.1999.mli.en` | `error G1 edge.kinds` |
| F5 | L dismissal `data:…/run_slicers.py:my.pua289.2024.pdf` removed | `open` (G5) |
| F6 | evidence of the cut edge `search_of --reads--> …/brief.json` (writer W, signer R) changed | `warning G7 sign.stale` |
| F7 | the 21 tests rows of `agent/tools/test_orchestrate.py` removed | `error G6 target.test` |
| T1 | curated `TaxAtlas --calls--> CountryPage` removed (its only caller) | `open nocaller:…/CountryPage.tsx::CountryPage`, "used at TaxAtlas.tsx" |

The new TypeScript check, with an exported `zzAuditProbe` added under TRY:

| # | how it is used | result |
|---|---|---|
| T2 | imported by name and called in `TaxAtlas.tsx` | open candidate |
| T3 | handed over as a value (`[1].map(zzAuditProbe)`) | open candidate |
| T4 | used only in its own file | open candidate |
| T5 | not used at all | no candidate, as spec §5.5 states (S134 lists only symbols used by name) |

### G4 (my script)

- 5,529 nodes and 25,454 edges; no dangling end and no duplicate.
- The only self-loop is the allowed `flows_to` of `flow:orchestrate.analysis` (`orchestrate.py:108`, spec `:63`).
- 5,082 `contains`: no node has two parents and there is no cycle. 4,984 nodes root at `repo:.` and the rest sit under
  pattern roots. No node of a tree kind lacks a parent.
- 122 nodes flagged generated (pat 77, file 43, set 2), each with exactly one generator, and no unflagged node has
  one.
- 18 `translates`, each with one master.
- 104 `calls` start at a file node; spec §6 item 9 allows this.

### G10: 12 questions (seed 4403; earlier items left out except the PDF, pool 1, and the agent, pool 3 and used up)

All 12 are correct:

| # | item | evidence |
|---|---|---|
| Q1 | `file:database/viewer/index.html` | hand-edited, not generated, local-only (`.gitignore:90`). `pull.py update` may replace the kit folder (`pull.py:12, 280`), and the brief shows this |
| Q2 | `pat:…/<run>/relocation/<id>/` | generated by `optimize.py`, written at `relocate.py:307` (`sub.run`). The writers are `relocate.study` and `State.run`. `Optimizer.run` has no edge, rightly: it hands on unchanged what it was given (charter clause 3, `CHARTER.md:337-343`) |
| Q3 | `sym:rule/tools/common.py::schedule_prefix` | its only caller is `RuleSet.schedule` (`eval.py:88`, method at :85). Layer 2 is `schedule_value` (`eval.py:382`) and `Optimizer.exit_cost` (`optimize.py:747`), matching grep. Tests: `rule/tools/build.py`, then `check.py` and the two test tables |
| Q4 | `sym:apps/web/src/components/HintButton.tsx::HintButton` | layer 1 is the 10 files that render it (grep `<HintButton`). The 4 uses in `TaxAtlas.tsx:226-229` lie in `WorldMap`, so the file node is the caller there. Test: `npm build` |
| Q5 | `sec:database/database_spec.en.md#4.10` | `specifies mcp:tax-db` (`:480`), whose `served_by` names `database/tools/mcp_server.py`. Translation `数据库规范.md#4.10` |
| Q6 | `lawdoc:in.itd.form67` | layer 1 is `param:in.inbound.foreign_tax_credit_form67_required`, the only row that cites it (`cite_id`). No rule reads that param |
| Q7 | `pat:cases/<case>/log/runs.jsonl` | the writer is `log_row` (`orchestrate.py:480-481`), and every function that calls `log_row` is listed (14 calls by grep). Readers: `last_stop` (`:489-492`) and `log_rows` (`server.py:507`) |
| Q8 | `file:agent/tools/report_limits.json` | `conv:word-limits-hidden-from-agents` (`analysis_agent_spec.md:43`), plus folder and repository rules |
| Q9 | `pat:…/briefing.pdf` | the same as round 3, and true (`render_pdf.py:374`, `case_server.py:1068/1074/1084`) |
| Q10 | `file:sysgraph/tools/query.py` | it needs no env or ext itself (imports at :39-52). `ext:git` appears at layer 6 through true data edges: `sg_base.py:89` → `sg_out.status` → `build.py` → `out/edges.csv` → `Snapshot.__init__` (`query.py:114`) |
| Q11 | `req:goals.en.md#4-2` | `optimize.py` (label setting, `heapq`, `-log(1-t)` at :568), `cmd:check.py` (exhaustive baseline, `check.py:119-168`) and spec §4.8 |
| Q12 | `agent:review` | 5 servers. tax-read-review offers 8 tools (`read_server.py:28-78`) and is served by `read_server.py` and `codex_mcp.py` |

### G10: MAP.md, spec and maintenance

**MAP.md** has 135 lines. Ten statements, all true:
1. Line 8 is the `--check` line.
2. The curated edges per block (T 284, L 888, R 945, A 1,963, W 1,071) equal the line counts of
   `blocks/<B>/edges.jsonl`.
3. The file nodes per block are W 85, A 72, T 65, L 60, R 51.
4. `calls` 4,005 and `imports` 321.
5. `specifies` 588 and `mirrors` 362.
6. sym 1,785, sec 694, mcptool 80.
7. tax-case-analysis has 13 tools: 6 common, `to_collect_append` and 6 of its own (`case_server.py:1734-1773`).
8. tax-db has 12 tools.
9. `/api/atlas/map` is handled by `atlas_map` (`server.py:1006-1007`).
10. render runs `render_pdf.py`.

**Spec.** English (493 lines) and Chinese (417 lines) have the same structure: 28 headings with the same numbers, 6
code fences with identical content, 74 table rows and 20 numbered items. The new TypeScript text of §5.5 agrees with
zh `:333-338` and with the behaviour (T1 to T5).

**Maintenance** (through `--try`):
- A changed TypeScript line (`CountryPage.tsx:44`) gave `evidence.bad` on the new curated call.
- A new file gave `attrs.missing` (F2).
- A new `__main__` in `relocate.py` gave the open candidate `cli:optimization/tools/relocate.py`.
- A new exported TypeScript helper in use gave an open `nocaller` (T2 to T4).

### G0 and G11

- No `__pycache__` or backups under `sysgraph/`. The files newer than `out/nodes.csv` are the build's outputs and
  `LEDGER.md`.
- Scratch folders: A, L, R, S, T and W hold 0 files; AC is still auditing; mine is emptied at the end.
- The numbers in `STATUS.md` and `MAP.md` are the build's (byte-identical).

## Remarks (not findings)

- By S134, an exported TypeScript symbol that nothing uses raises no candidate (T5), whereas an uncalled Python
  function is listed and must be dismissed. The spec states this; it is a choice, not a defect.

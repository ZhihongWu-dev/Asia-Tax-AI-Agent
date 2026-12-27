verdict: FAIL
hash: 9fa944807dea5213

> **Historical record.** A working paper of the system graph's construction, the audit of round 3: "Audit round 3, AS
> (soundness and use)". It records the state of the graph and the repository on 2026-12-25, the day it was written;
> the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit round 3, AS (soundness and use)

Brief: `sysgraph/process/round-3/audit/BRIEF-AUDIT-3.md`, with `round-2/audit/BRIEF-AUDIT-2.md`, the AS part of
`round-1/audit/BRIEF-AUDIT.md` and `CHARTER.md`. Seed 4303.

How I worked:
- Experiments ran with `build.py --check|--out --try` on TRY folders in my scratch folder; the repository was only read.
  `git status --short` shows `?? sysgraph/` only.
- Not opened: `.env`, `key.md`, `database/.env`, `.codex/runtime*/`. None of the system's programs was run.
- One slip: a recursive `grep -l localStorage` over the checkout listed three file names under `database/raw/`. I
  opened none of them.

`build.py --check` printed
`nodes=5526 edges=25303 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=9fa944807dea5213`.

Findings: 0 blocker, 1 major (AS-R3-01), 1 minor (AS-R3-02). The verdict is FAIL because of the major.

## Earlier findings

| id | state | evidence |
|---|---|---|
| AS-R2-01 (major) | closed | The three convention sections now have a section-level edge onto their servers, with true evidence:<br>- `sec:rule/rule_mcp_spec.md#3 --specifies--> file:rule/tools/mcp_server.py` (evidence `rule_mcp_spec.md:40-41`);<br>- `sec:optimization/optimization_mcp_spec.md#3 --> file:optimization/tools/mcp_server.py` (`:42-43`);<br>- `sec:database/database_mcp_spec.en.md#3 --> file:database/tools/mcp_server.py` (`:36, :38`).<br>`brief` lists them under "specifies", and `impact` lists the server under "to run or re-read". `specifies` carries no change (`schema/edge_types.csv` row `specifies`), as for every section. |
| S132 siblings (14) | 13 judged soundly; 1 is AS-R3-02 | Edges, read against their lines:<br>- `analysis_agent_spec#5 --specifies--> blocks pattern` (`:84, :95`);<br>- `#6 --mirrors--> access.py::denied` (`:99`; `access.py:121`);<br>- `orchestration_cli_spec#1 --> orchestrate.py` (`:17, :20`);<br>- `retrieval_spec#1 --> read_core.py` (`:28, :30`);<br>- `optimization_mcp_spec#1, #7 --> mcp_server.py` (`:13` with `mcp_server.py:340`; `:80` with `:348`);<br>- `collection_task_sheet#6` mirrors three spec sections;<br>- `optimization_layer_spec#0` has `optimize.py --mirrors--> #0` (`TERMS`, `optimize.py:78`).<br>NOTES dismissals I accept by O9: `goals.en.md` §1.2, §5, §7 (`blocks/W/NOTES.md:43-45`; §5 and §7 read, three targets each); `orchestration_cli_spec` §9.1; `retrieval_spec` §15 (`blocks/A/NOTES.md:57-60`). Not accepted: `front_agent_spec` §6 (AS-R3-02). |
| AS-R1-01 to 07 | stay closed | No change touched them: `req:goals.en.md#4-7a` still has its 5 realisers, spec §5.4, §5.6 and §6 items 4 and 14 stand in both languages, `REASON_MIN` stands at `sg_base.py:58`, and the scratch folder `S` holds 0 files. |

## Gates

### G1

- Two `--out` builds give `hash=9fa944807dea5213`. All 7 files are byte-identical to each other and to
  `sysgraph/out/*`, `STATUS.md` and `MAP.md`. My own sha256 over `nodes.csv` then `edges.csv` agrees.
- `selftest.py --quiet --scratch`: "523 cases, 0 failed", with no case passed over.
- Seven new failures, drawn with seed 4303, each through `--check --try`. All exited 1:

| # | change | output |
|---|---|---|
| F1 | quote of `blocks/R/edges.jsonl:29` (`Checker.version_hash --checks--> …/tax.json`) altered | `error G3 evidence.bad` |
| F2 | new file `agent/zz_audit_r3.md` | `error G2 attrs.missing` |
| F3 | second generator `file:database/tools/watch.py --generates--> …/briefing.pdf` | `error G4 gen.count` and `G1 edge.writer` |
| F4 | `conv:database-generated-files-not-by-hand --reads--> env:TAXRORA_PORT` | `error G1 edge.kinds` |
| F5 | L dismissal `data:database/samples/slicers-2026-10-23/run_slicers.py:jp.nta…` removed | `open` (G5) |
| F6 | evidence of the cut edge `mcp:tax-db --offers--> mcptool:…::params_for` (writer A, signer L) changed | `warning G7 sign.stale` |
| F7 | the 21 tests/checks/expects rows of `agent/tools/test_orchestrate.py` removed | `error G6 target.test` |

### G4 (my script)

- 5,526 nodes and 25,303 edges; no dangling end and no duplicate.
- One self-loop: `flow:orchestrate.analysis --flows_to--> itself`. It is true (`orchestrate.py:108`
  `"analysis": ("analysis", "review_draft")`) and allowed (`sysgraph_spec.md:63`, `flows_to` excepted).
- 5,079 `contains`: no node has two parents and there is no cycle. 4,981 nodes root at `repo:.` and the rest sit
  under the 7 pattern roots, none of which lies under a `dir` node.
- 122 nodes flagged generated (pat 77, file 43, set 2, the sets as `"generated":"yes"`). Each has exactly one
  generator, and the generation graph (156 nodes) has no cycle.
- 18 `translates`: each translation has one master, and every `spec_translation` file has one.

### G10: 12 questions (seed 4303; items of rounds 1 and 2 left out except the PDF, whose pool is 1)

| # | item | result |
|---|---|---|
| Q1 | `file:database/tools/fetch.py` | correct: code, not generated. `pull.py update` may replace the folder (`pull.py:280`), and the brief shows this under "written by" |
| Q2 | `file:.claude/agents/analysis.md` | correct: generated by `make_agents.py:80`, as line 7 of the file itself says |
| Q3 | `sym:agent/tools/panel.py::is_panel_run` | correct: its only caller is `build` (`panel.py:981`). Tests come through the callers of `build`: `test_case_server.py` and `test_orchestrate.py` |
| Q4 | `sym:apps/web/src/components/RunPanel.tsx::whoRuns` | **wrong** (AS-R3-01): no layer at all, although `RunGraph.tsx:127` and `RunPanel.tsx:148` call it. The test listed (`cmd:npm:build@apps/web`) is right |
| Q5 | `sec:agent/review_agent_spec.md#6` | correct as to code and translation: no code implements this conduct rule; `make_agents.prompt_of` reads it (`:53`); translation `zh#6`. See AS-R3-02 |
| Q6 | `lawdoc:in.itd.forms-transition2026` | correct: empty. No cite column of `param.csv`, `rule.csv` or either `decision.csv` names it; two `param.csv` notes mention it in free text only |
| Q7 | `pat:…/<run>/tax.json` | correct: written by `Optimizer.products` (`optimize.py:2473`) and its four callers. All 13 code readers I found by grep are listed. `check.py:324` (`run_tests`) reads test products under `optimization/products/`, not the case file |
| Q8 | `file:agent/tools/sections.py` | correct: folder and repository rules only. No conv of the system names this file |
| Q9 | `pat:…/briefing.pdf` | correct: layer 1 is `render_pdf.py` (`:374`), `render_pdf.main` and `Case.render_pdf` (`case_server.py:1084`). Layer 2 has `briefing.md` and `briefing.polished.md` (`:1068`, `:1074`) and `xelatex` (`render_pdf.py:355`) |
| Q10 | `file:rule/tools/query.py` | correct: `ext:supabase` (layer 1), then `database_url`, `supabase_key`, `supabase_url`, `tax_db` and `tax_db_cache`, reached through `common.py:15` → `dbsource`. Deeper items reach it through true data edges (`fetch.py:371`, `:384`) |
| Q11 | `req:goals.en.md#4-9` | correct: `trace.py` (number to clause), `optimize.py` (same input, same products: `inputs_sha256`, `:2396`) and `analysis_agent_spec#5` (rule 2: no tax arithmetic) |
| Q12 | `agent:front` | correct: uses tax-case-front, tax-read-front, tax-rule, tax-opt-front (`.claude/mcp/front.json`) and tax-files (`codex_adapter.py:127`). tax-case-front offers 15 tools (`case_server.py:1693-1734`, `remove_document` included); tax-opt-front offers 17 (`--role front`, `mcp_server.py:340`) |

Eleven of 12 are correct, which meets the threshold, but Q4 is answered wrongly, which is a major (S128).

### G10: MAP.md, spec and maintenance

**MAP.md** has 135 lines. Ten statements, all true:
1. Line 8 is the `--check` line.
2. The curated edges per block (T 281, L 888, R 945, A 1,947, W 956) equal the line counts of
   `blocks/<B>/edges.jsonl` and the curated rows per block in `edges.csv`.
3. `mirrors` 360, `specifies` 569, `depends_on` 44 and `refers_to` 2,462 equal the counts in `edges.csv`.
4. The commands by block are A 29, L 18, R 27, T 10, W 6.
5. tax-files has 4 tools (`codex_files.py:39-95`, added by `add_tool`).
6. tax-read-front has 8 tools.
7. tax-opt-front has 17 tools.
8. `agent:front` uses the five servers named.
9. `/messages` is handled at `server.py:762-763`, with the `own_page_only` middleware (`:93`).
10. `review_draft` runs `review_legal` (`orchestrate.py:72`).

**Spec.** English and Chinese have the same structure: 28 headings with the same numbers, 6 code fences with
identical content, 74 table rows and 20 numbered items.
- The widened item 15 agrees in both languages and with the code. The keys stand at `locale.tsx:23/52/61`,
  `RunPanel.tsx:54/92`, `auth.tsx:48/52` and `database/viewer/index.html:89/107`.
- I followed §5.6 again: `--check --try --block --candidates`, and `--out DIR --try TRY` with `impact --snapshot DIR`
  (a new caller showed at layer 1). The plain build refuses `--try`.

**Maintenance** (through `--try`), each with the expected result:
- A changed line of `apps/api/feed.py:38` gave `evidence.bad` and an open `nocaller:…::tool_label`.
- The new file `apps/api/zz_probe.py` gave `attrs.missing` and an open `nocaller`.
- A new route in `server.py` gave the open candidates `route:GET /api/zz_probe` and `nocaller`.

### G0 and G11

- No `__pycache__` or backup files under `sysgraph/`. The files newer than `out/nodes.csv` are the build's outputs and
  `LEDGER.md`.
- Scratch folders: A, L, R, S, T and W hold 0 files; AC is still auditing; mine is emptied at the end.
- The numbers in `STATUS.md` and `MAP.md` are the build's (byte-identical), and the spec's constants carry their
  source.

## Findings

**AS-R3-01 (major, G10; owner W for the curation, T for a tool-side remedy).** "Which tests and checks to run after
changing this symbol" is answered wrongly for a TypeScript helper.

- `impact sym:apps/web/src/components/RunPanel.tsx::whoRuns` prints no layer at all. Yet `RunGraph.tsx:127`
  (`{t(whoRuns(shown))}`) and `RunPanel.tsx:148` call it.
- Charter §9.2 (`CHARTER.md:493`) asks that no true item at distance 1 be missing.
- The cause is that the program extracts no TypeScript calls (`sysgraph_spec.md:430`, §6 item 1). W curated only "the
  render and hook chain from main.tsx to every calling component" (`blocks/W/NOTES.md:20-21`). No ruling in the
  charter accepts this limit; the declined list is at `CHARTER.md:609`.
- The same cause reaches further. My scan of `apps/web/src` found 41 of the 81 TypeScript symbols used by name in
  code but entered by no `calls` edge; 16 are entered. Among them are `atlasFormat.ts::humanize/jurName/num/rate`,
  `api.ts::request` and `RunPanel.tsx::duration`. The scan is a heuristic and the items were not each verified.
- The file-level impact works through `imports` (`impact file:…/RunPanel.tsx` lists `RunGraph.tsx`), so a remedy is at
  hand: curated `calls` for the used helpers (W), or a symbol in a TS file falling back to its file's importers (T), or
  a ruling that makes this a charter limit and has `impact` say so.

**AS-R3-02 (minor, O9 under S132; owner A).**
- The NOTES line for `front_agent_spec.md` §6 says the section governs `agent:front` and then calls it "No single
  thing" (`blocks/A/NOTES.md:55-56`). By O9 a section that governs one agent governs one identifiable thing.
- Its sibling `review_agent_spec.md` §6 (the same "Does not" form) has neither an edge nor a NOTES line. Its rule
  stands as `conv:review-only-checks` (governs `agent:review`, evidence `review_agent_spec.md:112`, inside §6), which
  the section's brief does not reach.
- No question turns on it: no code implements these sections. Fix: a section-level `specifies` onto the agent, or a
  reason that holds.

## Suggestions

- `brief sec:` could list the convs whose evidence lies inside the section (round-2 suggestion, still open). It would
  carry AS-R3-02's reader to the rule.

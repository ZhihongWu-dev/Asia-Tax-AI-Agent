verdict: FAIL
hash: ea100856e680b1da

> **Historical record.** A working paper of the system graph's construction, the audit of round 2: "Audit round 2, AS
> (soundness and use)". It records the state of the graph and the repository on 2026-12-25, the day it was written;
> the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Audit round 2, AS (soundness and use)

Brief: `sysgraph/process/round-2/audit/BRIEF-AUDIT-2.md`, and through it the AS part of
`sysgraph/process/round-1/audit/BRIEF-AUDIT.md` and the charter `sysgraph/process/CHARTER.md`. Seed 4203. All
experiments ran on copies in my scratch folder or with `build.py --try` on TRY folders there; the repository was only
read (`git status --short`: `?? sysgraph/` only, before and after). `.env`, `key.md`, `database/.env`,
`.codex/runtime/` and `.codex/claude-runtime/` were not opened. None of the system's own programs was run.

`build.py --check`, at the start and again before writing this file:
`nodes=5526 edges=25264 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=ea100856e680b1da`, exit 0.

Findings: 0 blocker, 1 major (AS-R2-01), 0 minor. Verdict FAIL because of the major (charter §9; ruling S128: the
severity list governs over the 11/12 threshold).

## Round-1 findings

| id | state | evidence (originals and the current build) |
|---|---|---|
| AS-R1-01 (major, W) | closed | `query.py brief req:goals.en.md#4-7a` lists 5 realisers. The two new ones: `file:agent/tools/sections.py` and `sec:agent/front_agent_spec.md#3` (`sysgraph/blocks/W/edges.jsonl:944-945`). Siblings in `round-1/fix/W.md:83-95` (7 clauses): I checked 2. `req:goals.en.md#4-12 --realised_by--> file:optimization/tools/optimize.py` is true: `optimize.py:375-380`, `Optimizer.considered`, keeps the jurisdictions the client chose plus those the case stands on. `#4-15 --> sec:agent/analysis_agent_spec.md#8` is true: `analysis_agent_spec.md:150` says "The report is in English by default; switch only when handoff.md asks". |
| AS-R1-02 (minor, T) | closed | Spec §5.4 table row (`sysgraph_spec.md:360`) and §6 item 14 (`:459-464`) state the limit, and so do zh lines 393-397. No warning was added; `round-1/fix/T.md:143` explains why (207 curated edges quote a line outside their symbol). |
| AS-R1-03 (minor, T) | closed | §6 item 4 (`sysgraph_spec.md:439`; zh `:376`) names `RuleSet`, and `rule/tools/eval.py:43` holds the `self.lib = lib or Library(db)` it cites. |
| AS-R1-04 (minor, T) | closed | `MAP.md:16-17` gives the definition ("a node several blocks declare counts for each"). I recounted from `sysgraph/blocks/<B>/`: W = 153 nodes + 3 sets + 2 local files = 158, and L = 96 + 3 + 31 = 130. Both equal the MAP row. |
| AS-R1-05 (minor, T) | closed | `REASON_MIN = 10` is defined at `sysgraph/tools/sg_base.py:58` and used at `sg_cand.py:660, 681, 697` and `sg_curated.py:414`. Spec §5.5 (`:384`) and §7 (`:475`) name it in both languages. |
| AS-R1-06 (minor, T) | closed | Spec §5.6 is followed below as written (G1 failures and G10 maintenance all ran through `--try`). An ignored file under TRY is not taken (hash unchanged). The plain build refuses `--try` (exit 2). `--out DIR --try TRY` followed by `query.py ... --snapshot DIR` works. |
| AS-R1-07 (minor, S) | closed | Scratch folder `S` holds 0 files. The running notes were moved to `scratchpad/sysgraph/supervisor-notes.md` (3,360 bytes) beside `roster.txt`. That move is recorded openly in `LEDGER.md:80` and S130 (`LEDGER.md:325`): it is the supervisor's working record of a construction still running, not a leftover. Folders A, L, R, T, W and AC hold 0 files. |

## Gates

### G1: build, self-test, checks that fail

- Two `build.py --out` builds into separate scratch folders each print `hash=ea100856e680b1da`. All 7 written files
  are byte-identical to `sysgraph/out/*`, `STATUS.md` and `MAP.md`. My own sha256 over `nodes.csv` then `edges.csv`
  also gives `ea100856e680b1da`.
- `selftest.py --quiet --scratch <scratch>` printed "523 cases, 0 failed", exit 0, with no case passed over.
- Seven failures, each made with `build.py --check --try TRY` and a TRY folder in scratch. Every one exited 1 and was
  reported:

| # | change under TRY | build output |
|---|---|---|
| E1 | quote of `blocks/W/edges.jsonl:809` (`send_message --calls--> CodexTurn.poll`) altered | `error G3 evidence.bad` |
| E2 | new file `validation/zz_audit_notes.md` | `error G2 attrs.missing` |
| E3 | `file:optimization/tools/fx.py --generates--> pat:…/<run>/brief.json` added (second generator) | `error G4 gen.count` |
| E4 | `file:optimization/tools/test_mcp_server.py --translates--> mcptool:…validate_input` | `error G1 edge.kinds` |
| E5 | dismissal `nocaller:optimization/tools/check.py::Checker.chain` removed | `open_candidates=1` (G5) |
| E6 | evidence of the cut edge `conv:db-no-baidu-ocr --mirrors--> conv:no-baidu-components` (writer L, signer W) changed | `warning G7 sign.stale`, `uncountersigned=1` |
| E7 | every tests/checks/expects row from `agent/tools/test_codex.py` removed | `error G6 target.test` |

G1 holds.

### G4: invariants (my own script over `out/nodes.csv` and `out/edges.csv`)

- 5,526 nodes and 25,264 edges; no dangling end, no duplicate, no self-loop.
- 5,079 `contains` edges: no node has two parents and there is no cycle. 4,982 nodes root at `repo:.`, and every
  node of a tree kind has a parent. The 7 pattern roots sit under no `dir` node.
- 122 nodes flagged generated (pat 77, file 43, set 2). Each has exactly one generator, no unflagged node has one, and
  the generation graph (156 nodes) has no cycle.
- 18 `translates` edges: each translation has one master, every `spec_translation` file has a master, and no
  translation is also a master.

G4 holds.

### G10: 12 management questions (seed 4203; round-1 items left out except where the pool has one)

I took each answer from the originals first, then asked with the spec's invocation (`sysgraph_spec.md:280-290`).

| # | type | item | result |
|---|---|---|---|
| Q1 | generator / hand edit | `file:database/采集任务单.md` | correct: role `spec_translation`, not generated, master `collection_task_sheet.en.md`; `pull.py update` writes it (`pull.py:280`) |
| Q2 | generator / hand edit | `file:case_end2end/expected/eval_hk-sg_onward.txt` | correct: generated by `cmd:rule/tools/eval.py` (`case_end2end/README.md:46`, which is among the edge's evidence) |
| Q3 | tests after a symbol change | `sym:agent/tools/read_server.py::build_server` | correct: layer 1 is 8 mcptools and `main` (`:97`); test `test_codex.py:180`; no other test reaches it |
| Q4 | tests after a symbol change | `sym:apps/api/feed.py::tool_label` | correct: the only caller is `items_of` (`feed.py:38`); `apps/api` has no tests |
| Q5 | spec section to code, translation | `sec:rule/rule_mcp_spec.md#3` | **wrong** (AS-R2-01): no "specifies" and no "implemented by"; impact layer 1 is 0 nodes |
| Q6 | library document cut anew | `lawdoc:treaty.cn-vn.1995.mli.en` | correct: layer 1 holds the 2 params (`database/param.csv:35-36`) and the 6 rules (`rule/rule.csv:102-104, 408, 409, 427`), which are every row citing it. No other rule reads the 2 params (grep). The 20 golden tests in `rule/rule_test.csv` match the build's "20 tests in all". `database/decision.csv` and `rule/decision.csv` do not cite it |
| Q7 | who reads/writes a case file | `pat:cases/<case>/intake/products/<run>/penalty/<id>.json` | correct: writer `Optimizer.products` (`optimize.py:2489`, from `hops_store` filled at `:1725`) and its callers `run` (`:2409`), `evaluate` (`:2741`), `State.run` and `State.evaluate` (`optimization/tools/mcp_server.py:156`, `:176`); readers `read_index.build_products` (`:429`), `Checker.rerun_hops` (`check.py:110`) and `State.subfile` (`mcp_server.py:295`) |
| Q8 | house rules of a path | `file:database/session_log.md` | correct: `db-session-log-appended` (`database_spec.en.md:398`) and `db-ai-text-english-quotes-original` (`:5`), plus the folder and repository rules |
| Q9 | report PDF upstream | `pat:cases/<case>/report/<run>/briefing.pdf` | correct (pool of 1): layer 1 is `render_pdf.py` (generates, `:374`), `render_pdf.main` and `Case.render_pdf` (`case_server.py:1084`). Layer 2 holds `briefing.md` and `briefing.polished.md` (`:1068`, `:1074`) and `ext:xelatex` (`render_pdf.py:355`) |
| Q10 | env keys and externals | `file:optimization/tools/mcp_server.py` | correct: `tax_db`, `database_url`, `supabase_key`, `supabase_url`, `tax_db_cache` (`dbsource.py:55, 68, 203, 207, 128`), `bot_api_key` (`fx.py:175`), `ext:supabase` and the five FX hosts (`fx.py:48-53`) are all present by layer 4. I checked two deeper items (`env:LANGSMITH_TRACING`, `env:LAW_GO_KR_OC`) with `path --carry`; their chains are true edge by edge (`orchestrate.py:29, 567`, `mcp_server.py:141`; `fetch.py:371, 384`, `query.py:62`, `mcp_server.py:39`) |
| Q11 | what realises a requirement | `req:goals.en.md#1.1-5` | correct: `agent:analysis`, `panel.py` (renders the briefing from blocks, `panel.py:1-11`), `render_pdf.py` and `briefing.pdf` |
| Q12 | an agent's MCP tools and code | `agent:review` | correct: uses tax-case-review, tax-read-review, tax-rule, tax-opt-calc (`.claude/mcp/review.json`) and tax-files on Codex (`codex_adapter.py:127`). tax-case-review offers 7 tools (`case_server.py:1793-1811`); tax-opt-calc offers `evaluate` and `fx` (`--only evaluate,fx`) |

Eleven of 12 are correct, which meets the threshold. Q5 is answered wrongly, and by charter §9 a wrong answer is a major.

### G10: MAP.md

`MAP.md` has 135 lines (at most 200). I checked ten statements and all hold:

1. Line 8 is the `--check` line.
2. Line 31: agent 3, mcp 14, cmd 90, conv 121, lawdoc 319, param 991, rule 453. The last three equal the row counts
   of `database/doc.csv`, `database/param.csv` and `rule/rule.csv`.
3. Line 35: 5,079 `contains`.
4. Line 37: 122 `generates`.
5. Line 38: 18 `translates` and 152 `realised_by`.
6. Line 46: commands by block are A 29, L 18, R 27, T 10, W 6.
7. Line 63: `/api/clause/` is handled at `database/viewer/server.py:153-154`.
8. Lines 87-88: tax-case-polish has 9 tools and no agent (no `polish` in `.claude/agents/`); tax-case-review has 7.
9. Lines 89 and 98: tax-db has 12 tools and tax-rule 14 (count of `.tool()` in the two servers).
10. Line 107: render runs `render_pdf.py` (`orchestrate.py:909` calls `Case.render_pdf`, and
    `case_server.py:1085-1088` runs the script).

### G10: the spec in English and Chinese

`sysgraph_spec.md` (477 lines) and `sysgraph_spec.zh.md` (406 lines) agree on structure: 28 headings at the same
levels and numbers, 6 code fences with byte-identical content, 74 table rows and 20 numbered items. I read the new
§5.6, §6 items 14 and 15, and the `REASON_MIN` lines side by side; they agree.

I followed the §5.6 procedure as someone who has only the spec: a TRY folder in scratch, the repository paths under
it, `--check --try TRY --block <B> --candidates`, and `--out DIR --try TRY` with `query.py --snapshot DIR`. It works
as written, and the three limits it states are honest. The invocations in §4.1 (the 10 question types) were all used
above.

### G10: maintenance on a copy (through `--try`)

- **M1, a changed line makes its evidence stale.** I changed `agent/tools/codex_files.py:93`. That gave 6
  `evidence.bad` errors (every edge quoting that line) and the open candidate
  `mcptool:agent/tools/codex_files.py::list__xfiles`.
- **M2, a new file is reported uncovered.** The new file `optimization/tools/zz_audit_helper.py` gave `attrs.missing`
  and an open `nocaller:` candidate.
- **M3, a new entry point appears as a candidate.** A new `@s.tool()` in `rule/tools/mcp_server.py` gave the open
  candidate `mcptool:rule/tools/mcp_server.py::zz_audit_probe`.
- **M4.** A function appended to `rule/tools/query.py` gave the open candidate `nocaller:rule/tools/query.py::zz_unused`.

### G0 and G11 in my lens

- No `__pycache__`, `*.pyc`, `*.tmp` or backup files under `sysgraph/`.
- The files under `sysgraph/` newer than `out/nodes.csv` are the build's own outputs and `LEDGER.md`.
- The builders' and auditors' scratch folders are empty except mine (emptied at the end).
- Every number in `STATUS.md` and `MAP.md` is printed by the build (byte-identical in my `--out` builds).
- The spec's numbers carry their source, and I checked them:
  - `CAP` 40 (`query.py:55`), `LIMIT` 200 (`sg_map.py:12`), `--max` default 40 (`build.py:95`);
  - `MIN_COMMITS` 2 and `MAX_FILES` 25 (`sg_history.py:13`);
  - the line examples `orchestrate.py:859`, `:968` and `database/tools/mcp_server.py:50` say what the spec says they
    say.

## Finding

**AS-R2-01 (major, G10, owner R; same cause in L).** The question "which code implements this spec section"
(`brief sec:rule/rule_mcp_spec.md#3`) names no code:

- Its brief shows only the folder-level `specified by`, the translation and three mirrors. `impact` reaches 0 nodes.
- The section governs one identifiable thing, the tax-rule service. `rule/tools/mcp_server.py` implements its bullets:
  - "`date` has no default value" (`rule_mcp_spec.md:40`) is implemented at `mcp_server.py:120`;
  - `--root` and `--db` are implemented at `:301-302`;
  - `version` on every return is implemented at `:103-105`.
- Charter O9 (`CHARTER.md:296`) asks for section-level `specifies` where a section governs one identifiable thing.
- The section's rules exist only as `conv:r-mcp-date-required-and-version-stamped` and
  `conv:r-mcp-in-process-no-call-log`. Those govern `file:rule/tools/mcp_server.py`, but the section's brief does not
  reach them.
- Same cause, verified:
  - `sec:optimization/optimization_mcp_spec.md#3` (R) has the same seven conventions for
    `optimization/tools/mcp_server.py`, with 0 nodes at layer 1.
  - `sec:database/database_mcp_spec.en.md#3` (L), for `database/tools/mcp_server.py`, also has 0 nodes at layer 1.
- Possible siblings, not verified one by one: my script lists 14 more sections that state a conv and have no
  `specifies` or `implements` from themselves or a subsection:
  - A: `analysis_agent_spec` #5, #6; `front_agent_spec` #6; `orchestration_cli_spec` #1, #9.1; `retrieval_spec` #1, #15.
  - L: `collection_task_sheet.en.md` #6.
  - W: `goals.en.md` #1.2, #5, #7.
  - R: `optimization_layer_spec` #0; `optimization_mcp_spec` #1, #7.

  Some of them may govern no single thing; each owner should judge by O9.

## Seen in the system (not the graph's defects)

- `database/database_mcp_spec.en.md:40` points to `agent/案卷MCP规范.md` §5. That file no longer exists; it is now
  `agent/case_mcp_spec.md`. The graph's `mirrors` edge (`out/edges.csv` row 14315) already aims at the right section.

## Suggestions

- `brief sec:` could list the convs whose evidence lies inside the section's lines ("rules stated here"). A reader
  would then reach the governed code even where a `specifies` edge is missing.
- For `impact --up --kinds env,ext --all`, the data-provenance chains reach the env of tools that only fill the
  library (`LAW_GO_KR_OC`, `qwen3-vl`) at depth 4 to 7. Saying in §4.1 that the nearest layers answer "needs" and the
  deeper ones "depends on through data" would help the reader.

## Files read

`BRIEF-AUDIT-2.md`, `round-1/audit/BRIEF-AUDIT.md`, `CHARTER.md` (O9 `:296`, G0 `:436`, §9.2 `:488`),
`round-1/fix/{BRIEF-AUDIT-FIX,T,W}.md`, `LEDGER.md` (`:80`, `:325`), `sysgraph_spec.md` and `.zh.md`, `MAP.md`,
`blocks/W/edges.jsonl`, `sysgraph/tools/{sg_base,sg_cand,sg_curated,sg_history,sg_map,query,build}.py` (lines
cited), and the system files cited per question above.

> **Historical record.** A working paper of the system graph's construction, round 1, phase 4 (fixes) and the fixes
> after the audit of round 1: "Phase 4, step 4a: block T (toolsmith)". It records the state of the graph and the
> repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Phase 4, step 4a: block T (toolsmith)

Brief: `fix/BRIEF-4.md`, part T; rulings `review/RULINGS-3.md` (S115 to S126). Log: `fix/T.jsonl` (11 lines). Each
item was checked against the original code first. The others' checks kept working throughout: `query.py cut` and
`sample` print what they printed before. The only change to the printed output of `build.py` is the per-block line
(item 5).

## 1. What changed in the tools, for the other blocks

| # | Item | Change | What you do |
|---|---|---|---|
| 1 | R-R1-03 (S124) | `sg_law.py`: a rule whose condition holds `listed(<prefix>, <var>)` gets `uses_param` to every parameter `<prefix>_<x>`, attribute `via=listed` (`rule/tools/eval.py:211` builds that id) | R: nothing; 12 edges from `rule:cn.cfc.include` |
| 2 | W-R1-04 (S124) | `sg_python.py` `runs_inside`: a call in a lambda that is a parameter default belongs to the function (not when the lambda uses a name that is also a parameter of the function) | nothing; `database/tools/find.py:69` now gives `search --calls--> squash` |
| 3 | A-R1-04 (S123) | `sg_curated.py` `hang_requirements`: each `req` hangs under the innermost section of its file whose lines hold its first evidence line in that file, else under the file; `req` is in the tree check | W: nothing; 60 of 60 under a section on the test build |
| 4 | L-R1-02 (S117) | key `cite:<citing file>:<line>:§<n>` in `dismissed.jsonl` for a section citation in code that names no spec; `STATUS.md` shows the key beside each such citation and lists the explained ones apart | **L**: one row, `{"candidate": "cite:database/tools/build.py:1456:§55", "reason": ...}`. One row explains both `§55` of the line (a second row with the same key is warned `dismiss.duplicate`). **A**: `agent/tools/textutil.py:3` has two such citations (keys `cite:agent/tools/textutil.py:3:§4` and `...:§6`) |
| 5 | S125 | the per-block column `cut_to_sign` is split into `to_sign` (cut edges of other blocks this block has not confirmed) and `own_disputed` (own cut edges another block disputes); the two sum to `uncountersigned` | read the two columns |
| 6 | A-R1-03, L-R1-03 (S124) | `sg_python.py`: an attribute set from a conditional expression whose arms give one class or `None`; `module.module.Class(...).m()`; a function whose every return gives one module of the repository (`f().name()`, `v = f(); v.name()`) | delete the curated `calls` now warned `edge.redundant` (§3) |
| 7 | W-R1-03 | `sg_out.py::write --writes--> dir:sysgraph/out/` in T's sources | nothing |

Beside them: `sg_map.py` (new) writes `MAP.md`; `sysgraph/MAP.md` is the seventh output of the build (the universe
counts it like `STATUS.md`); `build.py` passes the map to `sg_out.write`.

## 2. Each item

- **R-R1-03.** `rule/rule.csv` line 12 (`cn.cfc.include`) is the only rule with `listed`; 12 parameters
  `cn.cfc.cfc_whitelist_*`. A prefix with no parameter is counted in the D7 notes, no violation. No sibling: line
  211 is the only place in `eval.py` that composes a parameter id.
- **W-R1-04.** Before, the lambda's call was visited at module level and gave `file:database/tools/find.py --calls-->
  squash`. The exception (a name that is also a parameter of the function) keeps a lambda that refers to an outer
  name the function's own parameter would hide at the place where the function is defined.
- **S123.** `contains` from the section or the file; `STATUS.md`, "Universe and coverage", counts the requirements
  and those under a section. `brief req:...` now prints `inside: sec:... < file:...` and the house rules through
  the file.
- **S117.** "Names no spec" is the extractor's kind `other` (a word before the `§` that is no spec: a statute, a law)
  and the next item of a list after such a citation. A bare `§n` and a citation after a spec's name may mean a spec
  section: for those a `cite:` row is an error (`dismiss.cite`) and the remedy stays the `specifies` edge (S65).
- **S125.** Docstring of `build.py` and spec §3.1 state both columns.
- **A-R1-03, L-R1-03.** A module is carried as `mod:<path>` through the class inference. On a test build the
  mechanical `calls` outside `sysgraph/` grew by 51 and lost none; 50 of the 51 were curated before; the one new
  call is true (`agent/tools/test_codex.py:125`, `orch.claude_env`, `orch = orchestrate_codex.orch`,
  `agent/tools/orchestrate_codex.py:14` `import orchestrate as orch`). Not resolved and named in NOTES and spec §6:
  `case()` returns `_cases.setdefault(str(CASES), Case(CASES, "front"))` (`agent/tools/orchestrate.py:369`), the
  values of a dictionary; the curated edges through it stand (S124).
- **R-R1-04.** One sentence in `blocks/T/NOTES.md` and spec §1.3 and §6 (item 2); a selftest case.
- **W-R1-03.** `sg_out.py` lines 89 to 94. By the nearest producer the folder edge stands for no node inside: each
  table has its own `writes`.

## 3. Curated rows now extracted by the program (`edge.redundant`, the row can go)

Counted on the test build of the final sources (`violations.csv`, code `edge.redundant`): 50 rows.

| block | rows |
|---|---|
| A | 39: `blocks/A/edges.jsonl` 1616 to 1637 (`case_server.py`: `panel_mod()`, `form()`, `sections_mod()`), 1644 to 1646, 1650 (`Remote.meta`), 1651, 1652, 1655 to 1657, 1660 to 1667 (`orchestrate.py`: `imp()`, `secs()`) |
| L | 5: `blocks/L/edges.jsonl` 679 to 683 (`self.remote` in `database/tools/mcp_server.py`) |
| R | 5: `blocks/R/edges.jsonl` 746 to 748, 763, 764 (`self.remote` in `rule/tools/common.py`, `rule/tools/query.py`) |
| W | 1: `blocks/W/edges.jsonl:753` (`orch.imp().card_figures`) |

Line numbers are those of the sources at the time of the test build; the blocks were editing at the same time.

## 4. The deliverables of phase 4

- **The spec**: `sysgraph/sysgraph_spec.md` (master) and `sysgraph/sysgraph_spec.zh.md` (translation), the same
  seven numbered sections: 1 the model (dimensions, kinds, types, universe, scope), 2 who writes what (blocks and
  their source files, what the program extracts, the rules of the curated layer), 3 every invocation of
  `build.py`, `selftest.py`, `query.py` and the outputs, 4 the question table, how a path is asked (`--flow`,
  `--carry`, stations), how the walks read edges, 5 maintenance (after a change of code, of a spec, of a table; how a
  stale evidence, an uncovered file and a new entry point show; candidates, dismissals, signatures), 6 the limits
  (the seven of `review/T.md` plus S119, S122, S124 and no self-loops: 13 items), 7 numbers. The spec states no count
  of the graph; every number in it is a constant named with its file (G11).
- **`MAP.md`**: written by the build (`sg_map.atlas`), at most 200 lines (`LIMIT`), 134 on the test build: blocks
  and sources, kinds and types in use, entry points, the question table, paths. Every number in it is counted by
  the build. Its question table and the spec's are one list (`sg_map.QUESTIONS`, a `mirrors` edge onto spec §4.1);
  the self-test checks that each invocation stands in both spec files.
- **T's sources**: roles `spec`, `spec_translation`, `doc` (MAP.md), `code` (sg_map.py); a curated `translates`;
  18 `specifies` from the spec's sections; `generates` and `writes` onto MAP.md; `reads` of the spec by the
  self-test; `conv:graph-rebuilt-after-change --governs--> repo:.` (charter §7: the house rule that stands for the
  extractors reading every file); quotes of four T edges moved with the changed lines of `build.py`, `sg_cand.py`,
  `sg_base.py`, `selftest.py`. `blocks/T/NOTES.md` is back to 58 lines (S11), its `## Run` lines unchanged.

## 5. Counts and checks

| what | value | source |
|---|---|---|
| selftest | 516 cases, 0 failed | `selftest.py --quiet`, last run |
| `build.py --check --block T` | T: 0 errors, 0 warnings, 0 open candidates, 0 to sign, 0 own disputed, 0 unverified | last run |
| two test builds of the same sources | `nodes=5521 edges=25177 errors=0 warnings=56 open_candidates=0 uncountersigned=7 unverified=0 hash=0af9e717ef12cd07`, twice | `build.py --out` into the scratch folder |
| warnings | 56, none of block T: 50 `edge.redundant` (§3), 6 `sign.gone` of R and W (their own phase-4 removals) | `violations.csv` of that build |

One selftest run in the middle failed once on "the copy of the sources builds twice to the same hash" and passed on
the immediate rerun with nothing changed: the other blocks were editing their sources while the self-test copied
them. Not verified further.

## 6. S70 (the four countersign files)

No block added a source file in this step: no `attrs.missing` on block T; `query.py cut --block T` on the test build:
0 cut edges touch T's nodes.

## 7. Rulings

- S117 says "L writes the two rows". By the key the ruling gives (file, line, section) both citations of line 1456
  have one key, so one row explains both. I built the key as ruled and told L in §1.
- No ruling seems wrong.

## Files read

In full: `fix/BRIEF-4.md`, `review/RULINGS-3.md`, the findings on T (`*_on_T.jsonl`), `blocks/T/NOTES.md`,
`schema/edge_types.csv`, `node_kinds.csv`, `roles.csv`, `blocks.csv`, `dims.csv`. In part: `process/CHARTER.md`
§4, §6 to §12; `process/LEDGER.md` S11 to S13; the tools at the lines changed; `rule/tools/eval.py` 199 to 213;
`agent/tools/orchestrate.py` 295 to 370, 968; `agent/tools/case_server.py` 312 to 320, 784 to 852;
`agent/tools/test_codex.py` 1 to 40, 115 to 128; `agent/tools/orchestrate_codex.py` 14; `database/tools/build.py`
1456; `database/tools/find.py` 55 to 75.

## Unverified

Nothing stated as fact is unverified, apart from the cause of the one selftest failure in §5.

## Seen in the system

Nothing new.

## Schema proposals

None.

## After the audit

Brief: `fix/BRIEF-AUDIT-FIX.md`, part T; findings `audit/AF.jsonl`, `audit/AS.jsonl`, `audit/AC.jsonl`. Log:
`fix/T.jsonl` lines 12 to 19. I checked each finding against the originals; all eight hold and none is disputed.

**Tool changes the others see.**
- `build.py` has a new option, `--try TRY`. It is accepted only together with `--check` or `--out`, and TRY must be a
  folder outside the repository. The plain build refuses it.
- `MAP.md`, column "curated nodes": an environment key or external that several blocks declare now counts for each
  of them. W goes 138 → 158 and L 129 → 130.
- The `unverified` column counts such a node for each block that declares it.
- `query.py cut` and `sample` are unchanged.

| finding | what changed |
|---|---|
| AF-R1-01 | The note on `sg_base.py::git --invokes--> ext:git` now names the exception: `git_ignored` launches `check-ignore` itself (`sg_base.py:95`). |
| AF-R1-02 | The notes on the four `mcp_servers` reads edges now exclude `package.json`, which goes to `npm_scripts` (`sg_cand.py:65`). |
| AS-R1-02 | Spec §5.4 now states the condition, and §6 gains item 14 (the limit). Count from this step's sources: 9,892 quotes stand on 1 line, 171 on 2, 43 on 3. I did not add a warning: 207 curated edges from a symbol quote a line of its file that lies outside the symbol, most of them rightly, so the warning would not single out the silent case. Item 14 says so. |
| AS-R1-03 | Spec §6 item 4 now names `RuleSet` (`rule/tools/eval.py:43`). It says that which method takes which table of the remote is not recorded, and that `Context` has no edge onto the remote. |
| AS-R1-04 | `sg_map.py:75` counts each declaring block, and the MAP intro says so. Same cause found in `sg_out.per_block` (unverified) and fixed there too; spec §3.1 updated. |
| AS-R1-05 | The 10 is now `REASON_MIN` in `sg_base.py:58`, used by `sg_cand.py` (3 places) and `sg_curated.py` (signatures). Spec §5.5 and §7 name it. |
| AS-R1-06 | New `build.py --try TRY`: `sg_base.on_disk` and `tried_files`. Spec §3.1 and a new §5.6 give the procedure and what `--try` cannot show. I tried it once as §5.6 says (see below). |
| AC-R1-03 | S129: spec §6 item 15 names the three files and their keys. |

Both spec languages were changed together.

**The `--try` trial (AS-R1-06).** I copied `agent/tools/sections.py` into a scratch `TRY` folder and changed lines
124 and 125 there.
- `--check --try TRY --block A` reported `evidence.bad` at `blocks/A/edges.jsonl:675` (the quote on line 125, which
  stands on one line only).
- It reported nothing for line 124. That quote also stands on line 193, which shows the limit of AS-R1-02.
- It opened two data candidates.
- `--out DIR --try TRY` followed by `query.py impact … --snapshot DIR` worked.
- `git status agent/` stayed empty.

**T sources.**
- In `edges.jsonl`, 29 evidence quotes follow the changed code (now `path = on_disk(rel, BLOCKS / block / name)`),
  and 5 notes are reworded (the git note and the 4 `mcp_servers` notes).
- New rows:
  - 2 `specifies` edges from §5.6 onto `build.py` and `sg_base.py`;
  - `selftest.py::try_cases --reads--> blocks/T/edges.jsonl`;
  - 2 dismissals: the world's copy of `nodes.jsonl`, and the violation code `source.json`.
- `NOTES.md` "Not modelled" now names the `--try` folder (59 lines).

**Checks.**
- `selftest.py`: 523 cases, 0 failed. Seven cases are new: five for `--try`, one for the MAP count, one for the
  unverified count.
- `build.py --check --block T`: 0 in all six columns.
- Full check: `nodes=5526 edges=25264 errors=0 warnings=0 open_candidates=0 uncountersigned=18 unverified=0`.
- Test build: `MAP.md` has 135 lines.

**Read for this step:**
- In full: the brief, and the eight findings.
- In part: `sg_base.py` 60–100 and 350–390; `sg_cand.py` 55–75 and 655–700; `sg_curated.py` 20–30, 72–115 and
  315–360; `sg_map.py` 60–100; `sg_out.py` 70–100; `build.py`; `sg_universe.py` 1–60 and 110–140; `sg_text.py`
  170–195; `rule/tools/eval.py` 40–43 and 139–140; `apps/web/src/locale.tsx` 23, 52 and 61;
  `apps/web/src/components/RunPanel.tsx` 54 and 92; `apps/web/src/auth.tsx` 48–52; `agent/tools/sections.py`
  120–126 and 193.

**Unverified:** nothing.

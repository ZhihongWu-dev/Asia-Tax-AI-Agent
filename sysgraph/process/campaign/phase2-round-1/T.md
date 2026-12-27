# Campaign phase 2, round 1, worker T

Like R's report, this one is in `phase2-round-1/`. Nothing is committed.

## 1. Graph rows for `sysgraph/README.md`, and countersignatures

- **The README checked against the folder (verified now: yes).** I read `sysgraph/README.md` (N2, untracked) in full and checked each claim:
  - `schema/` holds the seven tables it names: blocks, dims, edge_types, node_kinds, roles, scope and waivers (`ls sysgraph/schema`).
  - `out/` holds the five tables (`OWN_TABLES`, `sg_base.py:36-38`).
  - `blocks/T` holds the files of spec §2.1.
  - The tools and commands it names exist and take the options it gives (`build.py:1-13`, `query.py:1-12`, spec §3.1–§3.3).
  - It says the plain build, which rewrites `out/`, `MAP.md` and `STATUS.md`, is the supervisor's. That agrees with spec §2.1 (S12) and `build.py:4-5`.
  - I found no false claim.
- **New row:** `blocks/T/file_attrs.jsonl:72` for `sysgraph/README.md`, role `doc`, generated false.
- **Requoted:** `blocks/T/edges.jsonl:123`, `sg_text.py::translations --mirrors--> sec:AGENTS.md#conventions`.
  - Its AGENTS.md quote broke because the Conventions line (`AGENTS.md:56`) now names `sysgraph/` as well. I requoted it to the new line.
  - The note now says what changed: the extractor still pairs only `agent/`, `rule/` and `optimization/` (`sg_text.py:554`). The pair under `sysgraph/` stays the curated `translates` edge `blocks/T/edges.jsonl:271`.
  - **For the supervisor:** the extractor could take `sysgraph/` too. That needs a tool change plus spec §2.2 in English and Chinese, so I left it.
- **Countersigned:** three of W's new cut edges, all `confirm`, in `blocks/T/countersign.jsonl:7-9`. Each reason names the lines I opened.
  - `conv:specs-english-master --governs-->` `sysgraph/sysgraph_spec.md` (`fbce79e2436a`) and `sysgraph/sysgraph_spec.zh.md` (`4b3a087d8dea`). Checked against `AGENTS.md:56` and line 3 of each spec.
  - `sec:README.md#taxrora --documents--> dir:sysgraph/` (`db4f3411bebd`). Checked against `README.md:17`, under `# Taxrora`.
- **`query.py cut --block T`** printed "0 cut edges". It reads the published snapshot. The three above showed up only under `build.py --check --cut`.

## 2. Tool docstrings: CHARTER citations pointed to the spec

What changes: comments, docstrings and four printed sentences. No logic changes. `query.py cut` and `sample` print what they printed before.

**Pointed to `sysgraph/sysgraph_spec.md`, where the spec states the same rule:**

| file:line | was | now |
|---|---|---|
| `build.py:1` | CHARTER §6 | spec §3.1 |
| `query.py:1` | CHARTER §6 | spec §3.3 |
| `query.py:29` | §4.1 of the charter (rules of containers) | spec §4.3 |
| `selftest.py:1` | CHARTER §6 | spec §3.2 |
| `selftest.py:1087` | CHARTER §6, G10 | spec §3.4 (MAP.md, `LIMIT`, longest list shortened first) |
| `sg_base.py:1` | CHARTER §4, §6 | spec §1.1, §1.4, §2.1 |
| `sg_base.py:53` | §11 of the charter (closed CLI homes) | spec §1.4, §2.3 (S72; "never a secret, a closed folder") |
| `sg_cand.py:1` | CHARTER §7 | spec §5.5 |
| `sg_curated.py:1` | CHARTER §4.3, §4.4, §5, §6 | spec §1.4, §2.1, §2.3, §5.5 |
| `sg_curated.py:226` | bare §4.1 | spec §4.3 |
| `sg_history.py:1`, `sg_law.py:1`, `sg_python.py:1`, `sg_text.py:1` | CHARTER §7 | spec §2.2 |
| `sg_map.py:1`, `:3`, `:12`, `:14` | CHARTER §6, §9 G10, §9.2 | spec §3.4; §4.1; §3.4, §7; §4.1 |
| `sg_out.py:1`, `:5` | CHARTER §6; bare §4.1, §4.3 | spec §3.4; §1.4, §3.4 |
| `sg_out.py:464-465`, `:497` | CHARTER §8 phase 3, §7, §4.1 | spec §3.4, §2.3, §4.3 |
| `sg_scope.py:1` | CHARTER §4.3 | spec §1.4 |
| `sg_universe.py:1`, `:171` | CHARTER §4.3, §5; §6 of the charter | spec §1.4, §2.1; §2.1 |
| `sg_walk.py:1` | CHARTER §4.1 | spec §4.2, §4.3 |

**Printed text** (MAP.md and STATUS.md):
- `sg_map.py:149`: "question of charter §9.2" is now "of the spec (§4.1)".
- `sg_out.py:440` and `:509`: "charter §4.1" is now "spec §4.3".
- MAP.md is still 133 lines.

**Left on the CHARTER, because the spec does not state the rule:**
- `query.py:235`: CHARTER §7. A mirrors edge names what it mirrors in its attribute `what`, else in its note (`CHARTER.md:384-386`). The spec never mentions `what`.
- `selftest.py:1` and `sg_curated.py:1-2`: the gates G1, G3, G4, G6 and G7 of CHARTER §9. The spec defines no gates; it only uses the codes (§5.4).
- `sg_out.py:490` (printed): "charter §7". The sentence also covers `reads` from a `cmd` and from an agent (`CHARTER.md:379-381`, O7). Spec §2.3 states only the symbol and class cases.
- The selftest docstrings at `selftest.py:761`, `1058`, `1151` and `1416` mention "charter amendment 3" with ruling numbers. They record when a rule came in and cite no section, so I left them.

**Side effects, checked:**
- **Home spec.** The tool files now name the spec at their head, so a bare `§n` in them resolves to the spec. I rewrote every bare or "of the charter" citation in them (listed above), so none lands on a wrong section of the spec.
- **Graph diff.** I ran `build.py --out` into scratch before and after:
  - 35 new mechanical `implements` edges from the tools to `sec:sysgraph/sysgraph_spec.md#…`.
  - "Section citations that name a working paper": was 39 in 15 files, now 3 in 3 files (the three left above).
  - "Section citations that do not resolve": still 1, not in the tools.
- **Requoted:** `blocks/T/edges.jsonl:272`, `sg_map.py --mirrors--> spec §4.1`. Its quote stood on the changed `sg_map.py:14`; the `what` attribute now names spec §4.1.
- **For the supervisor and N3:** the header of `sysgraph/process/CHARTER.md` (lines 3-5) still says §4 to §9 are cited as the specification by the tool docstrings. That is now true only of the three citations left above.

## 3. apps/web labels (N1)

I read `git diff` of the four files and changed none of them, so there is no note for W.
- **Step labels.** `RunPanel.tsx:14` now reads `analysis: "Report draft"`; `zh.ts:45-46` reads "Report draft" → 撰写报告 and "Draft review" → 报告复核.
  - Each English and Chinese pair has the same meaning. 报告复核 is not word for word: the literal form would be 报告草稿复核. It names the same step, the review of the report draft.
  - "Briefing" and 简报 no longer occur in `apps/web/src` (grep).
- **Keys match the host.** The labels are keyed by node id. The host's ids are `intake`, `review_intake`, `run`, `analysis`, `review_draft`, `render` (`apps/api/server.py:55-56`), with the lane `review_legal` (`agent/tools/orchestrate.py:72`). Every one of them has a label (`RunPanel.tsx:10-22`).
  - `apps/api/feed.py` has no step labels, only tool labels (`feed.py:8`).
- **Comments.** `{id}` became `{case_id}` in `ReportPanel.tsx:13` and `workspace.ts:82` and `:102`. That matches the routes the host declares (`server.py:961`, `:1014`).
- **Leads for others (not verified further):**
  - The agent tasks still say "briefing" (`orchestrate.py:60`, "Check the briefing draft"; `:862`, "write the briefing"). That is block A's text.
  - The labels `polish`, `review_final` and `review_final_legal` (`RunPanel.tsx:17-20`) have no producer in `orchestrate.py` or `server.py`. Old case logs read through `server.py:645` may still carry them; I did not check, because `cases/` holds runtime data.
- **`npm run build`** (`tsc -b && vite build`): built, with only the usual warning about a chunk over 500 kB. `dist/` is git-ignored.

## 4. Checks

- `build.py --check --block T --candidates --cut`: T 0 errors, 0 warnings, 0 open candidates, 0 to sign, 0 disputed, 0 unverified.
  - The whole graph at the last check: errors 0, warnings 1, uncountersigned 1 (W has 1 to sign), hash `c5afb4f7aa27a7d2`.
- `selftest.py --quiet`: 533 cases, 0 failed.
- No `__pycache__` under `sysgraph/tools`. The scratch folders `scratchpad/campaign/T/` and `scratchpad/sysgraph/T/` are emptied at the end.

## For OWNER.md

None.

## 5. Follow-ups from the supervisor

**CHARTER header** (`sysgraph/process/CHARTER.md:1-15`). Its middle part now reads:

> For using and maintaining the graph read `sysgraph/sysgraph_spec.md` first; since 2026-12-27 the docstrings of
> `sysgraph/tools/*.py` cite it as their specification. Still cited as current: §7 by the code (`query.py:235`, what a
> `mirrors` edge records; the STATUS.md line printed by `sg_out.py:490`), by the spec (`sysgraph_spec.md:160`, the
> obligations O1 to O14; `:165`, the clauses on `reads` and `writes`) and by the blocks' `NOTES.md` and the notes and
> reasons of their rows; §9 by the code for its gates (`selftest.py:1` G1; `sg_curated.py:1-2` G1, G3, G4, G6, G7) and
> §9.2 by the spec's question table (`sysgraph_spec.md:279`); §5 by `sysgraph/process/campaign/CAMPAIGN.md` §4; §2
> (the two supreme rules) is restated in CAMPAIGN.md §2; in places the blocks' rows and notes also cite §4.1, §5, §6,
> §9.1 or §11. §4, §6 and §8 are no longer cited by the code or the spec, which states the rules that use and
> maintenance need.

The sentence on §3, §10, §11, §12 and §13 is unchanged; the historical sections are still §3, §10, §12 and §13. How I checked:
- `git grep` of `CHARTER.md §` and `charter §` outside `sysgraph/process/` and `database/raw`. The code cites §7 and §9 only, and the spec §7 and §9.2 only.
- In the blocks' `.jsonl` rows: §7 391 times, §6 19, §11 4, §5 3, §4.1 1. In `NOTES.md`: §7 in five blocks and §9.1 in L.
- The published `sysgraph/MAP.md:114` and `STATUS.md:493` and `:607` still print "charter §9.2" and "charter §4.1". The next plain build replaces them with the spec wording.

`HISTORY.md`: one sentence added at the end of the CHARTER row's third column, dated 2026-12-27.

**Step labels of the removed nodes (verified now: yes, kept).**
- **Old logs reach the UI.** `blocks_of` in `apps/api/server.py` takes the node from the name of every `cases/<case>/log/runs/*.jsonl` except `front`. `Conversation.tsx:67` titles each block with `STEP_LABEL[block.node]`.
  - `cases/CASE-20261102-a032c0/log/runs/` holds 13 such logs: polish 6, review_final 5, review_final_legal 2. I listed the names only; no file was opened.
  - The run panel's own steps come from `PIPELINE` only (`steps_of` skips other nodes).
- **Change.** In `RunPanel.tsx`, `review_legal` moved up to line 16, and a comment at line 17 says why the three labels below it (lines 18-20) are kept. The zh strings are unchanged. W has the change note.
- **REGISTER.** The Kept row for these labels already existed (`sysgraph/process/cleanup/REGISTER.md:60`). I made its count precise: it said "26 logs", which counts the 13 `.err` files that the host does not read. I also added the re-check.
- **Lead for A/W (not verified further).** Such an old block gets the agent `program`, because `NODE_AGENT` and `LANE_AGENT` have no entry for these nodes. It is then titled "Optimizer · Polish and PDF".
- **Checks.** `npm run build` passes (tsc and vite). `build.py --check --block T --candidates --cut`: T 0 in every column. Whole graph: errors 0, 1 uncountersigned (W's), hash `8ec96434ea7138f0`.

**Agent label `polish`, at W's request (verified first).**
- **W's change.** `apps/api/server.py:57` now has `OLD_NODE_AGENT`: `polish` maps to `polish`, and `review_final` and `review_final_legal` map to `review`. Line 646 uses it after `NODE_AGENT` and `LANE_AGENT`. This matches `git show 6b07c54^:agent/tools/orchestrate.py`: `NODE_AGENT` (line 54) and `LANES` (line 75).
- **Why the label is needed.** `AGENT_LABEL` had no `polish` key, so an old block would be titled "polish · Polish and PDF".
- **Change.** `RunPanel.tsx` `AGENT_LABEL` gains `polish: "Polish agent"` with a comment. `zh.ts` gains `"Polish agent": "润色 Agent"`, the string it had before `9b33b6e` removed it.
- **REGISTER.** P7 is marked "Restored the same day", and the Kept row of the step labels names the agent label too.
- **Checks.** `npm run build` passes; T 0 in every column.

## 6. Tool fix: `query.py cut` and a snapshot older than the sources

**The condition, checked first: `query.py cut` did not omit stale signatures.**
- `sg_curated.one_signature` records a stale signature as verdict `stale`. `cut_edges` then gives the edge the state `unsigned`, and `owing` names the signer.
- `query.py cut` lists those rows and marks them "(signed before the edge changed: sign anew)".
- Tried: a test build with `--try` in which one of T's signatures had a wrong sig. `query.py cut --block T --snapshot DIR` listed it, and `--jsonl` gave the row with the present sig.
- **The real cause.** `query.py` reads the published snapshot, `sysgraph/out/`, and only the plain build rewrites it. `sysgraph/out/cut.csv` dates from 14:45 (5542 nodes) while the working tree has 5578. So during a round `cut` misses every signature added, removed or gone stale since then. That is what happened to me (W's three new edges) and to R (its stale ones).

**The change** (what `cut` prints on stdout is unchanged):
- `query.py:660` `outdated(g)`: the newest `sysgraph/blocks/*/*.jsonl` or `sysgraph/schema/*.csv` that changed after the snapshot's `cut.csv` was written, or None. `shown_path` prints paths relative to the repository.
- `query.py:640` `cut`: when a source is newer, it prints one note on stderr, so `--jsonl` output stays clean rows. Example:
  `note: sysgraph/out was written before sysgraph/blocks/R/countersign.jsonl changed: signatures added, removed or gone stale since then are not in this list. The current list: python sysgraph/tools/build.py --check --block T --cut, or build.py --out DIR and this query with --snapshot DIR`
- `query.py` now imports `sg_base` as a module, so that it reads the paths the self-test points elsewhere.

**Spec** (English and Chinese together):
- §3.3: `cut` also lists stale signatures, and gives the stderr note.
- §5.5: a stale row is listed by `cut` again; between two plain builds, the current list is `build.py --check --block B --cut`, or `cut` on a test build.
- STATUS.md and MAP.md needed no change: neither describes `cut`.

**Self-test:** `cut_queries` at `selftest.py:1152` adds 4 cases.
- On the self-test world:
  - `cut` lists the stale signature (`ghost_tool --writes-->`) with the present sig and "sign anew", and prints no note;
  - `--jsonl` gives its row with the present sig.
- With the snapshot's `cut.csv` aged by `os.utime` (and restored afterwards):
  - the note is on stderr and names `build.py --check --block W --cut`;
  - stdout of `--jsonl` holds only rows.
- I checked that the cases can fail: with stale rows filtered out of `cut`, 2 cases failed; then I restored the code.
- `selftest.py --quiet`: 537 cases (533 + 4), 0 failed.

**Graph:**
- Three `reads` edges from `sym:sysgraph/tools/query.py::outdated` (`edges.jsonl:286-288`), each noted as taking only the stat:
  - onto `file:sysgraph/out/cut.csv`;
  - onto `dir:sysgraph/blocks/`;
  - onto `dir:sysgraph/schema/`.
- One dismissal (`dismissed.jsonl:24`): `data:sysgraph/tools/selftest.py:cut.csv` is the scratch snapshot's file.
- `build.py --check --block T --candidates --cut`: T 0 in every column. Whole graph: errors 0, warnings 0, open candidates 0, uncountersigned 0.

**Left as it is:**
- `query.py candidates` reads the snapshot in the same way, but I gave it no note.
- `blocks/T/NOTES.md:57` still names `query.py cut` as the way to find what a block owes; that remains true with the note.
- The scratch folder is empty.

> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Builder A, round 1, step 2b: closing round (S102, S103)". It records the state of the graph and the repository on
> 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder A, round 1, step 2b: closing round (S102, S103)

2026-12-25. Repository `Asia-Tax-AI-Agent`, branch `ui-shell`, HEAD `6231c76` (`git rev-parse`, 17:30); `git status --short`
shows `?? sysgraph/` only. Read first, to the end: `RULINGS-2b-close.md` (16:27); then the rows S85, S102 and S103 of
`LEDGER.md` and §4.3, §7, §10 to §12 of the charter. I wrote in `sysgraph/blocks/A/nodes.jsonl`, `edges.jsonl`, `NOTES.md` and
this file, nowhere else. `A.md` and `A-2b.md` of this folder stand as they are. Nothing is countersigned, nothing is marked
`unverified`, and every line of code or spec named below was opened again today before this report was written.

**Last check** (17:30, and the same line again at 17:33 with my scratch folder empty; `python sysgraph/tools/build.py --check
--block A --candidates`):

```
block   errors warnings open_candidates cut_to_sign unverified
A            0        0               0         214          0
nodes=5448 edges=24867 errors=0 warnings=0 open_candidates=0 uncountersigned=867 unverified=0 hash=ed7466b7d8c8fa0c
```

## 1. Counts

**The sources.** Rows of the files in `sysgraph/blocks/A/`, read with a JSON reader. "Before" is the state handed back with
`A-2b.md`; I kept copies of it in my scratch folder during the round and compared against them.

| File | before | after | What |
|---|---|---|---|
| `nodes.jsonl` | 238 | 242 | 4 `pat` added (75 → 79); 2 `pat` changed in place (the attribute `prev_copy`) |
| `edges.jsonl` | 1,866 | 1,905 | 39 added; none removed, none changed |
| `dismissed.jsonl` | 86 | 86 | |
| `file_attrs.jsonl` | 72 | 72 | |
| `NOTES.md` | 60 lines | 60 lines | the figures, the sentence on the copies, the line on phase 3 |

| The 39 edges | `writes` | `reads` | `governs` | `specifies` | Sum |
|---|---|---|---|---|---|
| S102, the copies (§2) | 7 | 3 | 4 | 3 | 17 |
| S103, §9.6 and §9.8 of the spec (§3) | | | | 19 | 19 |
| Met on the way (§4) | | 2 | | 1 | 3 |
| Sum | 7 | 5 | 4 | 23 | 39 |
| Block A, before → after | 209 → 216 | 476 → 481 | 103 → 107 | 249 → 272 | 1,866 → 1,905 |

`specifies` that start at a section: 235 → 258; from `#9.6` 0 → 8, from `#9.8` 0 → 11. Of the 32 sections of the orchestration
spec, 8 have no such edge now: 1, 7, 9, 9.1, 9.2, 9.11, 9.13 and the title (test build of 17:31).

**In the graph.** The totals of a check move while the others work (T's tools and notes are files of the universe), so the
part of this round is measured by exchange: at 17:21 my two files were replaced for five seconds by their copies of the end of
step 2b, everything else as it stood, and the same check was run on both states.

| Block A as at | nodes | edges | errors | warnings | open candidates | uncountersigned | of them W to sign |
|---|---|---|---|---|---|---|---|
| the end of step 2b | 5,444 | 24,804 | 0 | 0 | 0 | 865 | 94 |
| the end of this round | 5,448 | 24,847 | 0 | 0 | 0 | 867 | 96 |

The round adds 4 nodes, 43 edges (the 39, and the 4 `contains` by which the program hangs the new patterns under their
folders) and 2 cut rows. The same exchange at 17:07 gave the same counts. The last check, at 17:30, reads 20 edges more
(24,867) with my files unchanged, byte for byte, since 17:21: the files of the universe that changed in between are
`blocks/T/NOTES.md` (17:21), `blocks/L/edges.jsonl` (17:22) and `blocks/L/NOTES.md` (17:29). For reference: my last line of
step 2b read `nodes=5440 edges=24778` (`A-2b.md` line 62); the rest of the difference is the others' work.

**New cut edges: 2, W signs both** (test builds of 17:19 and 17:31 in my scratch folder, the second with the hash of the last
check; `cut.csv`, state `unsigned`):

| sig | Edge |
|---|---|
| `24a8a0cfbc20` | `sec:agent/orchestration_cli_spec.md#9.8 --specifies--> sym:apps/api/server.py::settle` |
| `f77ba4f6ce36` | `sec:agent/orchestration_cli_spec.md#9.8 --specifies--> sym:apps/api/server.py::relay` |

On both builds: 867 cut rows, all unsigned. Written by A: 266, for R 174, W 50, L 42 (264 at the end of step 2b, with W 48).
Waiting for A: 214, written by W 181, R 16, L 13, T 4 (unchanged).

## 2. S102: the `.prev` copies

**The ruling's facts, checked first.** `git grep -n -F '.prev'` over `agent/tools apps/api export optimization/tools rule/tools
database/tools apps/web/src`: a copy is made at the five lines the ruling names and nowhere else: `agent/tools/case_server.py:487`
(`Case.write_with_prev`), `orchestrate.py:666` (`lane_prepare`), `panel.py:64` (`write_if_changed`) and `:876` (`write_block`),
`sections.py:743` (`assemble`). Three lines test that a copy lies there and put the answer into the tool's reply
(`case_server.py:629, 994, 1039`); `access.py:70-71` refuses the read to every identity; `read_core.py:235` leaves the copies out
of the reader's map; `test_case_server.py:82` checks the behaviour through the tool `write_intake` (the existing `tests` edge
onto that tool carries it). No block had a node for a copy (`grep -c -F '.prev'` over the five `nodes.jsonl`: now A 4, the
others 0; my copy of the end of step 2b: 0).

**Four patterns for the ruling's "a pattern".** A pattern id is a path with placeholders, one per kind of artefact, and the
program hangs it under the nearest folder pattern that prefixes its path (charter §4.3). The copies lie beside their files in
four folders, so one id would name a place where none of them lies; the block keeps one pattern per folder for the same kind of
file already (the packs `intake/index/pack/<node>.md` and `report/<run>/pack/<node>.md`).

| Pattern | Copies of | The program hangs it under |
|---|---|---|
| `pat:cases/<case>/intake/<name>.<ext>.prev` | facts.json, sources.json, answers.json, notes.md, constraints.json, handoff.md, review_intake.md | `pat:cases/<case>/` |
| `pat:cases/<case>/report/<run>/<name>.<ext>.prev` | briefing.md, briefing.sources.json, panel.json, the four checklists; the polished pair when the old polish tools write it | `pat:cases/<case>/report/<run>/` |
| `pat:cases/<case>/report/<run>/blocks/<name>.<ext>.prev` | strategy.md, plan.json, points.json (`panel.py:26`) | `pat:cases/<case>/report/<run>/` |
| `pat:cases/<case>/report/<run>/sections/<name>.md.prev` | the parts of a draft built from parts (off by default) | `pat:cases/<case>/report/<run>/sections/` |

Evidence of each node: the line that makes the copy, the line that builds the path of the file, `access.py:70`. The attribute
`prev_copy` stood on 15 patterns of files that get a copy. It is now set on the two polished patterns as well, with the value
`old polish tools only`: today's writer of that pair, `Case.client_copy`, keeps no copy (`case_server.py:1055-1057`); only
`write_polished` and `edit_polished` do (lines 1038, 786 with 765).

**The 17 edges.**

- **7 `writes`** at the body that names the copy (clause 1; under S80 the path a caller builds names the file, not its copy):
  `Case.write_with_prev` onto the intake, report and part copies (three edges; its nine call sites are lines 623, 765, 908, 935,
  993, 1038, 1140, 1208, 1268, and each note names the callers and their files); `lane_prepare` onto the report copy
  (`review_legal.md`, line 666); `panel.write_if_changed` onto the report copy (line 64; its one caller `panel.build` hands it
  briefing.md, briefing.sources.json and panel.json, lines 1001, 1002, 1005); `panel.write_block` onto the block copy (line
  876); `sections.assemble` onto the report copy (line 743, the sectioned path).
- **3 `reads`**, a test of presence and no more (S85; each note opens with these words): `Case.write_intake` onto the intake
  copy (line 629), `Case.write_report` (line 994) and `Case.write_polished` (line 1039) onto the report copy.
- **4 `governs`** from `conv:case-read-allowlist` onto each pattern: `agent/case_mcp_spec.md:191` names "`.prev` files" among
  what no identity reads, and the test stands before every permission (`access.py:70-71`).
- **3 `specifies`** from `sec:agent/case_mcp_spec.md#3`: onto `Case.write_with_prev` (line 72: "Write" = the whole file is
  overwritten and the previous version is kept as `<file>.prev`), onto the intake copy (lines 59, 63) and onto the report copy
  (lines 64, 66). No spec names the copies of the blocks and of the parts, nor those of review_legal.md, review_final_legal.md
  and panel.json (`git grep -F '.prev'` over `agent/*.md` and `.codex/README.md`: `case_mcp_spec.md` lines 13, 59, 63 to 66, 72,
  94, 191); the two patterns of blocks and parts have no `specifies`.

Asked on the test build of 17:19: `path --flow` finds the tool `write_intake` → `Case.write_intake` → `Case.write_with_prev`
→ the intake copy (3 steps), the tool `write_block` → the block copy (3), `flow:orchestrate.review_draft` → the legal lane →
`lane_prepare` → the report copy (3). `brief` of the intake copy shows its writer, the presence test, the house rule and the
section; the places printed for the two code edges lie inside their source symbols (lines 487 and 629).

## 3. S103: §9.6 and §9.8 of `agent/orchestration_cli_spec.md`, row by row

Both sections are tables: five rows (lines 294 to 298) and seven (lines 311 to 317). Every edge quotes the row's line first
and at least one line of the code after it; the note names the further lines. Where a row is older than the code (a whole
draft against the three blocks since §17; "the hook" against `access.py`; one clause without a counterpart), the note says so.

**§9.6, "Each step in a revised edition": 8 edges.**

| Line, row | Edge onto | Code lines (the quoted ones first) |
|---|---|---|
| 294 `review_intake` | none (below) | |
| 295 `analysis`, 296 `review_draft`: the mode's task and the way out | `orchestrate.py::agent_node` | 781, 858; 62-71, 781-782, 858-861 |
| 295, 296: the fallback `REWRITE: full` | `orchestrate.py::asked_full` | 695, 82; 698-702 |
| 295, 296: the entry condition | `orchestrate.py::mode_of` | 691; 687-691 |
| 295: names kept | `sections.py::name_structures` | 123, 148; 143-144 |
| 295: what is carried over | `panel.py::copy_baseline` | 1219; 1220-1229 |
| 295: the same on the sectioned path (off by default) | `orchestrate.py::sectioned_analysis` | 328, 330; 327-333, 358-359 |
| 295: the same on the sectioned path | `sections.py::carry` | 654; 656-679 |
| 296: the program's part of the check | `case_server.py::Case.report_check` | 1610, 1614; 1598-1600, 1605-1614, 1615-1629 |
| 297 `polish` | none (below) | |
| 298 `review_final` | none (below) | |

**§9.8, "Ledger and files": 11 edges.**

| Line, row | Edge onto | Code lines (the quoted ones first) |
|---|---|---|
| 311 `rounds.json`, per round | none (below) | |
| 312 Intake snapshot | none (below) | |
| 313 Preview directory | none (below) | |
| 314 Sources table (`kind: name`) | `impact.py::names` | 81, 142; 82-89, 165 |
| 314 | `sections.py::baseline_names` | 106; 109-117, 340 |
| 314 | `panel.py::sources` | 1017; 1016-1017 |
| 314, the sectioned path | `sections.py::assemble` | 734; 730-735 |
| 314 | `case_server.py::Case.write_report` | 986; 986-987 |
| 315 Read guard hook | `access.py::denied` | 119, 121; 117-121 |
| 315, its condition `mode = revise` | `access.py::baseline_of` | 38; 33-38 |
| 316 Stop reasons (`no_change`) | `orchestrate.py::optimizer_run` | 587, 583; 581-587 |
| 316 | `apps/api/server.py::settle` (cut, W) | 411; 411-412 |
| 316 | `apps/api/server.py::relay` (cut, W) | 71, 330; 328-332, 344 |
| 317 Task text | `orchestrate.py::agent_node` | 782, 63; 62-71, 781-782 |

**The six rows without an edge**, and what covers the code that does the work instead:

- **294, `review_intake`**: the row names `log/intake_changes.md`, which no code writes (`git grep -F intake_changes` over
  `agent apps/api export optimization/tools rule/tools database/tools`: the row and its translation only). The code writes
  `log/review_changes-review_intake.md` (`orchestrate.py:471`), which `sec:…#6` specifies (line 173). See §5, point 3.
- **297 `polish`, 298 `review_final`**: steps that §13 removed (line 414; the row `Graph`, line 420: "the `polish`,
  `review_final` and `review_final_legal` nodes are gone").
- **311, `rounds.json` per round**: the four values are not in the ledger. `impact.impact` writes `baseline_run`, `spec_sha`,
  `level` and `revise_chain` into `report/<run>/impact.json` (`impact.py:275, 303, 280`), as §9.12a says of itself (line 361).
  Covered by the existing `sec:…#9.12a → pat:…/report/<run>/impact.json` and `sec:…#9.5 → impact.py::impact`.
- **312, Intake snapshot**: the row has the case service copy the intake files to `intake/reviewed/round-N/`; no code writes
  that folder. The orchestrator's `keep_reviewed` writes `log/reviewed/review_intake/` after the review
  (`orchestrate.py:424-435, 856-857`), as §9.12a line 362 says. Covered by the existing `sec:…#9.12a →
  pat:…/log/reviewed/<node>/`.
- **313, Preview directory**: the row names `intake/preview/<run_id>/`; no code writes it. The preview's products lie in
  `intake/products/<run>/` (`orchestrate.py:1019-1025`), as §9.12a line 359 says. Covered by the new edge of §4.

(`git grep -F` for `intake/reviewed` and `intake/preview` over the same paths: lines of the spec and its translation only.)

## 4. Met on the way: 3 edges

1. `Case.edit_report --reads--> pat:…/report/<run>/briefing.md` and `Case.edit_polished --reads--> pat:…/briefing.polished.md`.
   Clause 1, the path handed to a helper: `Case.apply_edits` reads the text (`case_server.py:756`), replaces each old sentence
   (759-764) and writes the result back (765); the two tools hand it the path (778, 786). Step 2b had written the `writes`
   only. I saw it when I listed, for each body that hands a file to the copying helper, what it reads and what it writes: a
   miss of mine, not a new reading of the criterion.
2. `sec:agent/orchestration_cli_spec.md#9.12a --specifies--> sym:agent/tools/orchestrate.py::preview` (spec lines 359 and 363;
   code lines 1006, 1018). The row that corrects the preview directory of §9.8, and the row on when a card is made, three of
   whose tests stand in this function (1007-1008, 1009-1011, 1015-1018). `orchestrate.preview` had no `specifies` before.

## 5. What I could not settle

Each is a line I drew; the rows that would change are named.

1. **The read of the file that is copied.** The content of a copy comes from the file beside it, and the graph has no `reads`
   for that. My rule of step 2b (`A-2b.md` §2.1, point 5) counts an access that only serves the write of the same file (a
   backup copy, a write-if-absent test, the stat of a file just written) as part of the write; S85 confirmed the point and
   S102 changes it for the write of the copy. I wrote no `reads` on that ground alone. If the source of a copy is to be an
   edge, it is 17 pairs of body and file that have none for another reason: `Case.write_intake` 6, `Case.write_review` 5
   (review_intake.md and the four checklists), `panel.build` 3 (through `write_if_changed`, which also compares the present
   text with the new one, `panel.py:61`), `panel.write_block` 1, `sections.assemble` 2. The other bodies hold a `reads` onto
   the file already (`write_report`, `write_polished`, `apply_replacements`, `autofix_draft`, `write_section`, `edit_section`,
   `lane_prepare`, and now `edit_report`, `edit_polished`).
2. **A walk through the shared helper over-reaches.** `Case.write_with_prev` holds the copies of all its nine callers, so
   `path --flow` finds 3 steps from the tool `write_intake` to the report copy, which that tool never writes. S102 puts the
   edge at the body that makes the copy; the callers' edges onto the files themselves are exact.
3. **Row 294 leaves the light intake review without a section-level `specifies`.** `orchestrate.light_intake` and
   `impact.intake_light` (`orchestrate.py:461-473`, `impact.py:360-377`, the task text at `orchestrate.py:794-797`) do what the
   row describes, with another file name and another bound (Seen, 3), and no other section describes them. The file they
   write and the snapshot they read are covered (§3). If the ruling's exclusion is meant for the file name and not for the
   whole row, two edges from `#9.6` onto the two functions close it.
4. **The four `governs`** repeat what the folder gives: the allowlist governs `pat:cases/<case>/` and so everything inside.
   They are there because `brief` of a copy lists the folder's seven readers "[through pat:cases/<case>/]" (the Codex file
   server and the reader) and nothing else on the page says that those refuse the copy. Four rows remove them.
5. **Reachability.** The 19 edges of S103 say what the code does, not that a case gets there: `impact.baseline` finds a
   delivered edition by `review_final.md` (`impact.py:71`), which no node writes since 2026-11-06 (`construct/A.md`, Seen, 1;
   read again today: `git grep review_final` over `agent/tools apps/api`, `orchestrate.py:56-72`). Revise mode, the stop of
   line 587, the light intake review, the preview card and the baseline reads start from it.
6. **S97, on my block.** On both test builds 756 of the 760 curated `reads`, `writes`, `calls` and `uses` of block A that start
   at a symbol print a line inside it (a symbol taken from its first line to the line before the next symbol of the file that
   is not nested in it). The four others have their first quote on the line that names the file, outside the symbol, and
   their second inside: `doc_parse.parse → intake/documents/<name>` (`read_index.py:512`), `pack.outline_section →
   briefing.md` (`pack.py:75`), `impact.spec_sha →` the two agent specs (`impact.py:11`). Not touched (S97: no block changes a
   quote).

## 6. Originals read, commands run, disclosures

- **Read today, the lines named in this report**: `agent/tools/access.py`, `agent/tools/guard_hook.py`,
  `.claude/settings.json` and `agent/tools/codex_files.py` in full; in part `agent/tools/case_server.py` (482-488, 538-566,
  616-630, 750-790, 896-937, 964-996, 1028-1058, 1118-1146, 1176-1212, 1262-1269, 1586-1630), `orchestrate.py` (54-104,
  316-364, 416-474, 569-598, 639-672, 683-763, 769-872, 1003-1026), `panel.py` (56-66, 864-904, 994-1022, 1196-1202,
  1216-1232), `sections.py` (104-150, 336-342, 652-680, 704-708, 728-748), `impact.py` (9-28, 62-96, 132-145, 163-166,
  267-310, 340-378), `pack.py` (16-27, 73-76, 94-106), `doc_parse.py` (164-176), `test_case_server.py` (76-84),
  `apps/api/server.py` (64-72, 322-346, 400-414, 826-840; W's file), `agent/orchestration_cli_spec.md` (169-176, 286-320,
  350-364, 414-432), `agent/case_mcp_spec.md` (52-85, 186-193); by `git grep` single lines of `read_core.py`,
  `make_agents.py`, `agent/harness.json`; the tool lists of `.claude/agents.json`.
- **Run**: read-only `git` commands; `git grep` with explicit paths (those named above); `build.py --check --block A
  --candidates`; `build.py --out` into my scratch folder; `query.py --snapshot` (`brief`, `path --flow`) on that build; my own
  scripts, which read the sources and check each quote the way the build does (a substring of one line, 10 to 240 characters,
  on at most 3 lines of the file).
- **Disclosed**: plain `grep` on files under `sysgraph/` (my reports, the rulings, the ledger, the blocks' `nodes.jsonl`) and
  on `agent/harness.json`; `find sysgraph -newermt` three times, on file times. My two source files held the state of the
  end of step 2b for seconds five times (16:58, 17:02, 17:06, 17:07, 17:21: three exchanges to measure, two while my script
  rebuilt the new files) and were restored and compared byte for byte each time; their time stamps read 17:21 for that
  reason. One `git grep` ran over `apps/web/src` (its hits are `.preventDefault` and `.previous`). I read my own session
  record to count those exchanges.
- **Not opened**: `cases/`, `.env`, `key.md`, `.codex/runtime/`, `.codex/claude-runtime/`. Nothing of the system was run; no MCP
  tool, agent type or skill of the session was used. My scratch folder is empty.

## Seen in the system

By reading only; nothing was run to confirm. Items 2 to 5 are the spec against the code, in the two sections of S103; item 6
is code against its own docstring.

1. **On the Claude Code path a search inside a case is tested at its starting folder only.** `agent/tools/guard_hook.py` runs
   before a call (`.claude/settings.json`, `PreToolUse`): it sees the input and allows or denies. For `Grep` and `Glob` it
   refuses a search without a path, at the cases root or at a case folder (lines 65-74, as `agent/case_mcp_spec.md:74` says) and
   then asks `access.denied` about the one path the search starts from (line 83). `access.denied` lets the first folders of a
   case pass: `intake` (`access.py:74-75`), `notes` (98-99), `report` (114-115), and `log` for review (141-142). A search that
   starts at `cases/<case>/notes` is therefore allowed, and below it lie files the same rule set refuses when asked one by
   one: other agents' notebooks and earlier rounds (100-108); under `report`, earlier runs (117-121) and the `.prev` copies
   (70-71); under `intake`, earlier runs' products (91-92) and `withdrawn/` (80-81). The hook's own docstring gives this as the
   reason for refusing a search at the case folder ("it would sweep other agents' notes", line 9), and its message asks for
   "one sub-folder of the case" (line 74). The comment at `access.py:65` ("a listing shows only what may be read") holds for
   the Codex file server, which tests every file it lists or searches (`codex_files.py:52-58, 66-69`), and for the reader's
   map (`read_core.py:235`). Scope: the Claude Code executor (`make_agents.py:20` gives every agent Read, Glob and Grep);
   `agent/harness.json:2` makes Codex the default. On that path the front agent also has `Bash` (`.claude/agents.json`), which
   the hook's matcher does not name. What the host's search returns inside an allowed folder is not in this repository:
   unverified here.
2. **§9.6, line 296**: "which does not count as an ordinary revision" has no counterpart. A full rewrite that the draft
   review asks for raises the round's revision like any return (`orchestrate.py:862-864`, `case_server.py:544`) and counts
   towards the node limit (`orchestrate.py:761, 742-743`).
3. **§9.6, line 294**: "at most 10 changed leaves"; the code allows a light intake review up to 40 changed lines of a diff of
   the five files (`impact.py:13, 370-376`). The file name of the same row is in `A-2b.md` (Seen, 6).
4. **§9.8, line 315**: the row gives the analysis agent the baseline's draft and sources table and the polish agent its
   polished report; `access.py:119` gives all three files to the analysis and the polish identity alike.
5. **§9.8, line 316**: "and gives the points of the preview card": the message of the front turn after `no_change` carries the
   stop, its detail and the status (`apps/api/server.py:328-332`); a card is relayed by `card_turn` after a feedback turn
   (lines 835-838).
6. **`panel.copy_baseline`** speaks of a revised edition (`panel.py:1219`); `pack.build` calls it whenever an earlier
   delivered edition of another run exists (`pack.py:100-104`), also when `impact.json` says `full`, and `panel.build` (line
   105) then assembles a draft from the copied blocks (`panel.py:994-1003`), while the task of a full rewrite
   (`orchestrate.py:58-59`) does not mention them. Not reached today (§5, point 5).
7. **The light intake review tests the documents by their names** (`agent/tools/impact.py:365-367`): added with S108; it
   stands in the section "After S108" at the end of this file.

## Schema proposals

None.

## After S108

2026-12-25, after the report above was handed in. Ruling S108 (`RULINGS-2b-close-2.md`, set 6; read to the end twice, the
second time after my check of 17:43 and before anything was written) gives me two edges and a line for a note; S105 to S107
confirm or rule the rest of §5. HEAD `6231c76`, branch `ui-shell`, `git status --short`: `?? sysgraph/`. I wrote in
`sysgraph/blocks/A/edges.jsonl`, `NOTES.md` and this file, nowhere else. Nothing is countersigned, nothing is marked
`unverified`. The sections above stand as the record of their time; what this one replaces in them is listed below.

**Last check** (18:05, and the same line again at 18:06 with my scratch folder empty; `python sysgraph/tools/build.py --check
--block A --candidates`):

```
block   errors warnings open_candidates cut_to_sign unverified
A            0        0               0         216          0
nodes=5448 edges=24911 errors=0 warnings=0 open_candidates=0 uncountersigned=869 unverified=0 hash=8a1f23b20d71892c
```

**The ruling against the originals**, checked before anything was written. All of it holds.

- **The row.** Line 294 of `agent/orchestration_cli_spec.md`, row `review_intake` of §9.6: "Checks only the changes since the
  last `RUNNABLE`. The program compares with the snapshot (§9.8), writes `log/intake_changes.md`, and each change is checked
  against the documents and the client's words"; entry condition "A snapshot exists, no new documents, at most 10 changed
  leaves"; fallback "Otherwise a full check".
- **The code does it.** `agent/tools/orchestrate.py:461-473` (`light_intake`), `agent/tools/impact.py:360-377`
  (`intake_light`), the task text at `orchestrate.py:794-797`; the file name at `orchestrate.py:471`, the bound at
  `impact.py:13` and `:375`.
- **No `specifies` reached either function.** On the test build of 17:58 the edges onto the two are the two `contains`, the
  mechanical `agent_node --calls--> light_intake`, my `light_intake --calls--> intake_light` (`dynamic=yes`) and the two new
  ones.
- **No other section states what the two functions do.** `git grep -n -i` over the spec for `light`, `intake_changes`,
  `review_changes`, `changed leaves`, `documents.txt` and `reviewed/` finds, beside §9.6: line 173 (§6: the re-check inside
  one round, which is `changes_since_review`; its file has the edge from `#6`), line 229 (§9.3: the flow chart names the step
  "review_intake (light / full)"), line 312 (§9.8: the row that §9.12a replaces), line 346 (§9.11: a time estimate), line 362
  (§9.12a: where the snapshot lies; the edge from `#9.12a` onto the pattern) and line 408 (§12: the scope of the re-check
  inside one round).
- **Three differences beside the two that the ruling names** (the file name, the bound). They come from reading the two
  functions to the end, they are said in the notes of the edges, and they change nothing of the ruling:
  1. the place of the snapshot: the row points to §9.8, whose row 312 has `intake/reviewed/round-N/`; the code reads
     `log/reviewed/review_intake/` (`orchestrate.py:463`), as §9.12a says (line 362);
  2. the documents: the code compares the names in `intake/documents/` with the list `documents.txt` of the snapshot
     (`impact.py:365-368`), so a removed document ends the light check as a new one does, and a document replaced under its
     name does not (Seen, item 7, below);
  3. two conditions that the row's entry condition does not name (`orchestrate.py:465`): the snapshot is of another round than
     the current one (inside a round the re-check of §6 comes first, lines 790-793), and `impact.baseline` finds a delivered
     edition of an earlier round (`impact.py:64-73`).

**The two edges.** Each has the row's line first and the code's lines after it; the build prints line 294 of the spec as the
place of both. `attrs` is empty and `status` is `verified`, as everywhere in my file. Every quote stands on exactly one line
of its file.

1. `sec:agent/orchestration_cli_spec.md#9.6 --specifies--> sym:agent/tools/orchestrate.py::light_intake`
   - `agent/orchestration_cli_spec.md:294`: "Checks only the changes since the last `RUNNABLE`. The program compares with the
     snapshot (§9.8), writes `log/intake_changes.md`"
   - `agent/tools/orchestrate.py:462`: `"""The change file for a light intake review: the snapshot of an earlier round's
     passed review exists and little changed."""`
   - `agent/tools/orchestrate.py:471`: `target = CASES / case_id / "log" / "review_changes-review_intake.md"`
   - The note, in short: the program's part of the row. The function needs the snapshot that `keep_reviewed` makes after an
     intake review (lines 424-435, 856-857), of another round, and a delivered edition (all three in line 465); it has
     `impact.intake_light` compare (467), writes the change file (471-472) and returns its path for the task (794-797);
     otherwise None and a full review (466, 468-470). Where the code differs: the row's `log/intake_changes.md` is named by no
     code (`git grep` over `agent apps/api apps/web/src export optimization rule .claude .codex`: the row and its translation
     only); the place of the snapshot; the two conditions the row does not name.
2. `sec:agent/orchestration_cli_spec.md#9.6 --specifies--> sym:agent/tools/impact.py::intake_light`
   - `agent/orchestration_cli_spec.md:294`: "A snapshot exists, no new documents, at most 10 changed leaves | Otherwise a full
     check"
   - `agent/tools/impact.py:361`: `"""Whether the intake review may check only the changes since the last RUNNABLE of an
     earlier round, and the diff text."""`
   - `agent/tools/impact.py:367`: `if docs_then is None or docs_now != docs_then:`
   - `agent/tools/impact.py:375`: `if changed > LIGHT_LINES_MAX:`
   - `agent/tools/impact.py:13`: `LIGHT_LINES_MAX = 40`
   - The note, in short: the row's entry condition and its fallback. The names in `intake/documents/` must equal
     `documents.txt` of the snapshot (365-368); the five intake files are compared with their copies line by line (370-373);
     more than 40 changed lines end it (374-376); in both cases the caller has a full review (`orchestrate.py:468-470`). Where
     the code differs: 40 changed lines of a line diff against "at most 10 changed leaves"; the documents are compared by
     name, so a removed one ends the light check too and one replaced under its name does not (`case_server.py:640-648`).

**The changed edge**: `sec:agent/orchestration_cli_spec.md#9.6 --specifies--> sym:agent/tools/orchestrate.py::agent_node`. Its
note spoke of the rows `analysis` and `review_draft` and did not name lines 794 to 797. It now begins: "Rows `review_intake`,
`analysis` and `review_draft`. Row `review_intake`: the intake review has no revise mode (line 780); on its first check in a
round (changes_since_review gives nothing, lines 790-793), when light_intake gives a change file, the task gets the sentence
of lines 794-797: the round adds client feedback to a package passed in an earlier round, the file holds every change since
then, and the changes are to be checked against the documents and the client's words in dialogue.md." The rest of the note is
as it was, but for "The row `analysis` speaks of a whole draft" where it said "The row speaks". Three quotes follow the four
it had, so the place the build prints stays line 295:

- `agent/orchestration_cli_spec.md:294`: "each change is checked against the documents and the client's words"
- `agent/tools/orchestrate.py:796`: `task += (" This round adds client feedback to a package you passed in an earlier round:
  %s holds every change since then. Check those changes "`
- `agent/tools/orchestrate.py:797`: `"against the documents and the client's words in dialogue.md, and that they do not
  contradict the rest; do not re-check what has not changed." % light)`

**Counts: the sources.** Definition as in §1: rows of the files in `sysgraph/blocks/A/`, read with a JSON reader. "Before" is
the state handed in with the report above; a copy of it lay in my scratch folder and the new file was compared with it row by
row: 2 rows added, none removed, 1 changed in place, the order of the others kept.

| File | before | after | What |
|---|---|---|---|
| `edges.jsonl` | 1,905 | 1,907 | 2 added, after the eight of `#9.6`; 1 changed in place (`#9.6 → agent_node`: its note, three further quotes) |
| of them `specifies` | 272 | 274 | from a section 258 → 260; from `#9.6` 8 → 10; from `#9.8` 11 as before |
| `nodes.jsonl` | 242 | 242 | same bytes |
| `dismissed.jsonl`, `file_attrs.jsonl` | 86, 72 | 86, 72 | not written (file times 13:20 and 05:38) |
| `NOTES.md` | 60 lines | 60 lines | below |

**Counts: in the graph.** The totals move while L writes, so the part of S108 is measured by exchange, as in §1: at 17:53 my
`edges.jsonl` was replaced for five seconds by the copy of before, the same check ran on both states, and no other file under
`sysgraph/` changed in that window (`find sysgraph -newermt`). The part of S108 is 2 edges: no node, no cut row, nothing new
for another block to sign. All my checks of this piece, in order:

| Check at | My `edges.jsonl` | edges | cut rows unsigned | A to sign | hash | Changed since the line above (file times) |
|---|---|---|---|---|---|---|
| 17:43:31 | as handed in | 24,867 | 867 | 214 | `62d6a332aba4edff` | |
| 17:52:33 | with S108 | 24,919 | 869 | 216 | `87518bbcb5aed368` | mine; `blocks/L/edges.jsonl` 17:50:39 |
| 17:53:04 | with S108 | 24,921 | 869 | 216 | `1302292fb751e6e2` | `blocks/L/NOTES.md` 17:52:41 |
| 17:53:09 | as handed in (the exchange) | 24,919 | 869 | 216 | `b9deb6d9bb536ad8` | mine only |
| 17:53:14 | with S108, restored | 24,921 | 869 | 216 | `1302292fb751e6e2` | mine only |
| 17:56:01 | the same, new `NOTES.md` | 24,921 | 869 | 216 | `122eb08b4134a756` | my `NOTES.md`; `blocks/L/NOTES.md` 17:54:01 |
| 17:58:07 | the note of edge 2 reworded | 24,921 | 869 | 216 | `ed0fbd6868d1eb61` | mine only |
| 17:58:37 | the same | 24,911 | 869 | 216 | `e8b726e6a4b1479b` | `blocks/L/edges.jsonl` 17:58:12 |
| 18:05 and 18:06:35 (the last check) | the same | 24,911 | 869 | 216 | `8a1f23b20d71892c` | `blocks/L/edges.jsonl` 18:01:37, `blocks/L/NOTES.md` 18:02:16 |

Every line: 5,448 nodes, errors 0, warnings 0, open candidates 0, unverified 0; block A `0 0 0` before its figure to sign. The
line of 17:43 has the totals of the header's last check (17:33) and another hash: `blocks/L/edges.jsonl` had changed at 17:37.

**Test build of the final state** (17:58:22, into my scratch folder; hash `e8b726e6a4b1479b`, that of the check of 17:58:37).
Block A: 1,907 curated and 2,692 mechanical edges. The two targets are nodes of the build (mechanical; `orchestrate.py:461`,
`impact.py:360`); the two edges are not cut and print `agent/orchestration_cli_spec.md:294`; `#9.6 → agent_node` prints line
295 as before; `brief` of `light_intake` lists the section first under "specified by". Cut rows written by A: 266 (R 174, W
50, L 42), as in §1. Cut rows that wait for A: 216 (W 181, R 16, L 15, T 4), two more than the 214 of §1 (L 13 then), so both
are L's; the figure is the same with and without S108 (the exchange). Orchestration spec: 136 `specifies` from its sections
(135 by A, 1 by W); the eight sections without one are those of §1.

**`NOTES.md`**: 60 lines, the widest 145 characters. Changed: the header (rulings to S108, 1,907 edges; three lines for four);
the paragraph on where a `reads` or `writes` sits, which now names S106 and says "Nor an access that only serves the write of
the same file (its presence before, the comparison, the kept copy, its stat after; S106)" (five lines for four); the line on
phase 3 (216 to sign; 21 `specifies` for §9.6 and §9.8, S103 and S108). S107 is a limit of walks and goes into the spec: it
changes nothing in my sources and is not in the notes.

**What this section replaces above.**

- **The header and §1**: the last check of 17:33 and the figures 1,905 edges, 272 `specifies`, 8 from `#9.6`, 214 to sign were
  those of that time; the present ones are here.
- **§3**: row 294 has its edges now, two of its own and its task text in `#9.6 → agent_node`. The table line "294
  `review_intake`: none" and the first item of "The six rows without an edge" no longer hold. Five rows stay without an edge
  from their section, as S108 rules: 297 and 298 (§13 removed the steps), 311, 312 and 313 (§9.12a replaces each and carries
  the edges).
- **§5**: point 3 is closed by S108. Points 1, 2 and 4 are ruled as they were drawn: no `reads` for the 17 pairs (S106), the
  walk through `Case.write_with_prev` is a stated limit (S107), the four `governs` stand (S105). Points 5 and 6 are recorded
  as written. Point 5 holds for the two new edges as well: `light_intake` gives None unless `impact.baseline` finds a
  delivered edition (`orchestrate.py:465`, `impact.py:64-73`; `git grep review_final` over `agent/tools apps/api export` again
  today: no line of `orchestrate.py`).
- **Seen in the system**: item 7 is new and stands here, with a line that points to it in the section above; item 3 gains the
  smaller points of the same row.

**Seen in the system, item 7 (added).** By reading only; nothing was run.

- **The light intake review tests the documents by their names.** `impact.intake_light` compares the sorted names in
  `intake/documents/` with `documents.txt` of the snapshot (`impact.py:365-367`). A document can be replaced under its name:
  `Case.put_document` writes over an existing file and returns without marking the intake as changed
  (`agent/tools/case_server.py:640-651`; `remove_document` marks it, lines 670-671), and the web host calls it when the client
  attaches a file whose name is already in the case, keeping the old one under `log/replaced/` (`apps/api/server.py:716-722`,
  W's file). The two lists are then equal, the review gets the line diff of the five intake files, and its task ends "do not
  re-check what has not changed" (`orchestrate.py:797`): a fact that cites the replaced document and was not edited is not put
  before the review again. `Case.intake_check` does not catch it either: of a source it tests that `doc`, `page` and `quote`
  are filled and that the document was not withdrawn (`case_server.py:1405, 1416`), and it compares no quote with a document
  (the whole of it, lines 1340-1449). Not reached today (§5, point 5).
- **To item 3, the same row**: the code ends the light check for a removed document too (`impact.py:367`) and asks for a
  snapshot of another round and a delivered edition (`orchestrate.py:465`); the row's entry condition says neither. The row's
  snapshot is that of §9.8, which §9.12a replaces (line 362).

**Originals read for this piece, commands, disclosures.**

- **Read**: `RULINGS-2b-close-2.md` to the end; `agent/orchestration_cli_spec.md` 173, 290-298, 359-363, and by `git grep` its
  lines 229, 312, 346, 408 with the headings above them; `agent/tools/orchestrate.py` 60-72, 418-473, 755-866;
  `agent/tools/impact.py` 13, 64-86, 360-377; `agent/tools/case_server.py` 518-548, 632-672, 1340-1449; `apps/api/server.py`
  700-728 (W's file); `sysgraph/tools/sg_curated.py` 54-112 (how the build finds and measures a quote); my `NOTES.md` in full;
  of this report lines 1-45, 119-178 and 190-286.
- **Run**: `git rev-parse`, `git status --short`; `git grep` with explicit paths (the spec alone; `agent apps/api export
  .claude .codex optimization/tools rule/tools database/tools`; `agent apps/api apps/web/src export optimization rule .claude
  .codex .mcp.json`; `agent/tools apps/api export`; `apps/api/server.py` alone); `build.py --check --block A --candidates`
  (the lines above and the last check); `build.py --out` into my scratch folder at 17:53:34 and 17:58:22; `query.py
  --snapshot` (`brief`) once; my own scripts, which wrote the three rows with a JSON library, took every quote from its file
  and found it the way the build does.
- **Disclosed**: plain `grep -n`, `sed -n` and `awk` on single named files to print lines (`orchestrate.py`, `impact.py`,
  `case_server.py`, `apps/api/server.py`, the spec, the tools under `sysgraph/tools/`, this report, my notes); `find sysgraph
  -newermt` on file times; `diff` and `cmp` on my own files. One `git grep` took the whole folders `optimization` and `rule`
  of other blocks (tracked files only) for the one word `intake_changes`. My `edges.jsonl` held the state of before for five
  seconds at 17:53 and was restored and compared byte for byte; it was written at 17:52:33, 17:53:14 (the restore) and
  17:58:07, `NOTES.md` at 17:56:01. One command of mine stopped half-way: the check ends with exit code 1 while cut rows are
  unsigned, and the command was chained on it. It wrote nothing. The check ran twice more because of it shortly before 18:05:
  once unseen (its output stayed in a variable of the stopped command), once with the line of the last check.
- **Not opened**: `cases/`, `.env`, `key.md`, `.codex/runtime/`, `.codex/claude-runtime/`. Nothing of the system was run; no
  MCP tool, agent type or skill of the session was used. No schema proposal. My scratch folder is empty.

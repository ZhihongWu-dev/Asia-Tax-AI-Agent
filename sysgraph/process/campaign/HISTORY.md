# History labels (campaign 2026-12-27, phase 2, normaliser N3)

Purpose (CAMPAIGN.md §9, N3): later agents must not cite outdated history as the current design. Every tracked file that
is archived or records a past state got a short header at its top, in its own format: what it is, the date it stopped
being current (from git or a dated record, cited), what is current instead, and the sentence "Historical record: do not
cite as the current design." Bodies were not changed. Files that cannot carry a header (`.jsonl`, `.tsv`, `.txt`, `.svg`
kept byte for byte) are covered by a README beside them. Live lists got a header that says their rows describe the state
at their own date. Written 2026-12-27 against HEAD `fe4ac12` plus the uncommitted tree.

Where a date or a commit is given below, it was read with `git log --follow` / `git log --diff-filter=A` on the path, or
in the dated record named. In the audit reports (`round-<n>/audit/A?.md`) the first two lines are the verdict and the
hash (CHARTER.md §9: "first lines: `verdict:`, `hash:`"), so their header follows those two lines.

## 1. Labelled

| File or folder | What it is | Stopped being current (evidence) | Current instead |
|---|---|---|---|
| `archive/README.md` (new, phase 2 round 2; AU3 P2-3, NAMING.md N12) | the top README of `archive/`: one line per archived part with the date it left the system and what is current instead | per part, as in the two rows below | per part, as below |
| `archive/polish-stage-2026-11-06/README.md` | the README of the archived polish stage | 2026-11-06: `AGENTS.md` ("the polish stage was removed on 2026-11-06"), `agent/orchestration_cli_spec.md` §13 heading "No polish and no final comparison (2026-11-06)"; commit `6b07c54` (2026-11-07) "Drop the polish and final-review stages; the reviewed draft is the report"; folder made in `9b33b6e` (2026-12-27) | `agent/analysis_agent_spec.md`, `agent/review_agent_spec.md`, `agent/orchestration_cli_spec.md` §13 |
| `archive/polish-stage-2026-11-06/polish_agent_spec.md`, `polish_agent_spec.zh.md` | the removed polish agent's spec and its translation | as above. The header also says that the archived banner is out of date in two points: `write_polished` / `edit_polished` are gone from the case server (`9b33b6e`; the check "no identity has the removed polish tools (2026-11-06)" in `agent/tools/test_case_server.py` asserts it) and the files are no longer in `agent/` | as above |
| `archive/brand-marks-2026-12-27/README.md` (covers `logo-mark.svg`, `logo-mark-light.svg`, kept byte for byte) | two brand-mark SVGs | 2026-12-27: moved from `apps/web/public/brand/` in `fe4ac12` (`git show --stat fe4ac12`) | `BrandMark` in `apps/web/src/components/Brand.tsx` |
| `sysgraph/process/CHARTER.md` (partly) | the contract of the graph's construction | construction closed 2026-12-25: `LEDGER.md`, section Rounds, row "4 \| MINORS": "Construction of round 1 closed."; committed `77f99c4` (2026-12-26). **Current position** (the header, re-checked 2026-12-27 against the files): the tool docstrings cite `sysgraph/sysgraph_spec.md` as their specification; the charter is still cited for §7 (the docstring of `mirrored` in `sysgraph/tools/query.py`; the STATUS.md line "By the kind of their source (charter §7: …" in `sysgraph/tools/sg_out.py`; `sysgraph_spec.md` §2.3, "The obligations are the charter's §7 (O1 to O14)" and "(charter §7, clauses 1 to 4)"), for §9 (gates G1, G3, G4, G6, G7 in the docstrings of `selftest.py` and `sg_curated.py`; §9.2 in the header row "question (charter §9.2)" of the table in `sysgraph_spec.md` §4.1), for §5 by `CAMPAIGN.md` §4, and §2 is restated in `CAMPAIGN.md` §2; §4, §6 and §8 are no longer cited by code or spec. Labelled historical: §3, §10, §12, §13; §3's note that AGENTS.md opens with a deploy section no longer holds (`77f99c4` "AGENTS.md drops the deploy section"). **History of this row:** N3's first version (phase 2, round 1) said that §4 to §9 were cited by the tool docstrings; T then moved those citations to `sysgraph_spec.md` (`phase2-round-1/T.md` §2) and updated the header | `sysgraph/sysgraph_spec.md` for use and maintenance |
| `sysgraph/process/LEDGER.md` | the supervisor's ledger | live record, still appended (last rows: campaign 2026-12-27); header says every row describes the state at its date | the code and specs, the graph, `sysgraph/sysgraph_spec.md` (which cites the rulings by number) |
| `sysgraph/process/defects/DEFECTS.md` | the defect list | live list; header only says rows describe the state at their date | the code, the specs, the graph |
| `sysgraph/process/cleanup/REGISTER.md` | the register of unused parts | live list; same kind of header | the tree; `archive/` for what was archived |
| `sysgraph/process/round-1/` (README new, covers the 38 `.jsonl`/`.tsv`/`.txt` files) and its 45 `.md` files: `construct/` 6, `convert/` 18, `review/` 8, `fix/` 9, `audit/` 4 | the working papers of round 1 of the construction (four phases and the audit) | written 2026-12-25 (each file's own date line; LEDGER rows of round 1), committed `77f99c4` (2026-12-26); construction closed 2026-12-25 (LEDGER row above) | `sysgraph/STATUS.md`, `sysgraph/MAP.md`, `query.py`, `sysgraph/sysgraph_spec.md`, `sysgraph/blocks/<B>/NOTES.md`. The three `RULINGS-*.md` headers add that the rulings are kept in `LEDGER.md` (section Rulings) and the amended CHARTER |
| `sysgraph/process/round-2/`, `round-3/`, `round-4/` (README new in each, covering the `.jsonl` files) and their `.md` files (10, 8, 8) | the audits of rounds 2 to 4 and the fixes after them | audits dated 2026-12-25 in LEDGER rows "2 \| AUDIT", "3 \| AUDIT", "4 \| AUDIT"; committed `77f99c4`; closed with the construction | as for round 1 |
| `sysgraph/process/defects/BRIEF-VERIFY.md`, `V1-items.md`, `V1-result.md`, `V2-items.md`, `V2-result.md`, `V3-items.md`, `V3-result.md` | the verification of the 66 defects seen while building the graph | 2026-12-26, commit `84a726f`; verdicts carried into DEFECTS.md, every row since closed (`LEDGER.md`, row "CAMPAIGN phase 1, round 4": "Every DEFECTS row carries its closing"; `fe4ac12`) | `sysgraph/process/defects/DEFECTS.md`, the code |
| `sysgraph/process/maintenance/` (8 briefs) | the supervisor's maintenance briefs to block owners | each describes the tree before the commit that applied it: `2026-12-26-defect-13.md` `a4a291d` (2026-12-27); `2026-12-26-defect-41.md` `9ba8385` (2026-12-26); `2026-12-26-defects-23-31.md` `d847bc6` (2026-12-26); `2026-12-26-defects-27-32.md` `18e1b56` (2026-12-26); `2026-12-27-codex-agents.md` `ce1dc4b`; `2026-12-27-defect-17.md` `5c94492`; `2026-12-27-polish-leftovers.md` `9b33b6e`; `2026-12-27-unused-parts.md` `cb9d112` (all 2026-12-27; first-add commit of each file) | the code and specs as committed, `sysgraph/blocks/`, `sysgraph/sysgraph_spec.md` §5 |
| `sysgraph/process/campaign/round-1/` to `round-4/` (22 reports) | the reports of phase 1 of this campaign | phase 1 audited and committed 2026-12-27, `fe4ac12` "Campaign phase 1: fix the open defects, enforce move preconditions, audited"; LEDGER rows "CAMPAIGN phase 1, round 1" to "round 4" | the closings in DEFECTS.md, the committed code and specs, `CAMPAIGN.md` |
| `sysgraph/process/campaign/BRIEF-AUDIT.md` | the auditors' brief of phase 1, written against HEAD `5c94492` | phase 1 closed with `fe4ac12` (as above) | `CAMPAIGN.md` §8, §9; DEFECTS.md. If the supervisor reuses this brief for phase 2, the header should be removed or reworded (not verified whether it will be) |

Total (as written by N3): 118 files got a header; `case_end2end/README.md` lost it again on 2026-12-27 (§2) (`git diff --name-only` over `archive/`, `case_end2end/`, `sysgraph/process/`), and 4 READMEs
were added (`sysgraph/process/round-1/README.md` to `round-4/README.md`). The script that inserted the headers is in N3's
scratch folder and is deleted with it; it only prepends (or, in audit reports, inserts after the two first lines).

## 2. Judged current, left without a header

| File or folder | Why |
|---|---|
| `sysgraph/process/campaign/CAMPAIGN.md`, `OWNER.md` | the live contract and the live owner list of the running campaign |
| `sysgraph/process/campaign/kit-patches/*.patch` | pending proposals for the owner (CAMPAIGN.md §3), not history; a patch file should also stay applicable as written |
| `sysgraph/blocks/<B>/NOTES.md` | live block notes, updated 2026-12-27 (`git log -1`: `fe4ac12`) |
| `case_end2end_jp/` | the second test case (chosen 2026-11-12, its README); it holds a prompt and ground-truth facts, no recorded program output |
| `case_end2end/prompt.md`, `facts.json`, `documents/` | the current test case (AGENTS.md layout) |
| `case_end2end/README.md`, `expected/` | N3 labelled them partly historical (`expected/` generated 2026-10-31, last committed `0973ce1`, stale against D-cn-8, `owner_safe_harbour` and D-hk-2). On 2026-12-27 worker W (campaign phase 2, round 1) regenerated every `expected/` file from the current rule layer, because R had confirmed them stale (`phase2-round-1/R.md` item 5), wrote the full commands into the README ("Regenerating"; rerunning them reproduces the files) and removed the header. The README's 2026-10-31 additions stay as dated notes, followed by a dated 2026-12-27 note |
| `rule/library_gaps.md` | the open-items memo that the current `rule/rule_layer_spec.md` (the dated paragraph "2026-11-10 six jurisdictions added") names for "the remaining gaps"; dated in its title (2026-11-11). Whether each item is still open was not verified (owner of `rule/`: R) |
| `database/session_log.md` | an append-only, dated log of the collectors (its line 3); every section carries its date |
| `agent/retrieval_eval.md`, `database/coverage/watch.md`, `rule/STATUS.md`, `sysgraph/STATUS.md`, `database/STATUS.md` | generated by a program, which writes the date into the file (`read_eval.py` 2026-11-03, `watch.py` 2026-11-26, the builds); a header would be lost on the next run |
| `agent/orchestration_graph.mmd`, `.claude/agents/*.md`, `.codex/README.md`, `export/README*.md`, the specs | current (diagram updated 2026-12-27 in `9b33b6e`; generated agent files; current docs) |
| `agent/harness.gpt-luna.json` | a current alternative configuration (`.codex/README.md` line 5 and its GPT-alternative command block; `agent/orchestration_cli_spec.md` §14) |

## 3. Not labelled, for the owner

- **The memos `agent/备忘.md` and `ui/备忘.md`.** Both are design memos of 2026-10-31 that say of themselves that they are
  not specifications (line 3 of each), and parts are superseded: `agent/备忘.md:78` describes the polish agent as the
  fourth agent and names `agent/polish_agent_spec.zh.md` (removed 2026-11-06, archived 2026-12-27); `agent/备忘.md:17`
  points to `archive/old-model-2026-10-31/tax_graph`, which is not in this repository; `ui/备忘.md` plans a UI that
  `apps/web/` has since built. But `AGENTS.md` (Conventions, "Specs") says "the memos (`agent/备忘.md`, `ui/备忘.md`) stay
  as they are, by the owner's decision" (added in `47b7d29`, 2026-11-26). That sentence sits in the language rule, so it
  may mean "no English master" only; it may also mean "unchanged". N3 did not edit them. N2's new `ui/README.md` and
  `agent/README.md` already say the memos are not specifications and point to the current design. Proposed header, if the
  owner allows one (English, as a blockquote above line 1): "Historical record. Design memo of 2026-10-31, not a
  specification. Current instead: `agent/*_spec.md` (agents) / `apps/web/`, `apps/api/` and
  `agent/orchestration_cli_spec.md` §8 (UI). Historical record: do not cite as the current design."
  Decided 2026-12-27 (`OWNER.md` row 9: header, body unchanged): W added the adapted header to `ui/备忘.md` (lines 1-4);
  `agent/备忘.md` is A's.
- **`临时方向.md`** (owner's file, not edited). Its table "现状（2026-11-26 核对，开工前要重新核对）" lists items as not done that its own
  section "商定的做法（2026-12-18）" records as done between 2026-12-19 and 2026-12-21 (items 1 to 7). Decided 2026-12-27
  (`OWNER.md` row 10): W added a "Superseded" line above the table.
- `goals.en.md`, `目标.md`: the owner's; not reviewed for history by N3. Decided 2026-12-27 (`OWNER.md` rows 1 and 11):
  W updated the statements of the current state in both (11 jurisdictions, no polish agent, relocation built, Korea's exit
  rule) with their dates and aligned the wording ("optimization", "the library"); the goals and the quotes are unchanged.

## 4. Seen on the way (for the owners of those paths)

- **Paths to archives that are not in this repository** (stale path mentions, `build.py --check --block <B> --stale`,
  re-run 2026-12-27 after the phase-2 edits): `archive/old-model-2026-10-31/...` in `agent/retrieval_spec.md`,
  `agent/retrieval_spec.zh.md` and the docstring of `agent/tools/textutil.py` (block A; the text now says the archive is
  "not in this repository, it stays in the owner's earlier working copy", but the graph still lists the mentions as not
  explained); `archive/before-cloud-merge-2026-11-07/...` in three entries of `database/session_log.md` (block L, not
  explained); `agent/备忘.md` naming `agent/polish_agent_spec.zh.md` (block A, not explained). `ls archive/` holds only
  `brand-marks-2026-12-27/` and `polish-stage-2026-11-06/`. The block can explain each mention (sysgraph_spec.md §5.5).
- **Stale paths inside the archived polish spec** (`agent/polish_agent_spec*.md`, `agent/templates/flowchart.example.json`
  in both language versions): done, W marked all six mentions explained in the graph.
- **Dated build records inside current specs**: done by A. The two polish build records of `agent/case_mcp_spec.md`
  ("Build record (2026-11-01, evening, polish agent added)", "... night, review moved before polish") now carry
  "*(Superseded record: the polish stage was removed on 2026-11-06, ...)*", and `agent/orchestration_cli_spec.md` opens its
  build records with "*A dated record, superseded where it names the polish agent or the final comparison: both were
  removed on 2026-11-06 (§13).*"
- **The sysgraph tools cited CHARTER.md as their specification**: done by T; see the CHARTER row in §1.
- **`case_end2end/facts.json` lacks `owner_safe_harbour`**, which the current rule layer asks for
  `cn|company|outbound_wht|hk`. Done 2026-12-27 for `expected/`: W regenerated it with the full `--facts` in the
  README, which says in one line that such facts show as `MISSING` (§2); `facts.json` was not changed.

## 5. Checks

Phase 2, round 2 (2026-12-27, after AU3's findings P2-1, P2-2, P2-3, P2-5): every `file:line` reference in this file and
in the headers N3 wrote was re-read against the current files by script and by hand: 47 references (40 in this file, 7
in the CHARTER header). 36 still pointed at the cited text; 11 did not. Of these, 5 had moved: `test_case_server.py:55`
(the check is now at 78), `query.py:235` (twice, HISTORY and CHARTER; now 236), `sysgraph_spec.md:279` (twice; now
282). The other 6 now stood on different text: `build.py:1`, `sg_cand.py:1` and `sg_out.py:464`, which since T's change
cite `sysgraph_spec.md` and not the charter, `orchestration_cli_spec.md:424` (now a heading, the sentence is at 426), and
`orchestration_cli_spec.md:164, 168` (A added a note, so the records are now at 166 and 170). All 11 were fixed: the CHARTER row
was rewritten (P2-5), and every moving reference became an anchor (a function's docstring, a quoted line, a section
number). The line numbers left are `agent/备忘.md:17, :78` (a memo kept as it is), `sysgraph/tools/sg_base.py:49`, and
"line 3" / "line 5" of `agent/备忘.md`, `ui/备忘.md`, `database/session_log.md` and `.codex/README.md`, all re-read.

`python sysgraph/tools/build.py --check` after this round: `errors=1 warnings=0 open_candidates=0 uncountersigned=0
unverified=0 hash=eabca31eab9432a2`. The one error is `G2 attrs.missing` on the new `archive/README.md`; block W (owner of
`archive/`, CAMPAIGN.md §4) needs a row in `sysgraph/blocks/W/file_attrs.jsonl`, for example `{"path":
"archive/README.md", "role": "doc", "generated": false, "note": "the archive folder's top README: one line per archived
part with the date it left the system and what is current instead; nothing reads the folder"}`. The README names no path
that does not exist: there is no new stale mention. Stale path mentions not explained: A 6, L 3, W 0 (W explained its six).
The files under `sysgraph/process/` are outside the graph's universe (`sysgraph/tools/sg_base.py:49`). No test covers the
files N3 touched.

Phase 2, round 1 (2026-12-27, first labelling): `errors=19`, none on a file N3 changed (9 `G2` on N2's new folder
READMEs, 10 `G3` on quotes other agents had edited); stale mentions A 6, L 3, W 6, all present before N3's edits.

verdict: FINDINGS (2)
hash: 2fc172bcb70dd251

# Owner-decision round 2: auditor AU1 (re-check of my round-1 F1 and F2, the DEFECTS rows and REGISTER U18)

I was read-only and wrote only this file and scratch. The hash above is the one `python sysgraph/tools/build.py --check` printed, with `errors=0 warnings=0`.

## Round-1 F2 (the goals' absence-record statement had no date): fixed

- `goals.en.md:85` now reads "the other nine jurisdictions have absence records for an individual's exit (2026-12-27, `database/decision.csv`, `<jur>.absent.individual.exit`)".
- `目标.md:83` reads "其余九个法域有个人离境的缺项记录（2026-12-27，`database/decision.csv`，…）".
- The two match, and the statement is still true: `database/decision.csv` holds 9 such rows (checked in round 1).

## Round-1 F1 (the glossary was stale after rows 1 and 11): fixed, apart from one new sentence (F1 below)

- **Library row** (`GLOSSARY.md:65`): it no longer cites `goals.en.md:58` as saying "the database". It now cites the supervisor's quoted request at `goals.en.md:14` ("the variables from the database"), and says the goals use "the library" at `:58` and `:60`, with 法规库 at `目标.md:56`. All four lines hold the cited text.
- **§10** (`:151-152`): the two items are now marked "Decided 2026-12-27 (`OWNER.md` … row 11, done with row 1)". The lines they cite (`goals.en.md:21`, `:45`, `:52`, `:58`; `目标.md:35`, `:56`, `:58`) hold "optimization", "the library" and 法规库.
- **§9 "the briefing" bullet:** the citation of `agent/tools/pack.py:55` was dropped. That is correct: the working-tree diff of `pack.py` removes the line "the analysis is sent back to write the briefing in full", and `grep briefing agent/tools/pack.py` finds only the file name `briefing.md` (`:85`).
- **Preview row:** it now cites `agent/tools/orchestrate.py:1040`, which is `return imp().card(case_id, CASES / case_id / "intake" / "products" / run_id, answers), ""`.
- **All references:** my script resolved every `path:N` and `:N` reference in `GLOSSARY.md`, "refs 189 bad 0". I read the edited rows' targets.
- **The four W-block nodes:** `req:goals.en.md#1.2-1`, `#1.2-5`, `#4-2` and `#4-6` in `sysgraph/blocks/W/nodes.jsonl` (lines 98, 101, 114, 118) now say "optimization" in their labels and `state_basis`. The `state_basis` of `#1.2-5` quotes "The optimization is exact…", which is `goals.en.md:45`. `grep -c -i optimisation` gives 0 for `sysgraph/blocks/W/nodes.jsonl` and 0 for `sysgraph/out/nodes.csv`.

## DEFECTS rows 4, 8, 14, 37, 39, 46, 57 (and 55) and REGISTER U18: the facts are true

- **The kit patches are applied:** `git apply -R --check` succeeds for all eight patches in `kit-patches/` (L-04, L-07, L-08, L-37, L-38, L-39, L-46, L-57). So "applied to the local kit files on 2026-12-27" holds for rows 4, 8, 37, 39, 46 and 57.
- **Row 8:** `pull.py` uses `load_owner` on the folder's own `owner.py` and compares the remote's, printing the line counts (`database/tools/pull.py:203-217`). Through `git_work_tree` (`:225`) it refuses `--update` inside a git work tree unless `--to` is given (`:359-361`).
- **Row 39:** the kit's `AGENTS.md:36-37`, the task sheet's step 10 in both languages (en `:39`, zh `:37`) and `AGENTS.md:59` say what the row says. One small wording point: the kit texts say "unless the project lead asks" and the row says "the owner"; for this project these are the same person.
- **Row 14:** every line it cites holds the stated content:
  - `goals.en.md:21`, `:45` and `:52` (optimization); `:58` (the library, three agents); `:83`, `:84` and `:85` (the three §6 rows);
  - `目标.md:35` and `:58` (法规库); `:56` (three agents); `:81-83` (the three rows).

  The earlier text is marked *superseded*, as the file's rule asks.
- **Row 55:** "5 checks in `agent/tools/test_orchestrate.py`" is true. The checks at `:241-249` begin with "full-rewrite fallback: the analysis is sent back once with the blocks removed" and four "…" follow-ups. My run printed `ok` for all five and "orchestrator checks: PASSED", and its temporary folder was removed.
- **REGISTER U18:**
  - `grep -n groups database/tools/owner.py` finds only the parameter `groups` of `Owners.rows` (`:59-60`) and of `splice` (`:78-81`), and no `def groups`;
  - `.groups(` over `database/tools/*.py`, `database/tools/slicers/` and `database/viewer` finds only `build.py:438` and `:925` (regex `.groups()`);
  - `.gitignore:84` is `database/tools/*`;
  - the Candidates section (`REGISTER.md:65-67`) says "None (2026-12-27): the last one, `Owners.groups`, is U18 under Removed".

  All of this is true.

## Findings

**F1 (glossary, one wrong sentence): `GLOSSARY.md:12-13`.** The new sentence says `optimisation` "is left only in campaign records, in the graph's generated `sysgraph/out/nodes.csv` until its next build, and in verbatim law texts". The files show something else:
- `sysgraph/out/nodes.csv` has 0 matches: it has already been rebuilt.
- `database/text/` has 0 matches (`grep -rli optimisation database/text | wc -l` → 0).
- The git-ignored kit spec still has it: `database/database_spec.en.md:7` reads "Goal: a minimal database supporting the 'Asian cross-border dividend optimisation' workflow".
- In tracked files, `git grep -il optimisation` finds only campaign records under `sysgraph/process/campaign/`.

Suggested correction: "It is left only in campaign records and in the kit's `database/database_spec.en.md:7` (git-ignored; changed by a kit patch if at all)".

**F2 (DEFECTS, the file's own rule): rows 4, 8, 37, 39, 46 and 57 put their closing second and leave the earlier state unmarked.**
- **The rule:** the header of `sysgraph/process/defects/DEFECTS.md` says "each row carries its closing in bold at the start of the What cell … Text after the first closing describes an earlier state and is marked *superseded*".
- **What the six rows do:** each still opens with the pre-decision "**Owner decision** (`campaign/OWNER.md` row N; campaign 2026-12-27): …". The new "**Decided 2026-12-27** (…)" comes second, and none marks the earlier text *superseded*.
- **Row 46 is misleading as a result:** after the decision it still says "**Candidate 2026-12-27**: `Owners.groups` sits in a kit file outside git and waits for an approved kit upload (REGISTER, Candidates)". REGISTER now lists none under Candidates (`REGISTER.md:67`) and records the removal as U18.
- **Row 14 already has the right form:** the closing first, then "*superseded:*".

Suggested fix for the six rows: move "**Decided 2026-12-27** …" to the start of the What cell and prefix the former "Owner decision" and "Candidate" text with "*superseded:*".

Scratch emptied at the end of this audit.

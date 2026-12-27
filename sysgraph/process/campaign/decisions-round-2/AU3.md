verdict: FAIL (1 minor finding in GLOSSARY.md; my round-1 F1 and F2 are closed)
hash: 2fc172bcb70dd251

# Owner-decision round 2: auditor AU3

Baseline: HEAD `4e5c69c` plus the uncommitted working tree. I was read-only: nothing but this file was written in the
repository, plus scratch files under my scratch folder.

## 1. Graph and what changed since round 1

`python sysgraph/tools/build.py --check`:
`nodes=5589 edges=26281 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=2fc172bcb70dd251`.
This is your hash. `git status --short | md5sum` was the same before and after the run. I did not run selftest; the
538/0 is yours.

These changed or new paths are newer than `decisions-round-1/AU3.md` (mtime test over `git status -uall` and the kit
folders):
- the plain build's outputs: `sysgraph/MAP.md`, `STATUS.md` and `out/*.csv`;
- `sysgraph/blocks/A/edges.jsonl`;
- `sysgraph/process/campaign/GLOSSARY.md`;
- `sysgraph/process/cleanup/REGISTER.md`;
- `sysgraph/process/defects/DEFECTS.md`;
- the two new reports `decisions-round-2/AU1.md` and `AU2.md`.

No kit file changed. `database/tools/__pycache__` is gone (`ls`: no such directory). This matches the list in your
message.

**Not verified:** when the goals date at `goals.en.md:85` was added. The file is not newer than my round-1 report.
The date is there now; see §4.

## 2. Round-1 F1: block A edge notes

The three notes I named now hold.

**1444** reads "rows 255-257 against goals.en.md:58, 59, 61". `retrieval_spec.md:255-257` are §4.3 items 8, 9 and 11.

**1763 (`agent_node`)**:
- line 791 is the `mode = … {"level": "full"}` for `review_intake`;
- 792-793 append `REVISE_TASKS`, which runs from 62 to 71;
- 801 calls `changes_since_review`, 804-808 hold the light-intake sentence;
- 869-876 are the full-rewrite fallback with `clear_blocks`;
- `bump` is at 770 and 816, `round_revise` at 879.

**1764 (`asked_full`)**: the function spans 705-714, `review.md` is read at 709-710, the notebooks at 711-713, and
`REWRITE` is at 82.

**The other notes.** `git show HEAD:sysgraph/blocks/A/edges.jsonl` compared by edge key gives 48 notes changed against
HEAD; edge 1911 (`clear_blocks`) is new. I read 26 of the 48 against the files, across every kind:

- **858** (`run_process`): `orchestrate.py:290`.
- **1287**: `test_case_server.py:295/299/306/311` set and pop `TAX_NODE`.
- **1290 and 1499**: `orchestrate_codex.py:23-33`, `:31` `CLAUDE_CONFIG_DIR`, `:41` the call of the original, `:61` the
  rebinding.
- **1358, 1359, 1392, 1395 and 1889**:
  - `access.py:17` PACK, `:52-57` `packs_of`, `:118-123`, `:139`, `:146-147` and `:148-151`;
  - `pack.py:66`;
  - `read_server.py:73-76`.
- **1481, 1490, 1493 and 1496**:
  - `claude_env` sets the keys at `orchestrate.py:164`, `:165` and `:166`;
  - the processes get the environment at `:290`, `:1058` and `apps/api/server.py:264`.
- **1598**: `case_server.py:203-206`, `:233`, `:238`, `:1384-1386` match `optimize.py:50` SIX, `:106` CONDUCT_KEYS,
  `:275-277`, `:464` and `:739`.
- **1602 and 1612**: `server.py:340` `unsupported`, `:345` `relay`, `:349` `polished(...)`, `:370`.
- **1771**: `orchestrate.py:431` `keep_reviewed`, `:471`, `:473`, `:474-476`, `:477-478`, `:867-868`.
- **1772**: `impact.py:361-364`, `:366-369`, `:370-372`.
- **1778 and 1779**: `guard_hook.py:93`; `access.py:128-132` and `:34-39`.
- **1781**: `server.py:432` and `:345`.
- **1820**: `orchestration_cli_spec.md:437` (the flowchart "since moved to the summary page"); `analysis_agent_spec.md:41`.
- **1826**: `case_mcp_spec.md:111` `round_new`.
- **1854** (rewritten):
  - the review spec's §4a quote "the front agent's (`notes/front/`) are never read" is in the file;
  - `access.py:112-117` admits only review reading analysis notes after its own checklist;
  - `fe4ac12` changed `review_agent_spec.md` and `.zh.md` (`git show --stat`).

Every line reference I checked points at the text the note describes.

## 3. Round-1 F2: DEFECTS and REGISTER

**DEFECTS rows 4, 8, 37, 39, 46 and 57** each now carry "**Decided 2026-12-27** (`campaign/OWNER.md`, "Decisions
(2026-12-27)" row …)":
- the patch applied locally, the upload waiting for the owner (4, 37, 46, 57);
- options 2 and 3 with `L-08` (row 8);
- the split by audience with `L-39` (row 39).

Row 46 points to REGISTER U18. These match the decisions and the reverse-apply checks of round 1.

**DEFECTS row 14** is now "**Fixed 2026-12-27**". Its line references hold:
- `goals.en.md`: `:58`, `:83`, `:84`, `:85`, and `:21`, `:45`, `:52`;
- `目标.md`: `:35`, `:56`, `:58`, `:81-83`.

The old closing is kept after "*superseded:*".

**The counts line** (`DEFECTS.md:88`) still equals my recount: 71 rows; confirmed 60, partly 9, not confirmed 2; doc 26,
flow 25, hygiene 17, scope 2, result 1.

**REGISTER.** `Owners.groups` is now U18 under Removed (`REGISTER.md:45`). "Candidates not yet removed" reads "None
(2026-12-27): the last one, `Owners.groups`, is U18 under Removed" (`:67`). U18's evidence is true:
- `grep -n groups database/tools/owner.py` shows only parameters (`:59`, `:78-81`), no `def groups`;
- the only `.groups(` calls in `database/tools/*.py` are regex matches at `build.py:438` and `:925`;
- `.gitignore:84` is `database/tools/*`.

## 4. AU1's round-1 findings (checked because they changed shared files)

**GLOSSARY §10 (`:150-152`)** records both items as decided by row 11.

**The `library` row (`:65`)** now says the goals say "the library" since 2026-12-27 (`goals.en.md:58`, `:60`;
`目标.md:56`). Those lines hold.

**W's nodes** contain no "optimisation" (`grep -c` = 0).

**The goals' exit-tax row** is dated:
- `goals.en.md:85` reads "(2026-12-27, `database/decision.csv`, `<jur>.absent.individual.exit`)";
- `目标.md:83` says the same.

## 5. Finding

**F1 (minor, `GLOSSARY.md:11-13`: a claim about where "optimisation" remains is false).** The sentence reads "It is
left only in campaign records, in the graph's generated `sysgraph/out/nodes.csv` until its next build, and in verbatim
law texts." The files say otherwise:
- `git grep -n -i optimisation -- ':!sysgraph/process'` finds nothing in the tracked tree.
- `grep -c -i optimisation sysgraph/out/nodes.csv` is 0, because that file has been rebuilt since.
- `git grep -c -i optimisation -- database` is 0, so no law text in the repository has it.

The word now remains only in the campaign records under `sysgraph/process/`. A later agent would search for leftovers
that are not there.

Fix: "It is left only in the campaign records under `sysgraph/process/`."

## 6. Notes (not findings)

- Of the 48 notes changed against HEAD, some may have changed in earlier phase-2 rounds and not in this one. I sampled
  across all of them, so this does not affect the result.

VERDICT: FAIL (1 minor finding: F1 in `GLOSSARY.md:11-13`)

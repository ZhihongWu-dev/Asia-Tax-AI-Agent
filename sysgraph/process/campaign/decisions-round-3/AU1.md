verdict: PASS
hash: 2fc172bcb70dd251

# Owner-decision round 3: auditor AU1 (re-check of my round-2 F1 and F2)

I was read-only and wrote only this file and scratch. The hash above is the one `python sysgraph/tools/build.py --check` printed, with `errors=0 warnings=0`.

## Round-2 F1 (where "optimisation" remains): fixed

`GLOSSARY.md:11-13` now says that `optimisation` appeared in `goals.en.md`, which writes "optimization" since 2026-12-27 (row 11). It says the spelling remains in three places:
- the git-ignored kit spec `database/database_spec.en.md:7`, which changes only through a kit patch;
- campaign records (`CAMPAIGN.md`, `OWNER.md`, the auditors' reports);
- one agent run log under the git-ignored `cases/`.

I searched every text file of the work tree for "optimisation", ignored files included, with `grep -rIli`. I excluded `node_modules`, `.git`, `.env`, `key.md` and the two `.codex` runtime folders. It printed exactly these places:
- `cases/CASE-20261102-a032c0/log/runs/005-analysis.jsonl` (the one run log; I read only its path);
- `database/database_spec.en.md`, whose line 7 reads "Goal: a minimal database supporting the 'Asian cross-border dividend optimisation' workflow";
- under `sysgraph/process/campaign/`: `CAMPAIGN.md`, `OWNER.md`, `GLOSSARY.md` itself, and auditors' reports (`phase2-round-1/AU3.md`, `decisions-round-1/AU1.md`, `decisions-round-2/AU1.md`, `AU2.md`, `AU3.md`).

The sentence is true. The glossary's references resolve: my script printed "refs 190 bad 0".

## Round-2 F2 (the order of DEFECTS rows 4, 8, 37, 39, 46 and 57): fixed

- **The rule is followed:** each of the six rows now opens with "**Decided 2026-12-27** (`campaign/OWNER.md` "Decisions (2026-12-27)" row N, option …)". The former "**Owner decision** (…)" text follows, marked "*superseded:*". This is the rule in the file's header and the form of row 14.
- **The decided parts are unchanged in substance** and remain true, as checked in round 2:
  - all eight kit patches are applied (`git apply -R --check` succeeds for each);
  - row 8 matches `pull.py:203-217`, `:225` and `:359-361`;
  - row 39 matches the kit texts and `AGENTS.md:59`.
- **Row 46:** it now says that REGISTER "records the removal as U18 under Removed and lists no candidates any more". This matches `REGISTER.md:67`: "None (2026-12-27): the last one, `Owners.groups`, is U18 under Removed". The old "**Candidate 2026-12-27** … (REGISTER, Candidates)" sentence now comes after the *superseded:* marker, so it reads as the earlier state.

## No new findings

Scratch emptied at the end of this audit.

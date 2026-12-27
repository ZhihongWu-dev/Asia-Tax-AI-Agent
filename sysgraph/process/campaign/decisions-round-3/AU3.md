verdict: PASS
hash: 2fc172bcb70dd251

# Owner-decision round 3: auditor AU3

Baseline: HEAD `4e5c69c` plus the uncommitted working tree. I was read-only and wrote only this file in the repository.

## 1. Graph and what changed

`python sysgraph/tools/build.py --check`:
`nodes=5589 edges=26281 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=2fc172bcb70dd251`.
This is the same hash as in round 2. `git status --short | md5sum` was the same before and after the run.

**Changes since my round-2 report** (`decisions-round-2/AU3.md`, 18:39:21):
- Of the tracked, changed or untracked paths (`git status -uall`), only `sysgraph/process/campaign/GLOSSARY.md` is
  newer (18:42:54).
- No kit file under `database/tools`, `database/viewer`, `database/kit_root` or `database/*.md` is newer.
- `DEFECTS.md` was last written at 18:38:17, before my round-2 report. I read its current rows again here (§3).

Nothing else changed.

## 2. GLOSSARY.md lines 11-13 (my round-2 F1): closed

The sentence now reads: "It remains in the git-ignored kit spec (`database/database_spec.en.md:7` …), in campaign records
(`CAMPAIGN.md`, `OWNER.md`, the auditors' reports) and in one agent run log under the git-ignored `cases/`."

I checked it with `grep -rli optimisation` over the whole checkout, tracked and ignored files alike. I excluded `.git`,
`node_modules`, the two `.codex` runtime folders, `.env`, `key.md`, PDFs and the sqlite file. The search finds exactly
these files:
- `database/database_spec.en.md`: line 7 reads "…the "Asian cross-border dividend optimisation" workflow…", and
  `git check-ignore` confirms the file is ignored;
- `sysgraph/process/campaign/CAMPAIGN.md`, `OWNER.md` and `GLOSSARY.md`;
- the auditors' reports `phase2-round-1/AU3.md`, `decisions-round-1/AU1.md` and `decisions-round-2/AU1.md`, `AU2.md`,
  `AU3.md`;
- one run log, `cases/CASE-20261102-a032c0/log/runs/005-analysis.jsonl`.

That matches the sentence. My round-2 `git grep` could not see the ignored kit spec, so my suggested fix ("only in the
campaign records") would have been wrong. N1's wording is the right one.

## 3. DEFECTS rows 4, 8, 37, 39, 46 and 57 (AU1's round-2 F2): verified

In each row, the closing column now starts with "**Decided 2026-12-27** (`campaign/OWNER.md` "Decisions (2026-12-27)"
row …, option …)". The old text follows after "**Owner decision** (… row …); *superseded:*".

The decided parts match the decisions and the files I checked in rounds 1 and 2:
- rows 4, 37 and 57: the patch applied locally, the upload waits for the owner;
- row 8: options 2 and 3 with L-08;
- row 39: the split by audience with L-39, and `AGENTS.md`;
- row 46: `def groups` is gone, REGISTER U18, no candidates left.

**Table structure.** All 71 rows still have 8 fields (`awk -F'|'`: 71 rows of 8).

**Counts.** My recount still equals the counts line at `DEFECTS.md:88`: confirmed 60, partly 9, not confirmed 2; doc
26, flow 25, hygiene 17, scope 2, result 1.

## 4. Findings

None.

VERDICT: PASS

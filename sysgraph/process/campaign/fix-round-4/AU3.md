verdict: PASS
hash: 5ae944cc868cf2be

# Fix round 4 (sg.sda1929 re-check): auditor AU3

Baseline: HEAD `39f986c` plus the uncommitted working tree. I was read-only and wrote only this file in the repository.

I ran three checks with `tax_db=folder`:
- `database/tools/build.py --jur sg` (writes nothing);
- the rule build on a scratch copy of `rule/*.csv`;
- `sysgraph/tools/build.py --check`.

`git status --porcelain | md5sum` and the mtimes of the generated files were the same before and after.

## 1. Graph

`python sysgraph/tools/build.py --check`:
`nodes=5595 edges=26342 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=5ae944cc868cf2be`.

## 2. Correction to my fix-round-3 report

My F1 in `fix-round-3/AU3.md` named the wrong amending instruments, as the supervisor says. I re-fetched the archived SSO page 20260109042655 (`/Act/SDA1929?ProvIds=P18-`, `id_`). Its timeline reads, in order:
- "01 Oct 2025 … Amended by Act 12 of 2020";
- "04 Jul 2025 … Amended by S 480/2025";
- "09 Mar 2025 … Amended by Act 5 of 2025";
- "13 Oct 2023 … Amended by S 669/2023".

In round 3 I had put S 669/2023 with the 9 Mar 2025 version and Act 5 of 2025 with the 4 Jul 2025 version. The dates of the later versions and `effective_to` 2025-07-03 were right.

## 3. F1 (superseded version): closed

- **doc.csv:321** has `effective_to` `2025-07-03`. Its note says:
  - "version in force from 9/3/2025 (amended by Act 5 of 2025)";
  - "superseded by the versions in force from 4 Jul 2025 (S 480/2025) and 1 Oct 2025 (Act 12 of 2020), per the SSO timeline archived 20260109042655 … of which no archived copy exists";
  - "register the current version from the original site when it is reachable".

  All of this matches the timeline above. It also matches my round-3 CDX finding that no PDF or whole-Act capture is dated 2025 or 2026 under `ValidDate=` or `Historical/`.
- **The row still parses and the other fields are unchanged:**
  - 320 rows, 15 fields each, no duplicate id (`--force` replaced the row);
  - sha256 `dc076d53…a8f7`, equal to `sha256sum` of the raw file and to files.csv:283;
  - url, id, type, category and lang as in round 3.
- **The generated files were rebuilt after the re-registration.** doc.csv was written at 00:00:59; clause.csv, files.csv, database.sqlite and STATUS.md at 00:02:02-04.
  - database.sqlite (opened read-only): `sg.sda1929 | 2025-03-09 | 2025-07-03`, 240 clauses; doc 320, clause 44462.
  - `git diff --numstat`: clause.csv +12335/-0, files.csv +2/-0, doc.csv +1/-0. Nothing removed.

## 4. F2 (session record format): closed

- session_log.md:367-378 "## 2026-12-27 sg" has every line of collection_task_sheet.en.md:146-158 in order:
  - Registered, Download failures, Parameters added, Absence records added, Slicing problems, Rate-table mismatches, Handoff to a person, Tool changes, Acceptance;
  - `none` where a line is empty (task sheet :160).
- The Registered line names the later versions with the right instruments.
- session_log.md:372 reads "sg.sda1929 sliced as page, 240 clauses", which matches build.py:1848 `re.escape(doc) + r" sliced as (whole|page)"` and spec :312.
- The handoff item starts with its code (H1), says what was tried (403, three attempts in blocked.csv) and what the person must do (download the version in force from 1 Oct 2025 and register it), as the task sheet :160 requires.

## 5. Numbers and records

- `build.py --jur sg`: `acceptance sg: PASSED (errors=0 gaps=0)`.
- STATUS.md:15: errors/warnings `0 / 123`.
- STATUS.md:16: unresolved downloads 3 (vn, in, id lists).
- My rule build against the local folder: `rules=453 variables=94 predicates=11 decisions=205 tests=1368 failed=0 errors=0 coverage_gaps=24`. Its STATUS.md is identical to `rule/STATUS.md` after the header.
- These match session_log.md:378 and LEDGER row 97.
- **LEDGER row 97** is true on every point I can check:
  - the capture, page count and %%EOF;
  - the instruments and dates of the later versions;
  - the re-registration with effective_to 2025-07-03;
  - the rewritten session record;
  - the 1368/0 rerun;
  - "id, vn, in treaty lists still wait" (STATUS.md:485-487).
- Its statement that the first rule build "ran without `tax_db=folder` and read the remote" is the supervisor's own account of their command. It agrees with the cache files written at 23:49:27-52 (fix-round-3 §4); I cannot verify it beyond that.
- **"Not uploaded" holds.** `database/.pulled/manifest.json` was last written 2026-12-27 20:55:40 +0100, and upload.py rewrites `.pulled` after every upload (spec :379).
- **No unexpected file changed.** `git status --short` lists the same library files as in round 3, plus my untracked `campaign/fix-round-3/`.

No findings.

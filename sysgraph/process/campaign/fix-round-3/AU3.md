verdict: FAIL (2 findings)
hash: ed77b5efc740a566

# Fix round 3 (sg.sda1929 from the Internet Archive): auditor AU3

Baseline: HEAD `39f986c` plus the uncommitted working tree. I was read-only. In the repository I wrote only this file.
I ran three write-free checks, each with `tax_db=folder`:
- `database/tools/build.py --jur sg`, which writes nothing (build.py:11, :2225, :2252);
- the rule build on a scratch copy of `rule/*.csv` (`--root <scratch> --db database`);
- `sysgraph/tools/build.py --check`.

`git status --porcelain | md5sum` was the same before and after each run. Nothing was uploaded and nothing was written to Supabase.

## 1. Graph

`python sysgraph/tools/build.py --check`:
`nodes=5595 edges=26342 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=ed77b5efc740a566`.
The hash differs from the tracked snapshot (decisions round 3: 5589 nodes, `2fc172bcb70dd251`) because session_log.md and LEDGER.md gained rows. The snapshot needs to be rebuilt when this change is committed.

## 2. What checks out

- **Only the expected files changed.**
  - `git status --short` lists:
    - modified: STATUS.md, clause.csv, database.sqlite, doc.csv, files.csv, session_log.md and LEDGER.md;
    - new: `database/raw/sg/sg.sda1929.pdf` and `database/text/sg.sda1929.txt`.
  - A `find -newermt "2026-12-27 23:30"` over the project also shows:
    - all 320 `database/text/*.txt` rewritten by the build (git shows no content change in them);
    - `rule/STATUS.md` rewritten (no content change);
    - six pickles in the git-ignored `.cache/remote/20261227T195304Z/` (see §4).
  - No stray copy of the downloaded PDF is in the repository: `find -iname "*SDA1929*"` finds only the two new files.
- **clause.csv and files.csv add only the new document.**
  - A row-by-row comparison of clause.csv with `HEAD`: 240 rows added, all `doc_id=sg.sda1929`; 0 removed; same header.
  - files.csv adds exactly `raw/sg/sg.sda1929.pdf` and `text/sg.sda1929.txt`.
  - database.sqlite, opened read-only: doc 320, clause 44462, param 991, decision 57; 240 clauses of sg.sda1929.
- **The file.**
  - `sha256sum` = `dc076d53…a8f7`, which equals doc.csv and files.csv.
  - 885654 bytes; starts `%PDF-1.7` and ends `startxref 881116 %%EOF`.
  - 240 pages (pypdf).
  - The cover (text/sg.sda1929.txt, line 1 on) reads: "STAMP DUTIES ACT 1929 / 2021 REVISED EDITION … Informal Consolidation – version in force from 9/3/2025".
  - The last page is the end of the comparative table (pypdf, page 240), so the PDF is complete.
  - PDF CreationDate is `D:20250210175838+08'00'`.
- **The doc row** (doc.csv:321, parsed with csv: 15 fields like all 320 rows, no duplicate id):
  - id `sg.sda1929` (§4.2 naming `<jur>.<short name>`, like `sg.ita1947` at doc.csv:96);
  - type `law`;
  - category `9` (§2 item 9: stamp duty on share transfers);
  - title as the cover;
  - lang `en`;
  - `authentic` empty (treaties only);
  - effective_from `2025-03-09` (cover "9/3/2025", day/month);
  - `url` `https://sso.agc.gov.sg/Act/SDA1929?ViewType=Pdf`: the original official address, without the archive's cache-buster `&_=20200724040506`;
  - `note` opens with "Internet Archive 存档 20250401065130" plus the `id_` address, as spec §4.1 step 7 (database_spec.en.md:239-241) and :244/:276 require.
  - `alt_url` is empty, as in all 320 rows; this is not specific to this row.
- **The capture choice.**
  - The CDX listing of `sso.agc.gov.sg/Act/SDA1929*` (6805 rows, fetched 2026-12-27) shows 20250401065130 as the latest 200 capture of `/Act/SDA1929?ViewType=Pdf`.
  - Every later PDF capture is of a `/Historical/2018…` or `/Historical/2019…` version (20250401100900, 20260128041000, 20260206172714, 20260206193039).
  - No PDF or whole-Act capture exists with `ValidDate=` or `Historical/` dated 2025 or 2026.
  - So no archived copy of a later version exists, and this capture was the right one to take (but see F1).
- **The three blocked rows now count as resolved.**
  - blocked.csv:2-4 are the three sg.sda1929 rows.
  - `unresolved_blocked` (build.py:2152-2154) keeps only blocked ids not in doc.csv. STATUS.md:16 now shows "unresolved downloads 3" and the list at STATUS.md:495-497 names only vn.gdt.dta-list, in.itd.dtaa-list and id.dgt.dta-list.
  - In the committed STATUS.md the count was 2. That file was older than the blocked rows added in `39f986c` (that commit did not touch STATUS.md), so this diff also catches up on those three rows. That is expected of a rebuild.
- **Build numbers.**
  - STATUS.md:15 errors/warnings `0 / 123` (warnings unchanged from HEAD).
  - `build.py --jur sg` printed `acceptance sg: PASSED (errors=0 gaps=0)`.
  - My rule build against the local folder printed `rules=453 variables=94 predicates=11 decisions=205 tests=1368 failed=0 errors=0 coverage_gaps=24`. Its STATUS.md is identical to `rule/STATUS.md` after the header.
  - No rule or parameter cites sg.sda1929: `grep -c` gives 0 in database/param.csv, database/decision.csv and rule/*.csv.
  - The stamp parameters `sg.restructure.stamp_rate` and `stamp_base` still cite sg.iras.stamp.shares, as session_log.md:370 says.
- **Ledger row 97** is true on these points:
  - the owner's words (as in the coordinator's message);
  - capture, 240 pages, %%EOF, §4.1 step 7;
  - errors 0, sg PASSED (gaps 0), rule build 1368/0;
  - "id, vn, in treaty lists still wait" (STATUS.md:485-487).
- **"Not uploaded" holds.**
  - `database/.pulled/*`, which upload.py rewrites after every upload (spec :379), was last written 2026-12-27 20:55:40 +0100.
  - The remote's `uploaded_at` read at 23:49 was still `20261227T195304Z` (the cache folder name, dbsource.py:131).
- Ledger row 96 still says sg.sda1929 is not closed. It is a dated earlier row and row 97 follows it, so the ledger keeps both, as it should.

## 3. Findings

**F1: the registered text has been superseded twice, and no record says so.**
- **The current version is later.** The official SSO page archived at 20260109042655 (`https://sso.agc.gov.sg/Act/SDA1929?ProvIds=P18-`, fetched with `id_`) reads "Current version as at 09 Jan 2026". Its version timeline lists:
  - the registered version as `/Act/SDA1929/Historical/20250309?DocDate=20250703&ValidDate=20250309` (S 669/2023);
  - then `/Act/SDA1929/Historical/20250704?…ValidDate=20250704` (Act 5 of 2025);
  - then the current version, "find current version as at 01 Oct 2025", with the PDF link `/Act/SDA1929?ValidDate=20251001&ViewType=Pdf&_=20251002191426`.
- **So the version in force from 9/3/2025 ended on 2025-07-03** and is not the version in force on 2026-12-27.
- **The records do not reflect this:**
  - doc.csv:321 leaves `effective_to` empty, which reads as current. Spec :150 says "fill in only when known", and it is now known from the official timeline.
  - The note gives no hint that a later version exists.
  - session_log.md:369 calls the copy "the latest capture of the current-version PDF". That is true of the URL, but it does not say that the version is no longer current.
  - The open item (session_log.md:370 and the note: "replace it with the original file (`--force`)") does not say that the replacement will be a different version: in force from 2025-10-01, or later.
  - Spec §4.1 (database_spec.en.md:225) asks for the current consolidated version and, where there is none, for the amendments.
- **Not verified:** whether Act 5 of 2025 or the 2025-10-01 change touch the duty on share transfers. No parameter cites this document today.
- **Fix:**
  - Record `effective_to` 2025-07-03, for example by re-registering with `--force --effective-to 2025-07-03`. The supervisor can choose the means: spec :280 allows direct doc.csv edits only for categories.
  - In the note, the session record and ledger row 97, say that later versions exist (2025-07-04, Act 5 of 2025; 2025-10-01, current as at 2026-01-09), that none is archived, and that the replacement is the newer version.

**F2: the session record does not follow the prescribed format.**
- **The format.** collection_task_sheet.en.md:142-160 prescribes these lines: Registered, Download failures, Parameters added, Absence records added, Slicing problems, Rate-table mismatches, Handoff to a person, Tool changes and Acceptance. It adds "Write `none` for an empty item; do not delete the line". The section before follows it (session_log.md:350-365).
- **The new section** (session_log.md:367-372) uses Done / Still open / Slicing / Acceptance instead. It leaves out Registered, Download failures, Parameters added (0), Absence records added (0), Rate-table mismatches, Handoff to a person and Tool changes.
- **The slicing line is missing its prescribed wording.**
  - The section says "the PDF is sliced by page (240 clauses)". It does not have the line "sg.sda1929 sliced as page, 240 clauses" that spec :312 prescribes for a law sliced by page.
  - build.py:1848 looks for exactly `re.escape(doc) + r" sliced as (whole|page)"`.
  - No parameter cites `sg.sda1929#p…` today, so no warning appears now. The first parameter that cites a page of this document would raise the §4.3 warning.
- **Fix:** rewrite the section in the task-sheet format, including the line "sg.sda1929 sliced as page, 240 clauses".

## 4. Observation (not a finding)

The six pickles in `.cache/remote/20261227T195304Z/` were written between 23:49:27 and 23:49:52 +0100:
- after the library build (STATUS.md 23:49:16);
- before `rule/STATUS.md` (23:49:52).

dbsource.py writes them only when one of its processes reads the remote tables (dbsource.py:133-163). It reads the remote whenever `tax_db` resolves to `supabase` from the environment or from `.env`, whatever `--db` says (dbsource.py:4, :54-55; rule/tools/build.py:403-407). So the supervisor's rule build probably read Supabase rather than the local folder.

Which process wrote the pickles is not verified. The claimed result does not depend on it: my run with `tax_db=folder` against the local library gives the same 453/1368/0 and an identical STATUS.md. For checks of local library changes, set `tax_db=folder`, as the brief does.

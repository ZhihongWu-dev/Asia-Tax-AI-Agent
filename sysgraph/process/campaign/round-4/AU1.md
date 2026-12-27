> **Historical record.** A report of round 4 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 4 (closing): auditor AU1 (workers L and T)". It describes
> the working tree of that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1:
> fix the open defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase
> 1, round 1" to "round 4"). Line numbers are those of the tree at the time of writing. Current instead: the closing
> of each defect in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 4 (closing): auditor AU1 (workers L and T)

2026-12-27, read-only. Baseline: my round-2 PASS (`round-2/AU1.md`, written 13:19:17).

## Nothing changed in L's and T's paths since round 2

- **No file newer than my round-2 report.** Ran `find database export apps/web sysgraph/process/campaign/kit-patches
  -type f -newer round-2/AU1.md`, without `__pycache__`, `node_modules` and `dist`. Result: no file.
- **Same changed files as in round 2.** Ran `git status --short -- database export apps/web kit-patches` (HEAD is still
  `5c94492`, uncommitted). The list matches what I audited:
  - the six tracked database files;
  - `export/export.py`, `export/README.md`, `export/README.zh.md` and the new `export/test_export.py`;
  - the four `apps/web/src` files, `THIRD_PARTY_NOTICES.txt` and the two deleted logo marks;
  - `kit-patches/`.
- **Kit files untouched.** `find database/tools database/viewer database/kit_root database/samples database/*.md
  -newermt "2026-12-27 12:00"` lists only the four tracked tools and the two tracked MCP spec files.

## Checks

| Command | Last line |
|---|---|
| `python export/test_export.py` | `export checks: PASSED` (8 checks) |
| `python database/tools/test_mcp_server.py --root database` | `tax-db checks: PASSED` |
| `python sysgraph/tools/build.py --check --block L` | `nodes=5542 edges=25796 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=855fe0cd2010f704` |

## DEFECTS.md markings against my audit

Read: `sysgraph/process/defects/DEFECTS.md` rows 2, 4-9, 37-41, 46, 53, 57, 58, 60 and 63, and `campaign/OWNER.md` rows 2-5.

| Row | Marking | Agrees with my audit |
|---|---|---|
| 2, 5, 6, 60 | Fixed | yes (round 1 PASS) |
| 7 | Fixed (tracked part) + kit patch L-07 under OWNER row 2 | yes |
| 9 | Closed: export test Fixed, copies By design, kit tests OWNER row 3 | yes |
| 38 | Closed: spec names Fixed (item 2), kit text L-38 under OWNER row 2 | yes |
| 4, 37, 46, 57 | Owner decision, OWNER row 2, patches L-04, L-37, L-46, L-57 | yes. OWNER row 2 lists items 4, 7, 37, 38, 46, 57 |
| 8 | Owner decision, OWNER row 4 | yes. OWNER row 4 = `pull.py:194-201, 322, 247-286` |
| 39 | Owner decision, OWNER row 5 | yes |
| 53 | By design | yes |
| 58 | Fixed, round-2 guard after AU1 | yes (round 2 PASS) |
| 63 | Fixed, both specs | yes (round 1, plus `case_mcp_spec.md:143`) |
| 40, 41, 65 | Fixed (T) | yes (round 1 PASS) |

My round-1 note N7 is resolved: `OWNER.md` now holds L's questions as rows 2-5.

**Note, not a finding (for N3).** Three rows keep an older marking after the new one, and read alone that text
contradicts the new marking:
- row 9: "the duplicated constants and the missing tests stay open";
- row 41: "the UI parts … are not";
- row 46: "Candidate 2026-12-27".

The leading bold marking is the current one. A later reader would be helped by "superseded" in front of the older text.

## Verdict

No change since round 2; checks pass; markings agree with the audit.

VERDICT: PASS

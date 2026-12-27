> **Historical record.** A report of round 2 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 2: auditor AU1 (workers L and T)". It describes the working
> tree of that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open
> defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to
> "round 4"). Line numbers are those of the tree at the time of writing. Current instead: the closing of each defect
> in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 2: auditor AU1 (workers L and T)

2026-12-27, read-only. Scope: my round-1 finding F1 (`round-1/AU1.md`, defect 58, `export/export.py`) and any change in
L's and T's paths since round 1. Read: `BRIEF-AUDIT.md`, `round-2/L.md`, `git diff export/`, `export/test_export.py`.

## F1: the deletion guard of `export/export.py` — **PASS**

**The code now** (`export/export.py`, `previous_files` and the end of `main`):
- a `files` value that is neither an object nor a list gives an empty set;
- a name counts only if it is a non-empty `str`, has no anchor (`p.anchor`: drive or root) and no `..` part;
- the name must also resolve strictly inside `out.resolve()` (`target != root and target.is_relative_to(root)`);
- `main` deletes only resolved paths that this run did not write, and only when they are files (`if target.is_file()`).

The docstring and both READMEs now say that only names inside `--out` count.

**Reproduced independently.** My own script in scratch ran the current `export/export.py` as a subprocess, once per
case. Each time, a fresh `--out` held a hand-made `manifest.json` listing a `victim.txt` beside `--out`:

| Name listed in the previous manifest | rc | victim kept |
|---|---|---|
| rooted `/Users/…/victim.txt` (my round-1 case) | 0 | yes |
| rooted with a backslash `\Users\…\victim.txt` | 0 | yes |
| drive, absolute `C:\…\victim.txt` | 0 | yes |
| drive-relative `C:victim.txt` (also placed a copy in the cwd) | 0 | yes, both |
| `../victim.txt` | 0 | yes |
| `tables/../../victim.txt` | 0 | yes |
| UNC `//localhost/C$/…/victim.txt` | 0 | yes |

| Malformed manifest | rc | manifest written afterwards |
|---|---|---|
| `files` = list of objects `[{"path": "a.csv"}]` | 0 | 39 files (the full run) |
| `files` = `[["x"], 3, null, ""]` | 0 | 39 |
| `files` = `"abc"` / `5` | 0 | 39 / 39 |
| manifest itself a list `[1, 2]` | 0 | 39 |

**Legitimate deletion still works.** After a normal run I added two stale names to its manifest and created both
files: `jurisdictions/zz.json`, and `jurisdictions\zz2.json` spelled with a backslash. A rerun deleted both.

**L's tests.** The updated `export/test_export.py` has 8 checks. Two are new: the victim listed four ways, and the
list-of-objects manifest. It now exports into `<tmp>/out`, so the victim really lies outside `--out`.

## No regression since round 1

- `find … -newer round-1/AU1.md` over these paths lists only the four `export/` files above:
  - `database/` (tracked files and kit, two levels deep, without `raw/` and `text/`);
  - `export/`;
  - `apps/web/src`, `apps/web/public`, `index.html`, `package.json`, `vite.config.ts`;
  - `sysgraph/tools/` and `kit-patches/`.
- `git status` for `database`, `apps/web` and `kit-patches` is as in round 1. No `database/*.csv` or
  `export/mapping.csv` change.
- Kit files: nothing in the ignored kit was modified since round 1, so the round-1 hash and mtime result stands.
- `export/_round1_export.py`, L's temporary copy, is gone: `ls export/` shows `README.md`, `README.zh.md`, `export.py`,
  `mapping.csv`, `out`, `test_export.py`.
- `export/out/` is the git-ignored default output (`.gitignore:68`), dated 2026-12-19, so it predates the campaign.
- T's area is unchanged since round 1, so I did not repeat round 1's `npm run build` (it built then).

## Checks run

| Command | Last lines |
|---|---|
| `python export/test_export.py` | 8 × `ok`, `export checks: PASSED` |
| `python database/tools/test_mcp_server.py --root database` | `tax-db checks: PASSED` |
| `python sysgraph/tools/build.py --check --block L` | every block 0 in every column; `nodes=5540 edges=25781 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=10bc3b29f03d1f0c` |

## Round-1 notes still open (not findings)

N1 (`time` missing from the spec's find-log field list), N4 (graph rows to requote when the owner applies `L-37`), N5
(§1 "Agents want…"), N6 (`database/tools/__pycache__`), N7 (`OWNER.md` entries). Status not re-verified this round,
except that none of these files changed.

## Verdict

F1 fixed; no other finding in L's or T's area.

VERDICT: PASS

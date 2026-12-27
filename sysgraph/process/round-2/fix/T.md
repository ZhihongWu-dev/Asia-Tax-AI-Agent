> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 2:
> "Round 2, after the audit: block T". It records the state of the graph and the repository on 2026-12-25, the day it
> was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 |
> MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current
> instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Round 2, after the audit: block T

Brief: `round-2/fix/BRIEF-AUDIT-FIX-2.md` (the common part and part T); finding `round-2/audit/AC.jsonl` AC-R2-03.
Log: `round-2/fix/T.jsonl`, 2 lines.

**AC-R2-03: holds, fixed.**
- `database/viewer/index.html` reads the `localStorage` key `libmap-lang` at line 89 and writes it at line 107.
- The file is git-ignored (`.gitignore:90`) and declared local-only (`blocks/L/local_files.jsonl:27`).
- Spec §6 item 15 is now worded to cover every page of the repository, and it names the viewer. Both languages were
  changed.

**Sibling search for AC-R2-03.** Pattern: `localStorage|sessionStorage|indexedDB|document.cookie`.
- `git grep --untracked`, without the bulk folders and `sysgraph/`, finds only the three `apps/web` files the item
  already names.
- Reading every declared local-only file finds the viewer, plus `database/tools/fetch.py:92`. That line is a comment
  about a remote site's cookie, not browser storage of the repository.

**S132 siblings in block T.** Three sections of `sysgraph_spec.md` govern one thing and had no section-level edge. Each
now has a `specifies` edge:
- §4.2 → `sysgraph/tools/query.py`
- §1.3 → `sysgraph/schema/edge_types.csv`
- §1.2 → `sysgraph/schema/node_kinds.csv`

§5.1–5.4, §6 and §7 govern no single thing. `blocks/T/NOTES.md` now says so in one line; the file is at 60 lines.

**Checks.**
- `build.py --check --block T`: 0 in all six columns.
- Full check: `nodes=5526 edges=25269 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0`.
- `selftest.py`: 523 cases, 0 failed. The first run failed one case, "G1 the copy of the sources builds twice to the
  same hash", and the immediate rerun passed. The self-test copies only `blocks/` and `schema/`, and reads the
  repository's other files live. A block editing those files between the two builds changes the hash. This is
  inferred, not verified.

**Read:**
- In full: the brief and the finding.
- In part: `sysgraph_spec.md` §1.2, §1.3, §4.2 and §6; `database/viewer/index.html` lines 89 and 107; the declared
  local-only files, searched for the pattern.

**Unverified:** the cause of the one self-test failure.

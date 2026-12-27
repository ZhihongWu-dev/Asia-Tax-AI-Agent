> **Historical record.** A report of round 2 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 2: worker L". It describes the working tree of that day;
> phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce
> move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line
> numbers are those of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 2: worker L

2026-12-27. One finding, AU1 F1 (`round-1/AU1.md`), on my fix of defect 58 in `export/export.py`.

## F1: the deletion guard of `export/export.py`

**Verified now: yes, both parts.**
- (a) Python 3.11 on this machine: `Path('/Users/x').is_absolute()` is `False`, its `anchor` is `\`, and
  `Path('C:/o') / Path('/Users/x')` is `C:\Users\x`. A rooted name in the previous manifest therefore passed the round-1
  guard (`".." not in parts and not is_absolute()`), and `(out / name).unlink()` deleted a file outside `--out`.
- (b) A manifest whose `files` is a list of objects made `Path(dict)` raise `TypeError` outside the `try`.

**Change (`export/export.py`):**
- `previous_files` (`:111-130`) skips a `files` value that is neither an object nor a list (`:118`), and any name that
  is not a non-empty string. It also skips a name with an anchor (drive or root) or a `..` (`:125`), and a name that
  does not resolve strictly inside `out.resolve()` (`:128`). It returns resolved paths.
- `main` deletes only those resolved paths that this run did not write, and only when they are files (`:185-187`); the
  comparison is by resolved path, so a name spelled with backslashes is still matched.
- The docstring and both READMEs say that only names inside `--out` count.

**Test (`export/test_export.py`):** two new checks.
- A victim file beside `--out` (in the same temporary folder) is listed four ways: rooted `/Users/...`, with a drive,
  `../victim.txt` and `tables/../../victim.txt`. It survives.
- `files` as a list of objects (plus `["x"]`, `3`, `null`) is ignored, and the run completes with the right manifest.
- The test now runs the export into `<tmp>/out`, so the victim lies outside it.

## Checks
- `python export/test_export.py`: 8 × `ok`, `export checks: PASSED`.
- The same test against the round-1 code (a temporary copy `export/_round1_export.py`, removed after the run): the
  victim check FAILs, and the list-of-objects case dies with `TypeError: expected str, bytes or os.PathLike object, not
  dict`. The new checks catch both defects.
- `python sysgraph/tools/build.py --check --block L`: 0 in every column.

## Graph (block L)
- **edges.jsonl:**
  - 368 (`main --writes--> pat:export/out/`): requoted to `target.unlink()`; attribute `mode` and note updated.
  - 888 (`previous_files --reads--> manifest.json`): requoted to the inside-check, note updated.
- **dismissed.jsonl:** + `data:export/test_export.py:victim.txt` (a file in the test's own temporary folder).
- **countersign.jsonl:** + W's `sec:AGENTS.md#checks --documents--> cmd:export/test_export.py` (`AGENTS.md:45`), confirmed.

## Proposed marking
Item 58 stays Fixed (2026-12-27), now with the guard of round 2.

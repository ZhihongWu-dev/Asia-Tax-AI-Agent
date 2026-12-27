> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 4:
> "Round 4, the minors: block T". It records the state of the graph and the repository on 2026-12-25, the day it was
> written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current instead:
> the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Round 4, the minors: block T

Brief: `round-4/fix/BRIEF-MINORS.md`, part T. Finding: `round-4/audit/AF.jsonl` AF-R4-01. Log: `round-4/fix/T.jsonl`
(1 line).

**AF-R4-01: holds, fixed.**
- **The check.** A `grep dangling` over `sysgraph/tools/sg_*.py` finds two hits, both in `sg_curated.py`: line 253 (a
  docstring) and line 290 (the code that raises `edge.dangling`). Neither is in `sg_universe.py`. That module raises
  `attrs.missing` (line 166) and `attrs.nofile` (line 184).
- **The fix.** Spec row 362 names both messages, so its quote is now split between the two edges from §5.4:
  - the edge onto `sg_universe.py` quotes only the `attrs.nofile` half;
  - the edge onto `sg_curated.py` gains the `edge.dangling` half.
- Each of the two notes now names what its module raises, with the line numbers.
- **Sibling.** The edge onto `sg_cand.py` quotes only the `cli` candidates, and `sg_cand.py` does raise those. Nothing
  to change.

**Checks.**
- `build.py --check --block T`: 0 in all six columns.
- Full check: `nodes=5529 edges=25454 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0`.
- `selftest.py` was not run: no tool changed.

**Read:** in part, spec lines 360–364, `sg_curated.py` 253 and 290, and `sg_universe.py` 166 and 184.

## After the AGENTS.md change (S137)

**Six signatures.** W wrote six edges onto block T. I opened each in `AGENTS.md` and found all six true:
- line 23, the layout row for `sysgraph/`: the folder itself and `query.py brief|impact|path`;
- lines 42–43, the Checks lines: `build.py --check` and `selftest.py`.

All six are confirmed in `blocks/T/countersign.jsonl`, each with its sig. I took the sigs from `build.py --check
--cut`, because `query.py cut` reads the published snapshot, which is older than W's edges.

**The mirrors W proposed: added.** I read both texts:
- Spec §5 (line 329) says the graph is checked with `build.py --check` on the working tree after every change of the
  repository.
- §5.1 says to run the check and fix what fails.
- `AGENTS.md:42` gives every reader the same rule and points to §5.

It is the same rule, so by charter §5 (`CHARTER.md:218-219`) T writes `conv:graph-rebuilt-after-change --mirrors-->
conv:graph-checked-after-change`. Its evidence is the two spec lines and the AGENTS.md line. W countersigns it.

**Checks.**
- `build.py --check --block T`: 0 in all six columns.
- W's `to_sign` is 1: the new mirrors.

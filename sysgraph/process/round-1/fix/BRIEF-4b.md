> **Historical record.** A working paper of the system graph's construction, round 1, phase 4 (fixes) and the fixes
> after the audit of round 1: "Phase 4 of round 1, step 4b: the supervisor's brief (2026-12-25)". It records the state
> of the graph and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Phase 4 of round 1, step 4b: the supervisor's brief (2026-12-25)

Step 4a is closed. The supervisor's boundary build, twice the same, `selftest.py` 516 cases, 0 failed:

```
nodes=5521 edges=25177 errors=0 warnings=56 open_candidates=0 uncountersigned=7 unverified=0 hash=0af9e717ef12cd07
```

The per-block line has two columns in place of `cut_to_sign` (S125): `to_sign` (cut edges you sign) and
`own_disputed`. One more ruling: S127 at the end of `process/round-1/review/RULINGS-3.md` (what S115 point 2 requires).

Step 4b brings every column to zero but the hash. For your block, from `out/violations.csv` and `query.py cut`:

1. **`edge.redundant` (warning, G1)**: a curated row that the program now extracts itself (T's resolver follows more
   calls). Delete each row the warning names, after checking that the mechanical edge is the same relation (A 39, L 5,
   R 5, W 1).
2. **`sign.gone` (warning, G7)**: a signature row whose edge no longer exists (A removed or moved it). Delete the row
   (R rows 279 to 282, W rows 59 and 65 of your `countersign.jsonl`).
3. **`to_sign`**: sign the new cut edges as in phase 3, part (a): open the evidence and your side, `confirm` or
   `dispute` with evidence (R 4: the reads A moved to `build_products`; A 2: W's two new edges; W 1: A's `mirrors` from
   `make_codex.py`).
4. **S117 rows**: L writes one `dismissed.jsonl` row with the key `cite:database/tools/build.py:1456:§55` (both §55
   citations share it); A writes two, `cite:agent/tools/textutil.py:3:§4` and `...:§6`, each after reading the line.
   The key form is in `blocks/T/NOTES.md`.
5. Log each item in your `fix/<you>.jsonl` (append) and add a section "Step 4b" to your `fix/<you>.md`.

When you end, `build.py --check --block <you>` shows every column 0. Do not change anything else of your sources. Scratch
empty; final message at most 100 words.

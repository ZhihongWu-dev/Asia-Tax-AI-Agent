> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 2:
> "Builder W, round 2, after the audit: report". It records the state of the graph and the repository on 2026-12-25,
> the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row
> "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day.
> Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`,
> `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Builder W, round 2, after the audit: report

Read first: `round-2/fix/BRIEF-AUDIT-FIX-2.md` (in full) and `round-2/audit/AS.md:120-162`. Addressed to W: the S132
siblings `goals.en.md` #1.2, #5 and #7. AS listed them as sections that state a `conv` and have no `specifies` or
`implements`. AS did not verify them one by one; I judged each by O9 (`CHARTER.md:296`): a section-level edge is owed
where the section governs one identifiable thing.

| Section | Lines read | What it governs | Decision |
|---|---|---|---|
| §1.2 Meeting notes | `goals.en.md:17-25` | four requirement items (`req` 1.2-1, -2, -3, -5, with their `realised_by`) and one rule on the whole repository (`conv:supervisor-european-version-not-copied` governs `repo:.`) | no single thing: NOTES line |
| §5 Not done | `goals.en.md:73-77` | three prohibitions on three parts, each a `conv` with its own `governs` (`dir:optimization/` and the analysis spec §5; `optimization/move.csv`; `agent:front` and the front spec §6) | no single thing: NOTES line |
| §7 Change rules | `goals.en.md:88-92` | three rules on every design (`repo:.`), on §6's rows (`sec:goals.en.md#6`), and on the goals file and its translation | no single thing: NOTES line |

The `governs` targets were read from `out/edges.csv` (a script over the `conv` nodes whose evidence lies in
`goals.en.md`); the brief of `sec:goals.en.md#5` was asked with `query.py brief`.

**`blocks/W/NOTES.md`.** One bullet under "Project level (O11)" names the three sections and why each governs no
single thing. To keep the file at 60 lines I removed the stale line on the cut edges of phase 3 (all signed since:
`to_sign` 0), shortened the line on what was not opened, and put "none" on the heading line of the schema proposals.
No other source changed; no edge was added.

**Siblings in block W.** `goals.en.md` is the only file of the block with role `spec` (`blocks/W/file_attrs.jsonl`).
Its other sections (1.1, 2, 3, 4.1 to 4.5, 6) hold requirement items with `realised_by` edges, and §6 is governed by its
own rule. None governs one service, program or file, so there is nothing more to add.

**Counts.** 3 lines in `round-2/fix/W.jsonl`. `build.py --check --block W`: 0 in every column. Summary
`nodes=5526 edges=25269 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=6aab46f5bd6bad0d`.

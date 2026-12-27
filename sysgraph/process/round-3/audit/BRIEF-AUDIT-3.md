> **Historical record.** A working paper of the system graph's construction, the audit of round 3: "The audit of round
> 3: the supervisor's brief to the three auditors (2026-12-25)". It records the state of the graph and the repository
> on 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# The audit of round 3: the supervisor's brief to the three auditors (2026-12-25)

Round 2 (`process/round-2/audit/<X>.md`, `<X>.jsonl`): AF PASS, AC PASS (3 minors), AS FAIL (1 major, AS-R2-01). The
builders and the toolsmith have fixed every finding; none was disputed. What they did:
`process/round-2/fix/BRIEF-AUDIT-FIX-2.md` (rulings S131 and S132 of set 10, also in `process/LEDGER.md`) and each
block's log `round-2/fix/<B>.jsonl` with its report `round-2/fix/<B>.md`. In short: section-level `specifies` from the
MCP specs' §3 (and other sections that govern one service) onto their servers; AS's 14 possible siblings judged one by
one, each either an edge or a line in the block's `NOTES.md` saying why the section governs no single thing; `mirrors`
from the agent specs' tool sections onto `access.py::denied`; `depends_on ext:supabase` at `pull.py::get` and
`dbsource.py::Remote.object`; spec §6 item 15 widened. These are the builders' record: judge from the originals and the
build.

The build you audit:

```
nodes=5526 edges=25303 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=9fa944807dea5213
```

Every rule of `process/round-1/audit/BRIEF-AUDIT.md` holds as written (read it again to the end), with the changes of
`process/round-2/audit/BRIEF-AUDIT-2.md`, and these:

1. **First, your round-2 findings** (AC: AC-R2-01 to 03; AS: AS-R2-01; AF: none, and re-check that your round-1
   findings stay closed). State each `closed` or `open` with the evidence. A wrong or partial fix is a finding of this
   round. The NOTES lines that dismiss a section under S132 are in your sample space: judge them by O9 like a dismissal.
2. **Then your gates again, on the whole, with a new seed**: AC 4301, AF 4302, AS 4303. Draw new samples.
3. **Your files**: `sysgraph/process/round-3/audit/<X>.md` (first lines `verdict: PASS|FAIL` and `hash: ...`, then a
   section "Earlier findings" with each one's state, then your gates) and `round-3/audit/<X>.jsonl`, ids `<X>-R3-NN`.

Start by running `build.py --check` and seeing that it prints the hash above; if not, stop and tell me. Scratch folder
as before, empty when you end. Final message: verdict, hash, findings by severity, earlier findings closed and open; at
most 150 words.

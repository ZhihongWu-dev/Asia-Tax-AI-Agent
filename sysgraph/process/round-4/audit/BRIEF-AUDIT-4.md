> **Historical record.** A working paper of the system graph's construction, the audit of round 4: "The audit of round
> 4: the supervisor's brief to the three auditors (2026-12-25)". It records the state of the graph and the repository
> on 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# The audit of round 4: the supervisor's brief to the three auditors (2026-12-25)

Round 3 (`process/round-3/audit/<X>.md`, `<X>.jsonl`): AF PASS (1 minor), AC PASS (2 minors), AS FAIL (1 major,
AS-R3-01). Every finding was fixed; none was disputed. What was done: `process/round-3/fix/BRIEF-AUDIT-FIX-3.md`
(rulings S133 to S136 of set 11, also in `process/LEDGER.md`) and each block's `round-3/fix/<B>.jsonl` and `<B>.md`. In
short: the `nocaller` candidate now covers exported TypeScript symbols used by name (spec §5.5, §6 item 1); W closed
the 41 it found with 113 curated `calls`, 20 of them from the file where a non-exported function holds the line (spec
§6 item 9); A gave the agent specs' sections that govern one agent a `specifies` onto it; T gave spec §5.4 its edges;
W added two `mirrors`. These are the builders' record: judge from the originals and the build.

The build you audit:

```
nodes=5529 edges=25454 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=aebb9beff7d34962
```

Every rule of `process/round-1/audit/BRIEF-AUDIT.md` holds as written (read it again to the end), with the changes of
`process/round-2/audit/BRIEF-AUDIT-2.md` and `process/round-3/audit/BRIEF-AUDIT-3.md`, and these:

1. **First, your round-3 findings** (AF: AF-R3-01; AC: AC-R3-01, -02; AS: AS-R3-01, -02), and see that the earlier
   ones stay closed. State each `closed` or `open` with the evidence. A wrong or partial fix is a finding of this round.
   The 113 new TypeScript `calls` and the new TypeScript candidate check are in your sample space like anything else.
2. **Then your gates again, on the whole, with a new seed**: AC 4401, AF 4402, AS 4403. Draw new samples.
3. **Your files**: `sysgraph/process/round-4/audit/<X>.md` (first lines `verdict: PASS|FAIL` and `hash: ...`, then a
   section "Earlier findings", then your gates) and `round-4/audit/<X>.jsonl`, ids `<X>-R4-NN`.

Start by running `build.py --check` and seeing that it prints the hash above; if not, stop and tell me. Scratch folder
as before, empty when you end. Final message: verdict, hash, findings by severity, earlier findings closed and open; at
most 150 words.

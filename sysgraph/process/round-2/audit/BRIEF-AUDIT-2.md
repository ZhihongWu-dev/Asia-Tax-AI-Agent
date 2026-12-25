# The audit of round 2: the supervisor's brief to the three auditors (2026-12-25)

You audited round 1 (`process/round-1/audit/<X>.md`, `<X>.jsonl`): AF PASS, AC FAIL, AS FAIL. The builders and the
toolsmith have fixed every finding; none was disputed. What they did: `process/round-1/fix/BRIEF-AUDIT-FIX.md` (the
rulings S128 to S130 of set 9, also in `process/LEDGER.md`), `BRIEF-AUDIT-SIGN.md`, and each block's log
`fix/<B>.jsonl` with its sections "After the audit" and "Signing after the audit" in `fix/<B>.md`. Beyond your findings
W gave realisers to 7 more requirement clauses, A added 30 more `mirrors` between specs and reworded their notes, and
T added `build.py --try` (spec §5.6) and named the constant `REASON_MIN`. These are the builders' record: judge from
the originals and the build.

The build you audit:

```
nodes=5526 edges=25264 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=ea100856e680b1da
```

Every rule of `process/round-1/audit/BRIEF-AUDIT.md` holds as written (read it again to the end: the charter, the
supreme rules, the hard limits, how to judge, your gates and their methods), with these changes:

1. **First, your round-1 findings** (charter §10, "Every round audits the whole"). For each, re-open the originals and
   the current build and state it `closed` or `open`, with the evidence. A fix that is wrong or partial is a finding of
   this round. Look also at the siblings the builders say they found: a sample of what they added is in your gate's
   sample space like anything else.
2. **Then your gates again, on the whole, with a new seed**: AC 4201, AF 4202, AS 4203. Draw new samples; do not reuse
   the items of round 1 except where you re-check a finding.
3. **Your files**: `sysgraph/process/round-2/audit/<X>.md` (first lines `verdict: PASS|FAIL` and `hash: ...`, then a
   section "Round-1 findings" with each one's state, then your gates as before) and `round-2/audit/<X>.jsonl`, ids
   `<X>-R2-NN`. Nothing else is yours to write.
4. AS: the spec now says how to try a change on a copy (§5.6); follow it as someone who has only the spec.

Start by running `build.py --check` and seeing that it prints the hash above; if not, stop and tell me. Scratch folder
as before, empty when you end. Final message: verdict, hash, findings by severity, round-1 findings closed and open; at
most 150 words.

verdict: PASS
hash: 3a34211f476adcb3

# Campaign phase 2, round 5, follow-up: auditor AU3

This file covers my two follow-ups to `phase2-round-5/AU3.md`, which found one minor problem (F1) in the LEDGER row
"CAMPAIGN phase 2". In both follow-ups I was read-only and wrote only this file. `python sysgraph/tools/build.py
--check` gave `nodes=5587 edges=26237 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0
hash=3a34211f476adcb3` each time.

## Follow-up 1 (my result went in the hand-back only, as asked)

I checked the corrected row against the reports.

**What was right:**
- **Rounds:** the row says "rounds 1-5", and the folders `phase2-round-1/` to `-round-5/` exist.
- **Headers:** the row says "118 files (117 now: …)". 117 changed files carry an N3 header (`git diff` per file:
  `^+> **`). The `case_end2end/README.md` header was removed again, as `HISTORY.md` records.
- **AU1, 3 then 4:**
  - round 1: F1-F3 at `phase2-round-1/AU1.md:78, 94, 122`;
  - round 4: F1-F4 at `phase2-round-4/AU1.md:57, 66, 70, 82`;
  - the row calls round-4 F2 "a reversed sentence in orchestration §2". That is fair: §2 called the earlier edition the
    one "for other facts", when it is the later one (`phase2-round-4/AU1.md:66-68`).
- **AU2, 1 then 1 then 1:** round-1 F1, round-2 F2 and round-3 F1. Its PASS is `phase2-round-4/AU2.md:1`.
- **AU3, 5 then 2:** P2-1 to P2-5 (P2-5 included), then my round-4 F1 and F2.
- **AU1 PASS in round 5:** `phase2-round-5/AU1.md:1` is `verdict: PASS`.

**What was wrong:** the row cited `phase2-round-5/AU3.md` for an AU3 PASS. That file's first line is
`verdict: FAIL (1 minor finding, …)`, so the row named a file that said the opposite. I found 1 finding.

**Not verified:** the rule slip "recorded from block A's hand-back in round 2". Hand-backs are not on disk, and no file
under `sysgraph/process/` records it. The row names its source, so this is not a finding.

## Follow-up 2 (this file)

The row now reads: "AU2 PASS in round 4 (`phase2-round-4/AU2.md`); AU1 PASS in round 5 (`phase2-round-5/AU1.md`); AU3
FAIL in round 5 on this row's tally (`phase2-round-5/AU3.md`), then PASS on its follow-up after the row was corrected
(`phase2-round-5/AU3-followup.md`)."

Each citation now matches its file:
- `phase2-round-4/AU2.md:1` is PASS;
- `phase2-round-5/AU1.md:1` is PASS;
- `phase2-round-5/AU3.md:1` is FAIL, and its finding was this row's tally;
- this file is PASS.

The rest of the row is as I checked it in follow-up 1. "All fixed" holds: the last open finding, the row's own tally,
is corrected.

The finding of follow-up 1 is closed, and nothing new was found.

VERDICT: PASS

> **Historical record.** A working paper of the system graph's construction, round 1, phase 4 (fixes) and the fixes
> after the audit of round 1: "After the audit of round 1: the fixes (the supervisor, 2026-12-25)". It records the
> state of the graph and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# After the audit of round 1: the fixes (the supervisor, 2026-12-25)

The three auditors judged `hash=9092a0a4e80f5caa`: AF PASS, AC FAIL, AS FAIL (`process/round-1/audit/<X>.md` and
`<X>.jsonl`). No blocker. Two majors, each resting on one item: AC-R1-01 (G9 files 28 of 32 = 87.5 %, four files each
lacking one relation) and AS-R1-01 (one management question answered incompletely). Eleven minors (AC 3, AF 2,
AS 6; AS-R1-07 is the supervisor's and done, see S130). Charter §10: fix,
then every auditor re-checks its findings and audits the whole again on one new hash.

Rulings for this step (set 9, written into the ledger):

- **S128.** AS asked whether G10's threshold (11 of 12) governs, or §9's list where a question answered wrongly is a
  major. Both are §9 as written, and the verdict PASS asks for no major: the severity list governs, as AS applied it.
  The question is moot once AS-R1-01 is fixed.
- **S129.** AC-R1-03, the browser's localStorage: a store in the client's browser lies outside the checkout, like the
  outputs of S119. Not modelled; T states the limit in spec §6 (both languages) with the three places AC names.
- **S130.** AS-R1-07 is the supervisor's: the scratch folder `S` is emptied (46 files deleted; the ledger and the files
  under `process/` are the record).

Every owner: re-verify each finding from the originals first (charter §8, "Fix"), fix it or dispute it with evidence,
look for siblings of the same cause, and log in `process/round-1/fix/<you>.jsonl` (append) and a section "After the
audit" in `fix/<you>.md`. `build.py --check --block <you>` ends at 0 in every column except `to_sign`, which the
signing step closes. Charter §11 unchanged; scratch empty; final message at most 120 words.

## W

- AS-R1-01 (major): `req:goals.en.md#4-7a --realised_by--> file:agent/tools/sections.py`, and check every clause of 4-7a
  for its realiser. Then look at the other requirements of `goals.en.md` and `临时方向.md` with more than one clause:
  does each clause have a realiser? (AS sampled one of 60; the auditors draw new ones next round.)
- AC-R1-02: `governs` from `conv:collector-side-not-in-git` onto what AGENTS.md:27 names that the edges miss (the
  folders or the 11 files). These are cut edges: L signs them.

## A

- AC-R1-04: the `mirrors` from `sec:agent/analysis_agent_spec.md#3` onto the sections of
  `agent/orchestration_cli_spec.md` it restates (§17; §15 for the render step), with the evidence lines; and any other
  section of the agent specs that restates another spec's rule without such an edge (look for siblings).

## T

- AF-R1-01, AF-R1-02: the two notes, reworded to what the code does.
- AS-R1-02: spec §5.4 and §6, the limit for quotes on two or three lines (and a warning in the build if you can make it
  cheap and tested).
- AS-R1-03: `RuleSet`, not `Context.__init__`, in §6 item 4.
- AS-R1-04: the column "curated nodes" of `MAP.md` counted as its definition says, or the definition restated.
- AS-R1-05: the 10 characters as a named constant in one place of the tools, listed in spec §7.
- AS-R1-06: spec §5, how to try a change on a scratch copy (or an option that points the build at a copy), tried by
  you once as the spec says.
- AC-R1-03 (S129): the limit in spec §6.
- `selftest.py` green; both languages say the same.

## Then

The supervisor builds; L signs W's new `governs` edges and A signs W's new `realised_by` edge (the signing step, as
4b); the supervisor builds again and the three auditors audit round 2.

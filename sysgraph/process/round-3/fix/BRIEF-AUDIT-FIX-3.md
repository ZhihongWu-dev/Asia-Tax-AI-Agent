> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 3:
> "After the audit of round 3: the fixes (the supervisor, 2026-12-25)". It records the state of the graph and the
> repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# After the audit of round 3: the fixes (the supervisor, 2026-12-25)

The three auditors judged `hash=9fa944807dea5213` (`process/round-3/audit/<X>.md`, `<X>.jsonl`): AF PASS (1 minor),
AC PASS (2 minors), AS FAIL (1 major). Every earlier finding is closed. Charter §10: fix, then all three audit round 4
on one new hash.

Rulings for this step (set 11, written into the ledger):

- **S133.** AS-R3-01 holds. Spec §6 item 1 lists "TypeScript calls" among the calls the program does not resolve, and
  the same item says what follows: "a block writes the call by hand" (`sysgraph_spec.md:424-431`). It is the block's
  duty, not an accepted gap. W's note (`blocks/W/NOTES.md:21`) curated only the chain from `main.tsx` to the components
  that call the API, so helpers such as `RunPanel.tsx::whoRuns` (called at `RunGraph.tsx:127`, `RunPanel.tsx:148`) have
  no caller. The check that should catch this, `nocaller` (`tools/sg_cand.py:613`), looks at Python only.
- **S134.** So two fixes, in this order. **T** extends `nocaller` to TypeScript: an exported TypeScript symbol that is
  used by name (`name(`, `<Name`, or passed as a value) in its own file or in a file that imports it, and that has no
  incoming `calls`, is an open candidate; tested in `selftest.py`; spec §5.5 and §6 item 1 say so (both languages).
  Then **W** closes every candidate on W's symbols: a curated `calls` from the exported symbol that holds the calling
  line (`dynamic=yes` only where the call goes through a value), or a dismissal with a reason.
- **S135.** AS-R3-02 holds: by O9 one agent is one identifiable thing, so a "Does not" section that governs one agent
  takes a section-level `specifies` onto it; front and review alike (and analysis, if its section has none).
- **S136.** AF-R3-01 holds: spec §5.4 is a table of the messages the build prints; T gives it a section-level edge onto
  the code that raises them, or a NOTES reason that holds under O9.

Every owner: re-verify each item from the originals first, fix it or dispute it with evidence, look for siblings, log in
`process/round-3/fix/<you>.jsonl` and `round-3/fix/<you>.md`. `build.py --check --block <you>` ends at 0 in every
column except `to_sign`. Supreme rules; repo outside `sysgraph/` read-only; ignore AGENTS.md's "Read this first";
never open `.env`, `key.md`, `database/.env` or `.codex/runtime*/`. Scratch empty; final message at most 100 words.

## T (first)

- S134: `nocaller` for TypeScript, as above. When it is in, report the candidate count per block and tell nobody else
  to start; the supervisor sends W on.
- AF-R3-01 (S136).

## W (after T)

- AS-R3-01 (S134): close every TypeScript `nocaller` candidate on your symbols.
- AC-R3-01: `README.md` "How a case runs" (lines 30-38) restates orchestration §8 (lines 185, 187): a `mirrors` edge.
- AC-R3-02: `apps/web/public/THIRD_PARTY_NOTICES.txt` copies versions pinned in `apps/web/package.json:16-18`: a
  `mirrors` edge (the file's omissions are a system matter, in the ledger).

## A

- AS-R3-02 (S135): `front_agent_spec` §6 and `review_agent_spec` §6 (and the analysis spec's "Does not", if it has no
  edge) onto their agents; correct the NOTES line.

## Then

The supervisor checks; the end blocks sign the new cut edges; the supervisor builds twice; the three auditors audit
round 4.

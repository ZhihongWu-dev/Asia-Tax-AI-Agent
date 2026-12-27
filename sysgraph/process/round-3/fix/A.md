> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 3:
> "Block A after the audit of round 3 (builder A)". It records the state of the graph and the repository on
> 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Block A after the audit of round 3 (builder A)

Brief: `process/round-3/fix/BRIEF-AUDIT-FIX-3.md`, S135 and section A. Log: `round-3/fix/A.jsonl`.

## AS-R3-02: the "Does not" sections (fixed)

- **Re-read.** Each "Does not" section lists prohibitions on one agent, and its convention governs that agent:
  - front §6, `agent/front_agent_spec.md:75-81`: `conv:front-writes-no-tax-conclusion`
  - review §6, `review_agent_spec.md:110-113`: `conv:review-only-checks`
  - analysis §6, `analysis_agent_spec.md:97-100`: `conv:analysis-changes-no-facts-or-products`

  By S135 each section now `specifies` its agent. The analysis section keeps its `mirrors` of `access.py::denied` for the
  read clause.
- **Siblings, same cause.** Every other level-2 section of the three specs that had no `specifies` also governs its agent,
  so each now `specifies` it:
  - Role §1: the three file rows onto the agents quote line 15, inside §1, so they became §1's rows (S116), with the same
    quotes.
  - Inputs §2, Tools §4, Self-check (front and analysis §7, review §6a), review Procedure §5, and the prompt sections
    (front and analysis §8, review §7): 13 new rows.
  - With the three "Does not" rows that makes 16 new rows, plus the 3 moved.
  - Polish §8 is left out: the polish spec is superseded (`polish_agent_spec.md:3`) and the graph has no `agent:polish` node.
- **NOTES.** The two lines that dismissed front §6 and analysis §6 as "no single thing" are replaced by one line stating S135.
  The edge count is now 1,963.

## State

`build.py --check --block A`: every column 0. W's 41 open candidates come from T's new TypeScript check, as the
supervisor said. Scratch is empty.

## Signing (W's cut edge)

Confirmed: `sec:README.md#how-a-case-runs --mirrors--> sec:agent/orchestration_cli_spec.md#8` (sig c198e371ea7b).
README.md lines 32 and 37 restate in other words two rules of orchestration §8, lines 185 and 187:
- one client message is one front-agent turn;
- a run is its own process, so a page reload or a server restart does not stop it.
The edge's note says README line 36, but the second quote stands at line 37 (W's note; it does not change the signature).

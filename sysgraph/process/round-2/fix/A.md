> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 2:
> "Block A after the audit of round 2 (builder A)". It records the state of the graph and the repository on
> 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Block A after the audit of round 2 (builder A)

Brief: `process/round-2/fix/BRIEF-AUDIT-FIX-2.md`, section A. Log: `round-2/fix/A.jsonl`. Edges: rows 1938 to 1947 of `blocks/A/edges.jsonl`.

## AC-R2-01: the read allowlist restated (fixed, 7 `mirrors`)

- I re-read `front_agent_spec.md:52`, `review_agent_spec.md:78`, `case_mcp_spec.md:191` and `agent/tools/access.py:59-145`.
  - The per-identity lists the two sections give exist only in `access.py::denied`.
  - `case_mcp_spec.md:191` states the general rule and names no list.
  - So each `mirrors` goes onto `sym:agent/tools/access.py::denied`, written from the restating section. The case_mcp section
    already `specifies` `access.py`, so it still reaches the section through that edge.
- I read the agent specs' sections on tools and permissions, rules and does-not, and the procedure steps, for reworded
  restatements. Five more restate the same refusals: analysis §6 (line 99), review §4a (line 90), front §5 step 0 (line 67),
  review §5 step 0 (line 94) and case_mcp §6 (line 142). Each now has the same `mirrors`.
- Not done:
  - `polish_agent_spec.md` §8 is superseded; it is left without an edge.
  - The prompts handed over, at the end of each agent spec, were not read for this: not verified.
- Seen in the system, recorded in the notes:
  1. Analysis §6: the analysis "does not read … old-round reports". `access.py:119-120` and `orchestration_cli_spec.md:208` let it
     read the last delivered edition in a revision.
  2. `review_agent_spec.md:90`: both notebooks may be read after the checklist. `access.py:101-106` allows only the analysis notes,
     as review §4 and `case_mcp_spec.md:191` say.
  3. `access.py` does not split this run's products and report files by review lane (`:88-95`, `:127-128`). It splits only the
     checklists, the notebooks and the packs.
  4. Front §4 does not name `intake/withdrawn/`, which `access.py:80-81` lets the front read.
  5. Case_mcp §6 still points to the read table of §3, which line 191 supersedes.

## S132: the seven sections (each judged by O9)

| Section | Judgment | What |
|---|---|---|
| `analysis_agent_spec` §5 | `specifies` | onto `pat:cases/<case>/report/<run>/blocks/<name>.<ext>`: the rules bind the deliverables, the agent's three blocks (lines 84, 95; §3 line 25) |
| `analysis_agent_spec` §6 | `mirrors` + NOTES | the read clause mirrors `access.py::denied`; the other prohibitions are a conv on `agent:analysis`; no single thing |
| `front_agent_spec` §6 | NOTES | four prohibitions on the front's conduct, conv nodes on `agent:front`; no single thing |
| `orchestration_cli_spec` §1 | `specifies` | onto `file:agent/tools/orchestrate.py` (`claude -p` `:281`, status from files, no checkpointer `:10-11`) |
| `orchestration_cli_spec` §9.1 | NOTES | principles carried by 9.3 to 9.12a onto several files; no single thing |
| `retrieval_spec` §1 | `specifies` | onto `file:agent/tools/read_core.py` (deterministic, verbatim, no score: docstring lines 1-3) |
| `retrieval_spec` §15 | NOTES | decisions on four different things; `documents` to three `ext` already |

The NOTES lines are under "How these sources are written". Siblings: I found no other section that governs one service,
program or file and lacks a section-level edge, within the sections I read. The rest were not re-checked one by one:
not verified.

## State

`build.py --check --block A`: every column 0 except `to_sign` 1. That row is `sec:database/database_mcp_spec.en.md#4
--specifies--> mcp:tax-db`, L's new cut edge, to sign in the signing step. My new rows are all inside block A. Scratch
empty.

## Signing (L's cut edge)

Confirmed: `sec:database/database_mcp_spec.en.md#4 --specifies--> mcp:tax-db`. Section 4 governs the one service.
`mcp:tax-db` is the single entry in `.mcp.json`, and the 12 tools at `mcp_server.py:240-295` only read. The write at
`:126-132` is the find log, not a tool. Seen in the system: no generated agent definition lists `mcp__tax-db__*`, so
"shared by the three agents" is stale.


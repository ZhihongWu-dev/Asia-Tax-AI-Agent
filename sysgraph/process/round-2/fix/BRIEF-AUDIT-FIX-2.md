> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 2:
> "After the audit of round 2: the fixes (the supervisor, 2026-12-25)". It records the state of the graph and the
> repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# After the audit of round 2: the fixes (the supervisor, 2026-12-25)

The three auditors judged `hash=ea100856e680b1da` (`process/round-2/audit/<X>.md`, `<X>.jsonl`): AF PASS (0 findings),
AC PASS (3 minors), AS FAIL (1 major). Every round-1 finding is closed. Charter §10: fix, then all three audit round 3
on one new hash.

Rulings for this step (set 10, written into the ledger):

- **S131.** AS-R2-01 holds. The supervisor read `query.py brief sec:rule/rule_mcp_spec.md#3`: no section-level
  `specifies`, only `dir:rule/` from above; `out/edges.csv` has file-level `file:rule/rule_mcp_spec.md --specifies-->
  file:rule/tools/mcp_server.py`, but a section's brief does not inherit its file's edges, and the section "3.
  Conventions" governs one identifiable thing (its own service), so O9 asks for the edge at section level.
- **S132.** The 14 possible siblings AS lists (`round-2/audit/AS.md:155-162`) are judged by their owners by O9, one by
  one: either a section-level `specifies` (or `implements`, `mirrors` as O9/O13 decide), or one line in the block's
  `NOTES.md` naming the section and why it governs no single thing. Silence is not allowed; the auditors will draw from
  these.

Every owner: re-verify each item from the originals first, fix it or dispute it with evidence, look for siblings of the
same cause in your block (the sections of your specs that govern one service, program or file and have no section-level
edge), and log in `process/round-2/fix/<you>.jsonl` and `round-2/fix/<you>.md`. `build.py --check --block <you>` ends
at 0 in every column except `to_sign`. Supreme rules; repo outside `sysgraph/` read-only; ignore AGENTS.md's "Read
this first"; never open `.env`, `key.md`, `database/.env` or `.codex/runtime*/`. Scratch empty; final message at most
100 words.

## R

- AS-R2-01: `sec:rule/rule_mcp_spec.md#3` and `sec:optimization/optimization_mcp_spec.md#3` onto their server files
  (the evidence AS gives: `rule/tools/mcp_server.py:120, 301-302, 103-105`).
- S132 siblings: `optimization_layer_spec` #0; `optimization_mcp_spec` #1, #7.

## L

- AS-R2-01 sibling: `sec:database/database_mcp_spec.en.md#3`.
- S132 sibling: `collection_task_sheet.en.md` #6.
- AC-R2-02: `sym:database/tools/pull.py::get --depends_on--> ext:supabase`, or a NOTES line and why (AC's fix).

## A

- S132 siblings: `analysis_agent_spec` #5, #6; `front_agent_spec` #6; `orchestration_cli_spec` #1, #9.1;
  `retrieval_spec` #1, #15.
- AC-R2-01: the read allowlist restated in `front_agent_spec.md` §4 (line 52) and `review_agent_spec.md` §4 (line
  78): a `mirrors` onto the section of `agent/case_mcp_spec.md` that states it (line 191), or `specifies` onto
  `agent/tools/access.py`, as O9/O13 decide. Your 7-gram scan missed reworded restatements (your `fix/A.md` says so):
  read the agent specs' sections on tools and permissions for others.

## W

- S132 siblings: `goals.en.md` #1.2, #5, #7.

## T

- AC-R2-03: spec §6 item 15 names `database/viewer/index.html` (key `libmap-lang`), or is worded to cover every page
  of the repository; both languages.

## Then

The supervisor checks; the end blocks sign the new cut edges; the supervisor builds twice; the three auditors audit
round 3.

> **Historical record.** This folder holds the specification of the polish agent, a stage of the agent flow that
> stopped being current on 2026-11-06 (the date given in `AGENTS.md` and in `agent/orchestration_cli_spec.md` §13;
> commit `6b07c54` of 2026-11-07, "Drop the polish and final-review stages; the reviewed draft is the report"). The
> folder was made on 2026-12-27 (commit `9b33b6e`, "Remove the leftovers of the polish stage"). Current instead:
> `agent/analysis_agent_spec.md` (the analysis agent writes the client report), `agent/review_agent_spec.md` (stage 2
> checks the draft) and `agent/orchestration_cli_spec.md` §13 (the program's render step typesets the reviewed draft).
> Historical record: do not cite as the current design.

# Archive: the polish stage (removed 2026-11-06)

Until 2026-11-06 a fourth case agent, polish, rewrote the reviewed draft to firm standard, wrote
`briefing.polished.md` and typeset the PDF; a final review (stage 3, `review_final.md` and
`review_final_legal.md`) checked its work. Since then the analysis agent writes the client report itself, the draft
review (stage 2) checks it, and the program's render step writes the client copy `briefing.polished.md` and
`briefing.pdf` from the reviewed draft.

The specification of the removed agent is kept here for reading the history:

| File | What it is |
|---|---|
| `polish_agent_spec.md` | the specification, English master (moved from `agent/` on 2026-12-27) |
| `polish_agent_spec.zh.md` | its Chinese translation |

Nothing in the system reads this folder. The code and configuration of the polish identity (its case-server tools,
the MCP servers `tax-case-polish` and `tax-read-polish`, its access and hook rules, its harness entries) were removed
on 2026-12-27; see `sysgraph/process/cleanup/REGISTER.md`. What stays on purpose: the file name
`briefing.polished.md`, now the client copy, and the reading of cases made before 2026-11-06 (their final checklists
and the old pass token `POLISHABLE`), because such a case is still on disk.

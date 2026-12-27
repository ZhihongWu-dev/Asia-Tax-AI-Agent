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

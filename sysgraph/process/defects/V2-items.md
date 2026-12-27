> **Historical record.** Part of the verification of the defects seen while building the graph (2026-12-26, commit
> `84a726f`, "System graph: verification record of the 66 defects seen in the system"): "V2-items.md". It describes
> HEAD `6231c76` and the working tree of that day. The verdicts were carried into
> `sysgraph/process/defects/DEFECTS.md`, where every row has since been closed (Fixed, By design, Out of scope or
> Owner decision; `sysgraph/process/LEDGER.md`, row "CAMPAIGN phase 1, round 4": "Every DEFECTS row carries its
> closing", commit `fe4ac12`, 2026-12-27). Current instead: `sysgraph/process/defects/DEFECTS.md` and the code.
> Historical record: do not cite as the current design.

## Item 3 (reported by T, round 1 phase 1)

Section citations that resolve to no section: `agent/tools/test_case_server.py:97`, `apps/web/src/components/SearchView.tsx:10`, `:14`

State in the ledger: not yet

## Item 24 (reported by A, round 1 phase 1)

Leftovers of the removed polish stage: `.mcp.json` still configures `tax-case-polish`, `tax-read-polish`, and `tax-db` and `tax-opt`, which no agent is given; the harness files carry `review_final` and `polish`; `agent/orchestration_graph.mmd` shows the old flow; the front agent's prompt block (`agent/front_agent_spec.md:115, 116, 121`) still says the run includes polish, and the generated definitions carry it

State in the ledger: partly: no agent is given `tax-db` (S28); the rest not yet

## Item 26 (reported by A, round 1 phase 1)

The per-node read rules hold only on the Codex path: `TAX_NODE` is set by `agent/tools/codex_mcp.py:91` only, so on the Claude path the two review lanes are not told apart

State in the ledger: not yet

## Item 28 (reported by A, round 1 phase 1)

Specs keep older layers: `agent/case_mcp_spec.md` §2 to §4 and §7 still describe polish and give every agent `tax-db`; `agent/retrieval_spec.md:49` has the law index built by the library build; `.codex/README.md` line 6 against lines 111-112; a deny list that two specs name does not exist; tracked configurations name one machine's Python path

State in the ledger: not yet

## Item 29 (reported by T, round 1 step 1b)

The list of gateway keys is written by hand in two places: `agent/tools/orchestrate_codex.py:27-28` copies seven keys that `agent/tools/orchestrate.py:157-159` sets

State in the ledger: not yet

## Item 31 (reported by A, round 1 phase 2)

The read allowlist against what the flow asks of the agents: a draft checklist can return the case to the front (`agent/tools/case_server.py:131, 460-467`, `agent/tools/orchestrate.py:724-725`), whose prompt says to read the checklist (`agent/front_agent_spec.md:115`) while the allowlist gives the front one file of a report (`agent/tools/access.py:125-126`); the revise task points the analysis agent to `report/<run>/blocks/` (`orchestrate.py:63-64`), which the allowlist does not admit (`access.py:127-133`); the analysis spec sends it to `hops/, edges/` (`agent/analysis_agent_spec.md:21`) and `access.py:15, 93-94` refuses `edges`; the front's pack moves under `report/<run>/pack/` once the round has a run (`agent/tools/pack.py:56`), out of the front's reach

State in the ledger: not yet

## Item 32 (reported by A, round 1 phase 2)

`read_index.JUR` has ten jurisdictions, no `ae` (`agent/tools/read_index.py:68-69`); `sections.JUR` eleven (`agent/tools/sections.py:24-25`), as `database/jurisdiction.csv`

State in the ledger: not yet

## Item 33 (reported by A, round 1 phase 2)

`update.json` has a writer (`agent/tools/impact.py:173`) and no reader, and the spec places the card elsewhere (`agent/orchestration_cli_spec.md:217`); `render_pdf.py --preview` is passed by no caller; `agent/tools/codex_mcp.py:99-101` removes keys that `harness.py:57` already left out; the reader is bound to one case only under Codex (`codex_mcp.py:134-153`, `agent/tools/read_server.py:91-96`); 18 code files of the block have no test or check of their own

State in the ledger: not yet

## Item 34 (reported by A, round 1 phase 2)

More stale text: `.codex/README.md` lines 124, 109, 89; `agent/polish_agent_spec.md:9`, `agent/orchestration_cli_spec.md:7, 367`, `agent/retrieval_spec.md:261`; leftovers of polish in code (`case_server.py:1819, 131`, `codex_files.py:94`, `codex_adapter.py:113`)

State in the ledger: not yet

## Item 49 (reported by A, round 1 step 2b)

Dead code: `agent/tools/reasons.py:206` `unchanged_from`, `agent/tools/sections.py:72` `scenario_words`. A file loaded for nothing: `agent/tools/panel.py:380` parses `input.json` into `self.inp`

State in the ledger: `.inp`: yes (`grep` over `agent/tools/*.py`, `apps/api/*.py` finds line 380 only); the two functions: not yet

## Item 50 (reported by A, round 1 step 2b)

The optimizer's constraint keys are kept by hand in five places (`optimization/tools/optimize.py:106, 257-259`, `agent/tools/case_server.py:160, 161-163`, `agent/tools/orchestrate.py:512-514`); `orchestrate.py:560` takes the conduct keys by place, `CONSTRAINT_KEYS[5:9]`, and the two tuples begin in a different order. Two copies of `cn2int` (`agent/tools/textutil.py:11, 120`, `database/tools/build.py:82, 85`)

State in the ledger: not yet

## Item 51 (reported by A, round 1 step 2b)

`agent/orchestration_cli_spec.md` against the code: §15 (line 450) says up to two rewrites of a card note, `apps/api/server.py:451` asks for one; §9.9 (line 330) says a delivery note's figures are checked against the products, the host checks against the report's text (`server.py:321-347`); §9.12 and §9.8 name `guard_hook.py` for the baseline reads, the rule stands in `agent/tools/access.py:31, 118`; §9.6 (line 294) names `log/intake_changes.md`, the code writes `log/review_changes-review_intake.md` (`agent/tools/orchestrate.py:471`); §9.3, §9.6, §9.8, §9.11 still describe the polish and final-review steps that §13 removed

State in the ledger: not yet (the lines 290-298 and 307-317 of the spec were read for S103: the rows `polish` and `review_final` are there)

## Item 52 (reported by A, round 1 step 2b)

`agent/tools/render_pdf.py --preview` (lines 352, 382-383) is passed by no code; `agent/tools/case_server.py:701` reads `dialogue.md` twice in one expression

State in the ledger: not yet

## Item 55 (reported by A, round 1 step 2b, closing round)

`agent/orchestration_cli_spec.md` §9.6 and §9.8 against the code: line 294 names `log/intake_changes.md` and "at most 10 changed leaves", the code writes `log/review_changes-review_intake.md` and allows 40 changed lines; line 296 "does not count as an ordinary revision" has no counterpart; line 315 gives the baseline files per agent, `access.py:119` gives all three to both; line 316 "gives the points of the preview card" against the host's message; `panel.copy_baseline` is called also for a full rewrite

State in the ledger: line 294: yes (`agent/tools/orchestrate.py:471`, `agent/tools/impact.py:13, 375`, read by the supervisor); `access.py:119`: yes (read); the others not yet

## Item 56 (reported by A, round 1 step 2b, closing round)

The light intake review compares the documents by their names (`agent/tools/impact.py:365-367`); a document replaced under its name (`agent/tools/case_server.py:640-651`, `apps/api/server.py:716-722`) passes, and the review is told not to re-check what has not changed. Not reached today (the revise path starts from `review_final.md`, which no node writes)

State in the ledger: the comparison by name: yes (`impact.py:360-377` read by the supervisor); the replacement path not yet

## Item 62 (reported by A, round 2 after the audit)

The agent specs and the read allowlist `agent/tools/access.py` disagree in five places (`round-2/fix/A.md:18-26`): (1) analysis spec says it does not read old rounds' reports, `access.py:118-120` lets it read the last delivered edition in a revision; (2) `review_agent_spec.md:90` lets review read the front's notes after its checklist, `access.py:101-106` allows only the analysis notes; (3) the products and report files are not split by review lane; (4) front §4 does not name `intake/withdrawn/`; (5) `case_mcp_spec` §6 still points to the read table of §3

State in the ledger: (1) and (2) yes, by reading, 2026-12-25: `access.py:99-122`, `review_agent_spec.md:90`, `analysis_agent_spec.md:9`; (3) to (5) not yet


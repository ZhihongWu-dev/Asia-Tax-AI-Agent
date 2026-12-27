verdict: PASS
hash: 8ca8589c15a4a9dc

# Campaign phase 2, round 2: auditor AU1 (terminology)

2026-12-27. Read-only. `build.py --check`: `nodes=5581 edges=26195 errors=0 warnings=0 open_candidates=0
uncountersigned=0 unverified=0 hash=8ca8589c15a4a9dc`.

## Checks run

| Command | Last lines |
|---|---|
| `python agent/tools/test_codex.py` | `OK` |
| `python agent/tools/test_orchestrate.py` | `orchestrator checks: PASSED` |
| `cd apps/web && npm run build` (`tsc -b && vite build`) | `✓ built in 258ms` |
| regeneration check, by script: `make_agents.DESC` and `prompt_of` against `.claude/agents.json` and `.claude/agents/{front,analysis,review}.md` | `True` for all three: description and prompt as the specs generate them |
| all glossary references, by script (each `file:line` resolved and its line printed) | 176 references, 0 missing files, 0 out of range |

## Round-1 findings

**F1 (glossary statements): fixed.**
- The preview row (`GLOSSARY.md:27`) now gives the implemented location. Both sources agree:
  `orchestration_cli_spec.md:352` ("In `intake/products/<run_id>/`, unregistered") and `orchestrate.py:1030`.
- The design location `intake/preview/<run_id>/` is kept as such, with references `:212` and `:307` (the "Preview
  directory" row).
- §9 now says what R did. The TERMS sentence is at `optimization_layer_spec.md:24`, cited at `GLOSSARY.md:130, 138`.
  The hand-calculation title change is at `build_hand_calculation.py:219` (now "the case against the client"), cited
  at `:131`.
- The "favourable" row (`:56`) no longer counts line 219 as an "adverse" use. Only the `optimize.py:1363` comment
  stays, with its reason (`:139`).

**F2 (line references): fixed.** I read the line behind every one of the 176 references (more than the 30 asked):
- **Shifted in round 1, now right:**
  - in `server.py`: `:94` `def claim`, `:509` `def start_run`, `:345` `def relay`, `:66-71` `RELAY_*`,
    `:710` the case route;
  - in the orchestration spec: §8 at `:176`, the relay at `:183`, the claim at `:185`, `stopped` at `:186`, the preview
    at `:212`, the card at `:213-216`, `no_change` at `:310`, the trial at `:352`, the adjustment move at `:436`, render
    at `:418`, §17 at `:468-474`, the frame at `:469`, the panel and block states at `:473`;
  - in `RunPanel.tsx`: `PROGRAM_LABEL` at `:31`, `STOP_NOTE` at `:33-42`.
- **Also confirmed:**
  - `case_server.py:33-35` (verdicts) and `:435-456` (`status`);
  - `case_mcp_spec.md:20-34`, `:99` (`write_report` `name ∈ {briefing, sources}`), `:46-48`;
  - `optimization_layer_spec.md:243-251`, `:258-265`;
  - sysgraph spec `:105`, `:110`, `:411` (sig), §5.4 `:359-367`;
  - every `:5` header of the four MCP specs, and `database/tools/mcp_server.py:130`.
- **One loose range, not a finding:** `GLOSSARY.md:102` cites §5.5 as `:371-409`. The countersignature rules
  themselves are at `:410-417`, but the row also names "§5.5", which runs from `:369` to `:417`.

**F3 ("briefing" in prose): fixed where it mattered.**
- `README.md:85` now reads "(stage 2, report draft)".
- `make_agents.py:32-34` `DESC` reads "writes its blocks of the client report" and "checks the intake package and the
  report draft". Their copies in `.claude/agents/analysis.md:3` and `review.md:3` are regenerated (script above).
- The stage-3 prompt `review_agent_spec.md:191` now says "the author's parts of the report draft". Its translation
  `.zh.md:189` says "报告草稿中作者所写部分", and the generated copy is `.claude/agents/review.md:65`.
- `agent/README.md:15` reads "its blocks of the client report (the program renders the rest)".

**The accepted alias is acceptable, not misleading.**
- **Where it remains** (`GLOSSARY.md:137` lists every place; I checked each):
  - the shared language paragraph, "(replies to the client, the briefing)", in six specs, and "briefings" in the rule
    and optimization layer specs (grep over the eleven specs: exactly these eight);
  - `front_agent_spec.md:52` ("the delivered briefing");
  - `orchestration_cli_spec.md:374` (§10, a dated record);
  - four code comments: `case_server.py:340, 1764`, `pack.py:55`, `report_form.py:1`.
- **Why it does not mislead:**
  - none of these reaches an agent's prompt: a grep of `.claude/agents/*.md` finds no prose "briefing", only the file
    names `briefing.md`, `.sources.json`, `.polished.md` and `.pdf`;
  - none is a task text or a client string;
  - the word names the one client document, whose files are `briefing.*`, so it cannot be read as a different thing;
  - the glossary records it as an alias, with "report" preferred.

**Round-1 note on `make_codex.py`: fixed.** `BRIDGE` (`make_codex.py:17-18`) now says that within a round the host
resumes the node's session, that a revision of the analysis forks its first session, and that a new round or run
starts a new one. That matches `codex_adapter.plan` (`:212-217`) and `agent/harness.json` `sessions: {resume: true,
fork: ["analysis"]}`. The Codex path builds its instructions in memory (`make_codex.instruction`), so nothing needs
regenerating.

## The new `no_change` stop note

- **English** (`RunPanel.tsx:36`): "Nothing the report uses has changed, so the delivered report stands."
  - It matches the spec: `orchestration_cli_spec.md:310` says the stop detail explains "why the report stands (the
    facts, or nothing the report uses, unchanged …)".
  - It matches the host's fallback text for the client (`server.py:72`, "… your report, which stands as delivered").
- **Chinese** (`zh.ts`): "报告所依据的内容没有变化，已交付的报告仍然有效。" The key is the identical English string, so
  `translate` finds it. The sentence says the same and reads naturally.
- **Not shown as a failure:** `:109` puts `no_change` with `delivered` and `need_front` as not a problem.
- **The build passes.**

## Verdict

F1, F2 and F3 are fixed, the alias is acceptable, and the `no_change` note reads correctly in both languages.

VERDICT: PASS

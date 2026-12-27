verdict: FINDINGS (3)
hash: dfb761829a86f495

# Campaign phase 2, round 1: auditor AU1 (terminology, CAMPAIGN.md §9 N1)

2026-12-27. Read-only. Baseline: HEAD `fe4ac12` plus the uncommitted tree. `build.py --check` gives
`nodes=5578 edges=26182 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=dfb761829a86f495`,
the baseline hash.

Read: `GLOSSARY.md` in full, and `git diff fe4ac12` of every changed authored text:
- the spec pairs: case MCP, database MCP, rule MCP, optimization MCP, rule layer, optimization layer, orchestration,
  retrieval, sysgraph;
- `AGENTS.md`, `README.md`, `.codex/README.md`;
- the docstrings of `case_server.py`, `orchestrate.py`, `textutil.py`, `read_core.py`;
- `make_agents.py`, the regenerated `.claude/agents/review.md` and `.claude/agents.json`;
- the UI files `RunPanel.tsx`, `ReportPanel.tsx`, `workspace.ts`, `zh.ts`, and `apps/api/server.py`;
- the eleven new READMEs, scanned for off-glossary terms.

I also checked every `file:line` the glossary cites with my own script, which prints each cited line.

## Checks run

| Command | Last lines |
|---|---|
| `python agent/tools/test_orchestrate.py` | `orchestrator checks: PASSED (root …\Temp\taxorch-…\cases, removed)` |
| `python agent/tools/test_codex.py` | `Ran 10 tests in 7.922s` / `OK` |
| `python sysgraph/tools/build.py --check` | hash `dfb761829a86f495`, 0 in every column |
| stage selection, by script (import `orchestrate`, `make_agents`, `make_codex`) | the header of `prompt_of('review')` names three phrases: "Check the intake package" (1), "Check the report draft" (2), "Check the legal reasoning" (3). `TASKS['review_intake']` matches only 1, `TASKS['review_draft']` only 2, `LANE_TASK` only 3. The stage headers are `intake package`, `report draft`, `legal-reasoning lane` (`STAGES`, `make_agents.py:36`). `make_codex.instruction('review')` contains the same `prompt_of` text. `.claude/agents.json` holds every agent's current `prompt_of` and `DESC` |

## Item by item

1. **Glossary definitions and file:line: findings F1 and F2.** The rest of what I opened holds:
   - 11 entries in `.mcp.json`, with `tax-opt-calc` started as `--role reader --only evaluate,fx`;
   - the `run_id` formula (`optimization/tools/mcp_server.py:147`);
   - the verdict tokens and `LEGACY_PASS` (`case_server.py:33-35`);
   - the case statuses (`agent/case_mcp_spec.md:41-48`) and the stops (`orchestration_cli_spec.md:73-81`);
   - `TAX_NODE` (`agent/case_mcp_spec.md:189`) and `tax-files` (`codex_files.py:90`, `codex_adapter.py:127`);
   - the find-log row (`database/tools/mcp_server.py:130`);
   - the spec headers and §3 headings.
2. **Changed texts match the glossary without changing meaning: finding F3.** Otherwise they hold:
   - "five services" / "the other four" (case, database, rule and optimization MCP specs);
   - "working papers" / "intake package" / "tokens" (rule and optimization layer specs);
   - `{case_id}` in routes, and "the three agents" in the docstrings;
   - "Report draft" in the UI, the tasks and the stage names;
   - the Codex default in orchestration §1 and §8.
   - `.codex/README.md` says what the code does: `server.py:530-531` (`--harness codex`, `--config` from
     `TAX_HARNESS_CONFIG`), `orchestrate_codex.py:115-116` (no `--harness` means `harness.json`'s default
     `backend: codex`), `harness.ROLES` has three roles (`harness.py:8`), `agent/harness.gpt-luna.json` exists, and
     `.env.codex` is ignored (`.gitignore:3`). The README's session sentence matches `codex_adapter.plan` (`:212-217`:
     resume within the round, fork for analysis).
   - The terms sentence of `optimization_layer_spec.md:24` (and `.zh.md:22`) now describes `TERMS`
     (`optimize.py:78-84`). This is R's verified change (`phase2-round-1/R.md` §3); the TERMS dict itself is
     unchanged, so neither the products nor the run_id change.
3. **English and Chinese agree in every changed pair**, checked hunk by hunk:
   - case MCP `:5/:3`, `:14/:12`, `:162/:160`, superseded notes `:170, 172/:168, 170`;
   - database MCP `:5/:3`, `:11/:9`, `:19/:17` (the row `{time, words, jur, doc, total, relaxed}` in both), `:34/:32`;
   - rule MCP and optimization MCP `:5/:3` and the §3 headings;
   - orchestration `:13/:11`, the task table `:135/:133`, the dated-record note `:164/:162`, the routes, the limits
     `:191/:189`;
   - retrieval `:63/:61`, `:297/:295`;
   - sysgraph spec `:259/:224`, `:413/:352`.
   - `rule_layer_spec.md:7` and `optimization_layer_spec.md:7` changed only in English. Their `.zh.md:5` already said
     底稿, 交接包, 记号.
4. **No law, generated, goals or kit change.**
   - `git diff fe4ac12 --stat` over `rule/*.csv`, `database/*.csv`, `optimization/*.csv`, `export/mapping.csv`,
     `database/text`, `database/STATUS.md`, `database/database.sqlite`, `rule/STATUS.md`, `database/coverage`,
     `goals.en.md` and `目标.md` is empty.
   - Under `database/` only the two MCP spec files changed, plus the new untracked `database/README.md`, which is not
     git-ignored, so not a kit file.
   - No ignored kit file is newer than my round-4 report (`find … -newer round-4/AU1.md`).
   - `validation/hand_calculation.xlsx` was rebuilt by its generator after R's title change
     (`build_hand_calculation.py:219`), not edited by hand.
5. **The review agent's stage selection matches its tasks**: PASS, by the script above. The legal-lane task contains
   "report draft" but begins with "Check the legal reasoning", so it matches stage 3 only.

## Findings

### F1: two glossary statements are wrong against the code or the current files

- **Preview** (GLOSSARY §1, "preview"): "products in `intake/preview/<run_id>/`". That is the design.
  - The implementation differs, and the spec says so (`agent/orchestration_cli_spec.md:352`, §9.12a: "In
    `intake/products/<run_id>/`, unregistered").
  - The code agrees with the spec: `agent/tools/orchestrate.py:1030` builds the card from
    `CASES / case_id / "intake" / "products" / run_id`.
  - **Fix:** state the implemented location and keep the design one as a note.
- **§9 "Left, and why" no longer holds for two items R changed in phase 2:**
  - "`optimize.py` TERMS … the spec says … 'the same list' … for R to decide". The spec sentence was rewritten
    (`optimization_layer_spec.md:24`, `.zh.md:22`; `phase2-round-1/R.md` §3).
  - "'adverse': … the section title at `validation/build_hand_calculation.py:219` … for R". Line 219 now reads
    `s.section("This dividend, and the case against the client")`.
  - The §2 row "favourable" still lists `build_hand_calculation.py:219` among the places that say "adverse".
  - **Fix:** move both items to §8 or a note naming R's change, and drop line 219 from the synonyms.

### F2: about 20 glossary line references are off after the phase-2 edits of the same day

Edits made after the glossary was written shifted these lines:
- two lines inserted at `orchestration_cli_spec.md:164`;
- one at `apps/api/server.py:57` (`OLD_NODE_AGENT`);
- two in `RunPanel.tsx`.

The glossary allows for drift, but item (1) asks for the references to be right. As of now:

| Glossary row | Cited | Now |
|---|---|---|
| `case_id` | `server.py:709` (blank) | `:710` `@app.get("/api/cases/{case_id}")` |
| front turn | `orchestration_cli_spec.md:183`; `claim` `server.py:93` (blank) | `:185` (one claim per case); `:94` `def claim` |
| run | `start_run` `server.py:508` (blank) | `:509` |
| preview | `:210` (table rule), trial `:350` (table rule) | `:212`, `:352` |
| preview card, edition | `:211-214` (begins at "Feedback") | `:213-216` |
| web host | `orchestration_cli_spec.md:174` (§8), which is §7's text | §8 at `:176` |
| relay | `server.py:344` (blank), `RELAY_* :65-70`; spec `:181` | `:345` `def relay`, `:66-71`; spec `:183` |
| move, "adjustment move" | `orchestration_cli_spec.md:434` | `:436` |
| program steps; report | render `:416` (Program gates row) | `:418` (render node) |
| program steps, UI | `RunPanel.tsx:23-29` | `PROGRAM_LABEL` `:31` |
| block (report) | `:466-472` | `:468-474` |
| report panel; report block state (§6) | `:471` | `:473` (Host row: panel, block states) |
| frame | `:467` (table rule) | `:469` |
| stop of a run (§6) | `no_change :308`, `stopped :184`; UI notes `RunPanel.tsx:31-39` | `:310`, `:186`; `STOP_NOTE` `:33-41` |

**Fix:** recompute the references on the final tree, or cite the quoted name and the section only.

### F3: "briefing" is still used in prose for the report, against the glossary's preferred form

GLOSSARY §5, "report", says: "`briefing` stays in file names only: the agent-facing task texts say 'report draft'".
These texts still say otherwise:

- `README.md:85`: "`review_draft` (stage 2, briefing draft)". The stage is now named "report draft" (`STAGES`,
  `make_agents.py:36`; the prompt header, `.claude/agents/review.md:9`).
- `agent/tools/make_agents.py:33-34` `DESC`, with its copies in `.claude/agents/analysis.md:3` and `review.md:3`:
  "writes the client report (the briefing)" and "checks the intake package and the briefing". These descriptions are
  agent-facing.
- `agent/review_agent_spec.md:191`, copied to `.claude/agents/review.md:65` (the stage-3 prompt): "the author's parts
  of the briefing".
- `agent/README.md:15`, which is new: "the client report (the briefing)".

**Fix:** say "report" or "report draft". The two `DESC` lines and the spec line then need `make_agents.py` rerun.
Alternatively, keep "the briefing" as an allowed alias and say so in GLOSSARY §5 and §9.

## Notes (not findings)

- `agent/tools/make_codex.py` `BRIDGE` (unchanged in this phase) tells every Codex agent "the host gives each node a
  fresh isolated CLI session". Each call is a new process, but since 2026-11-17 the conversation resumes within a
  round (`codex_adapter.plan`, `:212-217`; `.codex/README.md` as corrected by N1). The sentence could mislead an agent
  about its context. For A.
- Two behaviour changes sit outside N1's terminology scope: `agent/tools/read_core.py:104-109` `close()` with its use
  in `orchestrate.read_hint`, and `apps/api/server.py:57` `OLD_NODE_AGENT`. They were not audited here; they belong to
  AU2 and AU3.
- `RunPanel.tsx` `STOP_NOTE` (`:33-41`) has no text for the stops `no_change` and `busy` listed in
  `orchestration_cli_spec.md:73-81` and `:310`. This predates the phase; not verified whether those stops reach the
  panel.

VERDICT: FINDINGS (3)

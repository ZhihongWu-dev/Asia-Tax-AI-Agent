# Naming and layout (campaign phase 2, normaliser N2)

Written 2026-12-27 on the working tree at commit `fe4ac12` (branch `ui-shell`), with the other normalisers' edits in
progress. Derived from `git ls-files` (1,163 tracked files; the law originals and texts under `database/raw/`,
`database/text/`, `database/ocr/` (319, 319 and 18 files) were checked by pattern only), from `AGENTS.md` (Layout,
Conventions), from the specs and, for the library, from its collector spec `database/database_spec.en.md` (local-only
kit file, read, not edited). Re-verified later the same day, after the other normalisers' edits: every file and line
reference checked against the files and given as an anchor (a quoted line, a name or a section) rather than a line
number. Every rule below cites where the repository states it; where nothing states it, it says
"followed, not stated" and gives the files that show it.

## 1. The conventions the repository follows

| # | Rule | Stated in / shown by |
|---|---|---|
| N1 | **Folders.** Lower case, words joined by `_` (`case_end2end`, `case_end2end_jp`); each layer keeps its code in `<layer>/tools/` (`database/tools`, `rule/tools`, `optimization/tools`, `agent/tools`, `sysgraph/tools`). The web product is `apps/api` and `apps/web`. Archived parts are `archive/<part>-<YYYY-MM-DD>/`, one folder each with a README | AGENTS.md Layout (`archive/`: "one folder each with a README"); followed, not stated, for the rest: `git ls-files` directory list |
| N2 | **Python modules.** `snake_case.py`, short names (`dbsource.py`, `textutil.py`, `hf_cache.py`); an MCP server is `mcp_server.py` in its layer's `tools/` (the agent layer's two are named after their service: `case_server.py`, `read_server.py`) | followed, not stated: `.mcp.json` (11 servers from 5 modules) |
| N3 | **Tests.** `test_<module or area>.py` beside the code it tests (`test_mcp_server.py`, `test_case_server.py`, `test_orchestrate.py`, `test_check.py`, `test_server.py`, `test_export.py`, `test_codex.py`); golden-test tables `<name>_test.csv` (`rule/rule_test.csv`, `optimization/optimization_test.csv`, `optimization/counterfactual_test.csv`) | AGENTS.md Checks lists them; followed, not stated |
| N4 | **Specs.** English master `<name>_spec.md` with the Chinese translation `<name>_spec.zh.md` beside it in `agent/`, `rule/`, `optimization/` (and `sysgraph/`); agent specs `<role>_agent_spec.md`, MCP specs `<layer or service>_mcp_spec.md` | AGENTS.md Conventions, "Specs" (names agent/, rule/, optimization/ and, since the phase-2 edit of 2026-12-27, sysgraph/); `sysgraph/sysgraph_spec.md` §2.2 (`translates` by this naming under the three folders) |
| N5 | **database/ is its own case.** Masters `*.en.md`, translations keep their Chinese names (`database_mcp_spec.en.md` / `数据库MCP规范.md`); originals `raw/<jur>/<doc_id>.<ext>`, texts `text/<doc_id>.txt`, OCR `ocr/<doc_id>.txt`; `doc_id` forms `<jur>.<short name>`, `<jur>.<authority>.<year-number>`, `treaty.<a>-<b>.<year>.<language>`, `intl.<short name>`; parameter ids `<scope>.<slot>.<name>` | AGENTS.md Conventions, "Specs"; `database/database_spec.en.md`: the layout line "raw/<jur>/<doc_id>.<ext> (saved as is)" (§1), the rule "Naming `doc_id`" and the paragraph "Originals are stored byte for byte" (§4.2), and "The param_id rule stays (`<scope>.<slot>.<name>`)" (§6.3) (the build and `fetch.py` check the id forms) |
| N6 | **Owner's files keep their names.** `goals.en.md` and `目标.md`, `临时方向.md`, the memos `agent/备忘.md` and `ui/备忘.md` | AGENTS.md Conventions ("stay as they are, by the owner's decision"); CAMPAIGN.md §3 |
| N7 | **Tables.** CSV, lower case, `snake_case`; the law and rule tables are named by the record a row holds, in the singular (`param`, `doc`, `decision`, `treaty`, `treaty_list`, `jurisdiction`, `rule`, `variable`, `predicate`, `move`, `mapping`) | followed, not stated: `git ls-files '*.csv'`; `TABLES` in `export/export.py` lists the library tables by these names |
| N8 | **Reports and fixed documents.** Upper case for the fixed names: `README.md`, `AGENTS.md`, generated `STATUS.md` (`database/`, `rule/`, `sysgraph/`) and `MAP.md`, the blocks' `NOTES.md`, the campaign's `CAMPAIGN.md`, `OWNER.md`; a README translation is `README.zh.md` (only `export/` keeps one) | followed, not stated: `git ls-files '*.md'` |
| N9 | **Configuration and data files.** JSON `snake_case.json`; a variant of one configuration is `<name>.<variant>.json` (`agent/harness.json`, `agent/harness.gpt-luna.json`) | followed, not stated |
| N10 | **The web page (TypeScript).** Components `PascalCase.tsx` in `src/components/`, hooks `useX.ts` in `src/hooks/`, other modules lower or camel case (`api.ts`, `atlasFormat.ts`), style sheets kebab case (`run-panel.css`), a component's own style sheet takes the component's name (`BrandLoader.css`) | followed, not stated: `git ls-files apps/web/src` |
| N11 | **Case material.** Simulated documents `S<NN>_<party>_<what>.<ext>`, real documents `R<NN>_<original title>.<ext>` (the title as published, Chinese included), expected outputs `<tool>_<pair>_<variant>.<ext>` | `case_end2end/README.md`, Files table; `case_end2end/documents/manifest.csv` |
| N12 | **Folder READMEs.** Every top-level folder git tracks has a short `README.md`: what it is, what is inside, its spec, its check. English only, except where the folder already keeps a translation (`export/README.zh.md`); none inside generated folders or under `cases/` | CAMPAIGN.md §9 (N2); applied in this round (§3) |

## 2. Tracked files and folders that depart from them

References are `git grep -l -F <name>` over the tracked tree without `sysgraph/process/` and `sysgraph/out/` (the
build's tables repeat every node). "Graph" means rows in `sysgraph/blocks/<B>/*.jsonl`, which only the block's owner
edits: by the campaign's rule (CAMPAIGN.md §4, §9) a rename that touches them is proposed, not done.

| Path | Rule | References | Decision |
|---|---|---|---|
| `agent/run_codex.ps1` | N1: code outside `agent/tools/` | `.codex/README.md`; graph A (`file_attrs`, `nodes` (its `cmd`), `edges`); the script finds the project as the parent of its own folder (`$taxProject = Split-Path -Parent $PSScriptRoot`) | **Leave.** A move changes the script's own path logic, the README line and three files of block A for no gain: it is a shortcut users call by this path |
| `export/export.py`, `export/test_export.py` | N1: scripts at the folder root, no `tools/` | AGENTS.md (Layout, Checks), `README.md`, `export/README.md`, `export/README.zh.md`, `临时方向.md` (owner's), graph L, R, W | **Leave.** A one-script folder; the commands are documented in five places and the owner's file names one |
| `validation/build_hand_calculation.py`, `validation/program_results.py` | N1: scripts at the folder root | AGENTS.md, `README.md`, each other, graph A, L, R, W | **Leave.** Same reason; `program_results.py` came in on 2026-12-27 in place of two session scripts (defect 22; its docstring) |
| `sysgraph/tools/selftest.py` | N3: a test not named `test_*.py` | AGENTS.md, `sysgraph/sysgraph_spec.md` and `.zh.md` §3.2, `sysgraph/process/CHARTER.md` §6, graph T, W | **Leave.** The name is part of the tool contract of the charter and the spec ("self-test" of the build, gate G1) |
| `agent/tools/test_codex.py` | N3: named after an area, not a module (there is no `codex.py`) | `.codex/README.md`, AGENTS.md, graph A, L, W | **Leave.** It tests the Codex path as a whole (`harness.py`, `codex_adapter.py`, `codex_mcp.py`); the name says so |
| `agent/tools/report_limits.json`, `agent/tools/report_words.json` | N1/N9: configuration in `tools/`, while the agent layer's other configuration (`harness.json`, `codex_model_catalog.json`, `retrieval_settings.json`) is at `agent/` | `report_limits.json`: 3 specs with translations (6 files), `case_server.py`, `panel.py`, `report_form.py`, `sections.py`, graph A; `report_words.json`: `front_agent_spec.md` and `.zh.md`, `case_server.py`, `orchestrate.py`, `reasons.py`, `render_pdf.py`, `words.py`, graph A, W | **Proposed, not done** (block A): moving them to `agent/` would make the layer's configuration one place; 10 and 7 files and the graph change with them |
| `optimization/examples/case001.json`, `case001_valued.json`, `fx_case001.json` | N9: numbered, while the other examples are `case_<topic>.json` | `case001`: `agent/front_agent_spec.md` and `.zh.md`, `.claude/agents/front.md`, `.claude/agents.json` (generated), `case_server.py`, `test_case_server.py`, 2 optimization specs with translations, both test tables, `test_check.py`, `test_mcp_server.py`, the examples `case001_valued.json`, `case_relocate_cn.json`, `case_relocate_group.json`, graph A, R, W | **Leave.** `001` is the case id CASE-001 of `case_end2end/`; golden tests (law-content tables under R) name the file |
| `agent/harness.gpt-luna.json` | N9: the only dotted variant name | `.codex/README.md`, `README.md`, `agent/orchestration_cli_spec.md` and `.zh.md`, `requirements.txt`, graph A, W | **Leave.** The dotted form is the variant rule N9 itself |
| `apps/web/src/components/BrandLoader.css` | N10: Pascal case among kebab-case style sheets | `BrandLoader.tsx`, graph W | **Leave.** A component's own style sheet beside the component (N10) |
| `database/files.csv`, `database/coverage/pairs.csv`, `sources.csv` | N7: plural | generated by the collectors' `build.py` and `coverage.py` | **Leave.** Generated files (AGENTS.md: never edited by hand); a rename is a kit change for the owner |
| `sysgraph/schema/*.csv` (`blocks`, `dims`, `edge_types`, `node_kinds`, `roles`, `waivers`), `sysgraph/out/*.csv` | N7: plural | every `sg_*.py` reads them by name; charter §6, spec §2 | **Leave.** The supervisor's schema and the build's outputs: lists of kinds, not law records |
| `goals.en.md` | N4: a database-style `.en.md` master at the root | AGENTS.md, many specs | **Leave.** Owner's file (N6) |
| `case_end2end/documents/real/R01_…`, `R04_…`, `R05_…` | AGENTS.md "Language": Chinese file names | `case_end2end/documents/manifest.csv`, `case_end2end/README.md` | **Leave.** Real documents under their published titles (N11) |
| `case_end2end/` beside `case_end2end_jp/` | N1: the first case has no suffix | AGENTS.md, `README.md`, specs, `sysgraph/schema/blocks.csv`, graph | **Leave.** Too many references, the schema among them; the README names each case |

No tracked file or folder breaks a rule without a reason recorded above. **Renames done in this round: none**: each
candidate either serves a documented interface, is generated, is the owner's, or touches another block's graph rows;
none is a doc file with few references.

### Stray and duplicate files

- Two tracked files have the same bytes: `case_end2end/expected/eval_cn-hk_bo_yes_ppt_no.txt` and
  `eval_cn-hk_safe_harbour_parent.txt` (git blob `59cb4ff` in the index; regenerated in the working tree on 2026-12-27 and still identical to each other, `git hash-object` `1beb255` for both). `case_end2end/README.md` describes them as two different
  evaluations (bo=yes with ppt=no; the parent's safe-harbour route). **Leave**, for W and R: identical output for the two
  inputs may be right (the same 5% floor) or a sign that one was written from the other's input; not verified.
- `agent/orchestration_graph.mmd` (generated by `orchestrate.py graph`) was regenerated on 2026-12-27 and shows the
  present nodes (no polish node). Current.
- No other duplicate content among tracked files outside the law originals (`git ls-files -s`, blob ids compared).

## 3. Folder READMEs

| Folder | Before | Now |
|---|---|---|
| `.claude/` | none | added: settings (hand-written) and the files `make_agents.py` generates |
| `.codex/` | present | not changed by N2 (A, N1 edit it); stale lines reported below |
| `agent/` | none | added |
| `apps/` | none | added (the host and the page; the API table stays in the root `README.md`) |
| `archive/` | none at the top; each part has one | `archive/README.md` now exists: written 2026-12-27 by N3 (AU3 finding P2-3), with the historical-record header, the two archived parts, when each stopped being current and what replaced it. N2 did not touch `archive/` (CAMPAIGN.md §9) |
| `case_end2end/`, `case_end2end_jp/` | present | checked against the files: every tracked file is described (9 PDF and 7 PNG simulated documents, R01 to R05, the 9 files of `expected/`) |
| `database/` | none | added (English only; the folder keeps Chinese-named translations of specs, not of READMEs) |
| `export/` | present, with `README.zh.md` | checked against `export/export.py` (its `TABLES` matches the README's list) |
| `optimization/`, `rule/`, `validation/`, `sysgraph/`, `ui/` | none | added |
| root `README.md` | folder table lacked four folders | rows added for `case_end2end_jp/`, `sysgraph/`, `archive/`, `ui/` |

Not added: inside `cases/` (git-ignored), inside generated folders (`.claude/agents/`, `.claude/mcp/`, `database/text/`,
`sysgraph/out/`), inside `archive/`.

**Graph rows the new files need** (each block's owner adds them; tried with `build.py --check --try`, which then
reports no error for these files and no stale path mention in them): one row in `file_attrs.jsonl` per file, role
`doc`, `generated` false: T `sysgraph/README.md`; L `database/README.md`; R `rule/README.md`, `optimization/README.md`,
`validation/README.md`; A `.claude/README.md`, `agent/README.md`; W `apps/README.md`, `ui/README.md`.

## 4. Seen, for other owners

- `AGENTS.md` (W): **resolved** on re-check (2026-12-27, later the same day): the Conventions sentence on `<name>_spec.md`
  now names `sysgraph/`; the Layout table has rows for `case_end2end_jp/` and `ui/`; the Checks comment of
  `test_check.py` says "four checks of check.py", as its docstring does (§7 items 1, 4, 8, 9).
- `.codex/README.md` (A, N1), section Run: **resolved** on re-check (2026-12-27): the phrases "still uses Claude",
  "This optional entry point", "Native GPT for every agent node" and "Default Claude/Qwen" are gone; the section now
  calls `orchestrate_codex.py` the default entry point, with the models of `agent/harness.json`.
- `README.md` (W), the key table: `site_url` "(`render.yaml` sets it there)": no `render.yaml` is tracked. Part of the
  cloud edition, out of maintenance (`sysgraph/schema/scope.csv`, `scope.cloud-deployment`).

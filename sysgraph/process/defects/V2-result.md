> **Historical record.** Part of the verification of the defects seen while building the graph (2026-12-26, commit
> `84a726f`, "System graph: verification record of the 66 defects seen in the system"): "V2 result (agent layer,
> `.mcp.json`, `.codex/`), 2026-12-26". It describes HEAD `6231c76` and the working tree of that day. The verdicts
> were carried into `sysgraph/process/defects/DEFECTS.md`, where every row has since been closed (Fixed, By design,
> Out of scope or Owner decision; `sysgraph/process/LEDGER.md`, row "CAMPAIGN phase 1, round 4": "Every DEFECTS row
> carries its closing", commit `fe4ac12`, 2026-12-27). Current instead: `sysgraph/process/defects/DEFECTS.md` and the
> code. Historical record: do not cite as the current design.

# V2 result (agent layer, `.mcp.json`, `.codex/`), 2026-12-26

Repository `C:\Coding\Projects\TUM\project_study\Asia-Tax-AI-Agent`, HEAD `6231c76`. Read only; nothing was run.

## Item 3
verdict: not confirmed
impact: hygiene. The citations resolve; they only do not name their document.
- `agent/tools/test_case_server.py:97`: `prev = root / C / "intake" / "products" / "20261101-preview1"           # a preview whose first structure turns on a choice (§4.7a)`
- `apps/web/src/components/SearchView.tsx:10`: `// Replays optimization/tools/optimize.py labels() (§4.3): a Pareto label-setting search ...`; `:14`: `... plain dominance into the frontier (§4.2).`
- `optimization/optimization_layer_spec.md:144` `### 4.2 Labels and dominance`, `:154` `### 4.3 Label algorithm`, `:295` `### 4.7a The client's own conduct, this payment and later ones, premises (2026-11-12)`.
All three sections exist in the optimization spec and match the content (labels/dominance; brief.conduct). The only snag: test_case_server.py's docstring (line 2) names `agent/case_mcp_spec.md §7`, and that spec has no §4.7a, so an unqualified reader might look in the wrong file.

## Item 24
verdict: confirmed
impact: doc. Stale configuration and prompt text; the live graph has no polish node, and the front can still read the client copy (`briefing.polished.md`, now written by render).
- `.mcp.json` defines `tax-case-polish` (line 75), `tax-read-polish` (137), `tax-db` (3), `tax-opt` (39). `agent/tools/make_agents.py:27-29` give the agents only `("tax-case-front", "tax-read-front", "tax-rule", "tax-opt-front")`, `("tax-case-analysis", "tax-read-analysis", "tax-rule", "tax-opt-calc")`, `("tax-case-review", "tax-read-review", "tax-rule", "tax-opt-calc")`; `codex_adapter.py:127` uses the same `SERVERS`.
- `agent/harness.json:18,20,21`: `"review_final": {"reasoning": "high"}`, `"review_final_legal": ...`, `"polish": {"reasoning": "medium"}`; same in `agent/harness.gpt-luna.json:9,11,12`.
- `agent/orchestration_graph.mmd` has nodes `polish(polish)`, `review_final(review_final)` and no `render`; the code: `orchestrate.py:104-110` `LEGAL = {"dispatch": ("review_intake", "run", "analysis", "review_draft", "render"), ...}`.
- `agent/front_agent_spec.md:115` "It runs review, the optimization layer, analysis and polish by itself"; `:116` "hand the polished report and briefing.pdf"; `:121` "(you → review → optimization layer → analysis → review → polish → review → client)"; the same text in `.claude/agents/front.md:21,22,27` and `.codex/agents/front.md:27,28,33`.

## Item 26
verdict: confirmed
impact: flow. On the Claude path the two review lanes read the same files and write bugs to the same file.
- The only setter: `agent/tools/codex_mcp.py:91` `os.environ["TAX_NODE"] = a.node` (grep over the repo; other hits are readers or tests).
- Claude path: `orchestrate.py:155-161` `claude_env` sets `ANTHROPIC_*`, `CLAUDE_AGENT_NAME`, etc., no `TAX_NODE`; `guard_hook.py:83` `reason = access.denied(agent, rel, cases_root)` (no node).
- `access.py:43` `node = str(node or os.environ.get("TAX_NODE", "")).strip()`; with no node, `packs_of` gives review `{"review_intake.md", "review_draft.md", "legal_draft.md"}` (line 54) and `access.py:136` lets either checklist through; `case_server.py:1321` `lane = self.agent == "review" and os.environ.get("TAX_NODE") == "review_legal"` makes both lanes write `bugs/review.md`.
The Claude path is the non-default one (`apps/api/server.py:42` `HARNESS = os.environ.get("TAX_HARNESS", "codex")`).

## Item 28
verdict: confirmed
impact: doc. Specs and README disagree with the code; the Python path is hygiene (breaks only on another machine).
- `agent/case_mcp_spec.md` §2 lines 29-34 (`briefing.polished.md ... rendered by polish`, `notes/polish/`, `bugs/polish.md`), §3 line 57/76 (polish column), §4 lines 99-103 (`write_polished`, `render_pdf | polish`, `review_final.md`), §7 line 146 "the front agent mounts `tax-case-front`, `tax-db`, `tax-rule`, `tax-opt-front`; the analysis agent mounts `tax-case-analysis`, `tax-db`, ...; the polish agent mounts only `tax-case-polish` and `tax-db`". Only a later "Change (2026-11-06)" section (line 180) records the removal.
- `agent/retrieval_spec.md:49` `law        at the end of database/tools/build.py          → database/index/`; `database/tools/build.py` has no index call (grep `index`); the law index is built by `agent/tools/law_index.py` on first use: `read_core.py:140-142` `if not p.exists(): import law_index; law_index.build()`.
- `.codex/README.md:6` "The web host starts on this harness unless `TAX_HARNESS=claude`" (true: `server.py:42`) against `:111-112` "The existing web host still launches its original Claude entry point. This implementation provides CLI selection; it does not switch the running web app."
- Deny list: `case_mcp_spec.md:146` "`Bash(*optimize.py run*)` is added to the deny list of analysis and review" and `optimization/optimization_mcp_spec.md:57` the same; `.claude/settings.json` has only hooks, the agent definitions only `tools:` allowlists (grep `deny`/`Bash(` finds nothing); `case_mcp_spec.md:84` itself says `permissions.deny` "is not used".
- Tracked (`git ls-files`) `.mcp.json`, `.claude/settings.json`, `.claude/mcp/*.json`, `.claude/agents/front.md`, `.codex/agents/front.md` carry `C:/Coding/Anaconda/envs/tax/python.exe`.

## Item 29
verdict: confirmed
impact: hygiene. A key added to one list would silently be missing on the other path.
- `agent/tools/orchestrate_codex.py:26-28`: `env.update({k: v for k, v in native.items() if k in ("ANTHROPIC_BASE_URL", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_MODEL", "ANTHROPIC_SMALL_FAST_MODEL", "ENABLE_TOOL_SEARCH", "CLAUDE_AGENT_NAME", "MCP_SERVER_CONNECTION_BATCH_SIZE")})` (seven keys).
- `agent/tools/orchestrate.py:157-159` sets those seven plus `"LANGSMITH_TRACING": "false"` (which `harness.process_env`, `harness.py:58`, sets on its own).

## Item 31
verdict: confirmed
impact: flow. Four reads the flow asks for are refused by the allowlist.
- Draft checklist to the front: `case_server.py:131` regex accepts `RETURN: (analysis|polish|front)`; `:460-467` records `{"which": which, "to": return_of(text) or default, "path": str(p)}` for `review.md`/`review_legal.md`; `orchestrate.py:724-725` `elif back and back["to"] == "front": return {"next": "end", "stop": "need_front", "detail": relative(back["path"])}`; `front_agent_spec.md:115` "on need_front, read the checklist or problems in detail"; `access.py:125-126` `if agent == "front": return None if rest == ["briefing.polished.md"] else no`.
- Blocks: `orchestrate.py:63-64` "Your blocks of the last edition are copied into report/{run_id}/blocks/"; `panel.py:46` `return rd_of(case_id, run_id) / "blocks"`; `access.py:127-139` admits `briefing.md`, `briefing.sources.json`, `impact.json`, `frame`, `sections`, `pack`, the checklists, the polished files, else `return no` (no `blocks`).
- Edges: `analysis_agent_spec.md:21` "when a number needs tracing, read hops/, edges/"; `access.py:15` `UI_ONLY = ("search.json", "graph.json", "labels.json", "edges", "index")`, `:93-94` `if len(p) >= 4 and p[3] in UI_ONLY: return no`.
- Front pack: `pack.py:56` `out_dir = cd / "report" / run / "pack" if run else cd / "intake" / "index" / "pack"`; the pack tool returns only a path (`read_core.py:912`), and the front cannot read `report/<run>/pack/` (line 126).

## Item 32
verdict: confirmed
impact: flow. UAE codes are not verbalised in the records index, so a search in words ("UAE", "Emirates") can miss them; no figure changes.
- `agent/tools/read_index.py:68-69` `JUR = {"cn": ..., "hk": ..., "sg": ..., "jp": ..., "th": ..., "kr": "Korea", "id": "Indonesia", "in": "India", "my": "Malaysia", "vn": "Vietnam"}` (ten, no `ae`); used at `:79`, `:81` with fallback `JUR.get(jur, jur)`.
- `agent/tools/sections.py:24-25` eleven, `"ae": "United Arab Emirates"`; `database/jurisdiction.csv` codes cn hk sg id vn my th ae jp kr in.

## Item 33
verdict: partly
impact: flow. Mostly dead output and a dead flag, but on the Claude path the reader is not bound to one case.
- Holds: `impact.py:173` `(products / "update.json").write_text(...)`; no code reads `update.json` (grep over agent/, apps/, optimization/); the card is used in memory (`orchestrate.py:1025` `return imp().card(...)`, `server.py:836`, `:446`); the spec places it elsewhere: `orchestration_cli_spec.md:217` "`intake/preview/<run_id>/update.json`" against `intake/products/<run_id>/`.
- Holds: `render_pdf.py:352` `ap.add_argument("--preview", default="")`, `:382-383`; the only callers (`case_server.py:1088` `[sys.executable, str(script), str(src), str(out)]`, `test_case_server.py:356,360`) never pass it.
- Does not hold: `codex_mcp.py:99-101` pops `OPENAI_`, `ANTHROPIC_`, `QWEN_` keys; `harness.py:57` filters inherited ones, but `harness.py:65`/`:67` then put the provider key back (`env[provider.get("env_key", "OPENAI_API_KEY")] = key` / `env["OPENAI_API_KEY"] = openai_key()`) into the Codex process env, so the MCP-side removal is not redundant (`.codex/README.md:76-78` "Provider credentials are removed from the MCP child environment").
- Holds: `codex_mcp.py:134-153` `BoundReader` raises `PermissionError("record belongs to another case")`; `read_server.py:91-97` takes `--root --db --rule --agent` only, and `read_core.py:119-120` `denied` calls `access.denied(self.agent, rel, self.cases)`, which knows no case.
- Unclear: "18 code files of the block have no test of their own": `agent/tools/` has 33 `.py` files, 3 of them tests (`test_case_server.py`, `test_codex.py`, `test_orchestrate.py`); the "block" and "own test" are not defined, so 18 cannot be checked.

## Item 34
verdict: confirmed
impact: doc. Stale text; the polish leftovers in code take a branch for a role no node uses.
- `.codex/README.md:89` "polish has no image tool"; `:109` "Each call is fresh; client continuity comes from the recorded case dialogue." against `codex_adapter.py:211-223` (resume / fork of the node's session, `how, sid = ("fork", ...) ... else ("resume", saved["last"])`); `:124` "Edit the authoritative Chinese spec" against `AGENTS.md:49` "English is the master of every specification".
- `agent/polish_agent_spec.md:9` "this specification is written in Chinese for human readers; this is its English copy" against its own line 5 "This English version is the master (since 2026-11-25)"; `orchestration_cli_spec.md:7` "only the body of the Chinese spec is in Chinese" (same); `:367` "That item has to be amended with the user's consent; until then this design is not implemented" against `goals.en.md:52` (item 6 now describes the preview card loop) and the built `impact.py`; `retrieval_spec.md:261` "This file + `retrieval_spec.md`" (the English file naming itself).
- Code: `case_server.py:131` (`polish` as a RETURN target), `:1819` docstring "review_final.md (which=final)", `codex_files.py:94` `if name != "read_image" or role != "polish":`, `codex_adapter.py:113` `q("disabled" if role == "polish" else "live")`.

## Item 49
verdict: confirmed
impact: hygiene. Dead code and one file parsed for nothing.
- `agent/tools/reasons.py:206` `def unchanged_from(base_text, new_text):`, `agent/tools/sections.py:72` `def scenario_words(sid):`; a repo-wide grep (excluding cases/, node_modules/, sysgraph/, .git, runtime dirs) finds each name only on its definition line (count 1 per file).
- `agent/tools/panel.py:380` `self.inp = S.jload(self.pd / "input.json") if (self.pd / "input.json").exists() else {}`; grep `\.inp\b` in agent/ and apps/ finds only this line.

## Item 50
verdict: confirmed
impact: hygiene. Today the copies agree and `CONSTRAINT_KEYS[5:9]` picks the four conduct keys; a reorder would break it silently.
- `optimization/tools/optimize.py:106` `CONDUCT_KEYS = ("receive_at_destination", "this_payment_can_wait", "declared_to_payee", "this_payment_to_payee")`; `:257-259` the defaults dict with the same keys.
- `agent/tools/case_server.py:160` `CONDUCT = (...)`; `:161-163` `CONSTRAINT_KEYS = ("consider", "exclude", "allow_restructure", ...)`.
- `agent/tools/orchestrate.py:512-514` `CONSTRAINT_KEYS = ("exclude", "consider", "allow_restructure", ...)`; `:560` `if k not in CONSTRAINT_KEYS[5:9] or isinstance(v, bool)`.
- `cn2int`: `agent/tools/textutil.py:11` `CN_DIGIT = {...}`, `:120` `def cn2int(s):` (also accepts digits); `database/tools/build.py:82` `CN_NUM = {...}`, `:85` `def cn2int(s):`.

## Item 51
verdict: confirmed
impact: doc. The spec describes behaviour the host and orchestrator do not have.
- `orchestration_cli_spec.md:450` "the host counts the words of the delivered cover note and of the preview-card note ... and, above 200, asks for up to two rewrites"; delivered note: `server.py:67` `RELAY_REWRITES = 2` (matches); card note: `server.py:451` `if reply and not wrong and ... too_long(reply):   # one rewrite for length only`.
- `:330` "Every figure of a preview card or delivery note is in the matching products"; the delivery note is checked against the report text: `server.py:321-323` `def unsupported(note, report): ... numbers(note) - numbers(report)`, `:347` `wrong = unsupported(text, report)` (the card note is checked against the card's figures, `:446`).
- `:315` "Read guard hook" and `:352` "`agent/tools/guard_hook.py` (baseline reads)"; the rule is in `access.py:31` `def baseline_of(...)` and `:118-120`; guard_hook only calls `access.denied` (`guard_hook.py:83`).
- `:294` "writes `log/intake_changes.md`"; code `orchestrate.py:471` `target = CASES / case_id / "log" / "review_changes-review_intake.md"`.
- Polish / final steps: `:230` "polish (carry unchanged parts) ── review_final", `:297-298` rows `polish`, `review_final`, `:315` "the polish agent `report/<baseline_run>/briefing.polished.md`", `:346` "polish 3–5, final comparison 3"; §13 (`:414-420`) removed them.

## Item 55
verdict: confirmed
impact: doc. The spec's numbers and rules differ from the code; the code paths concerned are not reached today (see item 56).
- `:294` "at most 10 changed leaves" against `impact.py:13` `LIGHT_LINES_MAX = 40`, `:374-376` counts changed diff lines, `if changed > LIGHT_LINES_MAX`.
- `:296` "which does not count as an ordinary revision": the full rewrite is a redo (`orchestrate.py:861` `state.update(redo="analysis", ...)`) and every node run is counted alike (`:759-761` `counts[node] = counts.get(node, 0) + 1`, limit `:742`); no exemption exists.
- `:315` baseline files per agent (analysis: briefing.md, sources; polish: polished) against `access.py:119` `if agent in ("analysis", "polish") and run == base and rest in (["briefing.md"], ["briefing.sources.json"], ["briefing.polished.md"])`.
- `:316` "the front agent tells the client the report stands and gives the points of the preview card": the host relays only the stop detail (`orchestrate.py:587` "nothing the report uses changed since run %s, so the report stands"; `server.py:330`, fallback `:71`).
- `pack.py:103-104` `if last and last.get("run_id") and last["run_id"] != run: panel.copy_baseline(case_id, run, last["run_id"])` runs whenever a baseline exists, whatever the impact level.

## Item 56
verdict: confirmed
impact: flow. A replaced document would pass a light intake review unread; latent, since the path is unreachable today.
- `impact.py:365-368` `docs_now = sorted(p.name for p in (it / "documents").iterdir())`, `docs_then = (snap / "documents.txt")...splitlines()`, `if docs_then is None or docs_now != docs_then: return None, ...` (names only).
- Replacement under the same name: `case_server.py:640` `dest = cd / "intake" / (... "documents/" + name)`, `:646` `shutil.copyfile(src, dest)` (overwrites, no ledger flag); `server.py:717-722` backs up an existing `dest` to `log/replaced/` and calls `put_document` with the same `source.name`.
- Told not to re-check: `orchestrate.py:796-797` "... do not re-check what has not changed."
- Not reached: `orchestrate.py:465` requires `imp().baseline(case_id)`; `impact.py:71` `if last_line(rd / "review_final.md") == "DELIVERABLE":` and no node writes `review_final.md` (graph `orchestrate.py:104-110`; delivered = PDF newer, `case_server.py:431-433`). The same `baseline()` gates `preview()` (`orchestrate.py:1007`), revise mode (`impact.py:284-285`) and `copy_baseline` (`pack.py:100`), so all of them are unreachable for editions delivered after 2026-11-06.

## Item 62
verdict: confirmed
impact: doc. The specs and the allowlist describe different reads; point (3) has little practical effect.
- (1) `analysis_agent_spec.md:9` "In round N the analysis agent does not read old rounds' `report/` ..." against `access.py:118-120` (baseline `briefing.md`, `briefing.sources.json`, `briefing.polished.md` readable by analysis in a revised edition).
- (2) `review_agent_spec.md:90` "after it is out they may be read" (both `notes/analysis/` and `notes/front/`) against `access.py:104` `if agent == "review" and owner == "analysis" and review_written ...: return None`, else `:106` refused.
- (3) `review_agent_spec.md:78` "the intake lane the intake package, the draft lane and the legal lane this run's products and report files"; `access.py:88-95` (products) and `:127-128` (report files) check only the agent, not the node. In practice the intake lane runs before the round has a run, so `:91` refuses products anyway; the draft and legal lanes are meant to share them.
- (4) `front_agent_spec.md:52` (§4) lists "the intake package and the client's documents, its own notebooks of the round, its own pack and, of the report, the delivered briefing only"; `access.py:82-83` `if p[1] == "withdrawn": return None if agent == "front" else no` (named only in §3, line 45).
- (5) `case_mcp_spec.md:143` "is borne by the host's permission rules, see §3" against `:191` "The read table of §3 above is superseded by it."

## Summary

| Item | Verdict | Impact | One line |
|---|---|---|---|
| 3 | not confirmed | hygiene | §4.7a, §4.3, §4.2 exist in the optimization spec; only the document is unnamed |
| 24 | confirmed | doc | polish/review_final left in .mcp.json, harness files, the .mmd, the front prompt and generated definitions; tax-db, tax-opt given to no agent |
| 26 | confirmed | flow | TAX_NODE only set on Codex; on Claude the review lanes share reads and bugs/review.md |
| 28 | confirmed | doc | case spec polish/tax-db, law index location, README 6 vs 111-112, missing deny list, machine Python path |
| 29 | confirmed | hygiene | seven gateway keys copied by hand |
| 31 | confirmed | flow | draft checklist, blocks/, edges/, front pack under report/ all refused by access.py |
| 32 | confirmed | flow | read_index.JUR lacks ae |
| 33 | partly | flow | update.json unread, --preview unused, reader unbound on Claude; MCP key removal is not redundant; "18 files" unclear |
| 34 | confirmed | doc | stale README/spec lines and polish branches in code |
| 49 | confirmed | hygiene | unchanged_from, scenario_words unused; panel.inp unused |
| 50 | confirmed | hygiene | constraint keys in five places, [5:9] by position; two cn2int |
| 51 | confirmed | doc | card-note rewrites, figure check source, guard_hook vs access.py, intake_changes.md, polish rows |
| 52 | confirmed | hygiene | --preview unused; dialogue.md read twice in one expression |
| 55 | confirmed | doc | 10 leaves vs 40 lines, no exemption for full rewrite, baseline files, no_change message, copy_baseline on any level |
| 56 | confirmed | flow | documents compared by name; unreachable because baseline() needs review_final.md |
| 62 | confirmed | doc | five spec/allowlist disagreements; (3) narrow |

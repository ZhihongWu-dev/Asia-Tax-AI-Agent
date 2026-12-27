> **Historical record.** Part of the verification of the defects seen while building the graph (2026-12-26, commit
> `84a726f`, "System graph: verification record of the 66 defects seen in the system"): "V3 result (2026-12-26)". It
> describes HEAD `6231c76` and the working tree of that day. The verdicts were carried into
> `sysgraph/process/defects/DEFECTS.md`, where every row has since been closed (Fixed, By design, Out of scope or
> Owner decision; `sysgraph/process/LEDGER.md`, row "CAMPAIGN phase 1, round 4": "Every DEFECTS row carries its
> closing", commit `fe4ac12`, 2026-12-27). Current instead: `sysgraph/process/defects/DEFECTS.md` and the code.
> Historical record: do not cite as the current design.

# V3 result (2026-12-26)

Repository `C:\Coding\Projects\TUM\project_study\Asia-Tax-AI-Agent`, HEAD 6231c76 plus the working tree (AGENTS.md and README.md modified, `deploy_guide.en.md` staged as deleted). Read only; no program of the system was run.

## Item 2

verdict: partly
impact: doc. Stale names in specs mislead a reader; nothing reads them at run time.

Evidence:
- `database/database_mcp_spec.en.md:5`: "One of four MCP services (the other three: `rule/规则层MCP规范.md`, `optimization/优化层MCP规范.md`, `agent/案卷MCP规范.md`)"; `:40` again "`agent/案卷MCP规范.md` §5". The translation `database/数据库MCP规范.md:3, 38` has the same. The files are now `rule/rule_mcp_spec.md`, `optimization/optimization_mcp_spec.md`, `agent/case_mcp_spec.md` (+ `.zh.md`), all present (ls).
- `agent/polish_agent_spec.md:41, 59, 88` and `.zh.md:39, 86` name `agent/templates/flowchart.example.json`; `ls agent/templates/` gives "No such file or directory".
- `deploy_guide.en.md`: `git diff --cached --stat` gives "deploy_guide.en.md | 152 ----- 1 file changed, 152 deletions(-)"; `ls deploy_guide*` gives "No such file". Its stale lines existed at HEAD (`git show HEAD:deploy_guide.en.md` line 11 "`apps/api/main.py`", line 12 "`apps/knowledge_api/`").
- `sysgraph/STATUS.md:273-274` now counts 5 + 8 stale path mentions, not 22; "22" not verified.

The three Chinese MCP spec names hold (and also in the translation and in the polish spec). The `deploy_guide.en.md` part no longer holds in the working tree: the file is staged for deletion today. The count of 22 could not be checked against the current STATUS.md, which lists 13.

## Item 11

verdict: confirmed
impact: doc. README under-documents the API; the host is unaffected.

Evidence: `README.md:101-110` (10 table rows naming 13 method/path pairs: session, login, logout, GET/POST cases, GET case, PATCH organization, messages, attachments, GET run, POST run, run/stop, briefing.pdf), e.g. `| GET | /api/cases/{id} | One case |`. `apps/api/server.py` declares 21 routes: `:631 @app.get("/api/auth/session")` ... `:1023 @app.get("/api/atlas/clause")`; missing from README: `:672 @app.delete("/api/cases/{case_id}")`, `:909 .../search`, `:942 @app.delete("/api/cases/{case_id}/documents/{name}")`, `:963 .../panel`, `:1006, 1011, 1018, 1023` the four `/api/atlas/*`. The code writes `{case_id}` throughout.

## Item 12

verdict: confirmed
impact: doc. One documented key does nothing, one read key is undocumented outside its own module.

Evidence: `.env.example:19-20` "# Cloud only: the public address of the deployment (render.yaml sets it there and overrides this file).` / `site_url=http://127.0.0.1:8000"; `README.md:50` "| `site_url` | The cloud only | The deployment's public address (`render.yaml` sets it there) |". `git grep -i site_url` outside `sysgraph/` finds only these two (plus unrelated third-party HTML; the search unintentionally covered `database/raw/`, whose hits are web-page JavaScript). `ls render.yaml`: "No such file". `optimization/tools/fx.py:175` `key = env_value("bot_api_key")`; it is named only in fx.py itself (`:17`, `:174`, `:243-244`), not in README.md or `.env.example`.

## Item 13

verdict: confirmed
impact: flow. On a machine without the models cached, BGE-M3, the reranker and the OCR model cannot be fetched as requirements.txt promises, unless the user knows to set the variable.

Evidence: `agent/tools/doc_parse.py:95` (in `ocr_engine`) `os.environ.setdefault("HF_HUB_OFFLINE", "1")`; `rerank.py:20`, `read_core.py:480`, `law_index.py:289` the same line. Also, beyond the report: `agent/tools/read_server.py:89` sets it by `setdefault`, and `agent/tools/harness.py:58` `env.update(..., HF_HUB_OFFLINE="1", ...)` forces it for every agent process even over a user's own setting. `requirements.txt:22` "# Models are downloaded from Hugging Face on first use: BAAI/bge-m3, Qwen/Qwen3-Reranker-0.6B, Qwen/Qwen3-VL-4B-Instruct (OCR)." `git grep HF_HUB_OFFLINE` finds no `.md` file.

The reported line `doc_parse.py:97` is off by two (the call is on line 95 in `ocr_engine`); the claim holds.

## Item 14

verdict: confirmed
impact: doc. The goals document (and its Chinese master) states three things the code has overtaken.

Evidence: `goals.en.md:83` "| All countries in Asia | The rule layer covers 5 jurisdictions | Not now; ..." against `:37` "Built: Mainland China, Hong Kong, Singapore, Japan, Thailand, Vietnam, Malaysia, the United Arab Emirates, Indonesia, India, Korea". `:58` "the agent layer has the front, analysis, polish and review agents" (README.md:81: "The polish agent ... was removed on 2026-11-06"). `:84` relocation "In progress, decided by the user on 2026-11-04". `临时方向.md:47` "6. 迁址路线和真实案例（2026-12-19 完成三步：...公司迁址 optimization/tools/relocate.py ...）"; `optimization/tools/relocate.py` exists. The Chinese master has the same three: `目标.md:81` "规则层建了 5 个法域", `:56` "前台、分析、润色、复核四个 agent", `:82` "在做，2026-11-04 用户定".

## Item 15

verdict: confirmed
impact: hygiene. Missing tests and unreferenced assets change nothing that runs.

Evidence: `git ls-files apps/` holds `apps/api/atlas.py, feed.py, server.py, locales/zh.json` and no test; no tracked Python file outside `apps/api` imports `server`, `feed` or `apps.api` (git grep empty), and nothing uses `TestClient`. `apps/web/package.json` scripts: `"dev"`, `"build": "tsc -b && vite build"`, `"preview"`; no test script. Of `apps/web/public/`, `brand/favicon.svg` and `brand/apple-touch-icon.png` are named in `apps/web/index.html:7-8`; `brand/logo-mark.svg`, `brand/logo-mark-light.svg` and `THIRD_PARTY_NOTICES.txt` are named by no tracked text (git grep empty, package-lock aside); `.node-version` (content `22.23.3`) is tracked and named nowhere (git grep "node-version" empty).

## Item 16

verdict: confirmed
impact: doc. A gap in the letter of a convention; no program reads it.

Evidence: `AGENTS.md:51` "- **Law content is not code.** `rule/*.csv`, `database/*.csv` and the specs encode legal positions with citations. Do not "fix" a number, ...". Tracked: `optimization/move.csv`, `optimization/optimization_test.csv`, `optimization/counterfactual_test.csv`, `export/mapping.csv`. `counterfactual_test.csv` has a `basis` column with citations ("JP-SG treaty Art. 10(2)(a) (treaty.jp-sg.1994.mli.en#10.2): 5% where ..."); `optimization_test.csv` holds expected rates ("best cn:company->sg:company->jp:company 6.102 23.200005"); `mapping.csv` maps library parameter names to outside fields.

## Item 40

verdict: confirmed
impact: flow. A network failure of a front turn shows the raw key "error:network" and no Retry button; an invalid attachment shows "error:attachment_invalid".

Evidence: `agent/tools/orchestrate.py:234-235` `if NETWORK.search(text):` / `return "network"`; both host turns use it (`apps/api/server.py:217` and `:273` `orch.classify(...)`); `server.py:801-806` `reply, code = turn.outcome()` ... `yield sse(type="error", code=code)`; `apps/web/src/api.ts:72` `if (event.type === "error") throw new ApiError(event.code);`; `useWorkspace.ts:71` `setError(e instanceof ApiError ? e.code : ...)`; `App.tsx:203-204` `{t(`error:${error}`)}` and `{isRetryable(error) && <HintButton onClick={retry}>`; `api.ts:9` retryable list `["network_error", "service_unavailable", "storage_unavailable", "auth_unavailable"]`; `locale.tsx` `translate` falls back to the key itself; `locales/errors.ts:3-16` has `"error:network_error"` but no `network` and no `attachment_invalid`. `server.py:715, 724` `raise failure("attachment_invalid")` inside `client_prompt`, called by the messages endpoint (`:771`), so it reaches the same banner; its text exists only in `apps/web/src/attachments.ts:55`, which only `Composer.tsx:120` (the upload line) consults.

The cited orchestrate.py lines are 234-235 rather than 236-237. The failed message's text is returned to the draft (`useWorkspace.ts`), so the client can resend by hand.

## Item 41

verdict: confirmed
impact: flow. A Word or Excel document is accepted and copied into the case, yet its text never reaches the case index, and most UI error texts can never appear.

Evidence: `apps/api/server.py:50` `UPLOAD_TYPES = {".pdf": "pdf", ".doc": "word", ".docx": "word", ".xls": "excel", ".xlsx": "excel", ...}`; `Composer.tsx:117` `accept=".pdf,.doc,.docx,.xls,.xlsx,.png,.jpg,.jpeg,.webp"`; `case_server.py:632-651` `put_document` copies any file. `agent/tools/doc_parse.py:171-173` `if path.suffix.lower() == ".pdf": pages = text_layer(path)` / `elif ... in (".png", ".jpg", ...)`; else `path.read_text(encoding="utf-8")` with `except (UnicodeDecodeError, ValueError): pages = []`, so binary Office files yield no pages; `:81` `page_images` handles PDF or image only. Of the 16 keys of `pdfErrors` (`attachments.ts:33-41`, `52-61`), `git grep` over Python finds only `pdf_too_large`, `attachment_type`, `attachment_invalid` in `server.py`; `word_body_only`, `excel_values_only`, `excel_cached_formulas` and `case_limit` (`errors.ts:10`) appear in no Python file. `attachments.ts:2` `export type Attachment = { name: string; kind?: ...; page_count: number; ... }` has no `id`, while `server.py:863` returns `{"id": token, ...}` and `:711` reads `f["id"]`.

## Item 42

verdict: confirmed
impact: flow. The host's jargon filter drives an automatic rewrite turn, so its mismatch with the spec lets spec-forbidden words ("products", "Appendix A of the report") through and rewrites for words the spec allows; the other points are doc.

Evidence: `apps/api/server.py:48` `FRONT_JARGON = re.compile(r"(?i)\b(?:intake package|handoff(?: file)?|return list|preview run|open items?|changes_rank|ranked recommendation|ranking|orchestrator|judgment points?|run_id|intake_check|facts\.json|answers\.json|unknown_not_asked)\b")` (15); `agent/front_agent_spec.md:21` "no intake package, handoff file, Appendix A of the report, ranking, orchestrator, products, judgment points or run_id, and no "ranked recommendation"" (9); 7 in both. `server.py:59` "your reply is a short cover note on Part 1 of the polished report". Counters: `server.py:69` `WORD = re.compile(r"[A-Za-z0-9][\w'’.,%-]*|[㐀-鿿]")`, `:311-313` `round(sum(0.5 if ... else 1 ...))`; `report_form.py:70-71` `latin = len(re.findall(r"[A-Za-z0-9][\w'’.,%/\-]*", prose))`, `cjk = len(re.findall(r"[一-鿿]", prose))`, `return latin + cjk // 2` (differences: CJK range from U+3400 vs U+4E00, `/` in a word, round vs floor). `README.md:5-14` folder table has no `export/` or `validation/` (AGENTS.md:19, 21 has them). `TAXRORA_API_URL` appears only in `apps/web/vite.config.ts:4, 6`.

## Item 43

verdict: confirmed
impact: doc. The case README misstates the pending group; the expected file and the rule layer are untouched.

Evidence: `case_end2end/README.md:29` "range [5, 10], pending group `(cn-hk.outbound_wht.cap_5, {bo})`" (and `:25` "the two predicates bo and ppt are still unknown"); `case_end2end/expected/eval_cn-hk_as_is.txt:17` "pending  cn-hk.outbound_wht.cap_5 -> DISCRETION:bo,DISCRETION:parent_bo; cn-hk.anti_abuse.ppt -> DISCRETION:ppt". Reported, not touched.

## Item 44

verdict: partly
impact: hygiene. The facts about the call sites hold, but the host keeps its turns and the orchestrator apart, so a shared number can arise only in a narrow window and overwrites nothing.

Evidence: `apps/api/server.py:171` `stem = folder / ("%03d-%s" % (orch.next_output_number(folder), self.label))` and `:237` the same with `label`, with no lock and no touch; `agent/tools/orchestrate.py:277-279` `with NUMBERING:` ... `stem.with_suffix(".jsonl").touch()`; `codex_adapter.py:279-281` likewise; `orchestrate.py:257-258` `return len(list(folder.glob("*.json*"))) + 1`; `:261` `NUMBERING = threading.Lock()`. Exclusion: `server.py:769-770` `if case_id in turning or run_active(case_id): raise failure("run_active", 409)`; `:917-918` resume refused while turning; `:403` `settle` returns if `run_active(case_id) or case_id in turning`; `:472-473` `run_active` = `case_id in starting or lock_pid(case_id) is not None`.

The window that remains: `settle` starts `relay` on a thread (`:412`), which builds its prompt before `turning[case_id] = Turn(...)` (`:333`), so a client message arriving in between could start a second turn with the same count; the labels differ ("front" vs "front-relay"), so no file is overwritten. That two turns at once is the larger issue, not the numbering, was not examined further.

## Item 45

verdict: confirmed
impact: hygiene. The two guards are defensive code for an event no code produces.

Evidence: `apps/api/feed.py:60` `if not self.path.exists():  # moved away (an archived attempt): keep what was read`; `apps/api/server.py:597` `if not path.exists():  # archived after it was read: its items keep their place, the block goes`. `git grep` for `unlink|rename|replace|shutil.move|rmtree|os.remove` in tracked Python: no call targets `log/runs/`; the moves and deletions are `case_server.py:668` (a document to `intake/withdrawn/`), `orchestrate.py:427` (`log/reviewed/<node>`), `orchestrate.py:959` (`run.lock`), `sections.py:337` (the frame folder), `render_pdf.py:338` (page images), `server.py:684` `shutil.rmtree(folder)` (the whole case, on DELETE) and test cleanups. `git grep -i archiv` in Python finds only these two comments, a textutil docstring and the case's `archived` flag (`server.py:698-699`).

The cited feed.py line is 60, not 61.

## Summary

| Item | Verdict | Impact | One line |
|---|---|---|---|
| 2 | partly | doc | Chinese MCP spec names in database MCP spec (and translation) and the polish flowchart path hold; deploy_guide is deleted in the index; "22" not verified |
| 11 | confirmed | doc | README lists 13 of 21 routes and writes `{id}` for `{case_id}` |
| 12 | confirmed | doc | `site_url` read by nothing, `render.yaml` absent; `bot_api_key` documented only in fx.py |
| 13 | confirmed | flow | HF_HUB_OFFLINE forced to 1 in six places (harness.py overrides) against "downloaded on first use"; no doc names it |
| 14 | confirmed | doc | goals.en.md and 目标.md: 5 jurisdictions, polish agent, relocation "in progress" |
| 15 | confirmed | hygiene | no apps/api test, UI check is the build, logo-mark x2, THIRD_PARTY_NOTICES, .node-version unreferenced |
| 16 | confirmed | doc | AGENTS.md law-content rule omits optimization/*.csv and export/mapping.csv |
| 40 | confirmed | flow | `network` and `attachment_invalid` reach the banner untranslated; no Retry for `network` |
| 41 | confirmed | flow | Word/Excel accepted but parsed to no pages; 13 of 16 upload codes, 3 warnings, case_limit never produced; Attachment lacks id |
| 42 | confirmed | flow | jargon filter vs spec list (7 of 15/9 shared), "polished report", counters differ, README folders, TAXRORA_API_URL |
| 43 | confirmed | doc | README `{bo}` vs expected `DISCRETION:bo, DISCRETION:parent_bo` |
| 44 | partly | hygiene | numbering outside lock confirmed; host excludes concurrent runs, only a narrow relay window, no overwrite |
| 45 | confirmed | hygiene | "archived" guards; nothing moves log/runs files except deleting a case |

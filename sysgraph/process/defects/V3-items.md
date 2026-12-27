> **Historical record.** Part of the verification of the defects seen while building the graph (2026-12-26, commit
> `84a726f`, "System graph: verification record of the 66 defects seen in the system"): "V3-items.md". It describes
> HEAD `6231c76` and the working tree of that day. The verdicts were carried into
> `sysgraph/process/defects/DEFECTS.md`, where every row has since been closed (Fixed, By design, Out of scope or
> Owner decision; `sysgraph/process/LEDGER.md`, row "CAMPAIGN phase 1, round 4": "Every DEFECTS row carries its
> closing", commit `fe4ac12`, 2026-12-27). Current instead: `sysgraph/process/defects/DEFECTS.md` and the code.
> Historical record: do not cite as the current design.

## Item 2 (reported by T, round 1 phase 1)

22 stale paths in documents (listed in `sysgraph/STATUS.md`), among them the Chinese names of three MCP specs in `database/database_mcp_spec.en.md` and old `apps/api` modules in `deploy_guide.en.md`

State in the ledger: not yet

## Item 11 (reported by W, round 1 phase 1)

README.md's API table (lines 101-110) lists 13 routes, the host declares 21; it writes `{id}` where the code says `{case_id}`

State in the ledger: not yet

## Item 12 (reported by W, round 1 phase 1)

`site_url` is a dead key (`.env.example:20`, README.md:50; no reader, no `render.yaml` in this branch); `bot_api_key` is read by `optimization/tools/fx.py:175` and documented nowhere

State in the ledger: not yet

## Item 13 (reported by W, round 1 phase 1)

The four model loaders set `HF_HUB_OFFLINE` to 1 unless it is set (`agent/tools/doc_parse.py:97`, `rerank.py:20`, `read_core.py:480`, `law_index.py:289`), while `requirements.txt:22` says the models are downloaded on first use; no document names the variable

State in the ledger: not yet

## Item 14 (reported by W, round 1 phase 1)

goals.en.md is behind: line 83 "5 jurisdictions" against eleven built (line 37); line 58 still names the polish agent; line 84 has the relocation "in progress" while 临时方向.md:47 records it built on 2026-12-19

State in the ledger: not yet

## Item 15 (reported by W, round 1 phase 1)

`apps/api` has no test; the UI's only check is the build; three brand and notice files and `.node-version` are named by no tracked text

State in the ledger: not yet

## Item 16 (reported by W, round 1 phase 1)

"Law content is not code" in AGENTS.md names `rule/*.csv` and `database/*.csv`; the three tables of `optimization/` and `export/mapping.csv` are outside its letter

State in the ledger: not yet

## Item 40 (reported by W, round 1 phase 2)

Two error codes of the chat endpoint have no text in the UI: `network` (`agent/tools/orchestrate.py:236-237` returns it, `apps/api/server.py:800-806` passes it on, `apps/web/src/locales/errors.ts:3-15` has `network_error` only), so the page would show "error:network" and offer no Retry; `attachment_invalid` (`server.py:715, 724`) has its text only in the upload line's table (`apps/web/src/attachments.ts:55`)

State in the ledger: not yet

## Item 41 (reported by W, round 1 phase 2)

The host and the file picker accept `.doc`, `.docx`, `.xls`, `.xlsx` (`apps/api/server.py:50`, `apps/web/src/components/Composer.tsx:117`) while `agent/tools/doc_parse.py:81, 171, 173` reads PDFs and images only; 13 of the 16 codes of `pdfErrors` and the three warnings are never produced by the local host; `case_limit` (`errors.ts:10`) is raised nowhere; the type `Attachment` declares no `id` though the host returns one

State in the ledger: not yet

## Item 42 (reported by W, round 1 phase 2)

Texts out of step: `FRONT_JARGON` (`apps/api/server.py:48`, 15 alternatives) against the list of the front spec (`agent/front_agent_spec.md:21`, 9 names), 7 in both; `WEB_NOTE` still speaks of "the polished report" (`server.py:59`); the host's word counter differs from the report form's in three details (`server.py:69, 311-313`, `agent/tools/report_form.py:70-71`); README's folder table lacks `export/` and `validation/`; `TAXRORA_API_URL` (`apps/web/vite.config.ts:6`) is named by no document

State in the ledger: not yet

## Item 43 (reported by W, round 1 phase 2)

`case_end2end/README.md:29` gives the pending group as `{bo}`; the expected file has `DISCRETION:bo` and `DISCRETION:parent_bo` (`case_end2end/expected/eval_cn-hk_as_is.txt:17`). Law content: reported, not touched

State in the ledger: not yet

## Item 44 (reported by W, round 1 step 2b)

The host takes the number of a new stream file with `orch.next_output_number(folder)` outside the lock `NUMBERING` and without the `touch()` that the two `call_agent` functions use: `apps/api/server.py:171, 237` against `agent/tools/orchestrate.py:277-279` and `agent/tools/codex_adapter.py:279-281`; the lock is a thread lock and the orchestrator another process. W did not establish whether two starts can number one folder at once; the labels differ, so a shared number would not overwrite a file

State in the ledger: the call sites read by the supervisor (`server.py:169-171, 234-237`, `orchestrate.py:270-279`); the race not examined

## Item 45 (reported by W, round 1 step 2b)

Two comments guard against a stream that was "archived" (`apps/api/feed.py:61`, `apps/api/server.py:597`); no code outside the tests moves or deletes a file of `log/runs/`, apart from the removal of a whole case

State in the ledger: not yet


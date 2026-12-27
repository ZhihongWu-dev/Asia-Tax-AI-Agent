# Case MCP specification (tax-case, minimal set)

This English version is the master (since 2026-11-25); `agent/case_mcp_spec.zh.md` is its Chinese translation, updated with it.

2026-11-01. One of the MCP services of `.mcp.json`, five since the retrieval service `tax-read` was added on 2026-11-03 (the other four: `database/database_mcp_spec.en.md`, `rule/rule_mcp_spec.md`, `optimization/optimization_mcp_spec.md`, and `agent/retrieval_spec.md` §10 for `tax-read`; this document defines only the case service). The case service is the **sole write entry point** of the three agents to `cases/<case_id>/`; reads do not go through it — the host's built-in Read (files, PDF by page, images), Glob and Grep do this better than a service could, so use them directly. Write permissions are hard-coded in the service by agent identity; read permissions rely on the host's subagent tool allowlist plus one PreToolUse guard hook (`agent/tools/guard_hook.py`, which decides by the `agent_type` in the hook input). No service is built for internet access; use the host's built-in search and fetch, with the policy written in the prompts of the three agent specifications. Call logs are not recorded by the service either; the host's PostToolUse hook records them (§5).

**Language**: this specification is written in English and is the master (since 2026-11-25); its Chinese translation `agent/case_mcp_spec.zh.md` is updated with it. Everything the AI writes into files in its own words is in English — code, comments, tool descriptions, prompts (what the system actually submits is the passage in the English copy), working papers, checklists, handoff, bug reports, logs, product fields; originals, clauses, quotations and the client's own words stay in their original language and are not translated. The only exception is text shown to the client (replies to the client, the briefing), which follows the client's language. The overall verdict of a checklist uses English tokens: intake package `RUNNABLE` / `REVISE`, draft `DELIVERABLE` / `REVISE`.

## 1. Positioning

- One directory per case, `cases/<case_id>/`, in four parts: `intake/` (the front agent's intake package), `report/<run_id>/` (analysis draft, the client copy the render step writes, PDF, review checklists), `notes/<agent>/round-N/` (working papers), `bugs/<agent>.md` (bug reports).
- The service starts with two parameters: `--root cases` and `--agent front|analysis|review`. The same code is started as three processes, one identity each; each subagent's tool allowlist mounts only the one for its own identity, so it cannot get hold of the other identities.
- The service does four things: writes with semantics (append, never overwrite; .prev; JSON validation; validation of the overall verdict in the last sentence), the ledger (round, run_id, status derivation), two read-only self-checks, and PDF rendering for the orchestrator's render step (the `render_pdf` subprocess calls `agent/tools/render_pdf.py`, a fixed template; the service itself makes no typesetting judgment). It does not read, does not log, does not make tax judgments, and does not call the other three layers.
- The path convention is the same as in the services of the other three MCP specs: every path parameter is relative to the `cases/` root (i.e. it includes the case_id). The tools' `case_id` parameter is passed explicitly.

## 2. Directory and ledger

```
cases/<case_id>/
  rounds.json                 ledger: current round, each round's run_id, revision number; status is derived from the files
  log/calls.jsonl             call log: written by the host hook (§5), the service does not touch it
  log/runs.jsonl  log/runs/  log/run.lock   run records, raw CLI output, run lock: written by the orchestrator
  intake/
    prompt.md  dialogue.md  documents/
    facts.json  sources.json  answers.json  notes.md  constraints.json
    handoff.md  to_collect.md  review_intake.md
    products/<run_id>/
  report/<run_id>/
    briefing.md  briefing.sources.json                    analysis draft
    briefing.polished.md  briefing.polished.sources.json  the client copy, written by the render step
    briefing.pdf                                          rendered by the render step
    review.md  review_legal.md                            checklists of review stage 2 and its legal lane
  report/<run_id>.round-<n>/   the report of an earlier round n whose run_id a later round registered, set aside (2026-12-27, defect 71)
  notes/front/round-N/  notes/analysis/round-N/  notes/review/round-N/
  bugs/front.md  bugs/analysis.md  bugs/review.md
```

`rounds.json`: `{"current": N, "rounds": [{"round": N, "revision": k, "run_id": "...|null", "opened": date, "intake_dirty": bool, "report": "<run_id>.round-<n>"}]}`; `report` is present only in a round whose report folder was set aside (2026-12-27, defect 71). Maintained by the service; agents can change it only through `case_new` / `round_new` / `round_revise` / `round_set_run`; read it with Read.

The status is not stored and not edited by hand; `round_current` derives it on the spot from the files:

| Status | Determination |
|---|---|
| intake | this round has no run_id and intake_ok does not hold; or it has a run_id but the intake package was written after the last intake review (check it and compute again) |
| intake_ok | the last sentence of review_intake.md is `RUNNABLE` and it was written later than the last write of facts / sources / answers / notes / constraints; when the round already has a run_id, also later than its registration (`run_registered`), and the old products no longer count |
| ran | has a run_id, `briefing.md` does not exist |
| drafted | `briefing.md` exists; `review.md` (and `review_legal.md` where the legal lane ran) does not exist, is older than the draft or does not end with `DELIVERABLE` (the draft's time is the newer of `briefing.md` and its sources table) |
| reviewed | the checklists end with `DELIVERABLE` and are not older than the draft; `briefing.pdf` does not exist or is older than the draft or the checklists |
| delivered | reviewed, and `briefing.pdf` is newer than the draft and the checklists (a case from before 2026-11-06 is delivered when its polished report passed `review_final.md`) |

This table is at the same time what the orchestrator decides from (see `agent/orchestration_cli_spec.md`). `round_current` also returns `return_to`: the `REVISE` checklist the current status is waiting on, as `{which, to, path}`, empty when there is none.

## 3. Permissions

**Write** (enforced by the service, by `--agent`)

| Path | front | analysis | review |
|---|---|---|---|
| facts, sources, answers, notes, constraints, handoff in `intake/` | write (keeps .prev) | — | — |
| `intake/documents/`, `prompt.md` | put (first round; for a case that comes in through the web chat the host writes prompt.md, verbatim, when it records the client's first message) | — | — |
| `intake/dialogue.md` | append | — | — |
| `intake/to_collect.md` | append | append | — |
| `intake/review_intake.md` | — | — | write (keeps .prev) |
| `report/<run_id>/briefing.md`, `briefing.sources.json` | — | write (keeps .prev) | — |
| `report/<run_id>/briefing.polished.md`, `.polished.sources.json`, `briefing.pdf` | — (written by the program's render step) | — | — |
| `report/<run_id>/review.md`, `review_legal.md` | — | — | write (keeps .prev) |
| `notes/<own>/round-N/` | append | append | append |
| `bugs/<own>.md` | append | append | append |
| `rounds.json` | via case_new / round_* | — | — |
| everything else | refused | refused | refused |

"Append" = entries may only be added at the end of the file; the service writes only if the existing content is a prefix of the new content. "Write" = the whole file is overwritten and the previous version is kept as `<file>.prev` (only one version is kept, so that review can "check only the changed places"; no diff tool is provided for now, review compares by itself).

**Read** (enforced by the host: subagent definitions do not support per-identity path refusal, so this is implemented with the PreToolUse hook `guard_hook.py` — it acts only when the hook input carries `agent_type` ∈ front / analysis / review, refuses according to the table below and gives the reason; it additionally refuses any Edit / Write by these three identities under `cases/`, and any Grep / Glob without a path or whose path is at the case root or above)

| What is read | front | analysis | review |
|---|---|---|---|
| `intake/`, `report/`, `rounds.json` | allowed | allowed (`report/` and `intake/products/` of old runs refused; for the old–new difference read only the current products' diff.json) | allowed |
| `notes/<own>/round-<current>/` | allowed | allowed | allowed |
| `notes/<own>/round-<old>/`, `notes/<other>/` | refused | refused | `notes/analysis/round-<current>/` readable after this round's review.md has been written (the ordering in time is constrained by the review specification); everything else refused |
| `bugs/<own>.md` | refused (write-only since 2026-11-12) | refused | refused |
| `log/` | — | — | only `log/review_changes-*.md` (since 2026-11-12) |

The guard hook reads the current round and run_id from `rounds.json` to decide "old round" and "old run", and decides whether review has already issued its checklist from whether `report/<run>/review.md` exists. The host's `permissions.deny` is session-level and does not distinguish subagents, so it is not used.

## 4. Tools

All tools take `case_id` explicitly. They return JSON; on error they return `{"error": kind, "detail": explanation, "path": path involved}`, and the kind is only one of `forbidden` (identity not allowed), `not_found`, `conflict` (overwriting an append-only file, wrong ledger status, directory already exists, a report folder that cannot be moved), `invalid` (malformed JSON, missing field, invalid last sentence).

**Write (by identity)**

| Tool | Identity | Parameters |
|---|---|---|
| `write_intake` | front | case_id, name ∈ {facts, sources, answers, notes, constraints, handoff}, content → overwrite, keeping .prev; facts / sources / answers / constraints must be valid JSON, and every sources entry must contain key, doc, page, quote; after writing anything but the handoff the ledger's intake_dirty = true |
| `put_document` | front | case_id, name, bytes → put into `intake/documents/`; `name = prompt` writes `intake/prompt.md` |
| `remove_document` | front | case_id, name → a document the client says is wrong moves from `intake/documents/` to `intake/withdrawn/` for the record (a timestamp is added if the name is taken); the ledger's intake_dirty = true and last_intake_write is set; returns cited_by, the source keys that still cite it |
| `dialogue_append` | front | case_id, speaker ∈ {client, front}, text → appends `### date \| round N.k \| speaker`, returns the entry number |
| `to_collect_append` | front, analysis | case_id, law, jur, url, why → appends one entry |
| `edit_report` | analysis | case_id, run_id, edits[{old, new}] → change sentences of the draft; each old text must occur exactly once, all or none |
| `write_report` | analysis | case_id, run_id, name ∈ {briefing, sources}, content, mode? → mode=append adds a part to the draft or adds and replaces source rows by id; writes `briefing.md` / `briefing.sources.json`; run_id must be the one in this round's ledger |
| `render_pdf` | the program (the orchestrator's render step) | case_id, run_id → runs the text checks first (`report_check` text_only) and renders nothing while they fail; builds the client copy of the draft (`briefing.polished.md`) and renders it into `briefing.pdf` with the fixed template (`agent/tools/render_pdf.py`), returns the total pages, the body pages before the appendices (5 to 10 expected), the page of each section and of the flowchart, the fill of each page, latex_errors and overfull; flowcharts come from the JSON in a flow block and are drawn by the template |
| `write_review` | review | case_id, which ∈ {intake, draft, legal_draft}, content, run_id? → `review_intake.md`, `report/<run_id>/review.md` or `review_legal.md`; the last sentence must be that stage's verdict (`RUNNABLE` / `REVISE`; `DELIVERABLE` / `REVISE`), and a `REVISE` in draft or legal_draft needs a `RETURN: <target>` line just before it (draft: analysis, front; legal_draft: analysis), otherwise `invalid`; `conflict` when the file under review does not exist |
| `notes_append` | self | case_id, book, text → appends to `notes/<agent>/round-N/<book>.md`, automatically writing the entry header `### <book>-<n> \| date \| round N.k \| run_id`, returns the number; book is limited to the notebooks named in that agent's specification |
| `bug_append` | self | case_id, layer, symptom, expected, repro, workaround, affects_result? → with affects_result (honoured from analysis and review) the entry is marked and the run stops at `system_defect` until cleared (`clear_defect` writes `bugs/cleared.md`, called only by the orchestrator CLI); first checks the agent's own bugs file for a duplicate by symptom; if it is a duplicate, appends `recurrence round N` under the original entry, otherwise a new entry `### B-<n>` |

**Ledger (front)**

| Tool | Description |
|---|---|
| `case_new` | case_id → creates all subdirectories of `cases/<case_id>/`, an empty rounds.json (current = 1), and one `notes/<agent>/round-1/` per agent; `conflict` if it already exists |
| `round_new` | case_id → current + 1, creates one `notes/<agent>/round-N/` per agent; requires the status delivered, or a report-stage checklist that says `RETURN: front` |
| `round_revise` | case_id → revision number + 1 (resubmission after fixing what review sent back) |
| `round_set_run` | case_id, run_id → registers it in the current round; requires the derived status to be intake_ok and `intake/products/<run_id>/version.json` to exist; after registration intake_dirty is cleared. A run_id an earlier round registered is accepted: unless that round holds the last delivered edition, its report folder is first moved to `report/<run_id>.round-<n>` and its ledger entry gets `report` (since 2026-12-27; orchestration spec §2). A folder Windows will not let move (a file inside open) is retried briefly, then answered as `conflict` naming the folder; nothing is registered and the ledger and the folder are unchanged. The host's PDF link carries the round and is resolved through `link_report`, so it keeps naming its round's folder after a set-aside (orchestration spec §2) |

**Status and self-checks (any identity, read-only)**

| Tool | Returns |
|---|---|
| `round_current` | case_id → the ledger's current entry plus the derived status (table in §2) and `return_to` |
| `review_status` | case_id, which ∈ {intake, draft, legal_draft} → the verdict of that checklist, its return target and its write time; returns `none` if it does not exist (`final` / `legal_final` read the checklists of a case made before 2026-11-06) |
| `intake_check` | case_id → list: facts.json can be read in by the optimization layer (a shape check in words an author can act on, then `optimize.Optimizer(facts)` built in process, the same test as `validate_input` of `tax-opt`); a choice of the group's that the last preview's brief.conduct shows to change the plan has an entry in constraints.json (true, false, or "unknown" when the client cannot say; 2026-11-12); declared_to_payee true has declared_on, a date on or before instructed_on, and declared_on appears only with it (2026-12-18: a declaration still to come is this_payment_to_payee); it carries no answers, has instructed_on, past_payments is a top-level list and each row has date and payee_share; destinations are written; the jurisdictions of payer, payee, entities and destinations are inside the rule layer's scope (they have rules and no coverage gap in the six dividend slots in `rule/STATUS.md`: with one cell missing the optimizer leaves the jurisdiction out of every search); the fact keys of payer, payee, payment and entities are rule-layer variables; the payee's parent (parent_jur) is in entities; constraints.json holds only consider, exclude, allow_restructure, payback_max, allowed_subjects and the client's own conduct (receive_at_destination, this_payment_can_wait, declared_to_payee, declared_on, this_payment_to_payee); the keys of answers.json are predicates; sources cover every key of facts, every entry has doc + page + quote, and none cites a document withdrawn from the case (`intake/withdrawn/`); yes / no / unknown_asked in answers all have the client's words and those words appear in dialogue.md; entries with confirmed_by_client true have a confirmed_note; whether the derived status is intake_ok |
| `report_check` | case_id, run_id, target ∈ {auto, draft, polished} (auto = check the client copy `briefing.polished.md` when it exists) → list: the heading date equals instructed_on; the refundable amount and the figures that do not reconcile from past_payments are in the report (each reading's base and refund when it has readings); every figure of the brief's must_state is in the report (optimization spec §4.7a); the body of the client copy has no optimizer vocabulary and no sentence over 55 words; report header, sections one to seven, appendices A / B all present; no system identifiers; every sources entry has where and its ref exists (product paths can be opened; cite_id looked up in the tax-db library, `database/tools/mcp_server.Library`, loaded in process); when checking the client copy it also reports `number_drift` (numbers in the report that are not in the draft), `claims_changed`, `where_unlocated`, spoken lead-ins, a case id or run_id left in the report, and a PDF that is stale or a body outside 5 to 10 pages; `numbers_omitted` and `sources_cut` only list what was cut and are not problems |

Self-checks only report, never change anything; the result is a list and the agent decides what to do; review still checks item by item according to its own specification and does not take a passed self-check as the standard. The two self-checks are the only place in the service that calls the other two services (importing their read functions, not via MCP).

## 5. Logging (host hook, not in the service)

- `.claude/settings.json` configures one PostToolUse hook with an empty matcher (all tools, including Read and every MCP), whose command is `agent/tools/log_hook.py`: it reads the JSON from stdin, derives the case_id from the first `cases/<case_id>/` path or `case_id` parameter appearing in `tool_input`, and appends one line to `cases/<case_id>/log/calls.jsonl`: `{time, session_id, agent, tool, input_summary}`; calls whose case_id cannot be derived are recorded in `cases/_log/calls.jsonl`. `agent` is taken from the hook input's `agent_type` (given by the host when a hook fires inside a subagent); failing that it is derived from the tool-name prefix (`mcp__tax-case-<agent>__`), and failing that it is recorded as `unknown`. `input_summary` keeps only keys such as path, name, book, run_id, not the body text.
- The advantage of logging this way is that it covers the host's Read: when an agent Reads `ranking.json` directly, that is in the log too, which a server-side log could not do.
- After this round's review.md is written, review reads `log/calls.jsonl` and checks one thing: the time of analysis's `notes_append(book = precommit)` is earlier than its first read of ranking / deltas (`ranking` / `deltas` of `tax-opt`, or Read of `…/ranking.json`). If it is not earlier, review adds an entry to the checklist: "doubt: pre-commitment later than viewing the results". This is the only objective way to check pre-registration.

## 6. Isolation rules (the part enforced by the service)

1. Any write outside one's identity is `forbidden`.
2. `dialogue.md`, `notes/*`, `bugs/*`, `to_collect.md` are append-only; the service writes only if the file's existing content is a prefix.
3. `notes_append` writes only to the current round's directory; any non-current round is `forbidden`.
4. After writing any intake file but the handoff, `intake_dirty = true` is set; `round_set_run` requires the derived status to be intake_ok, otherwise `conflict`. This is the machine guarantee of "run only when RUNNABLE".
5. The run_id of `write_report` must be the one registered in the current round; likewise the run_id of `write_review(draft / legal_draft)`.

Read isolation (analysis does not read old rounds, review does not read analysis's working papers before issuing its checklist, nobody reads anyone else's working papers) is borne by the read allowlist `agent/tools/access.py` (the change of 2026-11-12 below; it supersedes the read table of §3).

## 7. Identity binding and configuration

- `.mcp.json` is the project-level master list; the orchestrator and the front entry connect each agent only to its own services (`.claude/mcp/<name>.json`, generated by `make_agents.py`, with `--strict-mcp-config`), and isolation relies on that list and the tool allowlist in each subagent definition: the front agent mounts `tax-case-front`, `tax-read-front`, `tax-rule`, `tax-opt-front`; the analysis agent mounts `tax-case-analysis`, `tax-read-analysis`, `tax-rule`, `tax-opt-calc`; the review agent mounts `tax-case-review`, `tax-read-review`, `tax-rule`, `tax-opt-calc` (`make_agents.SERVERS`; the Codex path adds `tax-files`). `tax-db` and `tax-opt` (the optimizer's full reader) are mounted by no agent: they serve a person's own Claude Code session in this project and `agent/tools/mcp_call.py`. All three mount Read, Glob, Grep, and also WebSearch and WebFetch; Bash is given only to the front agent (hardly needed except for placing documents and starting a run); analysis and review have no Bash, so no deny list is needed.
- Tools with the same name across services (`requirements`, `version`, `diff`) are prefixed by the host with the service name, so they do not clash; when the agent specifications mention them they write "the rule layer's requirements", "the optimization layer's diff".

An excerpt of `.mcp.json` (the file also has the three `tax-read-<identity>` servers and `tax-opt-calc`):

```json
{
  "mcpServers": {
    "tax-case-front":    {"command": "C:/Coding/Anaconda/envs/tax/python.exe", "args": ["agent/tools/case_server.py", "--root", "cases", "--agent", "front"]},
    "tax-case-analysis": {"command": "C:/Coding/Anaconda/envs/tax/python.exe", "args": ["agent/tools/case_server.py", "--root", "cases", "--agent", "analysis"]},
    "tax-case-review":   {"command": "C:/Coding/Anaconda/envs/tax/python.exe", "args": ["agent/tools/case_server.py", "--root", "cases", "--agent", "review"]},
    "tax-db":            {"command": "C:/Coding/Anaconda/envs/tax/python.exe", "args": ["database/tools/mcp_server.py", "--root", "database"]},
    "tax-rule":          {"command": "C:/Coding/Anaconda/envs/tax/python.exe", "args": ["rule/tools/mcp_server.py", "--root", "rule", "--db", "database", "--cases", "cases"]},
    "tax-opt-front":     {"command": "C:/Coding/Anaconda/envs/tax/python.exe", "args": ["optimization/tools/mcp_server.py", "--root", "optimization", "--rule", "rule", "--db", "database", "--products-root", "cases", "--role", "front"]},
    "tax-opt":           {"command": "C:/Coding/Anaconda/envs/tax/python.exe", "args": ["optimization/tools/mcp_server.py", "--root", "optimization", "--rule", "rule", "--db", "database", "--products-root", "cases", "--role", "reader"]}
  }
}
```

- Environment: all five services use the same Python (`tax`); after `conda activate tax` run `pip install "mcp[cli]"` (checked 2026-11-01: not yet installed); `<tax env python>` is filled with that environment's interpreter path.
- File `agent/tools/case_server.py`, dependencies only `mcp` and the standard library; the self-checks import the read functions of `optimization/tools/optimize.py` and `database/tools/mcp_server.py`.
- The three subagent definitions are generated by `agent/tools/make_agents.py` from the ```text prompt blocks of the three agent specifications into `.claude/agents/<front|analysis|review>.md` (frontmatter: name, description, tools allowlist, model: inherit; the review body contains three prompt passages, and the orchestrator's task names which one to use). Rerun it whenever a specification changes; do not hand-edit the generated files.
- Hooks are in `.claude/settings.json`: PreToolUse (matcher `Read|Grep|Glob|Edit|Write|MultiEdit|NotebookEdit` → guard_hook.py) and PostToolUse (empty matcher → log_hook.py), in exec form, the command being the absolute path of the `tax` environment's interpreter and the script path using `${CLAUDE_PROJECT_DIR}`.
- Tests (part of the build, not a test battery): `agent/tools/test_case_server.py` starts the three identities against a temporary case and runs through the write-permission table (one assertion per cell), the prefix check of append-only files, the six status-derivation cases, the "run only when RUNNABLE" conflict, and the invalid of the last-sentence validation; `log_hook.py` is tested with a forged hook input for the inference of case_id and agent; `guard_hook.py` is run on a synthetic case tree for a folder search over a refused file, a search inside the agent's own notebooks, an allowed read and a read of another case under `TAX_CASE` (since 2026-12-27; the 21 cases of the build record are no longer in the file).

**Build record (2026-11-01)**: case_server, log_hook, guard_hook, make_agents, `.mcp.json`, `.claude/settings.json` and the three subagent definitions are all built; test_case_server 52 items and guard 21 items pass; the stdio handshake of the three identities tested and passed. One correction in status derivation: intake_ok looks at `review_intake_written` being strictly later than `last_intake_write` (microsecond timestamps), and intake_dirty is cleared after review writes.

**Build record (2026-11-01, evening, polish agent added)** *(Superseded record: the polish stage was removed on 2026-11-06, see "Change (2026-11-06): no polish stage" below.)*: the fourth identity, polish, is added — the flow becomes analysis writes the draft (status drafted) → polish rewrites polished.md / polished.sources.json + PDF (status polished) → review checks the polished report (comparing it to the draft to confirm the conclusions and the numbers have not changed) → delivered; status is derived from file mtimes (a re-drafted draft → back to drafted, a re-polished report → back to polished). `write_polished`, `render_pdf` (a subprocess calling render_pdf.py, ctexart template; no `-halt-on-error`, as otherwise a single undefined control sequence truncates the whole thing to one page; the JSON in a flow block is drawn by the template with TikZ in a fixed layout, so polish does not draw; other fenced blocks keep their spaces; numbered lists and multi-page tables are supported), and report_check gained target and three reconciliations (`number_drift` compares all numbers of both bodies, `claims_changed` compares both sources tables, `where_unlocated` requires verbatim fragments), with internal vocabulary added to the identifier check. First live run (qwen3.7-max on CASE-E2E-001): 10 pages and all numbers intact, but 40 of 81 where fragments unlocated, internal words left in the body and 6,130 characters of prose over target; not rerun yet. guard / log / make_agents / .mcp.json updated for polish; test_case_server updated and passes. Polish runs on qwen3.7-max.

**Build record (2026-11-01, night, review moved before polish)** *(Superseded record: the polish stage was removed on 2026-11-06, see "Change (2026-11-06): no polish stage" below.)*: status gains reviewed; review has three stages (`review.md` on the draft, `review_final.md` comparing the report); `RETURN` line validation; `round_current` returns `return_to`; `round_new` widened; `write_polished` requires a passed draft; writes of sources and notes also send the package back for review; Chinese verdict tokens are no longer accepted; `report_check` reads spoken labels and process wording in English reports. The orchestrator `agent/tools/orchestrate.py` is in `agent/orchestration_cli_spec.md`.

## 8. Not done

No reading (host Read / Glob / Grep); no logging (host hook); no search or internet access; no tax judgments; no changes to any file of the other three layers; no merging of working papers on the agents' behalf; no direct client access (the client interface is the UI layer's business).

## Change (2026-11-06): no polish stage

- `write_review`: `which` is intake, draft or legal_draft; the pass token of draft and legal_draft is `DELIVERABLE` (the old `POLISHABLE` is still read as a pass); `final` and `legal_final` remain for old cases only. A REVISE needs at least one Problem entry that states a problem; on a re-check a REVISE citing only unchanged lines that the previous checklist did not raise is refused. A checklist may carry a ```replacements block (a JSON list `[{"old", "new"}]`), which the program applies to the draft with `apply_replacements`; such a checklist says DELIVERABLE.
- `render_pdf`: open to the analysis identity and the program (until 2026-11-12; since then the program's step only, see the change of 2026-11-12 below); builds the client copy from `briefing.md` (markers `{{block:...}}` expanded, lines carrying the case id or run id removed, written as `briefing.polished.md`) and typesets it; refused while `report_check(target=draft, text_only=true)` reports problems.
- `report_check(target=draft)`: also tests the flow block, spoken lead-ins, the optimizer's vocabulary, long sentences, and a current PDF with a body of 5 to 10 pages.
- `bug_append`: `affects_result=true` requires `effect` (which figure or ranking of this case changes, from what to what), else refused; a modelling gap that leaves this case's figures as they are is false.
- Program only: `apply_replacements(case_id, run_id)`, `autofix_draft(case_id, run_id)`, `client_copy(rd, case_id, run_id)`.
- Status: `polished` no longer occurs; `delivered` = both review lanes passed and `briefing.pdf` newer than the draft and the checklists.

## Change (2026-11-12): read allowlist, report form by the program, hidden word limits

- **Reads are an allowlist** (`agent/tools/access.py`, shared by the guard hook, the Codex file server `tax-files` and tax-read): an identity reads only what is listed for it, and for review per node (`TAX_NODE`, which the Codex server wrapper sets from `--node`; the intake lane, the draft lane and the legal lane differ); everything else is refused, including anything outside `cases/` (specifications, code, configuration), `bugs/`, `chat.json`, `rounds.json`, `.prev` files, the raw records index, other nodes' packs, the search view's files and `log/` (review reads only the orchestrator's `log/review_changes-*.md`). A file a new feature adds is unreadable until it is listed. The read table of §3 above is superseded by it.
- **Bugs are write-only**: no identity reads `bugs/`; `bug_append` merges a repeat itself (same symptom: a line `recurrence round N` under the earlier entry) and answers in one sentence (`entry` or `duplicate_of` with a `note`, no path). The legal-reasoning lane writes `bugs/review_legal.md`, the other review nodes `bugs/review.md`, since the two lanes run at once.
- **`render_pdf` is the program's step**: refused for the analysis identity; the orchestrator's render node calls it after `apply_replacements`. It builds the client copy with `report_form.client_text` (the title and the date from facts.json, the flowchart from `frame/blocks/flow.json` at the end of Part 1, the tax table after the Part 5 heading, the assumptions table and the fact gaps in Appendix A, Appendix B from the citation markers and the sources table, citation markers printed as their labels, no line carrying the case id or run_id) and typesets it; it returns `written`, `latex_errors`, `overfull`, `flow_overlaps` and the version, no page counts.
- **`report_check(target=draft)` and `part_check`**: no heading-date, internal-reference, flow-block, long-sentence or page checks any more; they add `bad_cites` (a `{{cite:<cite_id>|<label>}}` whose cite_id is not a provision of the library, or whose label is a sentence) and the word limits per part (`agent/tools/report_limits.json`, not readable by the agents): a part over its limit is reported as "Part N: X words, limit Y. Cut it.", nothing else of the count is returned, and the counts of all parts are logged to `log/word_counts.jsonl`. The draft needs parts 1–7 and Appendix A; Appendix B is the program's.
- `apply_replacements` locates the reviewer's old text in the draft as written or as the client reads it (markers as labels), covering a marker it touches whole.

## Change (2026-11-25): the report as blocks

| Tool | Identity | What it does |
|---|---|---|
| `write_block` | analysis | case_id, run_id, block ∈ {strategy, plan, points}, content → writes `report/<run_id>/blocks/strategy.md` (text without a heading), `plan.json` (`{"steps": [...]}`) or `points.json` (`{"cards": [...], "notes": [...]}`); the structure is checked (unknown fields and missing titles or keys are refused); then the program renders the report (`agent/tools/panel.py`: `briefing.md`, `briefing.sources.json` once all three blocks exist, and `panel.json` always) and returns the block's content problems (unknown figure ids, amounts written as digits in the strategy, skeleton steps no step covers, a legal deadline without its provision, a web source without its access date, a point without a card, a card without its provision, its facts against or who confirms), `draft_ready` and `blocks_missing`; for the plan also `words` (the words of each step as Part 7 prints it against its share of the budget, 2026-11-25) and, when Part 7 runs over, a problem naming the steps over their share. run_id as for `write_report` |
| `edit_block` | analysis | case_id, run_id, block, edits = [{old, new}] → each old text occurs once in that block, all or none; then as `write_block` |

`write_report` and `edit_report` refuse a run whose frame has the figures table (every run framed since 2026-11-25): its `briefing.md` and sources table are the program's. `report_check` (target=draft) of such a run counts the word limits of Parts 1 and 7 and Appendix A only and adds each block's content problems. `apply_replacements` puts a reviewer's replacement into the block whose text holds the old sentence (figures written back as markers); a sentence of a program part is reported as superseded, not applied, and does not send the case back.

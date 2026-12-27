> **Historical record.** A report of round 1 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 1: worker A". It describes the working tree of that day;
> phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce
> move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line
> numbers are those of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 1: worker A

Worker A, block A (`agent/`, `.claude/`, `.codex/` except the two runtime folders, `.mcp.json`), 2026-12-27. Nothing
committed. I did not open `.env`, `key.md`, `database/.env`, or any file under `.codex/runtime/` or `.codex/claude-runtime/`.
(Early in the round I counted the folder names under `.codex/runtime/` once. I opened no file there.)

**Checks (§6, run from `agent/tools`, after the last code change):** `test_case_server.py` PASSED, `test_orchestrate.py`
PASSED, `test_codex.py` OK (10 tests). Graph: `build.py --check --block A --candidates` reports errors 0, open candidates
0, unverified 0. The 3 warnings left are A/countersign rows 42-44, waiting on W (see Requests).

Items: 24, 25, 26, 28, 33 (rest), 50, 51, 52, 54, 55, 59, 62, 66. The supervisor also routed to me: 42 (A part), 63 (other
half), 29, W's "products" question, and the re-signing.

## Per item

### 24 (doc): polish/review_final leftovers; tax-db and tax-opt given to no agent
- **Verified now:** the polish half no longer holds. Commit `9b33b6e` ("Remove the leftovers of the polish stage") removed it.
  `.mcp.json` registers no polish server. `.claude/agents/*`, `agent/harness.json` and the `.mmd` have no polish or
  review_final. The second half still holds: `.mcp.json:3` (`tax-db`) and `:39` (`tax-opt`) are not in
  `agent/tools/make_agents.py:26-30` `SERVERS`. They do have consumers, though: `agent/tools/mcp_call.py:7` names both, and
  the project `.mcp.json` serves people's own Claude Code sessions.
- **Change:** `agent/case_mcp_spec.md` §7 and `.zh.md` now give each agent's mounts as `make_agents.SERVERS` has them, and say
  that `tax-db` and `tax-opt` are mounted by no agent and serve people's sessions and `mcp_call.py`.
- **Proposed marking:** Fixed 2026-12-27 (polish half, 9b33b6e; doc half, case spec §7). Keeping the two unmounted servers is By design.

### 25 (hygiene): test_codex leaves a case in cases/
- **Verified now:** yes. The native test created `CASE-CODEX-NATIVE-<hex>` and printed its id.
- **Change:** `agent/tools/test_codex.py:6, 146-148`. The test now registers `addCleanup(shutil.rmtree, …)` for
  `cases/<id>` and `.codex/runtime/<id>`, and no longer prints the id. I also fixed the stub signature of `claude_env`.
- **Tests:** `test_codex.py` OK. The count of `CASE-CODEX-NATIVE-*` in `cases/` was 4 before my runs and 4 after. Those 4
  are from earlier runs: they are for the cleaner K1, and I did not delete them.
- **Proposed marking:** Fixed 2026-12-27.

### 26 (flow) and 33 (rest): TAX_NODE only on Codex; reader unbound on Claude
- **Verified now:** yes. Before the change, `orchestrate.claude_env` set neither the node nor the case.
- **Change:**
  - `agent/tools/orchestrate.py`: `claude_env(agent, node="", case_id="")` sets `TAX_NODE` and `TAX_CASE`, and `call_agent`
    passes its label and case (`:290`).
  - New `SESSION_KEYS` (`:155-157`): the one list of session keys (see 29).
  - `agent/tools/orchestrate_codex.py:23-26`: the wrapper passes the node and case through and copies `orch.SESSION_KEYS`.
  - `agent/tools/access.py:60-63`: new `other_case`, which `denied` asks first (`:73`). A session bound by `TAX_CASE` reads
    no other case.
  - `agent/tools/read_core.py:188`: `casefile` asks the same function, so tax-read is bound too.
- **Tests:**
  - `test_orchestrate.py`: new checks for `TAX_NODE`/`TAX_CASE` and for `SESSION_KEYS`.
  - `test_case_server.py`: new guard-hook checks with `TAX_CASE` and `access.denied` under `TAX_CASE`.
  - All pass.
- **Not verified:** whether Claude Code hands its process environment to stdio MCP servers. The hooks get it (the guard
  test runs the hook with that environment). The servers were not tested by a live session, because the rules allow no
  end-to-end LLM run.
- **33 rest:**
  - The "18 files" figure could not be verified.
  - The MCP-key removal part does not hold: removing the key is not redundant, as the defect row itself says.
  - `--preview` is kept as a manual option, per REGISTER ("Kept").
- **Proposed marking:** 26 Fixed 2026-12-27 (the MCP-server inheritance is not verified by a run). 33 Fixed 2026-12-27 for
  the unbound reader; the rest is By design (`--preview`, the key removal).

### 28 (doc): case spec polish/tax-db, law index location, README, deny list, machine Python path
- **Verified now:** yes, every part.
- **Change:**
  - Case spec §7 (both languages): the mounts per `SERVERS`, and the deny list. Analysis and review have no Bash, so no deny
    list is needed; the JSON is labelled an excerpt.
  - `agent/retrieval_spec.md` §3 and `.zh.md`: the law index is built by `agent/tools/law_index.py` on first use by tax-read,
    in `database/index/` (`law.sqlite`; `vec.npy` with `--dense`).
  - `.codex/README.md:111-112`: the web host uses this harness by default (`apps/api/server.py`, `TAX_HARNESS`, default
    `codex`).
- **Not changed:** the machine Python path `C:/Coding/Anaconda/envs/tax/python.exe`. It appears in `.mcp.json` (11
  times), `.claude/settings.json` (2), each `.claude/mcp/*.json` (4) and `agent/front_agent_spec.md` (1). This is a question
  for OWNER.md.
- **Proposed marking:** Fixed 2026-12-27 except the path, which is Owner decision.

### 50 (hygiene): constraint keys in five places, [5:9] by position; two cn2int
- **Verified now:** yes.
- **Change:**
  - `agent/tools/case_server.py:186-187`: `CONSTRAINT_KEYS = (five) + CONDUCT + ("declared_on",)`, so `CONDUCT` is written
    once.
  - `agent/tools/orchestrate.py:34` imports `CONDUCT, CONSTRAINT_KEYS` from case_server and drops its own tuple.
  - `orchestrate.py:561` tests `k not in CONDUCT` instead of the slice `[5:9]`.
- **Not mine:**
  - `optimization/tools/optimize.py` `CONDUCT_KEYS` and its constraints dict belong to R. The mirror edge
    `case_server.py --mirrors--> optimize.py` stays.
  - The second `cn2int` is in `database/tools/build.py`, a git-ignored kit file (`.gitignore:84-88`), so I cannot edit it.
- **Tests:** `test_orchestrate.py` and `test_case_server.py` PASSED.
- **Proposed marking:** Fixed 2026-12-27 for block A. R's copy stays open (route to R). The kit `cn2int` is By design (kit file).

### 51 (doc): card-note rewrites, figure-check source, guard_hook vs access.py, intake_changes.md, polish rows
- **Verified now:** yes.
- **Change:** `agent/orchestration_cli_spec.md` and `.zh.md`:
  - §9.9 (`:320`): the card note is checked against `card_figures` and the delivery note against the report text.
  - §9.12 (`:342`): the implementation list names `access.py` for the baseline reads, not the guard hook.
  - §9.6 (`:287`): the file is `log/review_changes-review_intake.md`.
  - §15: the host makes two rewrites for a delivered note and one for a card note's length only.
  - The zh copy no longer says 润色 (polish) in the list of agent specs.
- **Proposed marking:** Fixed 2026-12-27.

### 52 (hygiene): --preview unused; dialogue.md read twice in one expression
- **Verified now:** yes.
- **Change:** `agent/tools/case_server.py:712-713`. `dialogue_append` now reads the file once (`old = …`; the count uses
  `old`). `--preview` is kept, per REGISTER.
- **Tests:** `test_case_server.py` PASSED.
- **Proposed marking:** Fixed 2026-12-27. `--preview` is By design.

### 54 (flow): the Claude guard checks only the folder a search starts from
- **Verified now:** yes. Before the change, `guard_hook.py` asked `access.denied` for the target path only.
- **Change:** `agent/tools/guard_hook.py:38` adds `refused_inside`. For a Grep or Glob whose target is a folder, the hook
  walks the folder (`:95`) and refuses the search if any file inside is refused, naming that file.
- **Tests:** `test_case_server.py` has 4 new guard checks on a synthetic `CASE-G`. They pass.
- **Proposed marking:** Fixed 2026-12-27.

### 55 (doc): 10 leaves vs 40 lines, full-rewrite exemption, baseline files, no_change, copy_baseline on any level
- **Verified now:** yes.
- **Change:**
  - `agent/orchestration_cli_spec.md` and `.zh.md`:
    - §9.6 `:287`: the same documents (names and contents), at most 40 changed lines (`impact.LIGHT_LINES_MAX`).
    - §9.6 `:289`: a full rewrite counts toward the node limit.
    - §9.8 `:306`: the allowlist row names the three baseline files.
    - §9.8 `:307`: the stop detail of `no_change`.
  - Code: `agent/tools/pack.py:103-105` calls `copy_baseline` only when `report/<run>/impact.json` has level `revise`.
- **Tests:** none covers the new `pack.py` condition, because `pack.build` needs a full case with products. Not verified by
  a test.
- **Proposed marking:** Fixed 2026-12-27 (the code condition is untested).

### 59 (doc): the two agent specs disagree on where the flowchart goes
- **Verified now:** yes.
- **Change:** `agent/analysis_agent_spec.md` (and `.zh.md`) now says what the code does: the flowchart goes on the summary
  page after the recommendation (`:41, :51`), as `agent/tools/report_form.py:194` places it. The review spec says only that
  the flowchart is the program's (`review_agent_spec.md:60`), so it no longer disagrees.
- **Proposed marking:** Fixed 2026-12-27.

### 62 (doc): five spec/allowlist disagreements
- **Verified now:** all five held.
- **Change:**
  1. `analysis_agent_spec.md:9`: in a revised edition the allowlist admits the three files of the last delivered edition.
  2. `review_agent_spec.md:90`: the front's notes are never read; after the checklist, only this round's analysis notes may
     be read. This is what `access.py` allows.
  3. `review_agent_spec.md:78`: the intake lane runs before the round has a run, so the allowlist finds no products or report
     of this round for it (the narrow form).
  4. `front_agent_spec.md:52`: names `intake/withdrawn/`.
  5. `case_mcp_spec.md:139`: read isolation is borne by `access.py`, which supersedes the read table of §3.
  
  Every change is in both languages.
- **Proposed marking:** Fixed 2026-12-27.

### 66 (doc): Part 4 title
- **Verified now:** yes.
- **Change:** `agent/analysis_agent_spec.md:56` now reads `4. Optimal Plan`, as `agent/tools/sections.py:21` has it; the zh
  copy reads `4. 最优方案（Optimal Plan）`.
- **Proposed marking:** Fixed 2026-12-27.

### 42 (A part, routed): jargon filter vs the spec's list, "polished report", the two counters
- **Verified now:** yes (T.md).
- **Change:**
  - `agent/tools/report_words.json` has a new `front_jargon` list: the spec's names plus the internal identifiers.
  - `agent/tools/words.py:28` adds `FRONT_JARGON`, and `:33` adds `count`: a Latin word counts one, a CJK character counts
    half, rounded down.
  - `report_form.counted_words` uses `words.count` (`report_form.py:69`).
  - `case_server.py` messages say "client copy", not "polished report" (4 places: HEAD had 4 "polished report", the file now has 0; corrected in round 2 after AU2, the 8 I wrote counted the lines saying "client copy" afterwards).
  - `front_agent_spec.md:21` (and zh) points to `front_jargon`.
  - W's host now uses both (`apps/api/server.py:49, 319-320`).
- **Proposed marking:** Fixed 2026-12-27 for A's part.

### W's question: "products" in the shared list
- **Evidence:**
  - The spec's list names "products" (`front_agent_spec.md:21, :108`).
  - The regex matches any use of the word (`words.py:28`, `\b…\b`).
  - The host's old list left it out (`git show HEAD:apps/api/server.py:48`).
  - Neither recorded dialogue in `cases/*/intake/dialogue.md` uses the word (0 hits each). Even so, any client in a goods
    business may say it. A hit would make the front rewrite away the client's own word.
- **Decision:** narrow the term instead of dropping it.
  - The list has `optimizer products` and `optimizer's products` instead of `products`.
  - Both spec languages say "the optimizer's products" / 优化层的产物, and note that the client's own products are not
    caught.
  - I ran `make_agents.py` to regenerate `.claude/agents/front.md` and `agents.json`.
- **Check:** "Our products ship to HK" no longer matches; "the optimizer products say" still does.

### 63 (other half, routed from L): case spec §7 and tax-db
- **Verified now:** this part was already fixed in this round, by my §7 rewrite (see 24). L read the file before that edit.
- **Change:** `case_mcp_spec.md:121` (report_check) and zh: the cite_id lookup is now said to use the tax-db library,
  `database/tools/mcp_server.Library`, loaded in process. That is what `case_server.py:1402-1406` does; it is no MCP mount.

### 29 (routed from W): the gateway keys copied by hand
- **Verified now:** yes. `orchestrate_codex.py:26-28` named nine keys, seven of which `orchestrate.claude_env` set. No
  secret was opened: the values come from `qwen_key()` and are never printed.
- **Change:**
  - `agent/tools/orchestrate.py:155-157` adds `SESSION_KEYS`, the one list.
  - `orchestrate_codex.py:26` copies `orch.SESSION_KEYS`.
  - `test_orchestrate.py` checks that `claude_env` sets every key of the list.
- **Proposed marking:** Fixed 2026-12-27.

## Graph rows (block A)

- **nodes.jsonl (236 → 237):**
  - `+ env:TAX_CASE`.
  - 5 quotes requoted: conv nodes 201, 202 and 206; `env:MCP_SERVER_CONNECTION_BATCH_SIZE`.
- **edges.jsonl (1,902 → 1,907):**
  - Every quote the check flagged was requoted to the files as they stand: 79 G3 rows at first, then 17 more after the `SESSION_KEYS` and "optimizer's products" edits.
  - Removed `orchestrate.py --mirrors--> optimize.py` and `orchestrate.py --mirrors--> case_server.py`: the copy is gone,
    and orchestrate imports the keys.
  - Removed `orchestrate_codex.install --mirrors--> orchestrate.claude_env`: the key list is shared now.
  - Retargeted `sec:orchestration_cli_spec.md#9.12 --specifies-->` from `guard_hook.py` to `access.py`.
  - Added:
    - `access.other_case --reads--> env:TAX_CASE`
    - `orchestrate.claude_env --writes--> env:TAX_CASE` and `env:TAX_NODE`
    - `orchestrate_codex.install --writes--> env:TAX_CASE` and `env:TAX_NODE`
    - `test_case_server.main --writes--> env:TAX_CASE`
    - `test_case_server.main --invokes--> cmd:agent/tools/guard_hook.py`
    - `pack.build --reads--> pat:cases/<case>/report/<run>/impact.json`
  - Notes updated on the test_codex `case_new` edge (it now cleans up) and on `sections.py --mirrors--> analysis §3`.
- **dismissed.jsonl (90 → 92):**
  - `+` the test notebooks `reading.md` and `law.md` of `test_case_server.py` (temporary root).
  - Row 70 rewritten for the new comprehension over `orch.SESSION_KEYS`.
- **countersign.jsonl (217 → 213):**
  - Removed rows 86, 90, 104 and 112: W removed those edges; each was verified against the check's `sign.gone`.
  - Re-signed after reopening the evidence:
    - 8, 13, 17, 216 (L's database MCP spec)
    - 116 (`errors.ts` / `classify`)
    - 173-184 (AGENTS.md:53, law content)
    - 30 (R: optimization spec §8 / facts.json)
    - 63, 64, 76, 77 (`server.py:181-182, 245, 251`)
- `NOTES.md`: counts updated.

## Requests to other workers

- **W:**
  - Requote `W/edges.jsonl:729, 753, 780` (FRONT_JARGON `checks` edges). Their quote of `front_agent_spec.md:21` now reads
    "…orchestrator, the optimizer's products, preview run, return list, open items or judgment points…". After that, I
    re-sign A/countersign 42-44.
  - Re-sign W/countersign 46, 52, 64, 65, 66, 67. These are my spec edges requoted to the current text; their new sigs are
    d3b54977c499, 18522da01770, a2f3e222d56d, 53d1519f296f, 91d4be22b40a, 2b5677fb21ec.
- **R:** defect 50, R's part. `optimize.py` keeps its own `CONDUCT_KEYS` and constraint names next to
  `case_server.CONDUCT/CONSTRAINT_KEYS`.

## For OWNER.md

- **Machine Python path (defect 28):** `C:/Coding/Anaconda/envs/tax/python.exe` is written into `.mcp.json`,
  `.claude/settings.json`, `.claude/mcp/*.json` and `front_agent_spec.md`. The options are:
  - keep it (works only on this machine);
  - `python` on PATH;
  - `${VAR:-default}` expansion in `.mcp.json`. Not verified for hooks in `settings.json`.

## Left for the cleaners

- 4 old `cases/CASE-CODEX-NATIVE-*` folders (K1).
- 5 `%TEMP%/taxcase-*` / `taxorch-*` roots from earlier test runs (K2). I removed the two my last runs made.

## Follow-up (after W's and R's changes, 2026-12-27)

- **Re-signed** A/countersign 42, 43, 44 (W's FRONT_JARGON edges, now quoting `front_agent_spec.md:21` as it stands;
  `server.py:372, 485, 836-845`) and 109 (`settle --mirrors--> orchestrate.py`: `server.py:427` against `orchestrate.py:584,
  588, 724, 726, 732`).
- **Requoted** `edges.jsonl:1781` (`§9.8 --specifies--> settle`) to `server.py:427`
  `relayed = stop["stop"] in ("delivered", "need_front", "no_change")` (W's fix of defect 68). Its use is at `:434-435`:
  relayed stops start `relay`.
- **R's route (case spec `:120`):** `intake_check` does not call `validate_input`. It runs `shape_problems` and then builds
  `optimize.Optimizer(facts)` in process (`case_server.py:1310-1320`), the same test that `validate_input` makes
  (`optimization/tools/mcp_server.py:117-127`). Both spec languages now say this. `Optimizer.__init__` raises no
  `SystemExit`: the only one is in `evaluate`, `optimize.py:2715`. So `except Exception` is enough there.
- **Graph:** `edges.jsonl:1598` requoted to `optimize.py:258-259`. That is the constraints dict, now built with
  `**dict.fromkeys(CONDUCT_KEYS)`, and the mirror still holds. `:920` is requoted to the new spec text.
- **`--check --block A`:** 0 errors, 0 warnings, 0 open candidates. The 2 left to sign are other blocks' rows on my edges:
  R/countersign 40 (new sig a6f40ee7eea1) and W/countersign 65 (new sig 0ad54873f66a).

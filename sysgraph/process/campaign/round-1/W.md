> **Historical record.** A report of round 1 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 1: worker W (`apps/api/`, `case_end2end*/`, `ui/`, root
> files except `goals.en.md` and `目标.md`)". It describes the working tree of that day; phase 1 was audited and
> committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce move preconditions,
> audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line numbers are those
> of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 1: worker W (`apps/api/`, `case_end2end*/`, `ui/`, root files except `goals.en.md` and `目标.md`)

2026-12-27, written against the working tree: my changes plus the other workers' uncommitted ones. Before changing anything I
re-read each item where its defect row points (rule 1). Line numbers are those of the files after my changes. No secret was
opened. That includes item 29 and the `.env.example` edit: `.env.example` is the placeholder template, not `.env`.
Nothing is committed. `DEFECTS.md`, `LEDGER.md`, `OWNER.md` and `REGISTER.md` were not edited; the entries proposed for them
are below.

## Checks run

| Check | Result |
|---|---|
| `cd apps/web && npm run build` (§6), after all changes and after T's apps/web edits | `✓ built in 421ms`. One warning: a chunk over 500 kB, as before |
| Syntax check of `apps/api` (`ast.parse` of `server.py`, `feed.py`, `atlas.py`, `test_server.py`) | ok |
| `python apps/api/test_server.py` (new, see item 15) | 15 checks, `all passed` (it ran with `tax_db=folder`). Its temporary folders `taxapi-*` are removed; none was left |
| `python sysgraph/tools/build.py --check --block W --candidates` | W: errors 0, warnings 0, open candidates 0, to_sign 0, own_disputed 0, unverified 0 |

Line endings: every file I edited is LF both in the index and in the working tree (`git ls-files --eol`), so the diff shows only
real lines (9 files, 153+/107-, including the graph).

## Items

### 11 (doc): README's API table
- **Verified now: yes.** Before the fix, `README.md`'s API table listed 13 of the host's 21 routes, written with `{id}`. The
  routes are the `@app.*` decorators of `apps/api/server.py` (631-1023 at the start of the round). The missing ones were:
  - DELETE case;
  - DELETE documents;
  - search;
  - panel;
  - the four atlas routes.
- **Change.**
  - `README.md:99-119`: the table now names all 21 routes with the host's parameter names (`{case_id}`, `{name}`, `{code}`,
    `{run_id}`) and their query strings. The sign-in row now reads "Local sign-in of that user (accounts are not maintained)".
  - Below the table, a closing line names the check.
- **Tests.** `apps/api/test_server.py` compares the table with the declared `APIRoute`s in both directions; it passes.
- **Graph.**
  - 13 `sec:README.md#api documents api:*` rows requoted.
  - 8 rows added, for the routes listed above.
  - `sec:README.md#api documents cmd:apps/api/test_server.py` added.
- **Proposed marking: Fixed.**

### 12, 30, 1 (scope rows): close as Out of scope (owner, 2026-12-25)
- **Verified now.**
  - `site_url` stands in `.env.example:23-24` and in README's keys table, both marked "Cloud only". Cloud deployment is no
    longer maintained (owner's rule of 2026-12-25), so I left both in place.
  - No `render.yaml` exists (`ls`).
  - Item 1, sign-in routes the UI calls that the host lacks: sign-in is not maintained either; nothing was changed.
- **The one maintained part, documented.** `bot_api_key` is read by `optimization/tools/fx.py` (`env_value("bot_api_key")`,
  which reads `.env` only). Before this round neither README nor `.env.example` named it. It now stands in:
  - `README.md:52`: a keys-table row;
  - `.env.example:19-21`: a commented line with its explanation.
- **Graph.** `sec:README.md#keys-and-env documents env:bot_api_key` and `file:.env.example documents env:bot_api_key` added;
  both are cut edges to R.
- **Proposed marking.**
  - 1: Out of scope (owner 2026-12-25).
  - 12: Out of scope for the cloud keys; the documentation part (`bot_api_key`) is Fixed.
  - 30: Out of scope (owner 2026-12-25).

### 14 (goals): goes to OWNER.md
- **Verified now: yes.**
  - `goals.en.md:83` says "5 jurisdictions", while `:37` lists 11.
  - `:58` still names the polish agent, which was removed on 2026-11-06.
  - `:84` calls company relocation "In progress", while `optimization/tools/relocate.py` exists.
  - `目标.md:81`, `:56` and `:82` say the same.
- **Change:** none. Both files are the owner's (CAMPAIGN §3).
- **Proposed OWNER.md row:**

  | # | Question | Options | Evidence | Raised by |
  |---|---|---|---|---|
  | 14 | `goals.en.md`/`目标.md` are out of date in three places. May they be updated? | (a) update both files: 11 jurisdictions, no polish agent, relocation state as built; (b) leave as history and add a dated note at the top; (c) leave | `goals.en.md:37` vs `:83`; `:58`; `:84` vs `optimization/tools/relocate.py`; `目标.md:56, 81, 82` | W, campaign round 1 |

- **Proposed marking:** Open, referred to the owner (OWNER.md).

### 15 (hygiene): apps/api had no test; unconsumed files
- **Verified now: yes.**
  - No test under `apps/api/` (`ls`).
  - `.node-version` (root, `22.23.3`) was named nowhere.
  - `apps/web/public/brand/logo-mark.svg` and `logo-mark-light.svg` are referenced nowhere (`git grep logo-mark` outside
    `sysgraph/` is empty).
- **Change.**
  - New `apps/api/test_server.py`. It uses TestClient, calls no model, and writes no case. It checks:
    - the README API table against the declared routes, in both directions;
    - that a foreign host name gets 400;
    - that a write without the own-page header gets 403;
    - the local session;
    - that malformed case and atlas ids get 404 with their codes;
    - that a cover note is counted as the report's parts are (defect 42);
    - that 8 threads calling `new_stem` together get 8 distinct numbers (defect 44). This runs in a `tempfile` folder.
  - The test is named in `AGENTS.md:43` (Checks).
  - `README.md:20` names `.node-version` as the pin for Node version managers. It has a consumer outside the code, so it is
    kept.
- **Not mine, proposed for REGISTER.md.**
  - `logo-mark.svg` and `logo-mark-light.svg` were unused. T deleted them from `apps/web/public/brand/`. By the
    supervisor's decision (a brand mark may have human consumers that code search cannot see, such as slides and the
    final presentation) they are archived:
    - restored byte for byte from HEAD (`git show HEAD:…`; `git hash-object` equals the HEAD blobs `5b66e73`/`89d54df`)
      into `archive/brand-marks-2026-12-27/`;
    - a README there says what they are, that `Brand.tsx::BrandMark` draws the same four rectangles inline, and why they
      left `public/`;
    - `AGENTS.md:23` (archive row) names them.
    - Proposed REGISTER entry: "two brand-mark SVGs, unreferenced (`git grep logo-mark` empty, index.html links only
      favicon and touch icon); archived 2026-12-27 for use outside the code."
  - `apps/web/public/THIRD_PARTY_NOTICES.txt`: kept, as a public licence notice with a consumer outside the code. T extended it
    under defect 65.
- **Graph.**
  - `file_attrs` role `test` for `apps/api/test_server.py`.
  - Node `cmd:apps/api/test_server.py`, with `exposes` from `main`.
  - `tests` onto `file:apps/api/server.py`, `sym::new_stem` and `sym::note_words`.
  - `readme_routes reads file:README.md`.
  - `sec:AGENTS.md#checks documents cmd:apps/api/test_server.py`.
  - The `package.json mirrors .node-version` row requoted, and its note updated.
  - `sets.jsonl` row `set:apps/web/public/brand/*`: the label and reason now describe 2 files.
  - `file_attrs` for the three archive files: the README is `doc`, the two SVGs are `asset`.
  - `sec:AGENTS.md#layout documents dir:archive/` requoted.
- **Proposed marking: Fixed.** The apps/api test is added, `.node-version` is documented, and the logo marks are archived.

### 16 (doc): law-content rule did not name optimization/ and export/ tables
- **Verified now: yes.** Before this round, `AGENTS.md` named only `rule/*.csv` and `database/*.csv` and the specs. The rule
  did not cover `optimization/move.csv`, `optimization_test.csv` and `counterfactual_test.csv` (moves and expected results),
  nor `export/mapping.csv`. All four are tracked (`git ls-files`).
- **Change.** `AGENTS.md:53` now reads "`rule/*.csv`, `database/*.csv`, `optimization/*.csv` (moves and expected test
  results), `export/mapping.csv` and the specs encode legal positions with citations."
- **Graph.**
  - The node `conv:law-content-is-not-code` and its 40 governs rows are requoted (44 quotes).
  - 4 governs rows added: 3 onto `optimization/*.csv` (R) and 1 onto `export/mapping.csv` (L).
  - These are cut edges, to be countersigned again (list below).
- **Proposed marking: Fixed.**

### 29 (hygiene): the Claude key list copied in two places, routed to A
- **Verified now: yes.** `agent/tools/orchestrate_codex.py:26-28` copies nine keys from the native env. Seven of them are the
  ones `agent/tools/orchestrate.py:159-161` sets; A has just added `TAX_NODE` and `TAX_CASE`.
- **Change:** none. The item is entirely in A's path, and A is editing that file this round. I opened no secret.
- **Proposal for A:** one shared tuple in `orchestrate.py`, imported by `orchestrate_codex.py`.
- **Proposed marking:** Open, reassigned to A.

### 42 (flow, routed to me by the supervisor from T's notes): the host's parts
- **Verified now: yes.** These are the points of defect 42 in my files:
  - `apps/api/server.py:48` `FRONT_JARGON` had 15 terms. The spec's list (`agent/front_agent_spec.md:21`) had 9, and only 7
    were in both.
  - `:59` "Part 1 of the polished report" and the `polished()` docstring: there has been no polish stage since 2026-11-06.
    `briefing.polished.md` is now the client copy that the render step writes (`agent/tools/case_server.py:1001-1004`).
  - `:69, 311-313` `note_words` differed from `report_form.counted_words`:
    - its CJK range began at U+3400, not U+4E00;
    - its word pattern had no `/`;
    - it rounded the halves where report_form cuts them.
  - `README.md:5-14` lacked `export/` and `validation/`.
  - `TAXRORA_API_URL` was documented only in `apps/web/vite.config.ts:4`.
- **Change.**
  - `server.py:34, 49`: `FRONT_JARGON = words.FRONT_JARGON`. This is the one list that A built this round in
    `agent/tools/words.py` from `front_jargon` of `agent/tools/report_words.json`. The spec at `:21` now names that list.
  - `server.py:318-320`: `note_words` returns `words.count(text)`, the counter that report_form now uses too.
  - `server.py:60`: "Part 1 of the report".
  - `server.py:297`: the `polished()` docstring now says what the file is.
  - `README.md:13, 15`: folder rows for `export/` and `validation/`.
  - `README.md:30`: the dev proxy and `TAXRORA_API_URL`.
- **Dependency:** these `server.py` lines need A's uncommitted `words.FRONT_JARGON` and `words.count`. Commit both together.
- **For A or the owner:** A's list contains "products". Clients name their own products (the goods/trading cases), so a reply
  about the client's products would trigger a rewrite that asks the agent to avoid the word. Consider dropping it, or narrowing
  it to "products directory". Not verified in a run.
- **Tests.** `test_server.py`, check "a cover note is counted as the report's parts are" (4 texts: English, Chinese, mixed,
  Extension A): passes.
- **Graph.**
  - Removed `file:server.py mirrors sec:front_agent_spec.md#1` and `note_words mirrors report_form.counted_words`. These are
    now one list and one counter. The program finds `server.py imports words.py` and `note_words calls words.count`.
  - The spec quote is requoted in the 3 `checks conv:no-system-identifiers-in-client-text` rows; their notes now name the
    shared list.
  - `sec:README.md#taxrora documents dir:export/` (L) and `dir:validation/` (R) added.
  - `sec:README.md#run documents env:TAXRORA_API_URL` added.
- **Proposed marking:** Fixed for the host and README parts. The spec list and `report_form.py` are A's.

### 43 (doc): case_end2end pending group
- **Verified now: yes.** The row at `case_end2end/README.md:29` said `{bo}`, but `expected/eval_cn-hk_as_is.txt:17` gives
  `DISCRETION:bo,DISCRETION:parent_bo`. Line 25 named only two unknown predicates.
- **Change.**
  - `:25` now reads "three discretion predicates are still unknown: bo, parent_bo (…) and ppt".
  - `:29` now reads `(cn-hk.outbound_wht.cap_5, {DISCRETION:bo, DISCRETION:parent_bo})`.
  - The expected files are untouched.
- **Graph.** The `facts.json expects cmd:rule/tools/eval.py` row (R) and the `#what-the-rule-layer-should-give mirrors
  eval_cn-hk_as_is.txt` row are requoted.
- **Proposed marking: Fixed.**

### 44 (hygiene): front-turn stream numbering
- **Verified now: yes.** Before the fix, `server.py:171` (CodexTurn.start) and `:237` (ClaudeTurn) numbered the stream with no
  lock and no touch. `orchestrate.call_agent` does both: `with NUMBERING:` … `.touch()`.
- **Change.** New `server.py:154-162 new_stem(case_id, label)`: under `orch.NUMBERING` it numbers the stream and creates the
  `.jsonl` at once. Both turn kinds call it.
- **Tests.** 8 threads at once get 8 distinct names: passes.
- **Graph.**
  - The two `reads` rows of the turns move to `new_stem reads` the stream pattern.
  - `new_stem writes` the stream pattern is added.
  - The four `writes .err/.jsonl` rows of the turns are requoted to the lines that open the files.
- **Proposed marking: Fixed** (numbering). The concurrency I observed became defect 68 (below).

### 68 (flow): two front turns on one case at once
- **Verified now: yes.** In the code before this fix:
  - `settle` checked `case_id in turning`, marked the stop settled and started `relay` on a thread.
  - `relay` built its prompt: it loaded the case doc, read the client copy and the notices.
  - Only after that did `relay` set `turning[case_id] = Turn(...)`, and Python evaluates the right side first, so a process
    had to be spawned before the case counted as busy.
  - A client message (`send_message`) arriving in that window passed its own check and started a second front turn.
  - Two more windows:
    - `send_message` popped `turning` before `await asyncio.to_thread(orch.preview, …)`, so during the preview, which can
      take seconds, another message could start a turn alongside the coming card turn;
    - `start_run` checked `run_active` and only later added `starting`, without looking at `turning`.
- **Change** (`apps/api/server.py`):
  - `claim(case_id)` (`:93`): under `guard` it checks `turning` and `run_active` and puts the placeholder `HELD` (`:90`)
    into `turning`, in one step. Every reader of `turning` is a membership test or `getattr(…, "out", None)`, so `HELD` is
    safe there.
  - `settle`: claims the case before it marks the stop settled (`relayed = …`, then `claim` inside the same `with guard`).
    If a turn came first it returns without marking, so the next poll settles after that turn.
  - `relay`: if building the prompt or spawning fails, it releases the claim.
  - `send_message`: `if not claim(case_id)` gives 409 `run_active`, as before. If `client_prompt` raises (for example
    `attachment_invalid`), the claim is released.
  - The case stays claimed (`HELD`) through the preview and the card turn and is released in a `finally`.
  - `card_turn` keeps the claim (`HELD`) after its turns instead of popping it; its only caller releases the case.
  - `start_run`: the check (`run_active` or `turning`) and `starting.add` happen together under `guard`.
- **Tests** (`apps/api/test_server.py`, function `claims`, in the temporary folder). All 13 checks pass:
  - of 8 claims made together exactly one wins;
  - `settle` leaves a claimed case alone and does not mark the stop settled;
  - `start_run` does not reach `Popen` on a claimed case (`server.subprocess` is set to `None` during the check);
  - once the case is free, `settle` relays exactly once and the case is claimed for the relay (`HELD`).
  - Under the old code the last check fails, because the old code put nothing in `turning` before the turn was spawned.
    The eight-thread check cannot prove atomicity deterministically; the lock does.
- **Not changed.** `resume_run` still answers `{"started": true}` when a claim takes the case between its check and
  `start_run`; no second run or turn starts. Not verified in a live run (no end-to-end runs).
- **Graph.**
  - `settle calls relay` and `settle mirrors orchestrate.py`: requoted to `relayed = stop["stop"] in (...)`.
  - The program finds the calls to `claim`; there are no open candidates.
  - **A's row breaks:** `sysgraph/blocks/A/edges.jsonl:1781` (`sec:orchestration_cli_spec.md#9.8 specifies settle`) quotes
    the removed line `if stop["stop"] in ("delivered", "need_front", "no_change"):`. A should requote it to
    `relayed = stop["stop"] in ("delivered", "need_front", "no_change")`; then I re-sign countersign row 65.
- **Proposed marking: Fixed.**

### 45 (hygiene): guards for stream files that "move away"
- **Verified now: yes.** No code moves or deletes a file under `log/runs/`. V3's `git grep` lists every move and deletion;
  DELETE of a case refuses while a turn runs.
- **Why the guards stay.** If a file is deleted by hand, `Tail.read` and `blocks_of` would raise on every poll for good, since
  the tails are cached.
- **Change.** Only the comments were wrong ("archived"). They are corrected:
  - `apps/api/feed.py:61` now reads "deleted by hand (no code moves stream files): keep what was read";
  - `apps/api/server.py:620` now reads "deleted by hand after it was read: its items keep their place, the block goes".
- **Graph:** none (no row quoted these comments).
- **Proposed marking: Fixed** (the comments). The guards are kept on purpose.

## T's change note (items 40, 41, 65): rows updated
- `attachments.ts mirrors server.py::attachment`: the type line is requoted (it now has `id?`, and no longer `warnings?`); the
  note is updated.
- `pdfErrors mirrors`:
  - rebuilt onto `sym:apps/api/server.py::attachment`;
  - three keys now: two raised by `attachment()` (`server.py:863, 866`), plus `pdf_invalid` from the UI itself;
  - `attachment_invalid` now sits in errors.ts.
- `errors mirrors file:server.py`: `attachment_invalid` evidence added; note updated (`case_limit` gone).
- `errors mirrors orchestrate.classify`: evidence for `error:network` (`errors.ts:7`) added; note updated.
- The `THIRD_PARTY_NOTICES` mirrors rows still stand (the check passes).

### 69 (flow): resuming answered "started" without starting
- **Verified now: yes.** `resume_run` refused only a case in `turning`, then called `start_run` and answered
  `{"started": true}`. `start_run` returned silently when a run was already active, or, since defect 68, when a turn had
  claimed the case in between. So a resume on a running case was reported as a start.
- **Change** (`apps/api/server.py`):
  - `start_run` (`:499`) returns True when it launched the orchestrator and False when a run or a front turn has the case.
    The other callers (relay restart, after a message) ignore the value.
  - `resume_run` answers 409 `run_active` when `start_run` returns False. Its separate pre-check is gone, since
    `start_run` checks under the lock.
  - The UI calls resume as `void resume()` (`App.tsx:234`, `useRun.ts:62`), so a 409 there changes no screen. The panel
    shows the run's state on its next poll.
- **Tests** (`test_server.py`, `claims`):
  - `start_run` on a claimed case returns False and starts nothing;
  - POST `/run` on a claimed case gets 409 `run_active`;
  - POST `/run` on a case whose run is going (`starting`) gets 409 `run_active`. The old code answered 200 "started" here.
  - 15 checks, all pass.
- **Graph.** No requote needed. A candidate for the test's fixture `chat.json` (temporary folder) was dismissed with its
  reason.
- **Proposed marking: Fixed.**

### validation/ tools in the layouts (R's suggestion)
- **Verified:** `validation/program_results.py` exists and writes `validation/program_results.json` (its docstring, lines
  2-10). The two folder rows list validation's tool: `README.md:15` and `AGENTS.md:21` both name
  `build_hand_calculation.py`.
- **Change:** both rows now name `python validation/program_results.py` as the writer of the figures.
- **Graph:**
  - `sec:AGENTS.md#layout` and `sec:README.md#taxrora` `documents cmd:validation/program_results.py` added (cut edges to R);
  - the AGENTS row's quote in `documents cmd:validation/build_hand_calculation.py` and the README quote in
    `documents dir:validation/` requoted.

## Supervisor round: A's narrowed jargon list, re-signs
- `agent/front_agent_spec.md:21` now says "the optimizer's products". My edges 729, 753 and 780 (the three
  `checks conv:no-system-identifiers-in-client-text`) are requoted to the line as it stands.
- Countersign rows 46, 52, 64, 65, 66 and 67 re-signed with the new signatures, after I re-read each edge's quotes:
  - `orchestration_cli_spec.md:417`, `:438`, `:307` (twice), `:320` (twice);
  - against `server.py` `polished` :296-301, `note_words` :318-320, `relay` (RELAY_FALLBACK no_change), `settle`,
    `card_turn` (`card_figures`) and `unsupported`.
  - All six confirm.
  - Row 65 (settle) re-signed again with sig `0ad54873f66a` after A requoted its row 1781: `server.py:427`
    `relayed = …` checked.

## Other rows requoted because others edited the files they quote
- `req:goals.en.md#4-2` and `req:临时方向.md#做法-2 realised_by cmd:optimization/tools/check.py`: the docstring of
  `check.py` was rewrapped (R).
- `req:临时方向.md#做法-7 realised_by file:validation/program_results.json`: the docstring of
  `validation/build_hand_calculation.py` now names `program_results.py` (R, item 22). This edge is a cut edge to R as well.
- README's requirements sentence: requoted in 6 places (`ext:nodejs`, `ext:xelatex`, `conv:programs-outside-python`,
  `package.json`, `.node-version`).

## Cut edges waiting for countersignature (64)
- **A (22).**
  - 12 law-content governs onto `agent/*_spec*.md`.
  - The turns' 4 `writes` rows and new_stem's 2 rows.
  - 3 `checks conv:no-system-identifiers-in-client-text`.
  - `errors mirrors classify`.
- **R (22).**
  - Law-content governs onto `rule/*`, `optimization/*` and the optimization specs, including the 3 new csv rows.
  - `facts.json expects eval.py`.
  - The 2 `realised_by check.py` rows.
  - 2 `documents env:bot_api_key`.
  - `documents dir:validation/`.
- **L (20).**
  - Law-content governs onto `database/*`, including `export/mapping.csv`.
  - `documents dir:export/`.

Signatures are in `sysgraph/out/cut.csv` of a build (my scratch build listed them as `unsigned`, writer W).

## For OWNER.md
- Item 14 (the row above).

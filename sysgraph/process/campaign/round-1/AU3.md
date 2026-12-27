> **Historical record.** A report of round 1 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 1: auditor AU3 (worker W, the brand-mark archive, cross-file
> consistency, the system graph)". It describes the working tree of that day; phase 1 was audited and committed on
> 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce move preconditions, audited";
> `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line numbers are those of the tree
> at the time of writing. Current instead: the closing of each defect in `sysgraph/process/defects/DEFECTS.md`, the
> code and specs as committed, and the contract `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not
> cite as the current design.

# Campaign round 1: auditor AU3 (worker W, the brand-mark archive, cross-file consistency, the system graph)

2026-12-27, read-only, against HEAD `5c94492` plus the uncommitted working tree. Read first: `BRIEF-AUDIT.md`, `CAMPAIGN.md`
(to the end), DEFECTS rows 1, 11, 12, 14, 15, 16, 29, 30, 42, 43, 44, 45 (`DEFECTS.md:12-56`), their evidence
(`defects/V3-result.md:18-108`, `V2-result.md:38-41`), then the diff of W's files, then `round-1/W.md`. No secret was opened;
`.env.example` is the template. Line numbers are those of the working tree at the time of the audit.

## Checks run

| Command | Last lines |
|---|---|
| `python apps/api/test_server.py` (tax env, `PYTHONDONTWRITEBYTECODE=1 tax_db=folder`) | 15 `ok` lines, `all passed`, exit 0; no `taxapi-*` folder left in `%TEMP%` |
| `ast.parse` of `apps/api/server.py`, `feed.py`, `atlas.py`, `test_server.py` | `syntax ok` |
| `python sysgraph/tools/build.py --check` | `checked, nothing written in 5.6 s`; every block T, L, R, A, W: errors 0, warnings 0, open_candidates 0, to_sign 0, own_disputed 0, unverified 0; `nodes=5537 edges=25758 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0 hash=3cd951b35322af37` |
| `git status --short \| md5sum` before and after my runs | `0d7f06b165b98b5a87d135b236daed0a` both times (my runs changed nothing). The supervisor's plain build rewrote `sysgraph/MAP.md`, `STATUS.md` and `sysgraph/out/*` at 12:45 during the audit, before these runs |

Not run: `cd apps/web && npm run build`. It writes `apps/web/dist`, and I am read-only; `apps/web` is AU1's area.

## Per defect (worker W)

| # | Verdict | Evidence |
|---|---|---|
| 1 | PASS | Closed as Out of scope (owner 2026-12-25), nothing changed. README's sign-in row now says "accounts are not maintained" (`README.md:104`) |
| 11 | PASS | `README.md:101-117` lists the 21 routes with `{case_id}`/`{name}`/`{code}`/`{run_id}`. The query names match the handlers: `delete_case(case_id, revision: int)` `server.py:698`, `after` `:899`, `filename` `:884`, `date` `:1038, :1043`, `cite_id` `:1055`. The route test passes in both directions (`test_server.py:95-98`) |
| 12 | PASS | `bot_api_key` is documented at `README.md:52` and `.env.example:19-21`, and this matches `optimization/tools/fx.py:88-95` (reads `.env` only), `:175` and `:243-244, 258` (market rate labelled as a substitute). `site_url` was left as "Cloud only" under the owner's rule. `render.yaml` is absent |
| 14 | PASS (referred) | The evidence holds: `goals.en.md:37` vs `:83`, `:58`, `:84`; `目标.md:56, 81, 82`. Both files are unchanged (`git diff HEAD` empty). **The supervisor still has to write** the OWNER.md row: `OWNER.md` has a header and no rows |
| 15 | **FINDING F1** | See below |
| 16 | PASS | `AGENTS.md:53` now names the four tracked tables (`git ls-files 'optimization/*.csv' 'export/*.csv'`: `counterfactual_test.csv`, `move.csv`, `optimization_test.csv`, `mapping.csv`) |
| 29 | PASS (routing) | W changed nothing and routed the item to A. A has since added `SESSION_KEYS` (`agent/tools/orchestrate.py:155-157`), which `orchestrate_codex.py:26` reads. The fix itself is AU2's to audit. W.md still says "Open, reassigned to A", which is now out of date |
| 30 | PASS | Closed as Out of scope. The cloud section of README is left in place (`README.md:81-98`) |
| 42 | PASS (host and README parts) | `server.py:49` `FRONT_JARGON = words.FRONT_JARGON`, built from `report_words.json` `front_jargon` (`agent/tools/words.py:28`). The spec names that list (`front_agent_spec.md:21`, `.zh.md:19`). `note_words` returns `words.count` (`server.py:329-331`), and `report_form.counted_words` ends in `W.count(prose)` (`report_form.py:69`). "polished report" is gone (`server.py:60`), and the `polished()` docstring is corrected (`:307-309`). README has rows for `export/` and `validation/` (`:13, :15`) and documents `TAXRORA_API_URL` (`:30`), which matches `vite.config.ts` (`loadEnv(mode, ".", "TAXRORA_")`). The test compares the two counters on 4 texts |
| 43 | PASS | `case_end2end/README.md:25, :29` agree with `expected/eval_cn-hk_as_is.txt:17` (`DISCRETION:bo,DISCRETION:parent_bo`). `parent_bo` is indeed the predicate inside the parent safe harbour of `rule/rule.csv:75` |
| 44 | PASS | `new_stem` (`server.py:165-173`) numbers the stream and touches it under `orch.NUMBERING` (`orchestrate.py:268`), as `call_agent` does (`:284-286`). Both turn kinds call it (`:191, :255`). The 8-thread check passes |
| 45 | PASS | Only the comments are corrected (`feed.py:61`, `server.py:622`). The guards are kept for a hand deletion, and that reason holds: the tails are cached in `blocks_of` |
| 68 | PASS on the defect, residuals F4/F5 | `claim` (`server.py:93-100`) checks and claims under `guard`. `settle` claims before it marks the stop settled (`:427-431`). `send_message` claims (`:793`) and releases on a failed prompt (`:799-801`). The case stays `HELD` through the preview and the card turn (`:862-870`, `card_turn` `:466, :482`). Every reader of `turning` is a membership test or `getattr(…, "out", None)` (`:551-552`, `:648-649`, `:703`, `:978`); `grep turning apps/api/*.py` finds no other module. The checks in `test_server.py:47-91` pass |
| 69 | PASS on the defect, residual F5 | `start_run` returns False under `guard` when a run or a turn has the case (`server.py:499-503`). `resume_run` answers 409 `run_active` (`:946-950`). Tested on a claimed case and on a `starting` case (`test_server.py:75-83`). The UI calls `void resume()` (`App.tsx:234`, `useRun.ts:61-62`), and `error:run_active` has a text (`errors.ts`) |

**Archive `archive/brand-marks-2026-12-27/`: PASS.** `git hash-object` of the two SVGs gives `89d54df…` and `5b66e73…`,
equal to the HEAD blobs (`git ls-tree HEAD apps/web/public/brand/`) and to those at `0c2be07`, which the README names. The
README's claims hold: `git grep logo-mark` outside `sysgraph/` is empty, and `BrandMark` (`apps/web/src/components/Brand.tsx:2-11`)
draws the same four rectangles. The archive row is at `AGENTS.md:23`. Precondition for the commit: the README cites
`sysgraph/process/cleanup/REGISTER.md`, which has no brand-mark entry yet (grep `logo` is empty). The supervisor writes that entry.

## Findings

**F1 (defect 15, incomplete).** Defect 15 has five parts, and the DEFECTS row reads "no apps/api test, UI check is the build, logo-mark x2,
THIRD_PARTY_NOTICES, .node-version unreferenced". Two of them are not settled:
- **"UI check is the build".** It is neither fixed nor closed with a reason in `W.md` (item 15 does not mention it), and CAMPAIGN §1.1 says
  "Nothing is closed by silence".
- **`apps/web/public/THIRD_PARTY_NOTICES.txt`.** W.md says it is "kept, as a public licence notice with a consumer outside the code".
  CAMPAIGN §3 requires such a part to be "recorded and kept", but no row is proposed for the "Kept, with the consumer that is not code" table
  of `REGISTER.md`. The file is still named by no tracked text (`git grep THIRD_PARTY` outside `sysgraph/` and the lockfile is empty).

Fix: W closes or fixes the UI-test part with a stated reason, and proposes the REGISTER "Kept" row for the notices file.

**F2 (cross-file, `AGENTS.md` Checks).** The Checks block (`AGENTS.md:36-47`) omits three tracked or new test scripts:
- `python agent/tools/test_codex.py`: tracked since `cb9d112`, and CAMPAIGN §6 lists it as A's check;
- `python optimization/tools/test_check.py`: new (R), tampered-copy tests of check.py;
- `python export/test_export.py`: new (L), named only in `export/README.md`.

Fix (W, owner of AGENTS.md): add the three lines.

**F3 (doc vs code, validation).** `README.md:15` and `AGENTS.md:21` name `python validation/program_results.py` as the command that writes
the figures. The script has `ap.add_argument("--commit", required=True, …)` (`validation/program_results.py:47`), so the command as
written stops with an argparse error. Fix: write `python validation/program_results.py --commit <hash>` (its docstring, `:4`, gives the
full form).

**F4 (68/69 residual: a requested run can be dropped silently).** In two places the host releases the claim and only then calls
`start_run`, which re-checks under the lock:
- `relay`: `turning.pop` at `server.py:417`, then `start_run` at `:419`;
- `send_message`: `turning.pop` at `:870`, then `start_run` at `:872`.

A client message or a settle that claims the case in that gap makes `start_run` return False. Both callers ignore the value, so the run
the front asked for with `[[START_RUN]]` does not start, and nothing records it.
- Compared with before: earlier the run would have started beside the new turn (defect 68's problem), so concurrency is not worse.
  The drop is new and silent, which is the same pattern defect 69 removed from the API.
- The window is narrow. Not verified in a live run.

Fix: hand the claim over under one lock. For example, `start_run(case_id, held=True)` accepts `turning.get(case_id) is HELD`, pops it and
adds `starting` in the same `with guard`. Or, when the start is refused, set `held` so that the panel offers Resume.

**F5 (exception paths leave a case blocked until the host restarts).** Two steps that may fail now come after a reservation instead of
before it:
- `start_run` adds `starting` (`server.py:503`) before `load`/`save` (`:504-506`). The old code added it after the save. If the load or the
  save raises, `run_active` stays True for the case.
- `settle` claims (`:430`) before `save(doc, …)` (`:433`). A failed save leaves `HELD` in `turning`, so messages get 409 and resume is
  hidden.

A failing `Popen` already left `starting` set before this round (pre-existing). Low severity. Fix: release in an `except` (discard from
`starting`, pop the claim) around these steps, including the `Popen`.

**F6 (spec vs host, routed to A).** `agent/orchestration_cli_spec.md:183` (zh `:181`) still says "`POST /api/cases/{id}/run` continues from
the current status". Since defect 69 the host answers 409 `run_active` when a run or a front turn has the case (`server.py:946-950`). The
same section documents the 409 of the documents route (`:185`, "409 during a run or a front turn"). It also does not state the
one-claim-per-case rule of defect 68 (§8 `:178-187`). Fix (A): one clause in §8 (en and zh). README's row "Resume or stop a run" could add
"(409 while a run or a front turn has the case)".

## Notes for phase 2 (not findings of this round; outside or before the change set)

- `orchestration_cli_spec.md` §8 writes `{id}` (`:182-185`), while the host and README now write `{case_id}`. This is a terminology item for N1.
- Four specs say "One of four MCP services" (`rule/rule_mcp_spec.md:5`, `optimization/optimization_mcp_spec.md:5`, `agent/case_mcp_spec.md:5`,
  `database/database_mcp_spec.en.md:5`; dated 2026-11-01). There is a fifth service, `tax-read` (`.mcp.json` has `tax-read-*`), and
  `database_mcp_spec.en.md:45`, edited this round, names it itself.
- `orchestration_cli_spec.md:189` ("a run needs Claude Code") vs `README.md:20` (Claude Code only for `TAX_HARNESS=claude`).
- `W.md` line numbers drifted after the 68/69 insertions. For example, `new_stem` is at `:165`, not `:154`; `note_words` at `:329`, not
  `:318`; `polished` at `:307`, not `:296`; the blocks_of comment at `:622`, not `:620`. Each one is still traceable.
- In `send_message`, the local `words` (`server.py:797`) shadows the module `words` (`:34`). No module use is inside that function now
  (grep), so it is harmless but fragile.

## Hard limits

- Law content and goals: `git diff HEAD -- 'rule/*.csv' 'database/*.csv' 'optimization/*.csv' export/mapping.csv goals.en.md 目标.md`
  gives 0 lines.
- Secrets: `git status --untracked-files=all` lists only `.env.example` among env/key/runtime paths.
- Kit files under `database/tools/`: only the four tracked ones show in `git status`. The ignored kit files are AU1's to compare with
  the patches.
- Spec pairs: every changed English spec has its translation changed at the same hunks (`git diff -U0` hunk positions of the 10 agent,
  rule and optimization pairs, the database MCP pair, and the export README pair all correspond).

VERDICT: FINDINGS (6: F1-F6; F1 on defect 15, F2/F3/F6 doc consistency, F4/F5 residuals of the 68/69 change)

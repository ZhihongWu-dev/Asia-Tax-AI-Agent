> **Historical record.** A report of round 2 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Campaign round 2: worker W, findings F1–F5 of AU3". It describes the
> working tree of that day; phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix
> the open defects, enforce move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1,
> round 1" to "round 4"). Line numbers are those of the tree at the time of writing. Current instead: the closing of
> each defect in `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Campaign round 2: worker W, findings F1–F5 of AU3

2026-12-27, against the working tree. Each finding of `round-1/AU3.md` was taken as a lead and re-read where it points
before any change (rule 1). Line numbers are those of the files after my changes. No secret was opened. Nothing is
committed. `DEFECTS.md`, `LEDGER.md`, `OWNER.md` and `REGISTER.md` were not edited; the rows proposed for them are
below.

## Checks run

| Check | Result |
|---|---|
| `python apps/api/test_server.py` | 18 checks, `all passed`. The temporary folder is removed and no `taxapi-*` folder is left |
| `ast.parse` of `apps/api/server.py`, `feed.py`, `atlas.py`, `test_server.py` | `syntax ok` |
| `cd apps/web && npm run build` | `✓ built` (no UI file changed this round) |
| `python sysgraph/tools/build.py --check --block W --candidates` | W: errors 0, warnings 0, open candidates 0, to_sign 0, own_disputed 0, unverified 0 |

## F1: defect 15, the two parts not settled in round 1

### "UI check is the build": closed with a reason, no change
- **Verified:** `apps/web/package.json` has the scripts `dev`, `build` (`tsc -b && vite build`) and `preview`, and no test
  script. So the only check of the UI is the build.
- **What the build checks:**
  - `tsconfig.json` has `"strict": true`, `noUnusedLocals` and `noUnusedParameters`, and includes all of `src` and
    `vite.config.ts`.
  - `tsc -b` therefore type-checks every UI source file, including the API types against their use. This is the build
    that passed in this round and in round 1.
- **What lies outside the UI:**
  - The contract the UI depends on, its routes and error codes, is the host's. It is now checked on the host side:
    `apps/api/test_server.py` checks the README route table against the declared routes in both directions, and the
    error replies (`run_active`, `case_not_found`, `atlas_not_found`).
  - The graph's mirrors rows record where the UI copies host values: `pdfErrors`, `errors.ts`, the `Attachment` type.
- **Why not fix:** a UI test runner (Vitest or Playwright) would be a new dev dependency, which needs `npm ci`. That is a
  design decision for the owner, not a defect fix.
- **Proposed OWNER.md row:**

  | # | Question | Options | Evidence | Raised by |
  |---|---|---|---|---|
  | 15 | Should the UI get its own tests beyond `tsc -b && vite build`? | (a) no: type check and build, with the host's contract tested in `apps/api/test_server.py`; (b) Vitest unit tests for `api.ts`, `attachments.ts`, `workspace.ts`; (c) a Playwright smoke test against a running host | `apps/web/package.json:6-10`, `tsconfig.json` (strict), `apps/api/test_server.py` | W, campaign round 2 |

- **Proposed marking for this part:** Closed with reason; the owner decides (OWNER.md).

### THIRD_PARTY_NOTICES: REGISTER "Kept" row proposed
- **Verified:** no tracked text names the file (`git grep THIRD_PARTY` outside `sysgraph/` and the lockfile is empty).
- **Its consumers are not code:**
  - Vite copies `apps/web/public/` unchanged into `apps/web/dist/`, and the host serves `dist` through its mount (`api:MOUNT /`).
  - So the file is the licence notice that reaches whoever receives the built page.
  - The MIT and ISC licences of the 113 production packages ask that their notice go with copies. Its own lines 1-4 say
    so (T, defect 65).
- **Proposed REGISTER row** (table "Kept, with the consumer that is not code"):

  | Part | Consumer | Evidence |
  |---|---|---|
  | `apps/web/public/THIRD_PARTY_NOTICES.txt` | whoever receives the built page: the licence notices that the MIT/ISC licences of the production dependencies require with copies; served from `dist` by the host's mount | its lines 1-4; `apps/web/package-lock.json` (113 non-dev packages: 106 MIT, 7 ISC, T's count under defect 65); no code reads it, as expected for a notice |

- **Two more REGISTER rows still to be written by the supervisor** (named in round 1):
  - the archived brand marks;
  - `.node-version`, kept for Node version managers and now named at `README.md:20`.
- **Proposed marking of defect 15: Fixed / closed.** The apps/api test is added. `.node-version` is documented. The logo
  marks are archived. THIRD_PARTY_NOTICES is kept, with its Kept row. The UI test question goes to OWNER.md.

## F2: AGENTS.md Checks lacked three test scripts
- **Verified:** all three exist, and their docstrings name the command:
  - `agent/tools/test_codex.py` (tracked; CAMPAIGN §6 lists it for A);
  - `optimization/tools/test_check.py:7`;
  - `export/test_export.py:5`.
- None of them stood in `AGENTS.md:36-47`.
- **Change:** `AGENTS.md` Checks now lists `python optimization/tools/test_check.py`, `python agent/tools/test_codex.py` and
  `python export/test_export.py`, each beside its layer's other checks. The host test's comment now also says "one turn or
  run per case".
- **Graph:** 3 rows `sec:AGENTS.md#checks documents cmd:…` added, cut edges to R, A and L.
- **Proposed marking:** Fixed.

## F3: `program_results.py` documented without its required argument
- **Verified:** `validation/program_results.py:47` reads `ap.add_argument("--commit", required=True, …)`, and its docstring
  (`:4`) gives `--commit <hash>`. The command as written in round 1 stops with an argparse error.
- **Change:** `README.md:15` and `AGENTS.md:21` now read `python validation/program_results.py --commit <hash>`.
- **For R, a suggestion only:** `--commit` could default to `git rev-parse --short HEAD`, so the plain command works. I did
  not change the script; it is R's file.
- **Graph:** 3 rows requoted:
  - `documents dir:validation/`;
  - the two `documents cmd:validation/program_results.py`.
- **Proposed marking:** Fixed (the docs).

## F4: a requested run could be dropped between the release and `start_run`
- **Verified: yes.**
  - `relay` popped `turning` in its `finally` and then called `start_run`.
  - `send_message` popped the claim after the preview and the card turn, and then called `start_run`.
  - In that gap a settle or a client message could claim the case. `start_run` then returned False, both callers ignored
    the value, and the run asked for with `[[START_RUN]]` was lost without a trace.
- **Change** (`apps/api/server.py`):
  - `start_run(case_id, held=False)` (`:508`): with `held=True`, under the same `guard`, it pops the caller's `HELD` claim,
    re-checks, and adds `starting`. The case goes from the turn to the run with no gap.
  - `relay` (`:356, 416-423`): `handover` is set only at the very end of the `try`. In the `finally`, a hand-over puts
    `HELD` back over the relay's turn object (the turn may be a rewrite turn), then calls `start_run(case_id, held=True)`.
    Otherwise it pops the claim as before. An exception before the end of the `try` releases the claim.
  - `send_message` (`:881-891`): the same, after the preview and the card turn. The case is already `HELD` there.
- **Test:** check "a claim is handed to the run in one step", `test_server.py:95`.
  - A stand-in `subprocess` provides a `Popen` whose process waits on an event.
  - `start_run(case, held=True)` returns True, the case leaves `turning` and enters `starting`, and `claim(case)` fails.
  - Then the stand-in ends, and the test waits for the watch thread before restoring the patches.
- **Proposed marking:** a residual of 68/69, fixed.

## F5: a failing step after a reservation left the case blocked
- **Verified: yes.**
  - `start_run` added `starting` before `load`/`save`, and it was never discarded if they or `Popen` raised.
  - `settle` claimed before its `save`, so a failed save left `HELD` behind.
  - The `Popen` part was already like this before round 1.
- **Change:**
  - `start_run`: everything after `starting.add`, through `Popen`, is in a `try`; on any exception the case is discarded
    from `starting` and the exception re-raised.
  - `settle`: the save is in a `try` that pops the claim on failure.
- **Tests:**
  - With `save` replaced by one that raises `OSError`: "a run whose start fails leaves the case free" (`:111`) and "a settle
    whose save fails releases its claim" (`:117`).
  - Both checks fail on the round-1 code.
- **Proposed marking:** fixed with F4.

## F6 and the notes
- **F6 is A's:** `orchestration_cli_spec.md` §8 should state the 409 of resume and the one-claim rule. For README I added
  the part in my path: the resume row now says "(resume: 409 `run_active` while a run or a front turn has the case)"
  (`README.md:112`).
- **Round-1 report out of date:** `round-1/W.md` still says item 29 is "Open, reassigned to A". A has since added
  `SESSION_KEYS` (`agent/tools/orchestrate.py:155-157`), which `orchestrate_codex.py:26` reads. The marking for 29 is A's
  (AU2 audits it).
- **Shadowed name, not changed:** in `send_message` the local `words` shadows the module `words`. No module use is inside
  that function. A rename would break quotes of the graph in A's block too (`orch.case().client_said(case_id, words)`),
  so I left it.
- **Line-number drift** in `round-1/W.md`: those numbers stand as of round 1. The numbers in this report are current.

## Graph rows changed this round
- **Requoted (5):**
  - `sec:README.md#api documents` the two run routes;
  - `documents dir:validation/`;
  - the two `documents cmd:validation/program_results.py`.
- **Added (3):** `sec:AGENTS.md#checks documents cmd:optimization/tools/test_check.py`, `cmd:agent/tools/test_codex.py`
  and `cmd:export/test_export.py`.
- **Cut edges waiting for countersignature:**
  - R: `test_check`, `dir:validation/`, `program_results` ×2;
  - A: `test_codex`;
  - L: `test_export`.

## A-33 (AU2, the server.py part): the Claude front turn was not bound to its case
- **Verified: yes.**
  - `ClaudeTurn.__init__` started the session with `orch.claude_env("front")`, so `TAX_NODE` and `TAX_CASE` were empty.
  - `agent/tools/access.py` `other_case` binds a session to one case only when `TAX_CASE` is set (`:61-63`), so a web
    front turn on the Claude path could read other cases.
  - The orchestrator passes `claude_env(agent, label, case_id)` (`orchestrate.py:290`). The Codex path passes `--case` and
    `--node` for every role (`codex_adapter.py:131`).
- **Change** (`apps/api/server.py:263`): `env=orch.claude_env("front", label, case_id)`. The signature of `claude_env` is
  unchanged (`agent, node="", case_id=""`, `orchestrate.py:160`), so A needs to do nothing for my site.
  - The label (`front`, `front-relay`, `front-card`, …) goes to `TAX_NODE`, as the orchestrator passes its labels.
  - `access.node_of` maps every `front*` label to `front` (`:42-46`).
- **Test:** check "a Claude front turn is started bound to its case" (`test_server.py`, `claude_session`).
  - `orch.claude_env`, `claude_bin`, `qwen_key` and `subprocess` are stand-ins, so no key is read and no process starts.
  - The test runs in the temporary folder.
  - It fails on the old line, which gave node "" and case "".
  - 19 checks, all pass.
- **Graph:**
  - W row 692 (`ClaudeTurn.__init__ invokes ext:claude-code-cli`) requoted. W: 0 errors, 0 to sign.
  - **A's rows break:** `sysgraph/blocks/A/edges.jsonl` rows 1481, 1484, 1487, 1490, 1493 and 1496 (`env:ANTHROPIC_* configures
    agent:front`) quote the old `server.py` line.
    - A should requote them to `self.proc = subprocess.Popen(cmd, cwd=str(ROOT), env=orch.claude_env("front", label, case_id), stdin=subprocess.PIPE`.
    - A changes `orchestrate.py:1044` at the same time, which its own quotes also cite.
- **Proposed marking:** the `server.py` part of 33 fixed. The rest of 33 is A's.

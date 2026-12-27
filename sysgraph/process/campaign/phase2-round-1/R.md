# Campaign phase 2, round 1, worker R

The supervisor named no folder for phase-2 reports. This one is `phase2-round-1/`; move it if another name is chosen.

## 1. Graph rows

- **The three new READMEs.** `blocks/R/file_attrs.jsonl` gains three rows, each with role `doc` and generated false: `rule/README.md`, `optimization/README.md` and `validation/README.md`. Before this, the check showed G2 `attrs.missing` for all three.
- **`edges.jsonl:834`** (the conventions sections of the optimization and rule MCP specs mirror each other). Evidence 1 is requoted to N1's heading "## 3. Conventions (shared by the services of the four MCP specs)", at `optimization_mcp_spec.md:39` and `rule_mcp_spec.md:36`. The note now records the rewording.
- **`edges.jsonl:946`** (`optimize.py` TERMS mirrors spec §0). Evidence 4 is requoted to the corrected Terms sentence (item 3 below). The note's line for `Optimizer.brief` is corrected: it is `optimize.py:1602`, not 1578.
- **`countersign.jsonl:334, 335`** (A's edges: case spec §7 mirrors the optimization and rule MCP §3). The signatures `008f5a8e7f20` and `9d3a86ddbce9` are still current: A's edge evidence quotes the tools bullet, not the heading. Only my own row's evidence quoted the old heading. I requoted it and noted the change in the reason.
  - If A later requotes those edges, the signatures change and I sign again.
  - A is not done: block A shows 7 errors and 13 to sign in the last check.
- **Countersignatures waiting for R** (`build.py --check --block R --cut`): ten were stale. `query.py cut --block R` listed none, because a stale signature does not count there. I opened the evidence of each and re-signed it in place, with the new signature, the lines and the quotes:
  - W's eight edges `conv:specs-english-master --governs--> <the eight rule/optimization specs>` (rows 32-39). Their evidence is now `AGENTS.md:56`, which also names `sysgraph/`; all eight files are tracked.
  - L's two edges `sec:database/database_mcp_spec.en.md#3 --mirrors--> sec:optimization/optimization_mcp_spec.md#3` and `--> sec:rule/rule_mcp_spec.md#3` (rows 207, 208). The heading is the same in all three specs (library line 34, optimization line 39, rule line 36), and so is the tools bullet (library 41, optimization 47, rule 44).
- **A's renaming of `test_case_server.py` (`main` → `checks`, `def checks` at line 56).** It left four rows of mine pointing at edges that no longer exist (rows 294-297, G7 `sign.gone`) and four new edges waiting for me. I opened the test and re-signed the rows in place under the new edge names and signatures:
  - `checks --mirrors-->` `brief.json` (test line 118 against `optimize.py:2652, 2667, 2674, 2511`), `ranking.json` (line 163 against `:2483`) and `version.json` (line 162 against `:2514`);
  - `checks --reads--> optimization/examples/case001.json` (line 91).
- **Result.** At the last check, `build.py --check --block R --candidates --stale --cut` gives R 0 in every column. Overall: errors 0, and one uncountersigned edge, which belongs to another block.

## 2. The three READMEs against their folders

I compared each with `git ls-files` and the files it names.

- **`rule/README.md`** is correct:
  - The tables and their headers match.
  - The variable kinds `client_fact`, `structure` and `derived` match `rule/variable.csv`.
  - `STATUS.md` is written by `build.py` (`:396`).
  - The tools match `rule/tools/` (8 files).
  - The two checks are the commands of `AGENTS.md`.
- **`optimization/README.md`** had one fix:
  - The `products/` row said the folder holds "the products of command-line runs". `optimize.py run --out` writes wherever it is pointed; the docstring example `products/<case>/` is relative to the working folder. Only the golden tests write there by default: `check.py:494,496` writes `test-<test_id>/` under `optimization/products`. The row now says so.
  - The rest is correct. That covers the tables, `examples/` (case001 built from `case_end2end/facts.json`, `case001.json:3`), the 9 tools as their docstrings describe them, and products under `cases/<case_id>/intake/products/<run_id>/` (`optimization/tools/mcp_server.py:148`).
- **`validation/README.md`** is correct:
  - The four files match the folder.
  - `program_results.py` requires `--commit` (`:47`); `--figures` needs `--figures-source` (`:51`).
  - Cases 2 to 4 are the three example inputs it names (`:6-7`, `:28`, `:63`).
  - Item 7 is in `临时方向.md:48`.

## 3. The Terms table claim

**Verified.** `optimize.py:78-84` TERMS holds six keys. Two differ from the spec's table: `point` where the spec says "judgment point", and "worst case" written as "the all_unfavourable scenario". There is no `plan`. `brief.json` carries the dict as is (`:1602`). The spec's sentence "the `terms` of `brief.json` is the same list" (`optimization_layer_spec.md:24`) was therefore wrong.

**Change.** TERMS is unchanged. The sentence in both languages now says that the `terms` of `brief.json` (`TERMS` in `optimize.py`) carry the first six words in the products' own wording (the key `point`, "the all_unfavourable scenario"), and that `plan` is left out as a report-layer word.

## 4. "adverse"

- **`optimize.py:1363` comment: left.** The run_id hashes the bytes of `optimize.py` (`optimization/tools/mcp_server.py:142-147`: `raw + code`, where code is `optimize.py`, `rule.csv` and `param.csv` read as bytes). `version.json`'s `engine_sha256` does the same (`optimize.py:2406`). A comment edit would give every later run a new run_id and engine hash, for no change in output. Recorded here; the supervisor's instruction was to leave it in that case.
- **`validation/build_hand_calculation.py:219`: changed and rebuilt.** The section title is now "This dividend, and the case against the client"; the section shows beneficial ownership denied, that is the answer against the client. I rebuilt the workbook with `python validation/build_hand_calculation.py`. Comparing the cells of all sheets with openpyxl against a copy of the old workbook shows one difference, sheet "JP-SG dividend", cell B64: the title. The rebuild is cheap, deterministic in content, and keeps the workbook equal to its generator, so it was worth doing. As before, the workbook needs a recalculation on opening (README).

## 5. `eval_cn-hk_bo_yes_ppt_no.txt` and `eval_cn-hk_safe_harbour_parent.txt` are identical

**Method.** I ran `rule/tools/eval.py --flow cn hk company --date 2026-04-30` with:
- `--facts`: the payment and payee facts of `case_end2end/facts.json` flattened, payer facts prefixed with `payer.`;
- `--answers gaar=no;substance=no;fsie_mpr=no` plus each variant, as `case_end2end/README.md` (Regenerating, and the 2026-10-31 second addition) describes.

**Results.**
- `bo=yes;ppt=no` and `parent_bo=yes;ppt=no` give byte-identical outputs today as well (`diff` empty).
- That is legally expected. `cn-hk.outbound_wht.cap_5` holds on either route: the Hong Kong company is the beneficial owner, or the parent route of Announcement 2018 No. 9, item 3, applies (D-cn-5; the README's 2026-10-31 addition says 5% "has two routes"). The text output lists a condition only as `T`, not which answered predicate made it true. Everything else is the same.
- The identity also shows the parent file was made with `ppt=no`: with ppt unanswered the anti_abuse cell would read `U`.

**For W (owner of `case_end2end/`): the expected files are stale against the present rule layer.** None of the regenerated outputs matches its stored file. The differences:
- the outbound cell now also cites `cn.sta.2009-81#i3` and decision `D-cn-8`, and asks `MISSING:owner_safe_harbour` when nothing answers it (the optimizer derives that fact; `facts.json` does not carry it);
- the Hong Kong final cell's floor is `hk.final.cit`, pending on `amount_payee_ccy` and `other_taxable_income`, where the files have `cit_lower_tier` pending on `assessable_profits`;
- the files end with one more blank line.

The README itself says to rerun after a change to the rule layer. I changed no law content and no file under `case_end2end/`.

## Checks run

- `blocks/R/NOTES.md`: the file-role count is now 55.

- `python validation/build_hand_calculation.py`: wrote the workbook; one cell differs, the title.
- The `eval.py` runs above. Their outputs were written to scratch and deleted.
- `build.py --check --block R --candidates --stale --cut`: R 0 in every column.

Not run:
- The rule build: no rule table or rule tool changed (`rule/README.md` is new prose).
- The optimizer tests: only the spec prose and the README changed, and `optimize.py` is untouched.

Nothing is committed.

## Addendum: W's regenerated `case_end2end/expected/`, 19 countersignatures

- **Verified.** I ran the commands of `case_end2end/README.md` lines 53-64 from the repository root (`tax_db=folder`), writing to a scratch folder. All nine files of `expected/` came out identical to the stored ones once CRLF is normalised: the five cn→hk evaluations, the JSON, `judgment_points_cn-hk.json`, the trace and the two alternatives. Windows stdout writes CRLF; the stored files are LF.
- **Signed.** I re-signed the 19 stale rows of `blocks/R/countersign.jsonl` in place, each with its new sig, the evidence lines and the reason:
  - 8 `eval.py`/`trace.py --generates--> expected/*`;
  - 8 `expected/* --expects--> eval.py/trace.py`;
  - `facts.json --expects--> eval.py`: line 52, floor 5 and ceiling 10, matching `eval_cn-hk_as_is.txt:11`;
  - the 2 `README#regenerating --documents-->` rows.
- **Graph checks.**
  - `build.py --check --block R --candidates --stale --cut`: R 0 in every column.
  - `build.py --check` (whole graph), summary line: `nodes=5575 edges=26167 errors=0 warnings=0 open_candidates=0 uncountersigned=0 unverified=0`.

## Addendum 2: the 11 goals-related cut edges (2026-12-27)

W edited goals.en.md / 目标.md for the owner decisions. `build.py --check --block R --cut` listed 11 stale W edges (countersign rows 30, 79, 150, 151, 152, 160, 163-167). Each was re-checked against the files and re-signed in place with the new sig and current line numbers (some reasons cited old lines, e.g. optimize.py 568 is now 586).

Claims checked against rule/ and optimization/:
- goals.en.md:83, 11 jurisdictions: rule/rule.csv has rules for ae, cn, hk, id, in, jp, kr, my, sg, th, vn; rule/STATUS.md lines 19-29 list the same 11. True. "since 2026-11-10" for the six later ones: not verified from git (the earliest commit adding vn.final / kr.final rules is 9b13f82, 2026-11-15; the work date may precede the commit).
- goals.en.md:84, relocation: relocate.py:1 (§4.11, 2026-12-19); company exit only through a `<jur>|company|exit` rule, else `company_exit_not_covered` (relocate.py:244-247); the only such rule is cn.exit.company.liquidation (rule.csv:454), D-cn-11 at rule/decision.csv:206; each other company jurisdiction of the graph tried as seat, filtered by `to` (relocate.py:277-280); basis "tax per 100 of pre-tax profit" (relocate.py:240); individual exit rules exist for Japan (rule.csv:203-204) and Korea (453). True. Commit 4a0cdfd is dated 2026-12-20. The "still to collect" list (SG s43(6), pioneer, Mainland 15%, UAE free zone): not verified.
- goals.en.md:85, exit tax: jp.exit.deemed_transfer cites jp.ita#60-2.1 and #60-2.5 (rule.csv:203); kr.exit.departure at rule.csv:453. True. The absence list names cn/hk/sg/th only; database/decision.csv also has individual-exit absence records for ae, in, my, vn, id. Incomplete, not untrue.
- goals.en.md:45 and :58 (only the spelling and principle 8 changed): still true against check.py:7, :190-196, optimize.py:533, :586, :866, spec §4.8 (line 308), rule/tools/eval.py:2-3.
- 目标.md rows 82-83 say the same as goals.en.md:84-85.

Nothing untrue found. `build.py --check`: R 0 in every column; whole graph errors=0 warnings=0 uncountersigned=0 (hash 5c16acd9551b4787). Not committed.

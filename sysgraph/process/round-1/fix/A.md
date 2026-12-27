> **Historical record.** A working paper of the system graph's construction, round 1, phase 4 (fixes) and the fixes
> after the audit of round 1: "Builder A, round 1, phase 4, step 4a (FIX): report". It records the state of the graph
> and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Builder A, round 1, phase 4, step 4a (FIX): report

Builder A (the agent block), the builder who took the block over in phase 3. Read: `fix/BRIEF-4.md` (everyone and
"A"), `review/RULINGS-3.md` (S115 to S126) whole, the findings addressed to A (`review/T_on_A.jsonl` T-R1-01,
`review/R_on_A.jsonl` R-R1-01 and R-R1-02), and my own `review/A.md`. I re-verified each item in the originals before
I fixed it (charter §8). Disputed: none. Log: `process/round-1/fix/A.jsonl`, 6 lines.

Changed: `sysgraph/blocks/A/edges.jsonl` (1,907 rows before, 1,944 after: 2 removed, 39 added, 4 moved, 2 notes changed)
and `sysgraph/blocks/A/NOTES.md` (counts, the meaning of `exposes` by S115, the state line; still 60 lines). Nothing
outside `sysgraph/` changed and nothing was signed. The edits were made by one script that reads each evidence line
in the file before writing (scratch, deleted).

## Items

| Item | Re-verified in the original | What changed |
|---|---|---|
| S126, W's two disputes | `agent/orchestration_cli_spec.md:360` (§9.12a, "The host refuses client messages while a run is active (409)") replaces :302 (§9.7) and :339 (§9.10 item 3); `apps/api/server.py:769-770` | Removed `#9.7 --specifies--> server.py::send_message` and `#9.10 --specifies--> server.py::relay`. Siblings checked: the one other edge of these sections, `#9.10 --specifies--> optimize.py::diff`, rests on item 1, which no row of §9.12a replaces, and `diff` aligns by signature (`optimize.py:2745-2760`): it stands |
| S126, R's four disputes | `agent/tools/read_index.py:187-193` (`product_files` returns the list), :200 (`fp = fingerprint(product_files(pd))`), :165 (`st = p.stat()`) | The `reads` onto `branches.json`, `gap.json`, `variants.json`, `version.json` of `intake/products/<run>/` now start at `build_products`. First evidence: line 200; note: clause 1, size and mtime only. `product_files` holds no edge now |
| T-R1-01 (S115) | An ast scan of `build_server`: 25 nested wrappers under `@s.tool` in `case_server.py` (lines 1686-1832), 8 in `read_server.py` (23-84). Each declares the tool's name, parameters and docstring, and calls the `Case` or `Reader` method itself | Added 33 `exposes` from the two `build_server` functions. Evidence: the wrapper's `def` line. The 33 edges from the methods stay, by S115 (2) |
| T-R1-01, siblings | `doc_parse.py:199-203`, `reasons.py:352-355`, `make_codex.py:34-35`: each declares its command line in the module's `__main__` block (the file node). They were written only from the function that block calls | Added 3 `file --exposes--> cmd`. Unchanged and true by S115: `law_index.py` and `test_codex.py`, already from the file; every other command, already from the `main` that parses it; `codex_files.py:95` registers methods by name (bare registration, edges from `Files.<m>` alone); the 8 flow nodes (S115) |
| R-R1-01 | `read_index.py:471-480`: `report_sources` only tests `p.exists()` | The notes of its two `reads` now say: clause 1, existence only; `build_case` reads the rows (its own two edges) |
| R-R1-02 | `render_pdf.py:374` copies the PDF to `out`; :381 hands it to `layout` (which opens it, :294); :383 hands it to `previews` (which opens it, :339) | Added `render_pdf.py::main --reads--> pat:cases/<case>/report/<run>/briefing.pdf`, clause 1, at the body that hands the path to helpers taking it as a parameter. This is how the block reads `build_products`/`fingerprint` (S126) and how S118 places such an edge. No pattern for the preview PNGs: no caller passes `--preview` |
| Own report (the start marker) | `make_codex.py:13` types `[[START_RUN]]`; `apps/api/server.py:47` (`START`) and `orchestrate_codex.py:92` test the same literal | Added `make_codex.py --mirrors--> apps/api/server.py` (cut: W signs in 4b) and `--mirrors--> orchestrate_codex.py`, `what` = the start marker. W already holds `server.py --mirrors--> orchestrate_codex.py` |

## Counts and check

`python sysgraph/tools/build.py --check --block A`: block A errors 0, warnings 0, open candidates 0, unverified 0,
`cut_to_sign` 2. The full `--check` printed
`nodes=5457 edges=24906 errors=0 warnings=6 open_candidates=0 uncountersigned=7 unverified=0 hash=ba05c8835b052fff`
on the sources as they stood at my end (the other blocks were still at work). The 6 warnings are `sign.gone` on the
rows of R (4) and W (2) for the six edges I removed or moved. Those rows can go: it is their owners' files, and I did
not touch them. Cut edges for step 4b:
- A signs W's two new edges from A-R1-01 and A-R1-02: `ClaudeTurn.outcome --reads--> .../<id>-<node>.jsonl` and
  `case_end2end/facts.json --expects--> intake/sources.json`.
- R signs the four moved `build_products` reads.
- W signs `make_codex.py --mirrors--> server.py`.

## Not done, rulings

Nothing addressed to A is left undone. I think none of set 8 is wrong. One reading of S115 to state: I took its point (2)
as allowed, not required: I added the declaring code where it was missing, and did not add an edge from every function
that a command's `main` calls itself.

## Step 4b

Read: `fix/BRIEF-4b.md` and S127 (`review/RULINGS-3.md`), which settles my reading of S115 (2): it meets the ruling,
nothing to change. Log: 4 more lines in `fix/A.jsonl`.

- **`edge.redundant`**: deleted 39 curated `calls` rows (`edges.jsonl` 1,944 -> 1,905). For each I opened the code at
  the place the warning names and checked that it is the call the row stated: same source, type and target (22 in
  `case_server.py` through `panel_mod`, `form()`, `sections`; 17 in `orchestrate.py` through `imp()`, `secs()`,
  `sections`, and `Remote().meta()`). Every deleted row had only `dynamic=yes`; none had `when`, so none stood for a
  test's stand-in.
- **Signed** W's two new cut edges `confirm` after re-opening both sides (A-R1-01 `ClaudeTurn.outcome --reads-->` the
  stream file; A-R1-02 `case_end2end/facts.json --expects--> intake/sources.json`).
- **`sign.gone`**: deleted my signature row 35 (`card_turn --calls--> card_figures`). W deleted its curated row and the
  call is now a mechanical edge.
- **S117**: two `dismissed.jsonl` rows, `cite:agent/tools/textutil.py:3:§4` and `:§6`. The line cites the
  "round-I synthesis", a note of the archived knowledge layer that is not in the repository (`git ls-files archive`
  gives nothing). It is not a spec: the file's spec is cited on line 1 (`agent/retrieval_spec.md §4.1`) and resolves.

`build.py --check --block A`: errors 0, warnings 0, open candidates 0, `to_sign` 0, `own_disputed` 0, unverified 0. The
full line at my end: `nodes=5521 edges=25177 errors=0 warnings=6 open_candidates=0 uncountersigned=0 unverified=0
hash=9092a0a4e80f5caa`. The 6 warnings are block L's.

## After the audit

Read: `fix/BRIEF-AUDIT-FIX.md` (common part and "A") and AC-R1-04 in `audit/AC.jsonl`. Log: 1 more line in `fix/A.jsonl`.

**AC-R1-04, re-verified, fixed.** `agent/analysis_agent_spec.md:25` repeats `agent/orchestration_cli_spec.md:477` (§17)
in the same words: the program writes the basis, Parts 2 to 6, the tables, the flowchart and Appendix B (`panel.py`).
`:41` repeats the render step of `:446` (§15, `report_form.client_text`, then `render_pdf`). The graph had no `mirrors`
edge for either. Added `sec:...analysis_agent_spec.md#3 --mirrors--> sec:...orchestration_cli_spec.md#17` and
`--> #15`. Each edge has `what`, both lines as evidence, and a note.

**Siblings: how I looked.**
- I scanned for word 7-grams shared between each line of the hand-written agent specs (`agent/*_spec.md` without the
  translations and the polish spec, plus `agent/orchestration_cli_spec.md`) and every other tracked English `.md`.
  Excluded from the scan: the generated `.claude/agents/`, `.codex/agents/` and the law texts. Each line was keyed to
  its section by the graph's `sec` nodes.
- I read every section pair with at least 6 shared 7-grams on one line pair (62 pairs), line by line.
- A pair counts as a restatement when one section states a rule or a fact about the system that another section
  states (in shared wording: at least one run of seven words in common, rarely the whole line), and nothing keeps the two in step but hand. Each such pair got one edge, from the restating
  section to the one it restates. Where the three agent specs run parallel, the edge goes from the analysis and review
  specs to the front spec: the front spec's round definition says it is "shared by the four specifications"
  (`front_agent_spec.md:9`).
- The scan finds only restatements in the same words; one reworded is not found by it.

**Added (30 siblings + the hand-made copy of `.mcp.json`):**
- Rules of another spec, restated in an agent spec:
  - analysis §3 → case spec "Change 2026-11-12" (render step, `:41` / `:193`)
  - review §3 → orchestration §17 (`:60` / `:477`)
  - review §3 → orchestration §2 (the RETURN line, `:29` / `:46`)
  - front §3 → case spec §3 (prompt.md from the web chat, `:44` / `:60`)
  - analysis §3 → `goals.en.md` §4.2 (item 7a, the group's own conduct, `:63` / `:54`; **cut, W signs**)
  - front §3 → optimization layer spec §4.7a (the four conduct facts, `:41` / `:297`; **cut, R signs**)
- Restatements between the specs of this block:
  - case spec "Change 2026-11-06" → orchestration §13 (`:184` / `:422`)
  - case spec "Change 2026-11-12" → orchestration §15 (`:193` / `:446`)
  - orchestration §2 → case spec §4 (`round_new`'s condition, `:87` / `:112`)
  - orchestration §14 → `.codex/README.md` opening section (the default executor, `:435` / `:3`)
  - orchestration §16 → `.codex/README.md` "Sessions…" (the fallback, `:461` / `:141`)
- The rule shared by the four MCP specs:
  - case spec §7 → `database_mcp_spec.en.md` §3, `rule_mcp_spec.md` §3, `optimization_mcp_spec.md` §3 (tools of one
    name prefixed by the host, `:147` / `:41`, `:44`, `:47`; **cut: L 1, R 2**). L and R already mirror their three
    §3 sections to one another.
- Parallel sections of the three agent specs (analysis and review → front):
  - the title section (round definition)
  - §1 (the system in one sentence)
  - §4 (tools and permissions)
  - §4a (working papers)
  - §6a/§6b (bug reports)
  - the prompt sections §8/§7 (opening, bug item, working-paper discipline, web rule)
- The bug sections also restate the case service's rule (write-only, `bug_append` merges a repeat):
  front §6a, analysis §6a and review §6b → case spec "Change 2026-11-12" (`:192`).
- case spec §7 → `file:.mcp.json`: the spec copies the server entries by hand (`:158` / `.mcp.json:23`).

**Read and not added, with the reason:**
- The **Language** paragraphs and the "English version is the master" lines of every spec: covered by `conv` nodes
  (`conv:agent-specs-english-master`, `conv:agent-layer-writes-english-quotes-original`), which mirror W's house rules.
- The jurisdiction lists (front §1 and the others against `goals.en.md` §3): covered by the existing file-level
  `mirrors` onto `database/jurisdiction.csv`.
- The headers "One of four MCP services": a list of the sibling documents, not a rule.
- The review prompt's `write_review` instruction (`review_agent_spec.md:204`) against case spec `:182`: a call of
  the tool by its contract, not a restated rule.
- `retrieval_spec.md:160` against `database_mcp_spec.en.md:19`: the retrieval's own expansion, naming `find` as a
  parallel.
- `case_mcp_spec.md:146` against `optimization_mcp_spec.md:57`: different statements; the latter cites "case
  specification §7".
- Restatements inside one file (each prompt against its own §1 and §6a): not across documents.
- `agent/polish_agent_spec.md`: superseded on 2026-11-06 and "kept as history" (its line 3), so nothing is kept in
  step with it.

**Check.** `build.py --check --block A`: errors 0, warnings 0, open candidates 0, own_disputed 0, unverified 0, to_sign 7.
The 7 are W's new `realised_by` edges onto A's nodes, for the signing step. Full line at my end:
`nodes=5524 edges=25243 errors=0 warnings=0 open_candidates=0 uncountersigned=18 unverified=0 hash=49e287450c87ddd7`.
`edges.jsonl` now has 1,937 rows (1,905 + 32).

## Signing after the audit

The 7 cut edges W added onto A's nodes, all `realised_by`, all signed `confirm` after opening the requirement's line
and my side:
- `goals.en.md` 4-1 → `sections.py` (the favourable branch's figure per structure, :369)
- 4-15 → analysis §8 (:150, the report language from handoff.md)
- 4-5 → front §3 (:38)
- 4-7a → `sections.py` (both conduct rows, :456-476)
- 4-7a → front §3 (:41)
- `临时方向.md` 做法-4 → `render_pdf.py` (the flow block, :1-14)
- 做法-4 → `sections.py` (`flow_spec`, :256-262)

Disputed: none. Log: 1 line in `fix/A.jsonl`.

## Correction of the notes (after R's remark)

R noted, and the supervisor confirmed by comparing quotes, that the notes of the 31 new `mirrors` (rows 1906-1936) said
"in the same words" where the wording differs. I re-read each pair with a word diff:
- **Word for word:** only 1931 and 1932 (the system in one sentence).
- **Same quotes, different lines:** 1922 and 1923. The quoted pieces are the same; the lines differ later (an added
  phrase, a left-out clause, the file named).
- **Mostly the same:** 1917 to 1919 are the same up to "so they do not clash;".
- **Reworded:** the others restate the rule in other words, with shared runs.

Each note now says what holds: "restates the rule of <file>:<line>", with the shared run quoted, or "the same words up
to/but for …". Rows 1924 to 1926 point to where the rule stands on the quoted line, since the quoted piece is the line's
opening. The rereading also found a divergence in the system: `agent/analysis_agent_spec.md:41` puts the flowchart on the
summary page at the top, `agent/orchestration_cli_spec.md:446` (§15) at the end of Part 1. Row 1907 notes it; this is
what the edge is for.

Only notes changed. `sig` covers the ends, the type and the evidence, not the note, so no signature went stale. The
build agrees: `uncountersigned=0`. My method line above now says "shared wording" in place of "in the same words".

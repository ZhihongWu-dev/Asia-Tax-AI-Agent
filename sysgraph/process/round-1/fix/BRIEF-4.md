> **Historical record.** A working paper of the system graph's construction, round 1, phase 4 (fixes) and the fixes
> after the audit of round 1: "Phase 4 of round 1 (FIX), step 4a: the supervisor's brief (2026-12-25)". It records the
> state of the graph and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Phase 4 of round 1 (FIX), step 4a: the supervisor's brief (2026-12-25)

Phase 3 is closed. Seventeen findings were filed and six cut edges disputed; the supervisor ruled on what the reports
asked (`process/round-1/review/RULINGS-3.md`, S115 to S126: read it whole, it is short). The snapshot in
`sysgraph/out/` is the boundary build:

```
nodes=5456 edges=24910 errors=0 warnings=0 open_candidates=0 uncountersigned=6 unverified=0 hash=7c5575fcf3e8c74d
```

The schema changed at the boundary in one row: `contains` may end on `req` (S123).

Phase 4 has two steps. **Step 4a, now**: every block resolves what is addressed to it and changes its own sources;
T changes the tools and writes the spec. **Step 4b, after the supervisor's next build**: every block signs the cut
edges that became new or stale in 4a. Do not sign anything in 4a: the edges are still moving.

## For everyone

1. For each item addressed to your block: re-verify it first from the originals (charter §8, "Fix"; supreme rule two),
   then fix it, or dispute it with your evidence if the original does not bear it out. A ruling of set 8 is not
   disputed here; if you think one is wrong, say so in your report and apply it meanwhile.
2. Log every item in `process/round-1/fix/<you>.jsonl`, one line each:
   `{"finding": <id or ruling>, "action": "fixed"|"disputed", "what": ..., "ev": [...]}`.
3. While you fix a finding, look for its cause: a wrong item found once may have siblings in your block. Fix the
   siblings too and count them in the log line.
4. `python sysgraph/tools/build.py --check --block <you>` must show 0 errors, 0 open candidates and 0 unverified for
   your block when you end. Cut edges to sign are expected (step 4b).
5. Report `process/round-1/fix/<you>.md` (charter §12): each item, what changed, the counts, what you could not do.
   Final message at most 200 words.

Unchanged: charter §11 (the repository outside `sysgraph/` is read-only; the closed files and folders; no git writes);
the opening section of `AGENTS.md` about merging and deploying is not your task; your scratch folder is empty at the
end; never the plain build.

## L

- T-R1-02 (S116): remove the 74 twin `specifies` rows from files; keep line 617 and any file row that states
  something of its own.
- W-R1-01, W-R1-02: the two `mirrors` (re-verify first).
- S118: move the `reads` of `database/viewer/server.py::table` to the functions that name the tables.
- S119: `database/tools/pull.py::fresh` under "Not modelled" in `blocks/L/NOTES.md`, with its lines.
- S117: the two rows for the statute citations of `database/tools/build.py:1456` wait for T's key (step 4b).
- What your report `review/L.md` §4 lists for your own block.

## R

- L-R1-04 (S120, a blocker): remove the eight `reads` of `check.py::run_tests` onto the case patterns; look for other
  edges of block R that point at a case pattern for a file that lies elsewhere.
- L-R1-01 (S119): `fx.py`'s output as a pattern with `writes` from `main` and from the `cmd` node; `savings_map.py` and
  `lever_audit.py` under "Not modelled" in `blocks/R/NOTES.md`, with lines.
- S115: on each of the 14 targets with three or more `exposes` (list in `RULINGS-3.md`, S115), keep the declaring
  function and the functions the wrapper or `main` calls itself; remove the edges from functions further down.
- What your report `review/R.md` "My own block" lists.

## A

- S126: remove the two `specifies` of §9.7 and §9.10; move the four `reads` of `read_index.py::product_files` to
  `build_products`.
- T-R1-01 (S115): `exposes` from `agent/tools/case_server.py::build_server` onto its 25 tools and from
  `agent/tools/read_server.py::build_server` onto its 8, evidence the `def` line of each wrapper.
- R-R1-01: the notes of the two `report_sources` edges (existence test only). R-R1-02: the reads of `briefing.pdf` in
  `render_pdf.py` (clause 1).
- The `mirrors` from `agent/tools/make_codex.py` (the start marker), from your report.

## W

- A-R1-01: `ClaudeTurn.outcome --reads-->` the stream file. A-R1-02: `case_end2end/facts.json --expects-->`
  `intake/sources.json`. Both become cut edges that A signs in 4b.
- What your report `review/W.md` "Own block" lists.

## T

Tools first, in this order, so that the others' checks keep working: run `selftest.py` after each change and add a
case for each.

1. R-R1-03 (major, S124): `listed(<prefix>, <var>)` links the rule to every parameter `<prefix>_<x>`, `via=listed`.
2. W-R1-04 (S124): a call in a lambda that is a parameter default belongs to that function.
3. S123 / A-R1-04: each `req` hangs under the innermost section of its file whose lines hold its evidence line, else
   under the file.
4. S117 / L-R1-02: the key of a `dismissed.jsonl` row that explains a citation naming no spec; listed apart as
   explained. Write the key form into your notes, and tell L in your report (L writes its two rows in 4b).
5. S125: the column `cut_to_sign` named for what it holds, or split into "to sign" and "own, disputed".
6. A-R1-03, L-R1-03 (S124): follow the forms where the code states the class, else name them under "Not resolved";
   R-R1-04: no self-loops, one sentence.
7. W-R1-03: `sg_out.py::write --writes--> dir:sysgraph/out/` in your sources.

Then the deliverables of phase 4 (charter §6, §8): **the spec** `sysgraph/sysgraph_spec.md` and its translation
`sysgraph_spec.zh.md` (the English is the master; both say the same), and **`MAP.md`** (at most 200 lines, true). The
auditors judge them under G10 and G11; read §9 for what they will try. The spec must give at least:

- what the graph is, its dimensions, node kinds and edge types (from `schema/`), and where each block's sources lie;
- every invocation of the tools, and for each type of management question of charter §9.2 the invocation that answers
  it;
- how a path is asked: `--flow` for a chain through calls, flows, tools and writer → artefact → reader; `--carry` where
  content comes back by a return (a callee that reads and returns); stations for a leg, which are symbols and
  artefacts, not `cmd` nodes. (The supervisor tried the seven paths of charter §9.1 on the 2b snapshot: every leg held
  once asked so; asked with `--flow` across a return, the walk detours through the cores.)
- the maintenance procedure: what to do after a change of code, of a spec, of a table; how a stale evidence, an
  uncovered file and a new entry point show; who may write what;
- the limits, from your list `## Limits for the spec` in `review/T.md` and the ones set 8 adds (S119 outputs not
  modelled, S122, S124 forms not resolved, no self-loops);
- every number it states printed by the build or given with its definition and source (G11).

Your report: `process/round-1/fix/T.md`.

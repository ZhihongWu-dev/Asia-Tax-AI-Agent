> **Historical record.** A working paper of the system graph's construction, round 1, phase 3 (cross-review and
> countersigning): "Phase 3 of round 1 (CROSS): the supervisor's brief (2026-12-25)". It records the state of the
> graph and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Phase 3 of round 1 (CROSS): the supervisor's brief (2026-12-25)

Step 2b is closed. Every block's sources and the tools stand on amendment 4 of the charter, which holds the rulings
S77 to S114: what the reports of step 2b and of its closing round raised, and two rulings of this boundary on who
reads what in phase 3. Phase 3 is where the five of you check one another. Every edge that crosses a border gets its
second owner, every block is read by another block, and the mechanical layer is read by those who know the code.

The reason for the phase: after it, three auditors who have seen none of this work sample the graph against the
originals (charter §9). One cause with five wrong items fails the audit, and so does a wrong cut edge. What a peer
finds now is fixed in phase 4; what nobody finds costs a round. So the useful review is the one that tries to prove
an edge wrong, and a review that finds nothing says how it looked.

Read the part for everyone and your own part.

## For everyone

Read first, from the files and not from memory:

- `sysgraph/process/CHARTER.md` §7 from "Where a `reads` or `writes` edge sits" to the end of the section. It was
  rewritten at this boundary (four numbered clauses and the paragraphs after them). It is the text you sign and review
  by; the rulings you were sent during step 2b are in it, together with those sent to the other blocks, which you may
  not have seen.
- Charter §4.1 (the folder rule, the code-file rule), §5 (cut edges and signatures), §8 (the protocol of this phase and
  the forms of its files), §9 (when an edge is wrong; severities), §11.
- `sysgraph/blocks/T/NOTES.md`, "Countersigning" and the lines on the `cut` and `sample` queries.

The snapshot in `sysgraph/out/` is the supervisor's full build at this boundary, twice the same; `selftest.py` gave
493 cases, 0 failed, none passed over:

```
nodes=5448 edges=24884 errors=0 warnings=0 open_candidates=0 uncountersigned=868 unverified=0 hash=ca8d9b42f0667023
```

Everything you sign or review is on this snapshot. Do not change your own sources in this phase: an edge that
changes loses its signatures, and the samples below are drawn from the snapshot. What you find wrong in your own block
while you work goes into your report, and you fix it in phase 4 together with the findings of the others. (T's standing
duty S70 is the one exception, see T's part.)

Unchanged: the two supreme rules; charter §11 (the repository outside `sysgraph/` is read-only; the closed files and
folders; no git writes); the opening section of `AGENTS.md` about merging and deploying is not your task; you write
only `sysgraph/blocks/<you>/countersign.jsonl`, your findings files and your report under
`sysgraph/process/round-1/review/`; `build.py --check --block <you>` or `--out` into your scratch folder, never the
plain build; Python with `PYTHONDONTWRITEBYTECODE=1`; your scratch folder is empty when you end.

The parts the owner no longer maintains (`schema/scope.csv`: cloud deployment, accounts) stay in the graph. Their
edges are signed and reviewed like any other, since the graph must be true about them too. A defect of that code or of
those documents is not a finding.

### (a) Countersign

`python sysgraph/tools/query.py cut --block <you> --jsonl` prints the cut edges that touch your nodes and lack your
signature, as rows to fill in; without `--jsonl` it prints each with its evidence. For each edge open the evidence
the writer gave, and open your side: the node of yours the edge starts from or ends on (its code, its section, its
row, its definition). Then one row in `blocks/<you>/countersign.jsonl`, written with a JSON library:

- `confirm` when the ends, the type and the direction follow from the evidence read in context (charter §9), and, for
  `reads` and `writes`, the edge sits where §7 puts it. The reason says what you opened and saw.
- `dispute` with the reason and your evidence (`ev`) when they do not. A dispute is the normal outcome for an edge
  that is not right: the writer fixes it in phase 4 and you sign the new edge then. Do not confirm an edge with a
  reservation in the reason.

You sign for what you verified. A check by program counts when the program checks the right thing (the tool is
registered under that name in your server, the quote names your file); then the reason says what was checked and
how, and you still open by hand a sample of each kind you checked by program and say how many. Group your edges by
writer and type first, settle what makes an edge of that kind true, then go through the rows. Never sign by the look
of an id. Seven edges need two blocks (six L and W, one A and W): each signs in its own file.

A wrong cut edge is a major finding in the audit (charter §9), and it carries your signature.

### (b) Ring review

The ring: L reads R, R reads A, A reads W, W reads L; W also reads block T (S77). Five things, in this order:

1. `python sysgraph/tools/query.py sample --block <B> --source curated --n 30 --seed 3101`. Verify each sampled edge
   against its evidence, read in context: the ends, the type, the direction, and whether the evidence bears on it.
2. The first ten rows of `sysgraph/process/round-1/review/S52-<B>.tsv`: that block's curated `reads` and `writes` that
   a callee of the same symbol holds too (the supervisor's list from the snapshot, in an order fixed by a seed; an
   upper bound, the symbol may access the artefact itself). For each, decide from the code which of the four clauses
   of §7 the symbol's own body fulfils. An edge at a caller that only triggers is wrong; an edge that is right says
   which clause in its note when it is not the first.
3. `sample --block <B> --what dismissals --n 10 --seed 3103` and `sample --block <B> --what roles --n 10 --seed 3103`
   (all of them where the block has fewer). A dismissal is sound when its reason is true by the code and is a reason
   for no edge; a role is right by `schema/roles.csv`.
4. Five files of that block that you choose yourself, code and specs first; say why these. Read each to the end, list
   the relations of charter §7 that are visible in it, and ask the graph (`query.py brief`, `neighbors`) which of them
   it lacks. An edge that sits at the callee is not missing at the caller.
5. Every curated `calls` edge you meet in 1 to 4: a call through a function that is handed over is written from the
   function that hands it over, not from the helper that calls whatever it is given (S93, charter §7).

Findings go to `process/round-1/review/<you>_on_<owner>.jsonl`, one per line, in the form of charter §8, each with
the condition you verified (path, line, verbatim quote) and a severity by charter §9. A wrong edge, a missing
relation of §7, an unsound dismissal and a wrong role are findings; a matter of taste is not. When five or more items
share one cause, say so in the finding and list them: that is the kind the audit cannot forgive.

### (c) Mechanical review

1. `python sysgraph/tools/query.py sample --block <you> --source mech --n 20 --seed 3102`: open the place the
   extractor recorded for each edge and judge it.
2. The first 20 rows of `process/round-1/review/BYNAME-<you>.tsv`, all rows where the list is shorter: the mechanical
   `calls` of your block that the extractor resolved by name. There it inferred the receiver's class from an
   assignment, an annotation or a return some lines away (`blocks/T/NOTES.md`, the paragraph on `calls`). You know
   your code: is the object at that line an instance of that class, and is the method the one called?
3. What you know the extractor misses or mis-resolves on your turf.

Findings go to `process/round-1/review/<you>_on_T.jsonl`.

The rows of `sysgraph/schema/scope.csv` that bind your nodes belong to this review: is each target only what its rule
names, and is a node of yours missing? Findings go to `<you>_on_S.jsonl`; the supervisor owns them.

### Report

`sysgraph/process/round-1/review/<you>.md`, as charter §12 asks. For (a): the number confirmed and disputed per writer
and type, how each kind was verified (by hand, or by program with what check and the size of the hand sample). For
(b) and (c): per step the items read, the items wrong, the files read, the relations seen and the relations the graph
lacks. Then what you found in your own block, a ruling you think is wrong or unclear, and `## Seen in the system`.
The final message to the supervisor is at most 200 words; the supervisor reads the files.

If you need a ruling to go on, write the question into your report, decide the rest, and say which rows wait.

## L

(a) 230 cut edges: 95 written by W (`governs` 55, `realised_by` 13, `mirrors` 8, and others), 89 by R (`reads` 75),
42 by A (`reads` 21, `offers` 12), 4 by T. (b) You read **R** (`rule/`, `optimization/`, `validation/`): 978 curated
edges; its `S52` list has 164 rows. (c) Block L; `BYNAME-L.tsv` has 12 rows.

## R

(a) 334 cut edges, the largest share: 174 written by A (`reads` 91, `offers` 48, `documents` 17), 147 by W
(`realised_by` 59, `governs` 24, `documents` 14, `expects` 11, `reads` 10, `generates` 9), 8 by L, 5 by T.
(b) You read **A** (`agent/`, `.claude/`, `.codex/`, `.mcp.json`, the case folder patterns): 1,907 curated edges; its
`S52` list has 186 rows. (c) Block R; `BYNAME-R.tsv` has 114 rows.

## A

(a) 215 cut edges: 181 written by W (`governs` 43, `realised_by` 31, `documents` 24, `writes` 22, `reads` 17,
`mirrors` 15), 16 by R, 14 by L, 4 by T. (b) You read **W** (`apps/`, the two end-to-end cases, `ui/`, the root
files): 942 curated edges; its `S52` list has 31 rows. (c) Block A; `BYNAME-A.tsv` has 56 rows.

## W

(a) 96 cut edges: 50 written by A (`mirrors` 23, `specifies` 22), 22 by L (`mirrors` 18), 18 by R (`mirrors` 11),
6 by T. (b) You read **L** (`database/`, `export/`): 947 curated edges; its `S52` list has 39 rows. And you read
block **T** (`sysgraph/`: the tools, the schema tables, the blocks' source files as files; 239 curated edges, 19
dismissals): steps 1 to 3 and 5 as for L (its `S52` list has 11 rows), three tool files of your choice read to the
end for step 4, and for the mechanical layer `sample --block T --source mech --n 20 --seed 3102` and the first 20
rows of `BYNAME-T.tsv` (249 rows: the tools call their own classes this way more than any other block's code does).
Findings on T's curated layer and on its mechanical layer both go to `W_on_T.jsonl`; say in each which layer.
(c) Block W; `BYNAME-W.tsv` has 4 rows.

## T

1. No cut edge written by another block touches a node of block T: you sign nothing. Your 19 cut edges are signed by
   L, R, A and W, and W reads your block (S77).
2. **The systematic review.** Read every block's sources (`blocks/<B>/*.jsonl`) for defects that have one cause and
   many instances: evidence that does not bear on its edge, a type used against its meaning in
   `schema/edge_types.csv`, the same relation written at two levels, a note that states what was not verified, an id
   formed against charter §4.2, a `reads` or `writes` that §7 as amended does not give its holder. Find the pattern by
   program and verify instances with your eyes. Findings go to `process/round-1/review/T_on_<owner>.jsonl`, each with
   the number of instances and at least five of them listed. Three leads from the supervisor, none of them a
   verdict:
   - `review/CLAUSE3.tsv`: 147 callers that hold no `writes` onto an artefact where another caller of the same writer
     does (R 82, A 49, W 13, L 3). Either some hold an edge of a trigger or some lack the edge of clause 3; many are
     right as they are (a caller that passes identifiers only).
   - `review/FOLDER-PRODUCERS.txt`: the 56 producing edges that end on a folder, a pattern or a set, with the members
     inside by whether they have a producer of their own. Charter §4.1 says what such an edge is written for.
   - `exposes`: 68 of its 176 targets have more than one (R 47, L 12, T 8, A 1, W 0). In the two examples per block
     that the supervisor opened, R, L and T write it from the function that registers or dispatches and from the
     function that does the work (`cmd:sysgraph/tools/query.py brief` from `main` and `brief`;
     `mcptool:database/tools/mcp_server.py::absent` from `build_server` and `Library.absent`), A from one. Is each
     the code behind the entry by the meaning of the type, and do the five blocks mean the same by it?
3. `STATUS.md`: the graph metrics and the defects the graph shows, complete for amendment 4.
4. Your notes: `blocks/T/NOTES.md` read once more against the charter as amended (your point 5 of
   `convert/T-2b-close.md`).
5. Your standing duty (S70): four `countersign.jsonl` files appear in this phase. Add their `reads` and `checks` rows
   when they exist; these are new edges of block T and no cut edges. Nothing else of your sources changes.
6. For phase 4, start the list now, in your report under `## Limits for the spec`: the limits the rulings left for
   the spec (S86, S89, S106, S107, the calls resolved by name, a caller that only passes options is not carried to
   what its callee writes, your two limits of S97), each with its ruling and one example.
7. Report as above.

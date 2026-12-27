> **Historical record.** Working papers of the system graph's construction, round 1 (its four phases and its audit),
> written on 2026-12-25 (committed in `77f99c4`, 2026-12-26). They record the state of the graph and the repository on
> that day; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS":
> "Construction of round 1 closed."). Current instead: the graph as the build makes it from the working tree
> (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Round 1 of the system graph's construction

This README carries the history header for the files of this folder that cannot carry one themselves (`.jsonl`, `.tsv`, `.txt`); each Markdown file has its own.

| Folder | What it holds |
|---|---|
| `construct/` | phase 1 (build): each builder's report and T's report of step 1b |
| `convert/` | phase 2 (convert) and step 2b: the builders' reports, the supervisor's brief and rulings (sets 4 to 6), and the supervisor's lists from the boundary snapshot: `S52-<B>.tsv` (the block's curated `reads` and `writes` that a callee holds too, to be placed by ruling S52; `sysgraph/process/LEDGER.md`, S52 and S114) and `NOCALLER-<B>.tsv` (the block's Python functions and methods that no `calls` edge enters; `convert/BRIEF-2b.md`) |
| `review/` | phase 3 (cross-review and countersigning): the builders' reports, the findings one block filed on another (`<X>_on_<Y>.jsonl`), the supervisor's brief, takeover note and rulings (set 8), and lists for the reviewers: `S52-<B>.tsv`, `BYNAME-<B>.tsv` (calls the extractor resolved by name: number, source, destination, place, count), `CLAUSE3.tsv` (callers that hold no `writes` onto an artefact that another caller of the same writer holds; `review/BRIEF-3.md`) and `FOLDER-PRODUCERS.txt` (the folder-level producing edges and the nodes inside each) |
| `fix/` | phase 4 (fixes, steps 4a and 4b) and the fixes and signing after the audit of round 1: each block's report (`<B>.md`) and log (`<B>.jsonl`), and the supervisor's briefs |
| `audit/` | the auditors' reports (`AC.md`, `AF.md`, `AS.md`: completeness, faithfulness, soundness and use; the first two lines give the verdict and the hash judged), their findings one per line (`AC.jsonl`, `AF.jsonl`, `AS.jsonl`) and the supervisor's brief |

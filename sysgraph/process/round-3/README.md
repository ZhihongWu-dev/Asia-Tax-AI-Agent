> **Historical record.** Working papers of the system graph's construction, the audit of round 3 and the fixes after
> it, written on 2026-12-25 (committed in `77f99c4`, 2026-12-26). They record the state of the graph and the
> repository on that day; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row
> "4 | MINORS": "Construction of round 1 closed."). Current instead: the graph as the build makes it from the working
> tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Round 3 of the system graph's construction

This README carries the history header for the files of this folder that cannot carry one themselves (`.jsonl`, `.tsv`, `.txt`); each Markdown file has its own.

| Folder | What it holds |
|---|---|
| `audit/` | the auditors' reports (`AC.md`, `AF.md`, `AS.md`: completeness, faithfulness, soundness and use; the first two lines give the verdict and the hash judged), their findings one per line (`AC.jsonl`, `AF.jsonl`, `AS.jsonl`) and the supervisor's brief |
| `fix/` | each block's fix report (`<B>.md`), its log one finding per line (`<B>.jsonl`: finding, action, what) and the supervisor's briefs |

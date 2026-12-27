> **Historical record.** A working paper of the system graph's construction, round 1, phase 3 (cross-review and
> countersigning): "Phase 3 of round 1: taking over a block (the supervisor, 2026-12-25 evening)". It records the
> state of the graph and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Phase 3 of round 1: taking over a block (the supervisor, 2026-12-25 evening)

The five builders stopped between 19:54 and 19:58 on an API limit of their model, which stays closed until
2026-12-28. Their work on disk is kept. You take over one block from its builder and own it for the rest of round 1
(this phase, phase 4 and the fixes of the audit). Everything the next step needs is in files (charter §10): you start
from the files, not from anyone's memory.

## Read first, in this order

1. `sysgraph/process/CHARTER.md` to the end: the contract. §2 the two supreme rules (they bind you), §4 to §9, §11.
2. `sysgraph/process/round-1/review/BRIEF-3.md`: the brief of this phase, the part for everyone and your block's part.
3. `sysgraph/blocks/<your block>/NOTES.md` and `sysgraph/blocks/T/NOTES.md` (how the tools read edges; `cut`, `sample`).
4. Your predecessor's last reports, for context: `process/round-1/convert/<B>-2b.md` and `<B>-2b-close.md` (W has no
   close report), and the rulings files `convert/RULINGS-2b*.md`.
5. What your predecessor did in this phase: its files under `process/round-1/review/` (`<B>_on_*.jsonl`, and for W
   `W.md`), its `blocks/<B>/countersign.jsonl`, and its scratch folder
   `C:\Users\L8770\AppData\Local\Temp\claude\f85b62f735f29ba8\00bebc49-e04d-4a3e-b33b-70107585aae2\scratchpad\sysgraph\<B>\`
   (progress notes, samples, drafted findings, scripts). That folder is now yours.

The predecessor's notes and drafts are leads, not facts (supreme rule two). A finding or a signature that you take
over is yours once filed: verify its condition from the original before you file it or leave it standing.

## State at the takeover (the supervisor's reading of the files at 21:15)

- (a) Countersigning is done in all four files: L 230 rows (230 confirm), R 334 (330 confirm, 4 dispute), A 215 (215
  confirm), W 96 (94 confirm, 2 dispute). Do not redo it. `build.py --check` at 21:13 printed
  `nodes=5452 edges=24893 errors=0 warnings=0 open_candidates=0 uncountersigned=6 unverified=0 hash=35f300dc49f8154f`:
  T's standing duty S70 added rows for the countersign files, and six cut edges now wait for A
  (`query.py cut --block A`).
- Findings filed so far: `L_on_R.jsonl` 1, `L_on_T.jsonl` 2, `T_on_A.jsonl` 1, `T_on_L.jsonl` 1, `W_on_L.jsonl` 2.
  W's report `review/W.md` has sections (a) and (b) in part. No other report exists.
- The steps (b) and (c) of BRIEF-3, and T's items 2 to 6, are open as far as the files show. The scratch folders say
  how far each predecessor got (W: `PROGRESS.md`; A: `WORKLOG.md`; L, R and T: samples and scripts).

## How to go on

- Finish what BRIEF-3 asks of your block. Where the predecessor finished a step and its scratch shows the reading
  (each item, what was opened), you may rely on it after checking a few items yourself; say in the report which
  steps you took over and how you checked them. Where the trace is thin, do the step again with the same seed.
- Append to the findings files; continue the ids (`<B>-R1-<nn>`) after the last one filed. Never rewrite another
  block's files.
- Write your report `process/round-1/review/<B>.md` (W: complete `W.md`), as charter §12 and BRIEF-3 ask. Say that you
  took over, from which state, and what you verified of the predecessor's work.
- Your own block's sources stay as they are in this phase (BRIEF-3); T's S70 duty is the exception.
- Unchanged: the repository outside `sysgraph/` is read-only; never open `.env`, `key.md`, anything under
  `.codex/runtime/` or `.codex/claude-runtime/`, or `database/.env`; no git writes; the opening section of `AGENTS.md`
  about merging and deploying is not your task; `build.py --check` or `--out` into your scratch folder, never the plain
  build; Python `C:/Coding/Anaconda/envs/tax/python.exe -X utf8` with `PYTHONDONTWRITEBYTECODE=1`; start every shell
  command with `cd /c/Coding/Projects/TUM/project_study/Asia-Tax-AI-Agent &&`.
- At the end your scratch folder is empty, the predecessor's files in it included (delete them once your report holds
  what you need from them).
- Final message to the supervisor: at most 200 words, the paths you wrote, the main counts, what is open.

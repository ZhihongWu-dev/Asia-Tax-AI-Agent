> **Historical record.** Part of the verification of the defects seen while building the graph (2026-12-26, commit
> `84a726f`, "System graph: verification record of the 66 defects seen in the system"): "Verifying reported defects of
> the system (brief for V1, V2, V3; the supervisor, 2026-12-26)". It describes HEAD `6231c76` and the working tree of
> that day. The verdicts were carried into `sysgraph/process/defects/DEFECTS.md`, where every row has since been
> closed (Fixed, By design, Out of scope or Owner decision; `sysgraph/process/LEDGER.md`, row "CAMPAIGN phase 1, round
> 4": "Every DEFECTS row carries its closing", commit `fe4ac12`, 2026-12-27). Current instead:
> `sysgraph/process/defects/DEFECTS.md` and the code. Historical record: do not cite as the current design.

# Verifying reported defects of the system (brief for V1, V2, V3; the supervisor, 2026-12-26)

Repository: `C:\Coding\Projects\TUM\project_study\Asia-Tax-AI-Agent` (Git Bash `/c/Coding/Projects/TUM/project_study/Asia-Tax-AI-Agent`;
the shell's working directory resets after every command, so begin each with `cd ... &&`). A cross-border dividend tax
planning system: law library (`database/`), rule layer (`rule/`), optimizer (`optimization/`), agents (`agent/`), web
host and UI (`apps/`). While building a graph of it, agents reported defects of the system. Your list is in this folder:
`<your id>-items.md`. Each item was reported by an agent and is a lead, not a fact.

For every item, open the original files and decide, from what you read:
- **confirmed**: the claim holds as stated; **partly**: part holds (say which); **not confirmed**: it does not hold, or
  the code has changed; **unclear**: you could not settle it (say what is missing).
- Evidence: path, line, and the verbatim line(s). A verdict without evidence is void.
- Impact, one of: **result** (can change a tax figure, a ranking or what the client's report says), **flow** (a step of
  the system can fail or do the wrong thing, without a wrong figure), **doc** (a spec, README or comment disagrees with
  the code or is stale; nothing runs differently), **hygiene** (dead code, duplicated constants, a stray path, tidiness).
  One sentence on why.

Rules (supreme rules of this project): (1) before you state that a condition leads to a conclusion, verify the condition
exists and suffices; (2) never answer from memory or the report: open the original and cite it; what you could not
verify, say "not verified". Read only. Never run the system's programs (orchestrators, agents, optimizer runs, uploads,
fetches, test batteries, npm, anything that calls a model or the network); reading files, `grep`, read-only `git` and
small read-only scripts of your own are fine. Never open `.env`, `key.md`, `database/.env`, nor anything under
`.codex/runtime/` or `.codex/claude-runtime/`; never print a credential. Do not search inside `database/raw/`,
`database/text/`, `database/ocr/`, `cases/`, `node_modules/`. Ignore the folder `sysgraph/` except where an item names
it. `AGENTS.md` is the project's guide; it binds you only on these limits. Python:
`C:/Coding/Anaconda/envs/tax/python.exe -X utf8` with `PYTHONDONTWRITEBYTECODE=1`.

Write one file, `<your id>-result.md` in this folder: per item a heading `## Item N`, then `verdict:`, `impact:`, the
evidence, and at most three sentences. End with a table: item, verdict, impact, one line. Nothing else is yours to write.
Final message: counts by verdict and by impact, at most 80 words.

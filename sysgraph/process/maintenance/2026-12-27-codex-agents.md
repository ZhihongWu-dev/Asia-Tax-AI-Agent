> **Historical record.** A maintenance brief of the supervisor to the block owners: "Maintenance brief, 2026-12-27:
> generated `.codex/agents/*.md` removed, blocks A and W". The change it describes was committed in `ce1dc4b`
> (2026-12-27, "Remove the generated Codex role files nothing reads"); the brief describes the tree before that
> commit. Current instead: the code and specs as committed, the curated rows under `sysgraph/blocks/`, and the
> maintenance procedure `sysgraph/sysgraph_spec.md` §5. Historical record: do not cite as the current design.

# Maintenance brief, 2026-12-27: generated `.codex/agents/*.md` removed, blocks A and W

The three generated files `.codex/agents/analysis.md`, `front.md`, `review.md` were read by nothing: `codex_adapter.prepare`
builds each node's instructions with `make_codex.instruction(role)` and stores its own copy in the node's runtime folder,
and the Codex CLI (0.167, tested in a temporary trusted project with multi-agent on) loads only `*.toml` role files from a
project's `.codex/agents/`, ignoring `.md` without a warning. The supervisor removed them with their generator (uncommitted,
see `git diff` and `git status`; record in `sysgraph/process/cleanup/REGISTER.md`, section Removed, C1). Bring the curated
layer of your block in line, following `sysgraph/sysgraph_spec.md` §5.1 and §5.2. The two supreme rules apply: open every
changed file and quote what stands there now; nothing from memory, from this brief or from the old edge.

## What changed (read the diff, this list is a pointer only)

| File | Change |
|---|---|
| `.codex/agents/analysis.md`, `front.md`, `review.md` | deleted (`git rm`); the folder `.codex/agents/` no longer exists |
| `agent/tools/make_codex.py` | `generate()` and the `__main__` entry removed, so the command `python agent/tools/make_codex.py` is gone; imports `PROJECT`, `SPECS` dropped; new module docstring. `instruction(role)` and `BRIDGE` unchanged (still imported by `codex_adapter.py`) |
| `README.md` | section "Agents and their prompts": the make_codex command line and the `.codex/agents/` part of "Do not edit ... by hand" removed; the lead-in now says the Codex nodes build theirs at run time |
| `AGENTS.md` | layout row `.mcp.json`, `.claude/`, `.codex/`: make_codex no longer regenerates `.codex/agents`; the Codex nodes build their instructions at run time |
| `.codex/README.md` | section Run: the make_codex command removed; the paragraph about the role definitions in `.codex/agents/` rewritten (built at run time, nothing to regenerate) |

## What the check reports (`python sysgraph/tools/build.py --check`)

- Block A: 19 errors, 1 warning (file attrs of the three deleted files; requotes in `.codex/README.md` and `make_codex.py`;
  the command node `cmd:agent/tools/make_codex.py`; a countersign row for the removed `dir:.codex/agents/` edge).
- Block W: 8 errors (requotes in `README.md` and `AGENTS.md`; edges documenting the make_codex command).

## Expected

- Nodes and edges of removed parts go, with a line in your report: the three files, `dir:.codex/agents/` if it is still
  a node, the command `cmd:agent/tools/make_codex.py` and edges that document or expose it.
- The convention that agent definitions are not edited by hand now governs `.claude/agents/` only; requote it from the
  text as it stands. If a new text no longer supports an edge, remove the edge rather than stretch it.
- Cross-block edges: list them for countersignature; do not sign for others.
- Edit only your own block under `sysgraph/blocks/<block>/`. Finish at `--check --block <yours>` with 0 errors and 0 open
  candidates of yours. Only `--check`; never the plain build. Clean your scratch folder. Report rows changed, added,
  removed, one line each, and the countersignatures you need.

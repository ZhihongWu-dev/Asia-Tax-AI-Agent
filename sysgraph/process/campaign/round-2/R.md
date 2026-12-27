> **Historical record.** A report of round 2 of phase 1 of the campaign of 2026-12-27 (fixing the rows of
> `sysgraph/process/defects/DEFECTS.md`): "Round 2, worker R, 2026-12-27". It describes the working tree of that day;
> phase 1 was audited and committed on 2026-12-27 (commit `fe4ac12`, "Campaign phase 1: fix the open defects, enforce
> move preconditions, audited"; `sysgraph/process/LEDGER.md`, the rows "CAMPAIGN phase 1, round 1" to "round 4"). Line
> numbers are those of the tree at the time of writing. Current instead: the closing of each defect in
> `sysgraph/process/defects/DEFECTS.md`, the code and specs as committed, and the contract
> `sysgraph/process/campaign/CAMPAIGN.md`. Historical record: do not cite as the current design.

# Round 2, worker R, 2026-12-27

AU2 findings for R (`sysgraph/process/campaign/round-1/AU2.md`, lines 49 and 104). Both are documentation only. No code was
changed, and I did not run `check.py --tests`.

## R-1: deny list in the optimization MCP spec
- **Verified now:** yes.
  - `optimization/optimization_mcp_spec.md:57` (zh `:55`) said that `Bash(*optimize.py run*)` is added to the deny list of analysis
    and review.
  - `grep "optimize.py run"` over `.claude/settings.json`, `.claude/agents/*.md` and `agent/tools/make_agents.py` finds nothing.
  - `grep Bash` over `.claude/agents/analysis.md` and `review.md` finds nothing.
  - `agent/case_mcp_spec.md:143` says that analysis and review have no Bash, so no deny list is needed.
- **I found a second wrong claim in the same section:** the §4 table header said `tax-opt` is "shared by analysis and review". By
  `case_mcp_spec.md:143`, `tax-opt` is mounted by no agent; analysis and review mount `tax-opt-calc`.
- **Change**, in both language versions:
  - The §4 header now reads "process `tax-opt`, mounted by no agent; `tax-opt-calc` registers only `evaluate` and `fx` of it".
  - The §4 closing sentence now says that `tax-opt` serves a person's own session and `agent/tools/mcp_call.py`, and that analysis
    and review have no Bash, so no deny list is needed.
- **Proposed marking:** fixed 2026-12-27.

## R-2: precondition wording in §4.4
- **Verified now:** yes.
  - `optimization_layer_spec.md:175` (zh `:173`) said "evaluated against the as-is facts".
  - The code uses the hop's facts before its moves: `optimize.py` `precondition_ok` calls `hop_facts(tail, head, [], [])`, and
    `check.py:72-76` does the same.
  - The two differ on hops other than the as-is hop, for example 100% on new-entity hops (`optimize.py:441-443`).
- **Change**, in both language versions: "evaluated against the hop's facts before its moves (§4.1), `<arg>` replaced by the move's
  argument; an edge is not built when it is false".
- **Proposed marking:** fixed 2026-12-27.

## AU2's observation (not counted)
`evaluate` falls back to the edge without moves when the requested one is absent, yet still lists the move in the `x-` candidate
(`optimize.py:2711-2721`). I have not changed it:
- It predates round 1 and also applies to moves that the client's conduct blocks.
- Fixing it would change what `evaluate` returns.

The supervisor decides whether it becomes a defect row.

## Graph, block R
- **Node renamed:** `conv:optimize-run-denied-to-analysis-and-review` is now `conv:optimize-run-front-only`.
  - New label: only the front agent can start a run, because `run` is registered only in `tax-opt-front` and analysis and review
    have no Bash.
  - New evidence: `optimization_mcp_spec.md` §1 and §4.
  - Its edge `governs cmd:optimization/tools/optimize.py run` follows, with a new quote and note.
- **Requoted:** `sec:optimization_mcp_spec.md#4 specifies mcp:tax-opt` and `specifies mcp:tax-opt-front`, to the new table header.
- **Check:** `--check --block R --candidates --stale` gives 0 in every column.
- **Countersignatures needed from A:**
  - `sec:optimization/optimization_mcp_spec.md#4 --specifies--> mcp:tax-opt`, new sig 760642fe0db7.
  - `… --specifies--> mcp:tax-opt-front`, new sig c19b04146a76.

  These are A's countersign rows 32 and 33.

## Defect 70: evaluate labelled its tax with moves it did not apply

- **Verified before the change.** In `optimization/tools/optimize.py`, `evaluate` (old lines about 2704-2726) looked up each hop with `edge_by.get((a, b, tuple(moves or [])))`. When that lookup missed, it fell back to the hop's edge without moves. The candidate was still written with `"moves": moves or []`, which is the removed line in `git diff`. The x- candidate therefore named the requested moves while its hops and tax came from edges without them. This happens whenever the requested edge is absent from the graph: a move whose precondition is false (§4.4, not built since R-2), a move blocked by the client's conduct (`conduct_blocks`, §4.7a), and the other cases listed below.
- **Change.** `optimize.py:2729` `evaluate` now writes three fields:
  - `moves`: the moves on the edges actually evaluated (`optimize.py:2748`).
  - `moves_requested`: the moves asked for.
  - `moves_not_applied`: one entry per hop that fell back, `{hop, moves, reason}`.

  The reason comes from the new `why_no_edge` at `optimize.py:2703`. It gives the first that applies of: not a move of move.csv; a path or entity move; restructuring not allowed; more than max_moves; the client's conduct; a precondition that is false or does not evaluate; or "no such edge in graph.json". No figure is invented: the tax is still that of the evaluated edges.
- **Specs.**
  - `optimization_layer_spec.md` §4.10 and its `.zh.md` describe the three fields.
  - `optimization_mcp_spec.md` (and `.zh.md`) §2: the evaluate row now names them.
- **Test.** `optimization/tools/test_mcp_server.py:127-134` adds two checks:
  - `holding_pct(50)` on the first hop of candidate 0 must give `moves == []` and `moves_not_applied` with a reason that names the precondition.
  - `holding_pct(100)` must give `moves == ["holding_pct(100)"]` and an empty `moves_not_applied`.

  The old code would fail the first check, because it set `moves` to the requested list and had no `moves_not_applied`. This is reasoned from the old line; I did not run the old code. Run on the new code: "tax-opt checks: PASSED". I did not run `check.py --tests`.
- **Graph.** `build.py --check --block R --candidates --stale` gives R 0 in every column, and overall errors=0, open_candidates=0, uncountersigned=0. No countersignature is needed from another block.
- **Proposed DEFECTS.md marking.** 70: Fixed 2026-12-27 (supervisor to enter).

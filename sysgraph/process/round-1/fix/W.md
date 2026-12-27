> **Historical record.** A working paper of the system graph's construction, round 1, phase 4 (fixes) and the fixes
> after the audit of round 1: "Builder W, round 1, phase 4, step 4a (FIX): report". It records the state of the graph
> and the repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Builder W, round 1, phase 4, step 4a (FIX): report

Read first: `fix/BRIEF-4.md` (in full), `review/RULINGS-3.md` (S115 to S126, in full), `review/A_on_W.jsonl` (the two
findings addressed to W). My review report `review/W.md`, section "Own block", lists nothing to fix in block W.
Snapshot at the start: the boundary build, `hash=7c5575fcf3e8c74d`. Nothing was signed in this step.

## Items

| Item | Action | What changed |
|---|---|---|
| A-R1-01 | fixed | 1 edge added: `sym:apps/api/server.py::ClaudeTurn.outcome --reads--> pat:cases/<case>/log/runs/<id>-<node>.jsonl` |
| A-R1-02 | fixed | 1 edge added: `file:case_end2end/facts.json --expects--> pat:cases/<case>/intake/sources.json` |

**A-R1-01, re-verified.** `apps/api/server.py:266-280`: `outcome` calls `self.tail.read()` (268) and drops what it
returns, then takes `self.tail.result` (271) and `self.tail.session_id` (275, 278) by attribute; `self.tail` is the
`feed.Tail` the constructor builds on the stream file (251); `Tail.read` loads both from that file
(`apps/api/feed.py:60-82`). Charter §7 clause 1 (loaded content taken by attribute needs the edge, also when the body
calls a method of the holder). The finding holds. Siblings looked for: every access to a `Tail`'s attributes in
`apps/api/` (`Tail(` at `server.py:181, 251, 594` only; attributes read at 271-278 and in `blocks_of`, 598-606).
`blocks_of` holds its `reads` onto the pattern already; `CodexTurn.payload` reads the file itself and holds its
`reads`. No sibling lacks the edge.

**A-R1-02, re-verified.** `case_end2end/facts.json` line 3 ("every value names the document and the passage it comes
from") and line 9 (a value with `source` and `quote`); `case_end2end/README.md:13`; `agent/front_agent_spec.md:37`
(`sources.json`: one entry per fact with `doc, page, quote`). The pattern is block A's node
(`blocks/A/nodes.jsonl`, row 63); before the fix no `expects` entered it. The finding holds. Sibling:
`case_end2end_jp/facts.json` carries no `source` or `quote` (grep count 0): nothing lacking there. The `predicates`
part onto `intake/answers.json` stays unclaimed, as A left it (front spec line 38).

Both new edges are cut edges (W to A): A signs them in step 4b; I sign whatever becomes new or stale on my side then.

## Counts

- `blocks/W/edges.jsonl`: 2 rows appended, written with the JSON library; every quote checked on its line before
  writing (server.py 271, 275, 251; feed.py 79; facts.json 3, 9; README.md 13; front_agent_spec.md 37).
- `fix/W.jsonl`: 2 lines, both `fixed`.
- `build.py --check --block W` after the change: block W `errors 0, warnings 0, open_candidates 0, cut_to_sign 0,
  unverified 0`; summary `nodes=5456 edges=24838 errors=0 warnings=0 open_candidates=0 uncountersigned=8 unverified=0
  hash=540519f8f9195ca9` (the edge count is the other blocks' work in progress; A's 8 are its 6 own disputed edges and
  my 2 new ones, by S125's reading of the column).

## Rulings

My two questions were answered: S122 (S93 for objects) and S119 (`pull.py::fresh` not modelled, stated by L). I have
nothing against either.

## Not done, unverified

Nothing open for block W in 4a.

## Step 4b

Read `fix/BRIEF-4b.md`. At the start `build.py --check --block W` gave 3 warnings and 1 to sign
(boundary `hash=0af9e717ef12cd07`).

- `edge.redundant`: `blocks/W/edges.jsonl` row 753, the curated `card_turn --calls--> agent/tools/impact.py::card_figures`.
  The mechanical edge has the same ends, type and place (`apps/api/server.py:446`, `resolution=name`), so it is the same
  relation; row deleted. As a result A's signature of that edge (`blocks/A/countersign.jsonl:35`) is now `sign.gone`:
  A deletes it.
- `sign.gone`: `countersign.jsonl` rows 59 and 65, my disputes of the two `specifies` that A removed (S126); deleted.
- `to_sign`: `file:agent/tools/make_codex.py --mirrors--> file:apps/api/server.py` (sig `6a707af9b7bd`), confirmed:
  `make_codex.py:13` tells the Codex agents to return `[[START_RUN]]`, `server.py:47` holds the same literal by hand
  (used at 341-342, 444-445, 460).

Logged as three lines in `fix/W.jsonl`. After: block W `errors 0, warnings 0, open_candidates 0, to_sign 0,
own_disputed 0, unverified 0`; summary `nodes=5521 edges=25177 errors=0 warnings=54 open_candidates=0
uncountersigned=6 unverified=0 hash=bfbd538253b58639` (the other blocks still working). Nothing else changed.

## After the audit

Read `fix/BRIEF-AUDIT-FIX.md` (in full) and the two findings in `audit/AS.jsonl` and `audit/AC.jsonl`. Both hold up
against the original files.

**AS-R1-01 (major).** `goals.en.md:54`, item 7a, has four clauses: (1) the conduct is the client's choice, not a
judgment point; (2) it is asked before the handoff; (3) where unstated and decisive, both are computed; (4) the report
gives both, without choosing. The realisers covered (1) and (3) (`optimize.py`: `CONDUCT_KEYS`, `conduct_runs`; the
optimizer spec §4.7a) and (2) (`case_server.py:1395-1399`: `intake_check` refuses the handoff until a decisive
conduct has been asked). Clause (4) had none: `agent/tools/sections.py:456-480` writes the choices table, one row as
things are and one per unstated conduct run the other way. Added `req:goals.en.md#4-7a --realised_by-->
file:agent/tools/sections.py`, and `--> sec:agent/front_agent_spec.md#3` (line 41) for clause (2) as the front
agent's own rule.

Siblings: I read every requirement of `goals.en.md` (sections 1 to 4 and 6) and the agreed steps of `临时方向.md`
clause by clause against the realisers in `blocks/W/edges.jsonl`, opening the code or spec line for each candidate.
Seven more clauses had no realiser; one edge each:

| Requirement | Clause | Added realiser (lines read) |
|---|---|---|
| 4-1 | the report gives the single favourable figure | `file:agent/tools/sections.py` (366-372: each structure's figure from its all-favourable branch) |
| 4-12 | the client may choose the jurisdictions; the as-is ones stay | `file:optimization/tools/optimize.py` (`Optimizer.considered`, 375-380) |
| 4-10 | never bypassed; then one alternative source | `sec:database/database_spec.en.md#4.1` (227, 246) |
| 4-15 | the report follows the client's language | `sec:agent/analysis_agent_spec.md#8` (150) |
| 4-5 | a judgment point is answered only by the client's conclusion | `sec:agent/front_agent_spec.md#3` (38) |
| 做法-4 | the structure chart, today against recommended | `file:agent/tools/sections.py` (`flow_spec`, 256-258) and `file:agent/tools/render_pdf.py` (11-12) |

Judged covered already, after reading: 4-9 (the web stays out of the products: the analysis spec §5, item 4, line
89), 4-6 (the program decides revise or rewrite: `impact.py:270-283`), 4-10 retries and official sources
(`fetch.py:12, 82-84, 111, 164`). Requirements that are open or awaited (`待外部提供-*`, `现状-5`) were not given
realisers for what is still awaited. The existing edges were left as they are, so that their signatures stand.

**AC-R1-02.** `AGENTS.md:27` names the samples, the viewer and the collection tools; `.gitignore:84, 89, 90, 99`
ignore `database/tools/*` (the slicers with it), `samples/`, `viewer/` and `kit_root/`, in the block headed "The
collector side is not kept in git" (line 80). On the snapshot the rule governed 20 files and none of the 11 local file
nodes in those folders. Added 4 `governs` edges from `conv:collector-side-not-in-git` onto the four folders. A
script over `out/nodes.csv` found no other untracked `database/` file node without the rule.

**Counts.** 13 edges appended to `blocks/W/edges.jsonl` (9 `realised_by`, 4 `governs`), every quote checked on its
line before writing; no existing row changed. All 13 are cut edges: A signs 7, L 5 (4 `governs`, 1 `realised_by`),
R 1. Two lines appended to `fix/W.jsonl`. `build.py --check --block W`: block W shows 0 in every column. The summary
line at that moment was `errors=29` (block T's, evidence of its own edges onto `sg_base.py` while T edits that
file), `uncountersigned=13`, `hash=b70e9e2ff441e33e`.

## Signing after the audit

Read `fix/BRIEF-AUDIT-SIGN.md`. `query.py cut` reads the published snapshot, which did not hold the new edge yet, so
the list came from `build.py --check --block W --cut`: one edge, A's
`sec:agent/analysis_agent_spec.md#3 --mirrors--> sec:goals.en.md#4.2` (sig `d7495000e517`). **Confirmed.** A's line
`agent/analysis_agent_spec.md:63` lies in its section 3 (lines 23 to 68). My line `goals.en.md:54` (item 7a) lies in
section 4.2 (lines 48 to 55). Both state the same rule by hand: the group's conduct is the client's choice, and where
it is unstated and decisive the report gives both ways. Logged as one line in `fix/W.jsonl`. After signing,
`build.py --check --block W` shows 0 in every column; summary `uncountersigned=17`, `hash=8b0c8c51f06079d3`. No other
source was changed.

> **Historical record.** A working paper of the system graph's construction, the fixes after the audit of round 2:
> "Round 2, fixes after the audit: builder R". It records the state of the graph and the repository on 2026-12-25, the
> day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row "4
> | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. Current
> instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Round 2, fixes after the audit: builder R

Builder R, 2026-12-25. Brief: `process/round-2/fix/BRIEF-AUDIT-FIX-2.md` (the common part and "R"). Finding: `round-2/audit/AS.jsonl`
AS-R2-01 and `AS.md:155-162`. Rulings: S131, S132. Log: `round-2/fix/R.jsonl` (2 lines). Changed: `blocks/R/edges.jsonl` (8 edges
added) and `blocks/R/NOTES.md`. Nothing signed and nothing removed.

## Method

1. I built a scratch snapshot of hash `ea100856e680b1da`, the audited hash.
2. From it I listed every section of R's four specs (`rule_layer_spec`, `rule_mcp_spec`, `optimization_layer_spec`,
   `optimization_mcp_spec`) with the `specifies`, `implements` and `mirrors` edges that go out of it, out of its subsections, and
   into it.
3. A section with none of these is a sibling of AS-R2-01's cause. There are 13.
4. I read each of the 13 in the spec and decided it by O9 and O13. Where I added an edge, I opened the server or optimizer lines
   that its evidence quotes.
5. The script that added the edges checked every quote against its file.

## Items

1. **AS-R2-01: fixed.**
   - §3 of `rule_mcp_spec.md` (lines 36-44) states the conventions of the tax-rule service. The server keeps them: `need_date`
     (line 120), `stamp` (lines 100-105), `--root` and `--db` (lines 301-302), and the docstring's "writes nothing and keeps no
     log" (line 8).
   - §3 of `optimization_mcp_spec.md` (lines 39-46) does the same for tax-opt. The server keeps it: start arguments (lines
     431-434), `fx` refuses a missing date (line 310), `stamp` (lines 43-50), and the five error kinds (lines 99, 101, 150, 195, 310).
   - Added two section-level `specifies`, one from each §3 onto its server file.
   - The two file-level rows stay. They quote §5, a line of their own, so they do not repeat a section row (S116).
2. **S132 and the other siblings: 13 sections decided (the two above included). 8 now have an edge, 5 have a NOTES line.**
   - New `specifies` onto `file:rule/tools/mcp_server.py`:
     - `rule_mcp_spec` §1: read-only, with the four modules under their own names (server docstring, line 6);
     - §4: `--cases` is used only for trace items (lines 302, 141);
     - §7: "Not done" (docstring, line 8).
   - New `specifies` onto `file:optimization/tools/mcp_server.py`:
     - `optimization_mcp_spec` §1: `run` and `diff` exist only in the front process (line 340);
     - §7: "Not done".
   - New `mirrors` from `file:optimization/tools/optimize.py` onto `optimization_layer_spec` §0:
     - `TERMS` (lines 78-84) restates the six product terms of the §0 table, and `Optimizer.brief` writes them into `brief.json`
       (line 1593).
     - The spec's seventh word, "plan", belongs to the report layer.
     - The rest of §0 positions the layer as a whole.
   - Governing no single thing, so a line in `NOTES.md` instead of an edge:
     - `rule_layer_spec` §0: the layer as a whole; its table points at §2 to §7;
     - §1: an overview of the tables, the build and the functions;
     - §8: an index of the CLI, the MCP server and the products;
     - §9: worked examples (see "Seen in the system");
     - `optimization_layer_spec` §4.9: size estimates, not a requirement.
   - Not siblings: `optimization_layer_spec` §4.1, §4.5, §4.6, §4.7, §4.10 and `rule_layer_spec` §2.2, §3, §4. Each already has
     mechanical `implements` edges from the code that names it, so "implemented by" is answered for them.

## Counts (from `blocks/R/`, counted by program)

- Edges: 937 → 945 (7 `specifies` and 1 `mirrors` added). `mirrors`: 41 → 42.
- `NOTES.md`: 60 lines. It gives the new count and a line for the five sections that govern no single thing.
- `build.py --check --block R --candidates --stale`, block R: 0 errors, 0 warnings, 0 open candidates, 0 to sign, 0 own disputed,
  0 unverified. The whole build: errors=0, uncountersigned=1, which is not R's (R's `to_sign` is 0).

## Read

In full: `rule/rule_mcp_spec.md`, `optimization/optimization_mcp_spec.md` §1, §3 to §7, the brief, and AS's finding with
`AS.md:150-165`.

In part, at the lines cited:
- `optimization_layer_spec.md` (9-35, 131-143, 184-232, 308-323);
- `rule_layer_spec.md` (9-39, 252-287);
- `rule/tools/mcp_server.py` (1-12, 100-121, 139-150, 296-310);
- `optimization/tools/mcp_server.py` (1-10, 43-50, 99-101, 150, 195, 310, 340-349, 373, 431-436);
- `optimize.py` (76-88, 1593);
- `rule/rule.csv` (rows 4, 75, 76, 78, 124);
- `CHARTER.md` O9.

## Unverified

Whether the `MCPServer` of `mcp` 2.x that both servers import (`rule/tools/mcp_server.py:9`) is the "FastMCP" that §3 names. I did
not open the package.

## Seen in the system

The worked examples of `rule_layer_spec` §9 have drifted from `rule/rule.csv`:
- `cn-hk.outbound_wht.cap_10` has the slot `cn|all|outbound_wht|hk` in the spec, but `cn|company|outbound_wht|hk` in `rule.csv`
  line 76;
- the conditions of `cap_5` and `cap_10` in the CSV also carry the holding-months test and the safe harbours, which the spec rows
  lack (lines 75, 76).

They are illustrations, not a kept copy, so there is no `mirrors` edge; a reader of §9 should not take them as the current rows.

## Schema proposals

None.

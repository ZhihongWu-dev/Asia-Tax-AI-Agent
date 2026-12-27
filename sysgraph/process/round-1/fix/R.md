> **Historical record.** A working paper of the system graph's construction, round 1, phase 4 (fixes) and the fixes
> after the audit of round 1: "Phase 4, step 4a (fix): builder R". It records the state of the graph and the
> repository on 2026-12-25, the day it was written; the construction closed on 2026-12-25
> (`sysgraph/process/LEDGER.md`, section Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line
> numbers, counts and hashes in it are those of that day. Current instead: the graph as the build makes it from the
> working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification
> `sysgraph/sysgraph_spec.md` and the block notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as
> the current design.

# Phase 4, step 4a (fix): builder R

Builder R (the successor of the R that stopped in phase 3), 2026-12-25. Brief: `process/round-1/fix/BRIEF-4.md` ("for everyone" and
"R"); rulings `process/round-1/review/RULINGS-3.md` S115, S119, S120, S121. Log: `process/round-1/fix/R.jsonl` (3 lines). Changed
sources: `blocks/R/edges.jsonl`, `nodes.jsonl`, `dismissed.jsonl`, `NOTES.md`. Nothing signed.

## Method

Each item was re-verified from the code before an edge was touched (the lines are in the log and below). The edits were made by a
script that removes edges by their key (src, type, dst) after it has checked that every key exists, and it checked every new quote
against its file and line (10 to 240 characters, a piece of one line). For siblings, every edge of block R that touches
`pat:cases/` was listed by source and type, and the code of each source was read to see which directory it is given.

## Items

1. **L-R1-04 (S120, blocker): fixed.** `check.py:320` builds `out = <products root>/test-<test_id>`, and both callers (lines 417,
   419) pass `HERE.parent / "products"`. So the eight files lie in `optimization/products/test-<id>/`. I removed the eight `reads`
   from `run_tests` onto the case patterns. Its `reads` and `writes` onto `pat:optimization/products/test-<id>/` stay; the note of
   the `reads` edge names the eight files. Without those edges three data candidates came back as open (`brief.json`,
   `sequence.json`, `relocation.json`), and I dismissed them with the place.
   **Siblings (same cause: a case pattern used as a kind of file): 29 edges removed or re-aimed.**
   - `test_mcp_server.py::main`: 6 `reads`. Its `--work` root is by default a temporary folder outside the checkout (lines 24,
     35). I removed them and dismissed the 6 candidates (S119, as was already done for `bad.json`).
   - `rule/tools/trace.py::main`: 2 `reads` of `--items`, a path that only the user names (line 155; usage line 9). Removed.
   - `optimize.py::main`: 3 `reads` and 16 `writes` on the case patterns. The usage text names `products/<case>/` for `--out`
     and `--products` (lines 4 to 7). I removed the 19 edges, added `main --reads--> pat:optimization/products/<case>/` (lines
     2811, 2817, 2818), and gave the existing `main --writes-->` edge on that folder the `evaluate` and `requirements` evidence
     (lines 2815, 2821).
   - `cmd:optimization/tools/check.py --checks-->` the case products folder: usage line 4 names `products/<case>/`. Re-aimed to
     `pat:optimization/products/<case>/`.
   - `validation/program_results.json --expects-->` the case `relocation.json`: its source (line 18) is "Run of the example
     input", and no place is stated. Re-aimed to `Optimizer.run`, which writes the file (`optimize.py:2412`).
   - Added for the command-line `diff` (usage line 7): `diff` reads and writes `pat:optimization/products/<case>/`, and
     `branch_keys` reads it. Their edges on the case patterns stay, because `State.diff` passes case-run directories
     (`mcp_server.py:185-193`).
   - Kept:
     - the edges of `Checker`, `Optimizer.*`, `relocate.study` and `State.*` on the case patterns, because the MCP tools call
       them with case-run directories (`State.products_dir`, `mcp_server.py:95-102`);
     - the spec's `specifies` rows, which give record layouts, not places.
2. **L-R1-01 (S119): fixed.**
   - What I re-checked: `fx.py:23` names `--out products/<case>/fx.json`, and lines 281 and 282 write it. `savings_map.py`
     (usage line 6, write line 82) and `lever_audit.py` (usage line 6, write line 84) name no place.
   - Added `pat:optimization/products/<case>/fx.json` (generated), with:
     - `generates` from `file:optimization/tools/fx.py`;
     - `writes` from `fx.py::main` (clause 1);
     - `writes` from `cmd:optimization/tools/fx.py`.
   - Because the node has producers of its own, the folder's edges no longer stand for it. So I also added `optimize.py::main
     --writes-->` it (clause 3): `run` clears `--out` (line 2404), and `Optimizer.products` copies the input's fx table
     (line 2483).
   - I added no `reads` onto the new node: no code or text names it as an input.
   - `NOTES.md` has a "Not modelled" heading with `savings_map.py::main` (82), `lever_audit.py::main` (84), `trace.py::main
     --items` (155) and the MCP test's `--work` root (24, 35).
3. **S115: fixed, 9 `exposes` removed.**
   - The opt wrappers (`mcp_server.py:340-426`) only return `st.<method>(...)`. The State methods are what call:
     - `Optimizer.run` (156), `Optimizer.evaluate` (176), `diff` (193), `Optimizer.requirements` (215);
     - `Optimizer` (through `State.optimizer`, 125, 114), `fx.fetch` (319), `Checker.run_all` (305);
     - `Query.version`: in the opt server at line 39 (`State.__init__`), and in the rule server at line 95 (`State.__init__`;
       the wrapper returns `st.stamp({})`, line 177).
   - Kept, because the declaring code calls them itself:
     - the `check.py` command (`main` calls `run_all` and `run_tests`, lines 413 and 417);
     - rule `eval_cell` and `eval_flow` (the wrapper lambdas at lines 240 and 249 call them, and `cell_facts` / `flat_facts`);
     - `rule_tool` (five `RuleTool` methods called in the wrapper);
     - `trace` (`load_items` and `trace_item`, lines 265 and 276).
   - Targets with three or more `exposes`: 14 → 5. `exposes` in R: 122 → 113.
4. **"My own block" of `review/R.md`** listed only L-R1-01 and L-R1-04 (items 1 and 2 above).
5. **S121** rules my S95 question as A read it. My sample item stands, and nothing changes in block R. No log line.

## Counts (source: the JSONL files of `blocks/R/`, counted by program after the edits)

| | Before | After |
|---|---|---|
| Edges | 978 | 942 (46 removed, 10 added, 1 changed) |
| Nodes | 123 | 124 |
| Dismissals | 7 | 16 |
| `reads` | 239 | 223 |
| `writes` | 134 | 122 |
| `exposes` | 122 | 113 |
| `pat` nodes | 31 | 32 |

`NOTES.md` was updated to these numbers and stays at 60 lines.

`python sysgraph/tools/build.py --check --block R --candidates --stale` gives for R: 0 errors, 4 warnings, 0 open candidates, 4 to
sign, 0 unverified.
- The 4 warnings are G7 `sign.gone` on my countersign rows 279 to 282. They are the four `read_index.py::product_files` reads that
  A moved to `build_products` after my disputes (S126). I leave those rows for step 4b (no signing in 4a).
- The same build shows 4 errors in block T: evidence quotes of `sg_cand.py::settle` that are no longer in the file. They are not
  caused by R's edits.

## Read

In full: `fix/BRIEF-4.md` (the parts "for everyone" and "R"), `RULINGS-3.md` S115 to S121, `blocks/R/NOTES.md`.

In part, at the lines cited:
- `optimize.py` (1-12, 274-284, 2400-2414, 2478-2486, 2748-2822);
- `check.py` (1-12, 314-322, 345-358, 380-384, 404-427);
- `test_mcp_server.py` (20-80, 128-133);
- `mcp_server.py` (opt: 34-40, 95-116, 185-193, 300-306, 340-346, 422-426; rule: 95, 175-177, 240-276);
- `fx.py` (15-30, 275-290), `savings_map.py`, `lever_audit.py` (`--out` lines), `trace.py` (9, 140-169);
- `validation/program_results.json` (1-25);
- `CHARTER.md` (100-112, 228-236, 300-312, 364-372, 536-542);
- `sg_curated.py` (478-510).

## Unverified

- Which input and which products directory produced the `cn_reloc` figures of `program_results.json`: the file does not say.
- Whether any user feeds fx.py's output into an optimizer input: nothing in the repository says so.

## Seen in the system

`Optimizer.run` clears its `--out` folder (`optimize.py:2402-2404`). Running `fx.py --out products/<case>/fx.json` and then
`optimize.py run --out products/<case>/` therefore deletes fx.py's file before the run writes the input's table there again. This is
harmless when the input's `fx` names that file, because `Optimizer.__init__` has loaded it before the run starts (line 279).

## Schema proposals

None.

## Step 4b

Brief `fix/BRIEF-4b.md`; S127 confirms the five targets that keep three `exposes`, so nothing changes there. Log: lines 4 to 6 of
`fix/R.jsonl`.

1. **`edge.redundant`, 5 rows deleted.** Before deleting, I checked each row against `out/edges.csv`. The mechanical edge has the same
   source, type `calls` and target, at the line of the curated quote, with `dynamic=yes`:
   - `rule/tools/common.py:349`: `Library.__init__` → `Remote.clauses`;
   - `common.py:360`: `Library.clause` → `Remote.clause`;
   - `common.py:374`: `Library.clause_label` → `Remote.clause`;
   - `rule/tools/query.py:60`: `Query.version` → `Remote.digest`;
   - `query.py:61`: `Query.version` → `Remote.version`.
2. **`sign.gone`, 4 rows deleted:** countersign rows 279 to 282, my disputes of the `product_files` reads that A moved (S126).
3. **`to_sign`, 4 signed `confirm`:** the reads by `read_index.py::build_products` of `branches`, `gap`, `variants` and `version`.
   - `build_products` passes the list from `product_files` (lines 188-189) to `fingerprint` (line 200), which calls `p.stat()` on
     each file (line 165).
   - None of the four is loaded by name: `build_products` loads only the other product files, through `get(...)` from line 206.
   - The signatures are copied from `out/cut.csv`.

`NOTES.md` now says 937 edges and 56 edges with `dynamic=yes` (55 `calls`). `build.py --check --block R --candidates --stale` gives R: 0
errors, 0 warnings, 0 open candidates, 0 to sign, 0 own disputed, 0 unverified.

## Signing after the audit

Brief `fix/BRIEF-AUDIT-SIGN.md`. I opened the evidence and R's side of each edge and signed all four `confirm`. They are rows 335 to
338 of `blocks/R/countersign.jsonl` and log lines 7 to 10 of `fix/R.jsonl`; the signatures come from a build into scratch, whose hash
equals the supervisor's (`8b0c8c51f06079d3`).

1. **W's `req:goals.en.md#4-12 --realised_by--> optimize.py`.**
   - `goals.en.md:65` is item 12 of §4.
   - `Optimizer.considered` (`optimize.py:375-380`) keeps the jurisdictions in `consider` and adds the payer, the payee, the
     destinations and the known entities.
   - Line 388 applies this only when `consider` is given.
2. **A's two `mirrors` from `case_mcp_spec.md` §7 (line 147).**
   - Targets: `optimization_mcp_spec.md` §3 (line 47) and `rule_mcp_spec.md` §3 (line 44).
   - The first clause is word for word the same in all three lines; only the wording of the end of the line differs.
3. **A's `mirrors` from `front_agent_spec.md` §3 (line 41) onto `optimization_layer_spec.md` §4.7a (line 297).**
   - Both lines give the same four conduct keys, with the same meaning and the same three states.
   - The front spec line names §4.7a, and `optimize.py:106` uses the same four keys.
   - The edge note says "in the same words". That is loose: the wording differs. The relation still holds.

After signing, `build.py --check --block R --candidates --stale` gives 0 in every column for R. The whole build has `uncountersigned=0`.

> **Historical record.** A working paper of the system graph's construction, round 1, phase 4 (fixes) and the fixes
> after the audit of round 1: "Block L, round 1, step 4a: fixes". It records the state of the graph and the repository
> on 2026-12-25, the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of
> that day. Current instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`,
> `sysgraph/MAP.md`, `python sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block
> notes `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Block L, round 1, step 4a: fixes

Builder L (`database/`, `export/`, `.cache/`), 2026-12-25. Log: `process/round-1/fix/L.jsonl` (5 rows). Sources changed: `blocks/L/edges.jsonl`, `blocks/L/NOTES.md`. Nothing signed.

## Items

| Item | Action | What changed |
|---|---|---|
| T-R1-02 (S116) | fixed | 74 file-level `specifies` rows removed from `edges.jsonl`. A program re-checked each one first: it carries `section`, every section it names has its own row onto the same target, and its quotes are a subset of those rows' quotes (the 78 pairs of T's finding; four file rows name two sections). Kept: the file row `file:database/database_mcp_spec.en.md --specifies--> mcp:tax-db` (line 617 before the fix), which has no `section` and a quote of its own. NOTES line 32. |
| W-R1-01 | fixed | Re-verified: `database/tools/slicers/th.py:24` writes the whole-text clause (`<doc>#all`, kind `whole`, label `全文`) as `database/tools/build.py:1729` does; the docstring (`th.py:5`) says so. Grep of `#all` and `"全文"` over the tools and slicers finds those two lines only. Added `sym:database/tools/slicers/th.py::slice_doc --mirrors--> sym:database/tools/build.py::slice_doc`. |
| W-R1-02 | fixed | Re-verified: `database/tools/dbsource.py:195-196` (`Remote.status`) uses as keys the five labels that `build.py::write_status` writes into `STATUS.md` (lines 2318, 2319, 2322, 2323, 2325); `mcp_server.py:97-100` reads them back in folder mode. Added `sym:database/tools/dbsource.py::Remote.status --mirrors--> sym:database/tools/build.py::write_status`. |
| S118 (= `review/L.md` §4) | fixed | Re-verified: `database/viewer/server.py:25-36` (`table`) builds `ROOT/(name + ".csv")` and opens it. The syntax tree lists 18 calls of `table`, each with a literal name, in 8 functions. Removed the 7 `reads` of `table`. Added 21 `reads` at the callers, each citing its calling line: `codes` 1, `list_edges` 1, `graph` 5, `doc_index` 1, `jurisdiction` 5, `pair` 4, `clause` 1, `search` 3. NOTES line 23. |
| S119 | fixed | `database/tools/pull.py::fresh` (lines 157-191) is listed under "Not modelled" in NOTES (line 34). It writes into the folder given by `--to` (line 313), and `main` refuses a folder that already holds `database/doc.csv` (lines 328, 334-336), so it does not write into this checkout. |
| S117 | not done in 4a | The two dismissal rows for the statute citations of `database/tools/build.py:1456` need T's key. They are planned for step 4b, by the brief. |

## Siblings

- S116: after the fix I scanned all edges of block L for any other type written from both a file and its sections: none. The only such pair left is the kept file row onto `mcp:tax-db` with its two section rows. No duplicate (src, type, dst).
- Mirrors: no other hand copy of the clause dictionaries found. The schedule and part dictionaries of `slicers/my.py` (lines 45, 58) are already covered by the mirror `slicers/my.py::schedules` onto `build.py::my_schedules`. `Remote.version` (dbsource.py:213-216) builds its stamp from the remote's meta and copies no folder text.
- S118: no other helper of block L opens a table it is handed by name. `upload.py::local_tables` names its tables in its own lines and keeps its edges. The callers of `Remote.rows` hold none, by S81. In `mcp_server.py` the edges were already at `Library.__init__`, which names the tables.

## Counts

- `edges.jsonl`: 947 to 889 rows (-74 specifies, -7 reads, +21 reads, +2 mirrors). `specifies` 156 to 82, `mirrors` 75 to 77; nodes 96.
- `build.py --check --block L`: errors 0, warnings 0, open candidates 0, unverified 0, cut to sign 0. Whole build: nodes 5457, edges 24908, errors 0, warnings 6. All 6 warnings are `G7 sign.gone` rows in R's (4) and W's (2) countersign files, left by A's changes under S126; none is block L's.

## Not done

- S117: waits for T's key (step 4b).
- The countersignatures of the changed edges are for step 4b. In 4a nothing was signed.

## Step 4b

- **`edge.redundant` (5):** I deleted the curated `calls` rows that were at lines 679-683 of `edges.jsonl`: `Library.__init__` onto `Remote.status`, `.digest`, `.version` and `.count`, and `Library._load_clauses` onto `Remote.clauses`. Before deleting, I checked each one in a boundary snapshot built into scratch. The program extracts the same source, type and target from the lines the rows quoted, `database/tools/mcp_server.py` 60, 62, 63, 64 and 84. The rows' attributes `dynamic`/`via`/`when` (`tax_db=supabase`) are gone with them; the condition can still be read at `mcp_server.py:50`. No signature row named these edges.
- **S117:** added the `dismissed.jsonl` row `cite:database/tools/build.py:1456:§55`, after reading the line. Both `§55` on it refer to article 55 of the Korean Income Tax Act and of the Corporate Tax Act, which the slicer cuts.
- **Counts:** `edges.jsonl` 889 → 884, `dismissed.jsonl` 41 → 42. `build.py --check --block L` shows 0 in every column. Whole build: 49 warnings, all in R and A.
- **Not changed (by the brief):** `blocks/L/NOTES.md` line 37 still says "889 of 889 edges". The count is now 884.

## Signing after the audit

I signed all 6 cut edges of block L, each after reading the evidence and our side of the edge. All confirmed:

- **W's four `governs`** of `conv:collector-side-not-in-git`, onto `database/kit_root/`, `samples/`, `tools/slicers/` and `viewer/`. They rest on `AGENTS.md:27` and on `.gitignore`, lines 84, 89, 90 and 99, which sit under the comment of line 81. `git check-ignore` names those lines for the four folders, and `git ls-files` lists nothing under any of them.
- **W's `realised_by`** `req:goals.en.md#4-10` onto `database_spec.en.md` section 4.1. Section 4.1 states each part of the requirement: official domains only (line 223), two retries and one alternative address (line 227), no bypassing of bot checks (line 246).
- **A's `mirrors`** of `case_mcp_spec.md` section 7 (line 147) onto `database_mcp_spec.en.md` section 3 (line 41). Both lines state the same convention: the host prefixes same-named tools with the service name.

None disputed. Earlier closing-round fixes (step 4b sweeps) are logged in `fix/L.jsonl`: the NOTES count, 6 `sign.gone` rows.

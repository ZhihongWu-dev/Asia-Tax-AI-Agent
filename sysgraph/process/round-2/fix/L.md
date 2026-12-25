# Block L, after the audit of round 2: fixes

Builder L, 2026-12-25. Log: `process/round-2/fix/L.jsonl` (3 rows). Sources changed: `blocks/L/edges.jsonl` (884 → 888 rows) and `blocks/L/NOTES.md` (lines 23, 32, 37).

| Item | Action | What changed |
|---|---|---|
| AS-R2-01, L's sibling (S131) | fixed | Section 3 of `database/database_mcp_spec.en.md` (lines 34-41) had no section-level edge. I re-checked it against `database/tools/mcp_server.py`: stdio transport (line 307), `--root` with default `database/` (304), `version` stamped on every return (104), structured errors (`err`, 41-44). Added `sec:…#3 --specifies--> file:database/tools/mcp_server.py`. |
| Siblings of AS-R2-01 | fixed | I scanned every section of block L's three spec masters for a missing `specifies` or `implements`. Section 4 of the MCP spec (identity and permissions) governs the one service, so I added `sec:…#4 --specifies--> mcp:tax-db`. The rest govern no single thing, and NOTES line 32 names each with its reason: task sheet sections 0, 3, 5, 6, 7 and spec sections 4.7, 4.8. Spec section 6 was already listed under "Not modelled". |
| S132, `collection_task_sheet.en.md` #6 | fixed | "Do not" (lines 208-219) is ten prohibitions over different things. It holds three `mirrors` onto spec sections 4.9, 4.8 and 4.4. It is named in NOTES line 32. |
| AC-R2-02 | fixed | `pull.py::get` sends its own urllib request to the remote's storage (lines 75, 80). Added `depends_on --> ext:supabase` (part storage). |
| Sibling of AC-R2-02 | fixed | `dbsource.py::Remote.object` sends its own `requests.get` to the storage (lines 207-208), outside the connection that `Remote._connect` opens. Added its `depends_on`. The `upload.py` `Bucket` methods use the session opened under `upload.py` `main`, which holds the edge; they are unchanged. The rule is in NOTES line 23. |

Seen, not a graph defect: the spec's section 3 lists the error kind `internal`, but `mcp_server.py` returns only `invalid` and `not_found`.

`build.py --check --block L`: every column 0. The new edges are internal to block L, so nothing is left to sign.

> **Historical record.** A working paper of the system graph's construction, round 1, phase 2 (convert) and step 2b:
> "Rulings during step 2b (set 4, S78 to S83)". It records the state of the graph and the repository on 2026-12-25,
> the day it was written; the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section Rounds, the row
> "4 | MINORS": "Construction of round 1 closed."). Line numbers, counts and hashes in it are those of that day. The
> rulings it issued are kept, with the condition of each, in `sysgraph/process/LEDGER.md` (section Rulings); the
> amended `sysgraph/process/CHARTER.md` holds them and `sysgraph/sysgraph_spec.md` cites them by number. Current
> instead: the graph as the build makes it from the working tree (`sysgraph/STATUS.md`, `sysgraph/MAP.md`, `python
> sysgraph/tools/query.py`), its specification `sysgraph/sysgraph_spec.md` and the block notes
> `sysgraph/blocks/<B>/NOTES.md`. Historical record: do not cite as the current design.

# Rulings during step 2b (set 4, S78 to S83)

Supervisor, 2026-12-25, after reading `W-2b.md` and `L-2b.md` in full and the code they cite. These rulings are in
force now and stand beside `BRIEF-2b.md`; where they differ from the charter's text of amendment 3 they prevail, and
the charter is amended at the 2b boundary to say the same (amendment 4). Each is recorded in `process/LEDGER.md` with
the condition I verified. Both supreme rules bind this file as they bind you: check what it says about your block
against the originals before you act on it.

## S78. The folder rule for the producing types: nearest producer (replaces S54)

S54 as written hides true lines. Two cases, both verified in the code:

- `apps/api/server.py:673-686`: `delete_case` removes the whole case folder (`shutil.rmtree(folder)`). W's edge
  `delete_case --writes--> pat:cases/<case>/` would no longer be shown for `chat.json`, which has a generator of its
  own (W, `W-2b.md` §8 point 3).
- `database/tools/pull.py:204-205, 255, 280`: `pull.py --update` replaces the kit files under `database/coverage/`
  by the remote's copies (`is_generated`), files that `coverage.py` and `watch.py` generate. L's edge
  `pull.py::update --writes--> dir:database/coverage/` would stop at all six (L, `L-2b.md` §10).

The rule, for `generates` and `writes` only; every other type passes down as before:

1. **What stands for a node.** The producing edges of a node are its own. A producing edge on a folder (directory,
   set, folder pattern) stands for a node inside only when that node has no producing edge of its own, of either
   type, and no folder between the two has one. This is the nearest producer.
2. **A folder's producing edge speaks of the folder as a whole**: the code makes, fills, clears, replaces or deletes
   it. It is never hidden. For a node inside that has producers of its own, `brief` lists the producing edges of the
   folders around it apart, nearest folder first, under a heading that says so, never among the node's own
   generators and writers. `impact` names the folder and the number of nodes inside that the edge does not stand for.
   No walk passes from the folder's edge into such a node.
3. **Content is stated at the node.** Code that writes the content of a node which has producers of its own (it
   replaces the file, as an update from the remote does) holds a `writes` edge on that node, by §7. A deletion of the
   folder, or its creation, is the folder's edge and is not repeated per node.
4. O2 is unchanged: a generated artefact's generator is its own `generates`, else that of the nearest folder around
   it that has one.

On the boundary snapshot (my script over `sysgraph/out/`): 51 producing edges end on a folder; of the 692 pairs of
such an edge and a node inside, 445 nodes have a `generates` of their own, 218 a `writes` only, 29 neither (23 files
of `dir:database/tools/`, 4 of `samples/`, 2 of `viewer/`, all under `pull.py::update`). Only the 29 are reached
through the folder from now on.

Who does what:

- **T** builds this instead of S54's rule (points 1, 2, 4). Self-test cases to add: `brief
  pat:cases/<case>/chat.json` shows `delete_case` under the folder and not among its writers; `impact
  sym:apps/api/server.py::delete_case` names `pat:cases/<case>/` with the count and enters no node that has
  producers of its own; a file of `dir:database/tools/` is still reached from `pull.py::update`; no walk from
  `sym:optimization/tools/mcp_server.py::State.evaluate` to
  `pat:cases/<case>/intake/products/<run>/index/records.sqlite` rests on the folder's edge.
- **L** writes the `writes` edges of `pull.py::update` onto the generated files of `database/coverage/` that the kit
  carries (point 3), each with its evidence, and looks at its two folder edges onto `pat:database/.pulled/` the same
  way.
- **A, R, W**: nothing is due. I went through your folder edges (A: `Case.case_new`, `call_agent`, the native test,
  `Case.round_set_run`, `codex_adapter.py::prepare`; R: the five onto the products folder; W: `create_case`,
  `delete_case`): each makes, clears or deletes the folder, and the content writes sit at the nodes already. If you
  know one of yours that replaces content of a node with other producers, write it at the node.

## S79. How far clause 3 reaches (charter §7, where a `writes` edge sits)

Clause 3 reads: for `writes` only, the symbol's body builds, changes or brings in the content and hands it down to a
callee that writes it, directly or further down. A symbol that hands on unchanged what it was given holds no edge.

Why: `calls` carries a change from the callee to its caller and never down. Where content moves from a caller down to
the writer, nothing but this edge joins the code that decides the content to the artefact. Verified at
`apps/api/server.py:123-130` (`save` writes whatever document it is given) and `:693-701` (`organize` sets the title
and the archive flag and calls `save(doc)`): without an edge at `organize`, `chat.json` is not in its impact.
Content that a callee returns upwards needs no such edge: the `calls` edge carries it.

W's 19 edges (`W-2b.md` §3b, groups G1 to G5) stand. L's three at `upload.py::main`, `upload_all`, `upload_jur`
stand. A reads the clause the same way. **R and A: apply this reading where you have not**; at the boundary I list,
over the whole graph, the callers of a writer that takes its content as a parameter and that hold no `writes` edge
while another caller of the same writer holds one, and each block judges its rows.

## S80. What clause 2 is for

Clause 2 applies when the path the caller builds names the artefact the edge ends on: a file, or a folder that the
callee lists, fills or clears as a whole. A base folder under which the callee names its own files is a switch: the
caller holds no edge, the loader holds the edges, and `calls` carries the walk.

Verified: `apps/api/atlas.py:59` hands `ROOT / "database"` to L's `Library`, whose constructor appends the table
names itself (`database/tools/mcp_server.py:47-59`): no edge at `atlas.state`, as W decided; the same for A's
`Case._lib`. Against it: `apps/api/server.py:169-171` builds `log/runs/` and hands it to
`orch.next_output_number(folder)`, which counts the names in it: an edge, as W wrote.

## S81. The remote library under clause 1 (L's reading, confirmed)

For the remote the statement or the request stands in the place of the path. The edge sits at the symbol in whose own
lines the statement that names the table, or the request that names the object, is written. A helper that runs any
statement it is given holds none; a caller that passes a table's name and receives the rows holds none; `calls`
carries those walks. Verified at `database/tools/dbsource.py:74-88` (`Remote.query`) and `:91-95` (`Remote.rows`).

## S82. Supabase mode: the class edge onto the remote (clause 4)

The owner maintains two things: the local run and the Supabase library. A class whose instances hold library data
that comes from the remote when `tax_db=supabase`, loaded by its constructor directly or through a loader object it
builds and keeps, holds `reads ext:supabase` with the attribute `when: tax_db=supabase`, beside its edges onto the
folder's tables.

- **L**: your edge `sym:database/tools/mcp_server.py::Library --reads--> ext:supabase` is confirmed (verified:
  `database/tools/mcp_server.py:47-59`).
- **R**: `rule/tools/common.py::Library` loads the same tables from the remote in that mode (verified:
  `rule/tools/common.py:333-350`) and holds six class edges onto the csv files, none onto the remote. Write it, and
  judge your other classes that keep a loaded library by reading their constructors. L's walks show what is missing
  today: from the remote to `eval_cell` the graph goes round the folder through `pull.py --update` (`L-2b.md` §6).
- **No twin at the consumers.** An edge that says a symbol takes loaded rows of a table (clause 1, loaded content)
  stays on the table and gets no second edge onto the remote: the remote is one node, and the class edge says where
  the instance's rows come from in that mode. The limit, which goes into the spec: a consumer that is no method of
  such a class is reached from the remote through its calls, or through the folder's tables.

## S83. For T: a requirement's own state beside a `realised_by` line

`brief` prints the attribute `state` of a `realised_by` edge, which is the state of the realising part; the
requirement's own state is on the node and differs for 23 of W's 143 edges (W's count, `W-2b.md` §6; not re-counted
by me). Print the requirement's state beside the line, each named for what it is. W's sources stay as they are.

## Planned for the 2b boundary

S77: W reviews block T in phase 3 beside its ring review (block T has curated edges and dismissals since phase 2 and
the ring gives it no reviewer). It comes with the phase-3 brief.

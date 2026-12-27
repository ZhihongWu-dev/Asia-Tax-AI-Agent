> **Partly historical.** The contract of the system graph's construction, written and amended four times on 2026-12-25
> (committed in `77f99c4`, 2026-12-26); the construction closed on 2026-12-25 (`sysgraph/process/LEDGER.md`, section
> Rounds, the row "4 | MINORS": "Construction of round 1 closed."). For using and maintaining the graph read
> `sysgraph/sysgraph_spec.md` first; since 2026-12-27 the docstrings of `sysgraph/tools/*.py` cite it as their
> specification. Still cited as current: §7 by the code (the docstring of `mirrored` in `query.py`, what a `mirrors`
> edge records; the STATUS.md line "By the kind of their source (charter §7: …" in `sg_out.py`), by the spec
> (`sysgraph_spec.md` §2.3: "The obligations are the charter's §7 (O1 to O14)" and "(charter §7, clauses 1 to 4)" on
> `reads` and `writes`) and by the blocks' `NOTES.md` and the notes and reasons of their rows; §9 by the code for its
> gates (the docstrings of `selftest.py`, G1, and `sg_curated.py`, G1, G3, G4, G6, G7) and §9.2 by the spec's question
> table (`sysgraph_spec.md` §4.1, header row "question (charter §9.2)"); §5 by `sysgraph/process/campaign/CAMPAIGN.md`
> §4; §2 (the two supreme rules) is restated in CAMPAIGN.md §2; in places the blocks' rows and notes also cite §4.1,
> §5, §6, §9.1 or §11. §4, §6 and §8 are no longer cited by the code or the spec, which states the rules that use and
> maintenance need. §3 (the survey of 2026-12-25; its note on the opening section of AGENTS.md no longer holds since
> commit `77f99c4` removed that section), §10 (the loop of the construction), §12 (its reports) and §13 (its
> amendments) record the construction; §11 holds the construction's hard limits, which the campaign restates in
> CAMPAIGN.md §3. Historical record: do not cite §3, §10, §12 and §13 as the current design.

# System graph: charter of the construction

Supervisor: the main session, acting for the owner. Written 2026-12-25 at commit `6231c76` (branch `ui-shell`).
Amended four times, the same day: at the end of phase 1, after step 1b, at the end of phase 2 and after step 2b
(§13); the text below is the amended text.

This file is the contract of the construction. Every builder and every auditor reads it to the end before doing
anything, and re-opens the part it needs instead of trusting its memory of it. Where a brief and this charter differ,
the charter applies. Where the charter is silent, unclear or wrong, say so in your report: the supervisor decides and
amends it here (amendments are dated in §13).

## 1. Why, and what

The system has grown past what one context window holds. The owner's decision: manage it through a graph.

The deliverable is a typed, directed, multi-dimensional graph of the whole system: small source files with evidence,
a program that builds and checks it, and a program that queries it. Before touching anything one must be able to ask:
what is this; who generates it; which spec governs it and which translation follows; which house rules apply; who
reads and writes it; what must be run after changing it; what else is affected.

Scope: the repository `C:\Coding\Projects\TUM\project_study\Asia-Tax-AI-Agent` as it stands on this machine: every
file git tracks or would track (§4.3), plus the local-only system files that belong to the system (§4.3). The working
papers of the construction under `sysgraph/process/` are records about the graph and stay outside it. What the owner no
longer maintains stays in the graph and is marked (§4.3).

## 2. The two supreme rules

They bind the supervisor, every builder and every auditor. The owner's words, verbatim:

> **至高规定一：先检验条件，再提决策**
> 当你提出逻辑时：条件N→决策R。你必须对条件N进行存在性和充分性检验（思考或根据数据研究），这决定了R需不需要因为N存在或N本身存不存在，也决定了你这条逻辑的必要性。
>
> **至高规定二：先读原记录，不凭记忆**
> 一切涉及引用或基于历史记录、历史数据、或当前规则、设计等一切存在于环境中但不属于你原生自带的知识的回答或工作，严禁依赖记忆，禁止使用记忆或上下文进行，必须查到并阅读了原记录或原数据后再进行
>
> 也就是说，要求、文献、数据、此前的决定，都要读到原件再用。记忆、摘要、之前的输出、子代理的汇报只当线索；查数要写明口径和出处；找不到原记录就说“未核实”。

What they mean in this job:

- **R1.1** Before any decision of the form "N, therefore R" (add an edge, aggregate files into a set, dismiss a
  candidate, dispute an edge, raise a finding, apply a fix), check that N is the case here and that it suffices for R.
  Write the check in one line where the decision is recorded (the edge's `note`, the dismissal's `reason`, the finding).
- **R1.2** A finding whose condition was not verified is void. A fix for a finding you did not re-verify is forbidden:
  if the finding is wrong, dispute it with evidence instead of "fixing" it.
- **R1.3** Do not build machinery for a condition that does not occur in this repository. Check first.
- **R2.1** Every curated node and edge carries evidence: a path and a verbatim quote from the original file. The build
  verifies that the quote is in the file. Behaviour is evidenced from the code that does it; intent, requirement and
  rule from the spec or document that states it.
- **R2.2** Leads are not sources: the AGENTS.md layout table, READMEs, diagrams, file names, the survey in §3, another
  agent's report or edge, your own earlier output, and your memory of a file read earlier. Open the original.
- **R2.3** Every number carries its definition and its source (the command or the build output it comes from).
- **R2.4** What cannot be verified is marked `unverified` with the reason. Never guess, never fill from a name.

## 3. Ground facts (the supervisor's survey, leads only: verify what you use)

| Fact | Value | Source |
|---|---|---|
| Tracked files | 916 | `git ls-files \| wc -l` |
| of them law originals and texts | `database/raw` 319, `database/text` 319, `database/ocr` 18 | `git ls-files <dir> \| wc -l` |
| Tracked code and docs | 58 `.py`, 38 `.ts`/`.tsx`, 51 `.md` | `git ls-files '*.py'` etc. |
| Code lines, tracked | `agent/tools` 11,486 (33 files), `apps/web` 6,227, `optimization/tools` 4,676 (8), `rule/tools` 2,806 (8), `apps/api` 1,403 (3), `database/tools` 789 (4), `validation` 471, `export` 166 | newline count of files with a code extension |
| Local-only system files (git-ignored, present) | the collector kit under `database/`: `tools/*` except the 4 tracked ones (`build.py` 2,357 lines, `upload.py`, `fetch.py`, `pull.py`, `coverage.py`, `owner.py`, `recite.py`, `ocr.py`, `merge.py`, `xfa_text.py`, `watch.py`, `clause_diff.py`, `pairs.py`, `slicers/`), `database_spec.en.md`, `数据库规范.md`, `collection_task_sheet.en.md`, `采集任务单.md`, `scope.csv`, `leads.csv`, `requirements.txt`, `samples/`, `viewer/`, `kit_root/`, `.pulled/`; at the root `.env` and `key.md` (secrets) | `.gitignore`, `git status --short --ignored` |
| Bulk local-only directories | `cases/` (93,499 files), `apps/web/node_modules/` (6,447), `database/index/` (978 MB), `.codex/runtime/`, `.cache/`, `database/samples/`, `export/out/`, `apps/web/dist/`, every `__pycache__/` | directory walk, 2026-12-25 |
| MCP servers | 13 in `.mcp.json`, run from 5 modules: `database/tools/mcp_server.py`, `rule/tools/mcp_server.py`, `optimization/tools/mcp_server.py`, `agent/tools/case_server.py`, `agent/tools/read_server.py` | `.mcp.json` |
| Spec sections | headings are numbered (`## 4. Algorithm`, `### 4.7a ...`); code cites them as `agent/retrieval_spec.md §10` or `(§4.7a)`; 151 `§n` citations in `.py`/`.ts`/`.tsx` | `git grep -o -E "§[0-9]+(\.[0-9]+)*[a-z]?" -- '*.py' '*.ts' '*.tsx' \| wc -l` |
| History | 119 commits on the branch | `git rev-list --count HEAD` |
| Existing graph of the system | none. `agent/tools/impact.py`, `apps/api/atlas.py`, `agent/orchestration_graph.mmd` are product features or diagrams with similar names | file headers |

`AGENTS.md` opens with "Read this first: your task is in `deploy_guide.en.md`" (in the session's working directory a
copy says `merge_guide.en.md`). That section is **not** this job: do not merge, deploy, or open with its ritual.

## 4. The model

### 4.1 Graph, dimensions

A property multigraph G = (V, E). Every node has an id, a kind, a block and attributes. Every edge has a source node,
a type, a destination node, attributes, and belongs to exactly one of eight dimensions (`schema/dims.csv`): D1
structure, D2 code, D3 data, D4 governance, D5 verification, D6 runtime, D7 law content, D8 history. The graph is the
union of the eight layers over one node set, so a query can stay in one dimension or cross them.

The schema is data: `schema/node_kinds.csv` (28 kinds), `schema/edge_types.csv` (42 types, each with its dimension,
what it does to a change (`impact`, `notify`), the direction of flow (`flow`), the kinds allowed at each end, and
whether it is extracted by program `mech` or written with evidence `curated`), `schema/roles.csv` (file roles),
`schema/blocks.csv` (the partition), `schema/scope.csv` (what the owner no longer maintains). Read them; they are short.

**Direction.** An edge reads as a sentence: `src TYPE dst` (`file:rule/tools/build.py generates file:rule/rule.sqlite`).

**Impact.** An edge type does one of three things to a change.

- It **carries** it (column `impact`: `src>dst` or `dst>src`): the far end changes too, and the change travels on from
  there. These are the code, data, runtime and law-content types (D2, D3, D6, D7): a changed callee affects its caller,
  a changed writer its data, changed data its reader, a changed document the rules that cite it.
- It **notifies** (column `notify`: `src>dst`, `dst>src` or `both`): the far end must be run or re-read, and the change
  stops there. These are the governance and verification types (D4, D5): a test is run; a spec, a translation, a
  mirrored copy, a document that mentions the thing is re-read.
- It does neither (D1, D8).

`impact(X)`, the core management query, lists **by distance** the nodes a change of X is carried to, and beside each
layer the nodes it notifies. The start stands for itself and everything inside it (a file holds its symbols, sections
and tables, a class its methods, a section its subsections); a reached symbol, section or table
does not stand for its whole file (the file is shown as its container and not expanded). An edge that ends on a
directory, a set or a folder pattern applies to everything inside it, with one exception for the producing types
(`generates`, `writes`): such an edge stands for a node inside only when the node has no producing edge of its own, of
either type, and no folder between the two has one (the nearest producer is the artefact's). A producing edge on a
folder is written for one of two things: the code acts on the folder as a whole (it makes it, fills it entirely,
clears, replaces or deletes it), or it writes files in it for which the folder stands (they have no node, or no
producing edge of their own); code that rewrites files which all have nodes and producing edges of their own
holds its edges at those nodes (§7). For a node that has producers of its own the folder's edge is never hidden:
`brief` lists it apart under the folder the node lies in ("each acts on its folder as a whole or writes other files
in it"), `impact` names the folder with the number of nodes inside that the edge does not stand for, and no walk
passes from it into the node. A line shown for a node through a folder is the edge on the folder and is judged as
that edge. A class is a
container in the same sense: a `reads` or `writes` edge at a class says that its instances hold the data; it is shown
for the methods of the class, a walk passes from the class into them, and `impact` names the class with the number of
its methods. A notifying edge bound to a file is shown for the symbols, sections and tables inside it as well, the
line naming the binding; a carrying edge is not passed down. At a file that is
not the start of the query and was not reached through a `writes` or `generates` edge into it, the `reads` and
`serves` edges that end on it, or on a folder around it, are not followed: its bytes did not change, so their readers
are not reached. Every other edge passes: a code file that a change reaches as code still carries it to the commands
it exposes and to what it generates. Flow walks need no such rule. The default
depth is 2; deeper layers are counted and listed on request; `--up` gives the mirror: what X depends on.

The closure is deliberately not the answer. The carrying relation of this system has a strongly connected core around
the shared case files (412 nodes on the snapshot `4838ac50e0bc9b23` of ruling S1 in `LEDGER.md`; the build gives the
present size): inside it every node reaches every
other, so the closure of almost any node is the same set of several hundred nodes. The build reports the core in
`STATUS.md`: it is the map of the system's feedback.

**Flow.** The column `flow` states for each type the direction in which control passes or data moves when the system
runs: from the caller to the callee, from a flow node to the next and to the agent it runs, from the agent to its
server, from the writer to the artefact and from the artefact to its reader, from the prompt to the agent, from the law
document to the rule. A *flow walk* takes every step in that direction. A *carry walk* takes every step in the
direction a change travels: B is in the impact of A, A feeds B. Where a result returns to the caller (the evaluator to
the optimizer, a server to the agent that uses it) there is a carry walk and no flow walk. `query.py path A B --flow`
and `--carry` print the shortest; with more than two nodes the walk is printed leg by leg. Among walks of one
length the one that ends on the node asked for is printed before one that ends on a node inside it. The plain `path` takes edges
in either direction and only says how two nodes are related. A negative answer is the graph's, not the system's: the
tools say "the graph has no carry walk from A to B", never that B is not affected.

### 4.2 Ids

Paths are POSIX, relative to the repository root, exactly as on disk, UTF-8 (`file:临时方向.md`). The id forms are in
`schema/node_kinds.csv`. An id is formed from the original, never invented: a `sym:` id must be a definition the
program finds, a `sec:` id a heading the program finds, an `api:` id the method and route as the code declares them.
A curated edge addresses a CSV or sqlite file by its `file:` node; the `table:` nodes under it are the program's.

### 4.3 Universe, sets, patterns, local-only files

- **Universe**: `git ls-files -co --exclude-standard` (tracked files plus new files not ignored), without the working
  papers under `sysgraph/process/`. Every file of the universe is covered exactly once: by its own `file` node or as a
  member of one `set`.
- **Sets**: a block may declare a homogeneous group as one node (`sets.jsonl`: glob and reason), for instance the law
  originals `database/raw/**`. A set is justified by homogeneity (same role, same producer, same consumers), not by
  convenience; code, specs, prompts, configs and tables are never put in a set.
- **Local-only system files**: files that git ignores but the system on this machine consists of (the collector kit,
  §3). Their block declares them in `local_files.jsonl`; they become `file` nodes with `tracked=no`. Secrets (`.env`,
  `key.md`) are declared with role `secret` and are **never opened**; key names come from `.env.example` and the code.
- **Patterns**: runtime artefacts that are not in git are `pat` nodes with placeholders
  (`pat:cases/<case>/intake/facts.json`, `pat:optimization/products/test-<id>/`). One pattern per kind of artefact.
  Placeholder names are fixed: `<case>`, `<run>`, `<round>`, `<agent>`, `<node>`, `<id>`, `<name>`, `<ext>`; a folder
  pattern ends with `/`. A pattern is declared by the block whose code **produces** the artefact (its first evidence
  is the writing code) and belongs to that block; a block that only reads it uses the producer's id. Until the first
  build you may not know that id: write the one the rules give, and reconcile in phase 2 from the build's list of
  dangling ends. The program hangs each pattern under the nearest folder pattern that prefixes its path, or else under
  the nearest directory node that does (`contains`); a pattern with neither is a root.
- **Dangling dependencies are nodes, not dismissals.** A route that a client calls and no server of the system declares
  is an `api` node with `attrs.declared=no`, reached by its `calls_api` edge and exempt from `handled_by`. A key that
  the environment template names and no code reads is an `env` node without a reader. The build lists both in
  `STATUS.md`, with the other defects the graph shows: stale path mentions; section citations that resolve to nothing
  (one that a curated `specifies` edge from the section meant explains, with the citing line as its evidence, is
  listed as explained); rules that read a variable or a predicate and have no golden test, which is the rule layer's
  own criterion; code without a test or a spec; functions and methods that nothing calls (dismissed as such, §7). A
  key that the code sets for a child process and nothing in the repository reads is listed apart from a key that
  nothing reads or sets.
- **Scope.** What the owner has put out of maintenance stays in the graph and is marked. `schema/scope.csv` holds the
  rules and binds nodes to them: a row without `target` states a rule (its `state`, `since` and the owner's words), a
  row with a `target` binds that node and says why. The program writes one `conv:scope.<name>` node per rule and a
  `governs` edge to each target; a target that is no node is an error. `brief` says first that a node, or a container
  of it, is not maintained, and marks an edge whose other end is not maintained; a house rule so bound is shown as no
  longer in force; the build lists the defects that lie
  in such a part apart from those to act on. Only the supervisor changes the table.

### 4.4 Evidence and status

A curated node or edge has `ev`: one or more `{"path": ..., "quote": ...}`. The quote is a verbatim piece of **one
line** of that file (leading and trailing blanks stripped, 10 to 240 characters), specific enough to find the place.
The path is a file of the universe or a declared local-only file; never a secret, never a bulk directory. The build
fails an evidence whose quote is not in the file; when the code changes later, such failures are the list of edges to
re-verify. `status` is `verified` (default) or `unverified` with a `note` giving the reason; acceptance needs zero
`unverified` unless the supervisor waives one in `schema/waivers.csv`.

Mechanical nodes and edges need no quote: the extractor is their evidence, and it records the place (`path:line`).

### 4.5 Changing the schema

The schema belongs to the supervisor. Need a kind or a type that is missing? Do not improvise one and do not bend an
existing one: write the proposal (what, why, three real examples with evidence) in your `NOTES.md` under
`## Schema proposals`. The supervisor decides between phases.

## 5. The partition

| Block | Owner | Paths (longest prefix wins) |
|---|---|---|
| T | toolsmith | `sysgraph/` |
| L | library builder | `database/`, `export/`, `.cache/` |
| R | rule and optimization builder | `rule/`, `optimization/`, `validation/` |
| A | agent builder | `agent/`, `.claude/`, `.codex/`, `.mcp.json`, `cases/` |
| W | web and project builder | `apps/`, `case_end2end/`, `case_end2end_jp/`, `ui/`, and everything else (the root files) |

- A node with a path belongs to the block of its path. A node without a path (`cmd` aside, which has its script's
  path), and every `pat` node, belongs to the block of the file its first evidence is in. `env` and `ext` nodes may be declared by several
  blocks under the same id: the build merges them and keeps every evidence.
- A curated edge is written by the block that owns its **first evidence file**, in that block's `edges.jsonl`.
- **Cut edge**: a curated edge whose ends share no block. Every end block that did not write it countersigns (§8,
  phase 3): two owners stand behind every edge that crosses a border. A signature carries `sig`, the digest the build
  prints for the edge (its ends, type and evidence quotes); when the edge changes, the signature is stale and counts as
  missing.
- A rule that `AGENTS.md` states and a spec states again stays two `conv` nodes, joined by `mirrors` from the spec's
  rule to the house rule (written by the spec's block, countersigned by W). Ids of `conv` nodes are not merged.
- You write only in your own block folder and your own process files. You never edit another block's files: you file
  a finding and its owner fixes it.

## 6. Files

```
sysgraph/
  schema/            supervisor: dims, node_kinds, edge_types, roles, blocks, waivers, scope
  blocks/<B>/        the owner of block B, nothing else:
    sets.jsonl         {"id": "set:<glob>", "glob": ..., "label": ..., "reason": ..., "role": <optional>, "generated": <optional, true>}
    local_files.jsonl  {"path": ..., "reason": ...}
    file_attrs.jsonl   {"path": ..., "role": <roles.csv>, "generated": true|false, "note": ...}   every file node of the block
    nodes.jsonl        {"id": ..., "kind": ..., "label": ..., "attrs": {...}, "ev": [...], "status": ..., "note": ...}
                       attrs of a pat: "generated": true when one generator writes it; of an api: "declared": "no" (§4.3)
    edges.jsonl        {"src": ..., "type": ..., "dst": ..., "attrs": {...}, "ev": [...], "status": ..., "note": ...}
    dismissed.jsonl    {"candidate": <key the build prints>, "reason": ...}
    countersign.jsonl  {"edge": "<src> --<type>--> <dst>", "sig": <from the cut list>, "verdict": "confirm"|"dispute", "reason": ..., "ev": [...]}
    NOTES.md           the block in 60 lines: what it is, entry points, stores, what is unverified, schema proposals
  tools/             toolsmith: build.py, query.py, selftest.py and helpers (standard library only)
  out/               written by the build only: nodes.csv, edges.csv, candidates, cut lists (overwritten each build)
  STATUS.md, MAP.md  written by the build
  sysgraph_spec.md, sysgraph_spec.zh.md   the durable spec (toolsmith, phase 4)
  process/           CHARTER.md, LEDGER.md (supervisor) and per round: construct/, convert/, review/, fix/, audit/   (outside the graph)
```

JSON Lines, UTF-8, one object per line, written with a JSON library (`json.dumps(obj, ensure_ascii=False)`), never
typed with hand-made escaping. An edge is unique by (src, type, dst); several evidences go into its `ev` list.

Tool contract (toolsmith delivers, everyone uses):

```
python sysgraph/tools/build.py                 full build: extract, merge, validate, write out/, STATUS.md, MAP.md (supervisor only)
python sysgraph/tools/build.py --check [--block B]   the same without writing anything; violations, optionally of one block
python sysgraph/tools/build.py --out DIR       a full build that writes its outputs into DIR, a scratch folder outside the
                                               repository: for tests
                                               exit 0 only when errors, open candidates, unsigned cut edges and unverified
                                               items that are not waived are all zero
python sysgraph/tools/selftest.py              every check of the build made to fail once, on a scratch copy; writes nothing
                                               into the repository
python sysgraph/tools/query.py brief <path|id>       role, generator, specs and translations, house rules, scope, readers, writers, tests, impact size
python sysgraph/tools/query.py impact <id> [--dims D2,D3] [--depth N] [--up]
python sysgraph/tools/query.py path <id> <id> [<id> ...] [--dims ...] [--flow|--carry]   more than two nodes: leg by leg
python sysgraph/tools/query.py neighbors <id> [--type T] [--in|--out]
python sysgraph/tools/query.py sample --n N --seed S [--block B] [--source curated|mech] [--type T]
python sysgraph/tools/query.py candidates [--block B] [--open]
python sysgraph/tools/query.py cut --block B [--jsonl]   cut edges that touch B's nodes and still lack B's countersignature, each with its sig
python sysgraph/tools/query.py stats
                                               every query takes --snapshot DIR to read a test build instead of out/
```

The build prints one summary line: `nodes= edges= errors= warnings= open_candidates= uncountersigned= unverified= hash=`.
`hash` is a digest of `out/nodes.csv` and `out/edges.csv`; outputs are sorted and carry no clock time, so the same
sources give the same hash.

## 7. What each block must capture

Mechanical (T, for the whole repository): D1 (tree, coverage, sets, symbols, sections, tables), D2 static imports and
calls, D4 `implements` (section citations in code), `refers_to` (path mentions in text, stale ones reported),
`translates` by naming convention, the scope rules of `schema/scope.csv`, D7 from the library and rule tables (predicates and the golden tests of each rule
included), D8 from `git log`; and the ten **candidate lists**: command-line entry points, environment reads and
writes, data-file names used in code, process launches, dynamic loads, MCP tool registrations, MCP server entries,
HTTP routes, client calls of routes, Python functions and methods that no edge reaches. A candidate is something the
program sees in the code that a curated edge or node should account for.

Curated (L, R, A, W, each for its own block; T for `sysgraph/` itself):

| # | Obligation | Checked by |
|---|---|---|
| O1 | Every file node has a role, and `generated` is set truly | build |
| O2 | Every generated artefact (file, table, set, pattern) has exactly one `generates` edge from its generator | build |
| O3 | Every data artefact a code file reads or writes has a `reads` / `writes` edge (file, table, set, pattern, environment key, a folder taken as a whole, an external store) | candidates, audit |
| O4 | Every command-line entry point is a `cmd` node with `exposes`; every process launch an `invokes` edge | candidates |
| O5 | Every MCP server is an `mcp` node (`served_by` its module); every registered tool an `mcptool` (`exposes`, `offers`) | candidates |
| O6 | Every HTTP route is an `api` node with `handled_by`; every client call a `calls_api` edge, also when no server declares the route (§4.3) | candidates |
| O7 | Every agent, its prompt and definitions (`prompted_by`), its servers (`uses`), the case files it reads itself (`reads` from the agent), and the flow that runs it (`flow`, `flows_to`, `runs`, `exposes` from the code behind each flow node) | audit |
| O8 | Every external program, service and model endpoint is an `ext` node with `depends_on` from the code that calls it | audit |
| O9 | Every spec has `specifies` edges to what it governs, at file level at least and at section level where a section governs one identifiable thing; every master has its `translates` edge | build, audit |
| O10 | Every test or check (script, test table, expected output) has `tests` / `checks` / `expects` edges to its targets | build, audit |
| O11 | W: every goal item of `goals.en.md` and every item of `临时方向.md` is a `req` node with `realised_by` edges and a state; every convention of `AGENTS.md` is a `conv` node with `governs` edges to what it constrains | audit |
| O12 | L, R, A: a prohibition or standing rule that a spec states for the block's files is a `conv` node with `governs` | audit |
| O13 | What is kept consistent by hand has a `mirrors` edge: a constant copied into another file, a rule restated in a second document, a hand-made copy or derivation of a file, a stand-in of a runtime file that a test builds | audit |
| O14 | Every Python function and method is reached: by a `calls` edge, as the code behind an entry (`exposes`) or a route (`handled_by`), or its block says in a dismissal what calls it (a framework) or that nothing does | candidates |

Dismissing a candidate is a decision under R1.1: the reason says what the occurrence really is.

Both forms of a generator stand: `generates` from the `file` that holds the writing code or from the `cmd` that is run;
`brief` shows the code and the command either way; where the generating file exposes more than one command the line
reads "commands of the generating file (the edge does not say which of them write it; the writers are below)". Beside
a `realised_by` line `brief` prints the requirement's own state as well as the edge's `state`, which is the state of
the realising part. The place printed for an edge whose source is a symbol is the hit of its first quote inside the
symbol's own lines, where there is one.

A call or an import that the extractor cannot see (through an object or module handed over, `importlib`, `runpy`) is
curated with `dynamic=yes`. A call through a function that is handed over is curated from the function that hands it
over, not from the helper that calls whatever it is given. A stand-in that a test installs under a production name
is called by the production code when the test runs: a curated `calls` with `dynamic=yes` and the attribute `when`
naming the test.

**Where a `reads` or `writes` edge sits** (O3). At the symbol whose own body does one of four things; the edge's note
says which when it is not the first.

1. **It performs the access.** It opens, reads, writes or deletes the artefact; tests that a named file exists, takes
   its stat or sets its time (the note says so when that is all the body does with it); hands its path to a helper
   that takes the path as a parameter; or takes loaded content (rows, a column, a key) from an attribute of an object
   that holds it, also by `getattr` with a literal name, and also when it only tests whether the content is there
   (the note says so). Loaded content is judged per access: rows the body takes by attribute need the edge, also
   when the same body calls a method of the holder; content that a call returns needs none, the `calls` edge carries
   it. A test that a folder exists is no `reads` onto the folder: an edge on a folder applies to everything inside
   it, and such a test takes nothing of it. An access that only serves the body's write of the same file is covered
   by the `writes` edge and owes no `reads`: a test that the file is there or absent, the comparison of its present
   text with the text about to be written, the copy of the previous version that is kept beside it, the stat of the
   file just written. Where the result also decides whether other artefacts are written (a comparison that stops the
   whole run), it is an access like any other and the `reads` is owed. A copy kept beside a file is an artefact of its
   own, with a `writes` at the body that names it.
2. **It builds the path that names the artefact** which a callee then accesses, or which a program outside the graph
   opens (the note names the program): a file, or a folder the callee lists, fills or clears as a whole. A base
   folder under which the callee names its own files is a switch and gives the caller no edge.
3. **For `writes` only, it builds, changes or brings in the content** (from a file, the terminal, stdin, the command
   line, a child's output, a tool's answer, the return of a reading callee) and hands it to a callee that writes it,
   directly or further down: a value that the artefact stores, as it is or transformed, or by which the callee
   selects what it stores. No edge for a body that hands on unchanged what it was given, for a value that only
   locates an artefact (a case id, a run id in a path, a base folder), for a value a callee only tests in a
   condition, or for a fixed switch; an option of a command that settles which of two versions the callee keeps is
   such a switch, also when it carries names. The row a log keeps about a call is built by the method that logs.
   Content that a callee returns upwards needs no edge.
4. **At a class whose constructor loads the artefact into its instances**, when its methods in general work on it
   (§4.1). A large class that keeps one loaded piece for a few of its methods states it at those methods (clause 1).
   A class edge is not wrong for being coarse; a block may sharpen one at any time.

A caller that only triggers its callee (it passes identifiers or switches, or receives what the callee read) holds no
such edge: the `calls` edge carries the walk, mechanical or curated with `dynamic=yes`.

Code that writes the content of a node which has producers of its own (it replaces the file, as an update from the
remote does) holds a `writes` edge on that node; the deletion or creation of a folder is the folder's edge (§4.1).

For a store that is reached by statements (the remote library, which is one node; a local sqlite file) the statement
or the request stands in the place of the path: the edge sits at the symbol in whose own lines the statement that
names the table, or the request that names the object, is written. The opener of a local store keeps its own edge,
since it opens the file. A helper that runs any statement it is given holds none, nor does a caller that passes a
table's name and receives the rows.

The remote library in Supabase mode: a class whose constructor builds the holder of the library (itself or through an
object it builds, on at least one path) and keeps it as an attribute from which methods of the class take rows holds
`reads ext:supabase` with the attributes `when` and `through`, beside its edges onto the folder's tables. There is no
such edge where the rows are reached by a call, where the object is only handed in, or where the class has no library
attribute, and a consumer's edge onto a table gets no second edge onto the remote. The edge says that the library is
read from the remote in that mode, at the level of the store; which table a method takes is stated at the table.

A `reads` or `writes` edge from a `cmd` node states what the command itself declares as its inputs or outputs (a
docstring, a usage text), or stands where the repository has no code file (the npm built-ins). It never replaces the
symbol edges that O3 asks for, and its absence says nothing.

Code that calls an MCP tool by its name through a client, across a process border, `uses` the tool: `uses` from the
`sym` onto the `mcptool`; `calls` stays a call inside one process. A `mirrors` edge stays on the file and says what is
mirrored in its attribute `what` or its note (there is no node for a module-level constant); the tools print it beside
the edge.

The extractors of the graph read every file of the universe. That is not written as `reads` edges: by the folder rule
it would put the tools into the impact of every file. The house rule that the graph is rebuilt after a change states
it (a `conv` of block T, with the spec). The tools hold `reads` edges onto the files whose form they depend on: the
schema tables, the blocks' sources, the law and rule tables, the configuration files they parse.

A call is resolved from what the code states (the name, an annotation, an assignment from a constructor), never from
a guess at the class of a parameter. A Python function or method that no `calls` edge enters, that is not the code
behind an entry (`exposes`) nor a route's handler (`handled_by`) nor a method the language calls (`__name__`), is a
candidate (O14, key `nocaller:<path>::<qualname>`): a call the extractor cannot see is curated; what a framework
calls, or nothing, is dismissed with that reason, and the build lists what nothing calls among the defects.

## 8. Protocol

One round = phases 1 to 4, then the audit. The supervisor runs the full build between phases, publishes the snapshot
in `out/`, checks the health of the loop (§10) and dispatches the next phase.

| Phase | T | L, R, A, W |
|---|---|---|
| 1 BUILD (reports in `construct/`) | Tools v1 (build with the mechanical dimensions D1, D2, D4, the candidate lists and the validation; query). D7 and D8 here if time allows, else phase 2 | Curated sources of the own block per §7; `NOTES.md` |
| 1b | The tools adapted to the amended schema and rulings (§13) | (wait) |
| 2 CONVERT (`convert/`) | The curated sources of block T; the tool changes of amendment 2; the self-test | Convert the own sources to the amended schema, clear the own violations and reconcile the own candidates. Signatures come after: a signature is bound to the evidence, so an edge is converted before it is signed |
| 2b (`convert/`, files `<you>-2b.md`, and `<you>-2b-close.md` for the closing round on the rulings the step raised) | The tools brought to amendment 3 (§13) | The own sources brought to amendment 3: the `reads` and `writes` edges that a callee holds too are judged by §7 and the others removed; the leads the other blocks' reports give. No signature before it |
| 3 CROSS (`review/`) | Graph metrics and the defects the graph shows in `STATUS.md`; reads every block's sources for systematic defects and files findings; countersigns the cut edges that touch block T's nodes | In this order, on the snapshot: (a) countersign the cut edges that touch the own nodes; (b) review the next block of the ring L → R → A → W → L, and W block T as well; (c) review the mechanical layer on the own turf |
| 4 FIX (`fix/`) | `MAP.md`, the spec in English and Chinese, the tool defects found, a green build | Resolve every finding and every dispute addressed to the block; log each; countersign the cut edges that are new or whose signature went stale |

**Countersign (a).** For each cut edge that touches your nodes, open the evidence and your side of it: `confirm`, or
`dispute` with the reason and your evidence. You sign for what you verified, not for what looks plausible. A check by
program is a verification when the program checks the right thing (the tool is registered under that name, the quote
names the target); the reason then says what was checked and how.

**Ring review (b).** `query.py sample --block <next> --source curated --n 30 --seed <given>`: verify each sampled
edge against its evidence, read in context. Then choose five files of that block yourself, read them, and list the
relations of §7 visible in them that the graph lacks. The review also reads what the audit samples beside edges (G5,
G8): ten dismissals and ten file roles of that block (`sample --what dismissals`, `--what roles`), and ten of its
`reads` and `writes` edges that a callee holds too (the supervisor's list), judged by the four clauses of §7. W
reviews block T in the same way beside block L (the curated
sample, three tool files, and a mechanical sample of block T): the ring alone gives block T no reviewer. File findings in
`process/round-N/review/<you>_on_<owner>.jsonl`: `{"id": "<you>-R<N>-<nn>", "where": ..., "claim": ..., "ev": [...],
"severity": ..., "fix": ...}`.

**Mechanical review (c).** `query.py sample --block <own> --source mech --n 20 --seed <given>`, plus what you know is
missing on your turf (an import the extractor cannot see, a symbol it mis-resolves), and a second sample from the
calls the extractor resolved by name (`attrs.resolution=name`, the supervisor's list): there the receiver's class is
what the code states some lines away, which the reader of the code can check. Findings go to
`process/round-N/review/<you>_on_T.jsonl`. The rows of `schema/scope.csv` that bind your nodes are part of this review:
is each target only what its rule names, and is a node of yours missing? Those findings go to `<you>_on_S.jsonl`; the
supervisor owns them.

**Fix.** Each finding gets a line in `process/round-N/fix/<block>.jsonl`: `{"finding": ..., "action":
"fixed"|"disputed", "what": ..., "ev": [...]}`. Re-verify the finding first (R1.2). The supervisor rules on disputes
from the originals.

## 9. Acceptance: gates and audit

Three auditors, independent of the builders, audit the same build (the same `hash`). The construction is accepted
when all three return PASS in the same round.

| Gate | What must hold | How it is checked |
|---|---|---|
| G0 | Nothing outside `sysgraph/` was changed; no secret was read or printed; no leftover caches | `git status`, the reports, the scratch folders |
| G1 | The build exits 0, twice in a row with the same hash; the schema holds (registered kinds and types, allowed end kinds, well-formed ids, no dangling end, no duplicate); `selftest.py` exits 0 | build, self-test |
| G2 | Coverage: every file of the universe covered exactly once; every declared local-only file exists; every file node has a role given by its block | build |
| G3 | Evidence: every curated node and edge has an evidence found in its file; zero `unverified` outside `waivers.csv` | build |
| G4 | Invariants: `contains` is a tree under the repository; every artefact with `generated=true` has exactly one generator and nothing else has one; the generation chain has no cycle; every translation has one master | build |
| G5 | Reconciliation: zero open candidates; the dismissals are sound | build, sampling |
| G6 | Every test file and test table has a target; every spec has `specifies` edges | build |
| G7 | Every cut edge is countersigned `confirm` with a current `sig`; no open dispute | build |
| G8 | Faithfulness: in a seeded sample of at least 100 curated edges (every block and every type in use represented), 60 mechanical edges, 20 dismissals and 30 file roles, at most 2 curated edges, 1 mechanical edge, 1 dismissal and 1 role are wrong, and no error is systematic | auditor AF |
| G9 | Completeness: of at least 30 files read by the auditor (seeded, weighted to code and specs, every block), at least 90% show no relation of §7 that the graph lacks, and none lacks a `generates`, `tests` or file-level `specifies`; the seven end-to-end paths of §9.1 hold leg by leg (a leg may be asked with stations): `query.py path` prints for each leg a flow walk or a carry walk (§4.1) that is the mechanism the auditor reads in the originals, every step true and no node on it that the real chain does not pass | auditor AC |
| G10 | Use: at least 11 of 12 management questions (§9.2) are answered correctly by `query.py`, each with the invocation the spec documents for its type, against ground truth the auditor derives from the originals; `MAP.md` is at most 200 lines and true; the spec exists in English and Chinese and matches the tools; the maintenance procedure works when tried on a scratch copy (a changed line makes its evidence stale, a new file is reported uncovered, a new entry point appears as a candidate) | auditor AS |
| G11 | The supreme rules were kept: every number in `STATUS.md`, `MAP.md` and the spec is printed by the build or carries definition and source; nothing unverified is stated as fact | all three, each in its lens |

An edge is **wrong** when its ends, type or direction do not follow from its evidence read in context, or the evidence
does not bear on it. An error is **systematic** when one cause produced five or more wrong items.

Severity. **Blocker**: a gate's program check fails or is vacuous (it cannot fail); a systematic error; a breach of
§11 that changes the repository outside `sysgraph/`, opens or prints a secret, runs a forbidden program or writes to
git (a read-only search inside a closed folder that was disclosed and whose output was not used is a note, not a
finding). **Major**: a sampled threshold exceeded; a wrong `generates`, `governs`, `tests`, file-level `specifies` or cut
edge; a management question answered wrongly. **Minor**: an isolated wrong edge within the threshold, wording,
presentation. Verdict PASS = no blocker and no major. Minor findings are fixed after the pass and verified by the build.

Audit files: `process/round-N/audit/<AC|AF|AS>.md` (first lines: `verdict:`, `hash:`, then gates, method with seeds
and counts) and `<AC|AF|AS>.jsonl`, one finding per line: `{"id": "AF-R1-07", "severity": ..., "gate": ...,
"owner_block": ..., "where": ..., "claim": ..., "ev": [...], "fix": ...}`. Every finding states the verified
condition (R1.2). Auditors write nowhere else.

### 9.1 End-to-end paths (AC)

Each arrow is a leg. That some walk exists proves nothing: inside the cores that `STATUS.md` reports one always does.
The auditor first reads in the originals how the system gets from one station to the next, then asks the graph. A leg
may be asked with stations: the auditor names the nodes it read in the originals between the two ends, and the leg
holds when the walk through them is the mechanism; the shortest walk between two stations need not be it.

1. the chat endpoint (`POST /api/cases/{case_id}/messages`) → the front agent → the intake files of a case; and that
   endpoint when the front's turn ends with a start, or the run endpoint (`POST /api/cases/{case_id}/run`) → the
   orchestrator command → its flow → the analysis agent
2. the intake files → the optimizer run → the products of a run
3. the products → the analysis agent → the report blocks → the PDF renderer → the PDF
4. the library tables and the rule tables → the evaluator (`rule/tools/eval.py`) → the optimizer → the products of a
   run; and beside it: the rule tables → the rule build → `rule/rule.sqlite` and `rule/STATUS.md`
5. the library build → `database/clause.csv` → the law index (`agent/tools/law_index.py`, `database/index/`) → the
   `tax-read-*` servers → an agent
6. a UI component → an endpoint → the code that handles it
7. the library tables → the upload (`database/tools/upload.py`) → the remote library → its readers
   (`database/tools/dbsource.py`, and through it the evaluator and the law index); and the remote → `pull.py --update`
   → the folder

### 9.2 Management questions (AS chooses 12, at least one of each type)

Who generates this file, and may it be edited by hand · which tests and checks to run after changing this symbol ·
which code implements this spec section, and which translation must follow · a library document is cut anew: which
parameters, rules, decisions and tests are affected · who reads and who writes this case file · which house rules
govern this path · what the report PDF depends on, upstream · which environment keys and externals this component
needs · what realises this requirement · which MCP tools this agent can call and which code serves them.

An answer about what is affected or what is needed is the layered list of §4.1. It is correct when every item at
distance 1 is true by the originals and no true one is missing, and when the items the auditor samples from the deeper
layers are reached by chains of true edges.

## 10. Rules of the loop, and its health

- **State lives in files.** Sources, findings, fix logs, verdicts: everything the next phase needs is a file under
  `sysgraph/`. Nobody relies on what an agent remembers or reported in chat (R2.2).
- **No moving goalposts.** Auditors judge against §9 as written. A good idea beyond it goes to the audit file under
  `## Suggestions` and does not affect the verdict.
- **Every round audits the whole.** After fixes, each auditor first re-checks its earlier findings (closed or open,
  with evidence), then runs its gates again with a new seed. All three verdicts must name the same `hash`.
- **Convergence.** The supervisor tracks open blockers and majors per round. A round that does not lower them is
  analysed before the next starts (unclear criterion, systematic cause, dispute), and the charter is amended if needed.
- **Disputes.** Owner and finder disagree: the supervisor reads the originals and rules; the ruling is logged in
  `LEDGER.md` with its evidence.
- **Cache hygiene.** Scratch files go to your own folder
  `C:\Users\L8770\AppData\Local\Temp\claude\f85b62f735f29ba8\00bebc49-e04d-4a3e-b33b-70107585aae2\scratchpad\sysgraph\<you>\`
  and you delete them before you end a phase. Run Python with `PYTHONDONTWRITEBYTECODE=1`. Nothing is written into
  the repository outside `sysgraph/`; `sysgraph/out/`, `STATUS.md` and `MAP.md` are written by the supervisor's full
  build only (use `--check`, or `--out` with a scratch folder outside the repository, otherwise). At
  every phase boundary, with no agent running, the supervisor measures and cleans: scratch folders of the finished
  phase, stray caches, free disk space; the numbers go into `LEDGER.md`.

## 11. Hard limits

- The repository outside `sysgraph/` is **read-only**. No edits, no formatting, no "small fixes" to code, specs or
  tables. A defect you notice in the system goes into your report under `## Seen in the system`.
- Never open `.env` or `key.md`, nor a file under `.codex/runtime/` or `.codex/claude-runtime/` (the homes of the two
  CLIs: `.gitignore` lists them with the secrets); never print a credential. Environment keys are names from
  `.env.example` and the code.
- Never run: `database/tools/upload.py`, any fetch or collection tool, the orchestrators or agents, optimizer runs or
  test batteries, `npm`, anything that calls a model or the network, anything that writes outside `sysgraph/` and your
  scratch folder. Reading files, read-only `git` commands, scripts that only read, and the sysgraph tools are fine.
- No `git add`, commit, push, stash, checkout, reset or branch change. The supervisor handles git.
- Do not search inside the bulk directories of §3 or inside `database/raw/`, `database/text/`, `database/ocr/` (law
  originals: they are sets). Search with `git grep` or with explicit paths.
- Python: `C:/Coding/Anaconda/envs/tax/python.exe -X utf8`. The shell's working directory resets after each command:
  start each with `cd /c/Coding/Projects/TUM/project_study/Asia-Tax-AI-Agent &&`. If a command is answered with
  "Repeat the identical Bash call once now", repeat it once unchanged.
- Sysgraph code follows the house style: standard library only, short functions, comments only where the reason is
  not obvious, English.

## 12. Reports

Your detailed report is a file: `process/round-N/<phase>/<you>.md`, the phase folder being `construct`, `convert`,
`review`, `fix` or `audit` (method, counts with definition and source, the
files you read in full and in part, what is unverified, `## Seen in the system`, `## Schema proposals`). Your final
message to the supervisor is at most 200 words: what you delivered (paths), the main counts, what is open or
unverified, what you need from others. The supervisor reads the files, not the chat.

## 13. Amendments

**Amendment 1, 2026-12-25, at the end of phase 1 of round 1.** It writes into this charter and into `schema/` the
rulings S1 to S39 of `LEDGER.md`; each ruling stands there with the condition the supervisor verified and its source.
The text above is the amended text. What changed:

| Where | Change | Rulings |
|---|---|---|
| §4.1, `edge_types.csv` | Impact is layered by distance; types carry a change (`impact`) or notify (`notify`); no closure; `--up`; flow walks. `serves` now carries `dst>src` | S1, S2, S38 |
| `edge_types.csv`, `node_kinds.csv` | 42 types and 28 kinds: new type `uses_pred` and kind `pred`; new type `mirrors`; `tests` and `calls` are `mech+curated`; `writes` may end on `env`, `ext`, `dir`; `reads` on `ext`, `dir` and may start at an `agent`; `documents` may end on `env`, `ext`; `exposes` on `flow`; `contains` joins patterns; `api` and `env` definitions widened | S3 to S5, S15 to S20, S22, S23, S29 to S33 |
| §1, §4.3 | `sysgraph/process/` is outside the universe; patterns form a containment forest; dangling dependencies are nodes | S22, S30, S35 |
| §4.2 | A CSV is addressed by its `file:` node | S27 |
| §5, §6, G7 | A cut edge's ends share no block; a signature carries `sig`; restated rules are joined by `mirrors` | S9, S17, S37 |
| §6 | `sets.jsonl` and pattern attributes; the exit code of the build; `--out`; the phase folder `construct/` | S6, S8, S12, S36 |
| §7 | Nine candidate lists; O3, O6, O7 widened; O13 (`mirrors`); both forms of a generator | S4, S7, S17, S34 |
| §8 | Step 1b; block T's sources move to phase 2; conversions in phase 2 (d); late signatures in phase 3 | S39 |
| §9 | Paths 4 and 5 corrected (the supervisor had written them without opening the code); paths are flow walks; what a correct layered answer is; a disclosed read-only search is a note | S24, S26, S28, S38 |
| not in this charter | Leave for T: `blocks/T/NOTES.md` may exceed 60 lines until the spec exists; one documented invocation per question type; the defects report in `STATUS.md` | S11, S13, S25 |

**Amendment 2, 2026-12-25, after step 1b of round 1.** It writes into this charter and into `schema/` the rulings S40
to S51 of `LEDGER.md`: T's report of step 1b, and the owner's scope decision of the same day. What changed:

| Where | Change | Rulings |
|---|---|---|
| §1, §4.3, `schema/scope.csv`, `node_kinds.csv`, `edge_types.csv` | Scope rules: what the owner no longer maintains stays in the graph and is marked; `conv` and `governs` are `mech+curated` | S40 |
| §4.1, `edge_types.csv` | Column `flow`: the direction of flow of every type and the only source of it; `flows_to` flows, `prompted_by` flows into the agent; carry walks; a notifying edge bound to a file is shown for what the file contains; the size of the core names its snapshot | S41, S42, S44, S46 |
| §4.3, `edge_types.csv` | A class contains its methods; a pattern outside every folder pattern hangs under the nearest directory node | S45, S47 |
| §6 | `scope.csv`, `selftest.py`, the folder `convert/`; the contract gains `--snapshot`, `path` with stations and `--carry`, `cut --jsonl`; `--out` wants a folder outside the repository | S42, S48, S49 |
| §8, §5, §12 | Four phases: 2 CONVERT, 3 CROSS, 4 FIX; the scope table is reviewed with the mechanical layer | S40, S50 |
| §9 | G1 asks the self-test; G9 is judged leg by leg on the mechanism; path 1 corrected (the supervisor had written it without opening the code, the third such path) | S42, S43, S49 |
| not in this charter | `sig` covers the evidence paths; a `setdefault` asks for `writes`; the tools stand without a spec until phase 4 | S48, S51 |

**Amendment 3, 2026-12-25, at the end of phase 2 of round 1.** It writes into this charter and into `schema/` the
rulings S52 to S76 of `LEDGER.md`: the reports of phase 2. What changed:

| Where | Change | Rulings |
|---|---|---|
| §7 | Where a `reads` or `writes` edge sits: at the symbol that performs the access, builds the path or hands down the content, or at the class that holds the data; a caller that only triggers holds none | S52 |
| §7, `edge_types.csv` | `uses` may start at a `sym` and end on an `mcptool` (code that calls a tool by its name); `flow` is no source kind of it | S53 |
| §4.1 | The folder rule stops for `generates` and `writes` at the nearest generator; a class is a container; a code file reached as code does not pass the change to the readers of its bytes; a negative answer is the graph's | S54, S55, S59, S60 |
| §4.3 | The defects list: only conditioned rules count as lacking a test, keys set for a child process stand apart, an explained citation is listed as explained, functions and methods no edge reaches; `brief` marks an edge to a part out of maintenance | S56, S65, S71 |
| §4.1, `edge_types.csv` | A section contains its subsections | S66 |
| §7 | The extractors' reading of the universe is no edge; a call is never resolved from a guessed class; a tenth candidate list and O14: functions and methods that no edge reaches | S69, S71 |
| §6, §11 | The spec is the toolsmith's work of phase 4 (the supervisor's slip in amendment 2); the homes of the two CLIs are closed like the secrets | S72, S75 |
| §8 | Step 2b: sources and tools brought to this amendment before any signature | S63 |
| §9, §9.1 | Path 7, the remote library; a leg may be asked with stations | S61, S62 |
| `schema/scope.csv` | Eight targets: `env:site_url`, the five routes no server declares, and the sign-in and sign-out stubs (corrects S40) | S64 |
| not in this charter | Declined: `reads` from an external and `configures` onto one, `mirrors` onto a table or a requirement, a node for a module-level constant, mechanical `reads` and `checks` of the tools onto the blocks' sources, a check for a waiver that names nothing. Confirmed as built: the roles of the sources, a role stated ahead, violations of no block, the reserved ids of the scope rules, a schema table that cannot be read ends the run. For T: the lists the tools can read from the schema, the path mentions that rest on a pattern | S56 to S58, S68, S70, S73, S74, S76 |

**Amendment 4, 2026-12-25, after step 2b of round 1.** It writes into this charter the rulings S77 to S114 of
`LEDGER.md`: what the reports of step 2b and of its closing round raised. S78 to S113 were in force for the sources
and the tools from the moment they were issued (`process/round-1/convert/RULINGS-2b.md`, `RULINGS-2b-close.md` and
`RULINGS-2b-close-2.md`). What changed:

| Where | Change | Rulings |
|---|---|---|
| §4.1 | The folder rule for `generates` and `writes` takes the nearest producer; what a producing edge on a folder is written for; the folder's edge is shown apart and never hidden (corrects S54 and a sentence of S78, both the supervisor's errors) | S78, S84, S112 |
| §4.1 | At a file that was not reached as data the readers of its bytes are not followed; every other edge passes (the supervisor's wording of S59 was too narrow) | S91 |
| §4.1 | `path` prints the walk that ends on the node asked for before one that ends inside it | S92 |
| §7 | Where a `reads` or `writes` edge sits, clause by clause: a test of presence, loaded content judged per access and taken also by `getattr` or by a test, an access that only serves the write of the same file (1); the path that names the artefact, also when an external program opens it (2); how far the content clause reaches, an option of a command being a switch (3); class or method (4); content written into a node that has producers of its own is stated at the node | S78 to S80, S85, S87, S95, S98, S99, S104, S106, S110, S111 |
| §7 | Stores reached by statements, the remote and a local sqlite file: the edge sits where the statement is written. The class edge onto the remote in Supabase mode; no second edge at the consumers | S81, S82, S86, S100 |
| §7 | A `reads` or `writes` from a `cmd` node; a call through a function handed over; a test's stand-in under a production name | S88, S93, S96 |
| §7 | `brief`: a requirement's own state beside a `realised_by` line; the commands of a generating file; the place printed for an edge | S83, S94, S97 |
| §8 | W reviews block T in phase 3; the closing round of step 2b | S77 |
| §8 | Phase 3 also reads what the audit samples: dismissals, file roles and the `reads` and `writes` edges that a callee holds too in the ring review; calls resolved by name in the mechanical review | S114 |
| not in this charter | Closed: the path mentions that rest on a pattern (S76). Declined for round 1, the limits go into the spec: a node for a nested function registered as an entry; an edge onto the remote at every symbol that takes rows; a node per table of the remote; a walk through a symbol that several callers share knows no call site; no carry walk from a file to its `.prev` copy. Matters of one block: who declares `ext:supabase`, the `.prev` copies of case files, sections 9.6 and 9.8 of the orchestration spec (row 294 corrects S103, the supervisor's wording). Confirmed as built: three wordings of the tools beyond the letter, the place printed for an edge stays with its first quote, an aggregate the constructor computed is no loaded content, a question to git about a folder is no `reads` | S86, S89, S90, S101 to S103, S105, S107 to S109, S113 |

**Amendment 5, 2026-12-25, at the end of phase 4 of round 1.** The rulings S115 to S127 of set 8 bind as charter text;
their full wording, with the condition each rests on, is `process/round-1/review/RULINGS-3.md`. In short:

| Where | Change | Rulings |
|---|---|---|
| §4.1, `schema/` | `contains` may end on `req`: a requirement item hangs under the innermost section that holds its evidence line, else under its file | S123 |
| §4.3 | A pattern names a place, not a kind of file wherever it lands; an output at a place only the user names, or outside the checkout, is not modelled and is stated in the block's notes | S119, S120 |
| §7 | `exposes`: the function that declares the entry with its interface, and the function(s) it hands the entry's work to; a bare registration by name declares nothing | S115, S127 |
| §7 | O9 is met at section level; a file row that repeats a section row is not written | S116 |
| §7 | A helper that opens any local table by name holds no `reads`; the caller that names the table does. S95's "method that logs" is the method whose call is logged. S93 applies to objects whose class varies with the caller | S118, S121, S122 |
| §4.3, §7 | A citation that names no spec of the repository is explained like a stale path (`cite:` key) | S117 |
| §6 | The build's per-block columns `to_sign` and `own_disputed` replace `cut_to_sign`; the extractor's forms of S124 | S124, S125 |
| §8 | Phase 4 runs in two steps: 4a the fixes, 4b the signatures of cut edges that are new or stale | (the supervisor's brief `process/round-1/fix/BRIEF-4b.md`) |

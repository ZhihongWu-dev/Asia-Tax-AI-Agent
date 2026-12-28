# The system graph: specification

This English text is the master; `sysgraph_spec.zh.md` is its Chinese translation, and where the two differ this
version applies. It describes the graph of the software system in this repository, the tools that build and ask it,
and how it is kept true. The rules of its construction are in `sysgraph/process/CHARTER.md` and the rulings in
`sysgraph/process/LEDGER.md` (working papers outside the graph); rulings are cited here by their number (S1, S2, ...).
This spec states no count of the graph: every count is printed by the build in `STATUS.md` and `MAP.md`, and a number
written below is a definition (a constant of the tools, named with its file).

## 1. What the graph is

### 1.1 Nodes, edges, dimensions

A typed multigraph. A node has an id (`<kind>:<rest>`), a kind, a block and attributes; an edge has a source, a type,
a destination and attributes, reads as a sentence (`src TYPE dst`) and is unique by the three. Each type belongs to
one of eight dimensions (`sysgraph/schema/dims.csv`): D1 structure, D2 code, D3 data, D4 governance, D5 verification,
D6 runtime, D7 law content, D8 history. Mechanical nodes and edges are extracted by the program on every build, from
the working tree and from `git log`; curated ones are written by the blocks, each with evidence (§2.3). An edge that
both write counts as `mech+curated`.

The schema is data in `sysgraph/schema/` and belongs to the supervisor: `node_kinds.csv` (kind, id form, source),
`edge_types.csv` (type, dimension, `impact`, `notify`, `flow`, source, allowed end kinds), `roles.csv` (file roles),
`blocks.csv` (the partition), `scope.csv` (what the owner no longer maintains), `waivers.csv` (unverified items the
supervisor accepts). A kind or type that is missing is proposed in the proposer's `NOTES.md`, never improvised.

What an edge does to a change is its type's word in `edge_types.csv`: it **carries** it (`impact` `src>dst` or
`dst>src`: D2, D3, D6, D7; the far end changes too and the change goes on from there), it **notifies** (`notify`:
D4, D5; the far end is run or re-read and the change stops there), or neither (D1, D8). The column `flow` states the
direction in which control passes or data moves when the system runs.

### 1.2 Node kinds

| kind | id | written by |
|---|---|---|
| `repo`, `block`, `dir`, `sym`, `sec`, `table` | `repo:.`, `block:<B>`, `dir:<path>/`, `sym:<path>::<qualname>`, `sec:<path>#<anchor>`, `table:<path>[::<name>]` | the program |
| `file` | `file:<path>` | the program; its block states its role (`file_attrs.jsonl`) |
| `set` | `set:<glob>` | a block (`sets.jsonl`): a homogeneous group of files of the universe |
| `pat` | `pat:<path with placeholders>` | the block whose code produces the runtime artefact |
| `cmd`, `mcp`, `mcptool`, `agent`, `flow`, `api`, `env`, `ext`, `req`, `dec` | as in `node_kinds.csv` | a block (`nodes.jsonl`) |
| `conv` | `conv:<slug>` | a block; `conv:scope.<name>` the program, from `scope.csv` |
| `jur`, `slot`, `lawdoc`, `param`, `rule`, `lawdec`, `var`, `pred` | as in `node_kinds.csv` | the program, from the law and rule tables |

Paths are POSIX, relative to the repository root, as on disk, UTF-8. Placeholders of a pattern are fixed: `<case>`,
`<run>`, `<round>`, `<agent>`, `<node>`, `<id>`, `<name>`, `<ext>`; a folder pattern ends with `/`. An id is formed
from the original, never invented: a `sym:` id is a definition the program finds, a `sec:` id a heading it finds
(the number when the heading starts with one, else its slug), an `api:` id the method and route as declared.

### 1.3 Edge types

| dimension | types |
|---|---|
| D1 structure | `contains` (the tree: directory, file, set, symbol, section, table, pattern; a class contains its methods, a section its subsections, a file or section its requirements) |
| D2 code | `imports`, `calls`, `invokes` (a process launch), `exposes` (code behind an entry point: a command, a tool, a flow node) |
| D3 data | `reads`, `writes`, `generates`, `configures`, `serves` |
| D4 governance | `specifies`, `implements` (a section cited in code), `translates`, `governs` (a house rule), `realised_by` (a requirement), `decides`, `documents`, `refers_to` (a path written in a text), `supersedes`, `mirrors` (kept consistent by hand) |
| D5 verification | `tests`, `checks`, `expects` |
| D6 runtime | `runs`, `flows_to`, `prompted_by`, `uses`, `served_by`, `offers`, `calls_api`, `handled_by`, `depends_on` |
| D7 law content | `in_jur`, `in_slot`, `cites`, `uses_param`, `uses_var`, `uses_pred`, `interpreted_by`, `overrides`, `stored_as` |
| D8 history | `cochanges` |

`edge_types.csv` gives for each type its meaning, the kinds allowed at each end and whether the program, a block or
both write it. The build refuses an edge whose ends are not allowed, and an edge from a node to itself (a curated
`flows_to` excepted): a call of a function to itself is no edge (no self-loops, §6).

### 1.4 Universe, sets, patterns, local-only files, scope

- **Universe**: `git ls-files -co --exclude-standard` (tracked files and new files git does not ignore) without the
  working papers under `sysgraph/process/`, plus the outputs of the build (`sysgraph/out/*.csv`, `STATUS.md`,
  `MAP.md`), counted whether written yet or not. Every file of the universe is covered exactly once: by its own `file`
  node or as the member of one `set`. Code, specs, prompts, configs and tables are never put in a set.
- **Local-only files**: files git ignores but the system on this machine consists of, declared in `local_files.jsonl`
  (`tracked=no`). A credential file is declared with role `secret` and never opened; nor is any file under
  `.codex/runtime/` or `.codex/claude-runtime/` (S72).
- **Patterns**: runtime artefacts that are not in git, one pattern per kind of artefact. The program hangs a pattern
  under the nearest folder pattern that prefixes its path, else under the nearest directory node above it (S47).
- **Requirements**: the program hangs each `req` under the innermost section of its file whose lines hold the first
  evidence line the requirement has in that file, else under the file (S123).
- **Scope**: `schema/scope.csv` states rules (`state`, `since`, the owner's words) and binds nodes to them. The program
  writes `conv:scope.<name>` and a `governs` edge to each target. A part bound to a rule with state `not_maintained`
  stays in the graph and is marked: `brief` says so first, a house rule so bound shows as no longer in force, and
  `STATUS.md` lists the defects of such parts apart. Only the supervisor changes the table.

## 2. Who writes what

### 2.1 The blocks and their sources

| block | owns (`schema/blocks.csv`) |
|---|---|
| T | `sysgraph/`: the tools, the schema files as files, the blocks' source files as files, the build's outputs |
| L | `database/`, `export/`, `.cache/` |
| R | `rule/`, `optimization/`, `validation/` |
| A | `agent/`, `.claude/`, `.codex/`, `.mcp.json`, `cases/` |
| W | `apps/`, `case_end2end/`, `case_end2end_jp/`, `ui/` and every path no other block claims |

Each block writes only under `sysgraph/blocks/<B>/` (one JSON object per line, written with a JSON library):

| file | one row |
|---|---|
| `sets.jsonl` | `{"id": "set:<glob>", "glob": ..., "label": ..., "reason": ..., "role": <optional>, "generated": <optional>}` |
| `local_files.jsonl` | `{"path": ..., "reason": ...}` |
| `file_attrs.jsonl` | `{"path": ..., "role": <roles.csv>, "generated": true or false, "note": ...}` for every file node of the block |
| `nodes.jsonl` | `{"id": ..., "kind": ..., "label": ..., "attrs": {...}, "ev": [...], "status": ..., "note": ...}` |
| `edges.jsonl` | `{"src": ..., "type": ..., "dst": ..., "attrs": {...}, "ev": [...], "status": ..., "note": ...}` |
| `dismissed.jsonl` | `{"candidate": <key>, "reason": ...}` (§5.5) |
| `countersign.jsonl` | `{"edge": "<src> --<type>--> <dst>", "sig": ..., "verdict": "confirm" or "dispute", "reason": ..., "ev": [...]}` |
| `NOTES.md` | the block in 60 lines: what it is, entry points, stores, what is not modelled, what is unverified, schema proposals |

A node with a path (`cmd`, `mcptool`, `req`) is declared by the block of that path, any other by the block of its
first evidence file; `env` and `ext` may be declared by several blocks (one node). An edge is written by the block
of its first evidence file (`edge.writer`). A **cut edge** is a curated edge whose ends share no block; every end
block that did not write it countersigns it (§5.5). The roles of the blocks' source files stand in T's
`file_attrs.jsonl`. The schema is the supervisor's; `sysgraph/out/`, `STATUS.md` and `MAP.md` are written only by the
supervisor's plain build (S12).

### 2.2 What the program extracts

- **D1**: the tree of directories and files, sets, Python symbols (top-level functions and classes, methods under
  their class), TypeScript exports (by regular expression, first line only), Markdown sections (a subsection under the
  section above), CSV headers and sqlite schemas as `table` nodes (rows are never opened; `database/clause.csv` is
  never opened), patterns and requirements in the tree (§1.4).
- **imports** (Python): the program replays `sys.path` per file (`resolution` `sibling`, `syspath`, `inherited`;
  `lazy=yes` inside a function); TypeScript: relative specifiers only.
- **calls** (Python), from what the code states, never from a guess: `exact` for a same-file definition, a
  from-import, `module.name`, `module.module.name`, a re-exported name, `self.m`, `super().m`, class and base-class
  methods, `Class(...).m()` also as `module.Class(...)` and `module.module.Class(...)`; `name` where the receiver's
  class is stated some lines away: `v = Class(...)`, an annotation (`def f(g: Graph)`, also as a string,
  `Optional[Class]`, `Class | None`), a function whose return annotation names the class or whose every return gives
  one class, an attribute that the instances of a known class hold (also through several steps and set from a
  conditional expression whose arms give one class or `None`, S124), a function whose every return gives one module
  of the repository (`imp().impact(...)`, `pm = self.panel_mod(); pm.build(...)`, S124), and a tuple assignment piece
  by piece. A call in a lambda that is a parameter default belongs to that function (S124), unless the lambda uses a
name that is also a parameter of the function. An instantiation gives an
  edge to the class and one to its `__init__` (`via=instantiation`). What is not resolved is listed in §6.
- **implements**: a `§n` in a comment or docstring of code, resolved to a section of the document named before it,
  of a spec named in words, of the next item of a list, or, for a bare `§n`, of the document named last in the same
  comment, the spec named at the head of the file, or the one other document the file names that has that section.
  Citations of the working papers under `sysgraph/process/` are no edges. What does not resolve is listed in
  `STATUS.md` (§5.5).
- **refers_to**: a literal path in a text file, from the section around it; a path that exists nowhere is a stale
  mention (§5.5).
- **translates**: `<name>_spec.md` to `<name>_spec.zh.md` under `agent/`, `rule/`, `optimization/` (AGENTS.md,
  Conventions); every other pair is curated.
- **governs** from the scope rules (§1.4).
- **D7** from the library and rule tables: `cites`, `uses_param` (also every parameter `<prefix>_<x>` that a condition
  `listed(<prefix>, <var>)` can name, marked `via=listed`, S124), `uses_var` (also from a derived variable to its
  inputs, `via=inputs`), `uses_pred`, `interpreted_by`,
  `overrides`, `in_jur`, `in_slot`, `stored_as`, and `tests` from `table:rule/rule_test.csv` to every rule with a
  golden test. A rule whose effect is `schedule:<base>_bracket_1_rate` reads every band of the schedule and the two
  amounts the evaluator puts through it (`other_taxable_income`, `amount_payee_ccy`), marked `via=schedule`.
- **D8** `cochanges`: two file nodes that at least `MIN_COMMITS` commits of at most `MAX_FILES` file nodes changed
  together (`sysgraph/tools/sg_history.py`: 2 and 25).
- **Candidates**: ten lists of what the program sees in the code that a curated node or edge should account for
  (§5.5).

### 2.3 What a block writes

Every curated node and edge has `ev`: one or more `{"path": ..., "quote": ...}`; the quote is a verbatim piece of one
line of that file, `QUOTE_MIN` to `QUOTE_MAX` characters, warned as vague when it stands on more than `VAGUE` lines
(`sysgraph/tools/sg_curated.py`: 10, 240, 3). The path is a file of the universe or a declared local-only file,
never a secret, a closed folder or an output of the build. `status` is `verified` or `unverified` with a note; the
place shown for an edge is the first hit of its first quote, inside the source symbol's own lines where it stands
there (S97). The obligations are the charter's §7 (O1 to O14). The rules a block applies most often:

- `generates` from the file or the command that writes a generated artefact, exactly one per artefact flagged
  `generated`; `reads` and `writes` at the symbol whose own body performs the access, builds the path a callee
  accesses, or (for `writes`) builds the content a callee writes; at a class whose constructor loads the artefact
  (charter §7, clauses 1 to 4). A producing edge on a folder is written when the code acts on the folder as a whole
  or writes files in it that have no node of their own (S84); a pattern names a place, not a kind of file wherever it
  lands (S120).
- A helper that opens whatever table it is handed by name holds no `reads`; the edge sits at the caller in whose own
  lines the name is written (S118). Where a function receives an object and calls a fixed method of it, the edge at
  the receiving function stands when the object's class is the same for every caller; where the class varies with
  the caller, the edge is written at each caller that hands the object over (S122).
- `exposes` runs from the function in whose own lines the entry is declared with its interface (a nested wrapper,
  or `main`'s argument parser), and from every function that this declared code calls itself; a bare registration by
  name declares no interface (S115).
- A call or import the program cannot see is curated with `"attrs": {"dynamic": "yes"}`; a call through a function
  handed to a helper is written from the function that hands it over (S93).
- An output whose place only the user names, or that lies outside the checkout, is no artefact of the graph: the
  block names the symbol and its lines in its `NOTES.md` under "Not modelled" (S119).

## 3. The tools

Python 3.11, standard library only, in `sysgraph/tools/`; run from the repository root with
`C:/Coding/Anaconda/envs/tax/python.exe -X utf8` and `PYTHONDONTWRITEBYTECODE=1`. The tools read the working tree and
write only their outputs.

### 3.1 build.py

```
python sysgraph/tools/build.py                       full build: writes sysgraph/out/, STATUS.md, MAP.md (the supervisor only)
python sysgraph/tools/build.py --check [--block B]   the same, writing nothing; --block shows the violations of one block
       [--candidates] [--cut] [--stale] [--max N]    also B's open candidates / the cut edges B has to sign / the stale
                                                     mentions with their keys; N violations printed (default 40)
python sysgraph/tools/build.py --out DIR             a full build that writes every output into DIR, a folder outside
                                                     the repository (for tests); not together with --check
python sysgraph/tools/build.py --check|--out DIR --try TRY
                                                     read the files under TRY in place of the originals: a change is
                                                     tried without touching the working tree (§5.6)
```

It prints the violations, one line per block, the summary line, and exits 0 only when errors, open candidates, cut
edges not confirmed and unverified items that `waivers.csv` does not name are all zero. Per block:

| column | what it counts |
|---|---|
| `errors`, `warnings` | rows of `out/violations.csv` of the block by severity |
| `open_candidates` | candidates of the block with state `open` |
| `to_sign` | cut edges written by another block that this block has not confirmed yet |
| `own_disputed` | cut edges this block wrote that another block disputes: the writer settles them (S125) |
| `unverified` | nodes and edges of the block with status `unverified` that `waivers.csv` does not name (a node several blocks declare counts for each) |

`to_sign` and `own_disputed` over all blocks sum to `uncountersigned`. The summary line:
`nodes= edges= errors= warnings= open_candidates= uncountersigned= unverified= hash=`: the rows of
`out/nodes.csv` and `out/edges.csv`, the rows of `out/violations.csv` by severity, the open candidates, the rows of
`out/cut.csv` whose state is not `confirmed`, the open unverified items, and the first 16 hex digits of the SHA-256
of `out/nodes.csv` followed by `out/edges.csv`. The outputs are sorted and carry no clock time: the same sources give
the same hash.

### 3.2 selftest.py

```
python sysgraph/tools/selftest.py [--quiet] [--scratch DIR]
```

Copies `blocks/` and `schema/` into a scratch folder outside the repository (the system's temporary folder, or DIR),
adds synthetic files and rows, builds in memory and makes every check of the build fail once; one line per case
(`--quiet`: the failures and the last line). It writes nothing into the repository. Run it after every change of the
tools.

### 3.3 query.py

```
python sysgraph/tools/query.py brief <path|id> [--all]
python sysgraph/tools/query.py impact <path|id> [--up] [--depth N] [--dims D2,D3] [--kinds env,ext] [--all]
python sysgraph/tools/query.py path <path|id> <path|id> [<path|id> ...] [--flow | --carry] [--dims D2,D6]
python sysgraph/tools/query.py neighbors <path|id> [--type T] [--in | --out]
python sysgraph/tools/query.py sample --n N --seed S [--block B] [--source curated|mech] [--type T]
                                      [--what edges|roles|dismissals] [--spread]
python sysgraph/tools/query.py candidates [--block B] [--open] [--list L]
python sysgraph/tools/query.py cut --block B [--jsonl]
python sysgraph/tools/query.py stats
```

Every query reads `sysgraph/out/` or, with `--snapshot DIR`, a test build. A repository path is taken for its node;
an id that holds blanks or `<>` is quoted.

- `brief`: one node: role and flags, the scope mark, the generator with its code and command, specs, translations,
  house rules, requirements, documents, readers and writers (also through a folder or a class), the producers of the
  folders around it, tests and checks, the runtime wiring, and the sizes of the first two layers of impact.
- `impact`: by distance, the nodes a change is carried to, and beside the start and each layer what is to be run or
  re-read (tests and checks first, then translations, specs, house rules, documents; a text that only mentions a path
  is counted). Two layers are listed and the deeper ones counted (`--depth N`; `--all` lists every layer and lifts
  the cap of `CAP` lines per list, `sysgraph/tools/query.py`: 40). `--up`: what the node depends on. `--kinds`: only
  nodes of those kinds. `--dims`: only edges of those dimensions.
- `path`: how nodes are related (§4.2).
- `neighbors`: the edges at one node, by type and direction.
- `sample`: a seeded, reproducible sample of edges, file roles or dismissals; `--spread` takes every block and type in
  use in turn.
- `candidates`: the candidate lists with their state. `cut`: the cut edges block B still has to countersign, each with
  its `sig`, a stale signature among them (`--jsonl`: the rows for `countersign.jsonl`, verdict and reason left
  empty). When a source file of the blocks or a schema table changed after the snapshot was written, `cut` and
  `candidates` say so on stderr and name the `build.py --check` that gives the current list (§5.5); for `candidates`
  every other file of the universe counts too, since a change of code opens or settles candidates. `stats`: the
  counts of the snapshot, its summary line and hash, the scope rules.

### 3.4 The outputs

The plain build writes `sysgraph/out/nodes.csv`, `edges.csv`, `candidates.csv`, `cut.csv`, `violations.csv`,
`sysgraph/STATUS.md` and `sysgraph/MAP.md`, and deletes every other file in `sysgraph/out/`. `STATUS.md`: the gates,
coverage, counts, candidates, cut edges, violations, the mechanical layer, the scope rules, the defects the graph shows
(each list says what it counts), the core of the carrying relation and the graph metrics; every number is counted by
that build. `MAP.md`: the blocks with their sources, the kinds and types in use, the entry points, and the question
table of §4.1; at most `LIMIT` lines (`sysgraph/tools/sg_map.py`: 200; the longest list is shortened first). Both are
generated by `cmd:sysgraph/tools/build.py` and never edited by hand.

## 4. Asking the graph

### 4.1 The question types and their invocations

Prefix every invocation with `python sysgraph/tools/query.py`. An answer about what is affected or needed is the
layered list of `impact`: layer 1 is what a single edge reaches; read the line beside each node for the edge.

| question (charter §9.2) | invocation | read |
|---|---|---|
| Who generates this file, and may it be edited by hand | `brief <path>` | the first line (role, `generated`) and "generated by": a generated file is changed through its generator |
| Which tests and checks to run after changing this symbol | `impact <sym id>` | "to run or re-read" beside the start and beside each layer |
| Which code implements this spec section, and which translation must follow | `brief sec:<path>#<anchor>` | "specifies", "implemented by", "translations" |
| A library document is cut anew: which parameters, rules, decisions and tests are affected | `impact lawdoc:<id> --depth 4` | the layers (parameters and rules that cite it, rules that read those) and "to run or re-read" (the tests) |
| Who reads and who writes this case file | `brief pat:cases/<case>/<...>` | "read by", "written by", "generated by" and the producers of the folders around it |
| Which house rules govern this path | `brief <path\|id>` | "house rules that govern it" (a rule on a folder applies inside; one out of maintenance is marked) |
| What the report PDF depends on, upstream | `impact pat:cases/<case>/report/<run>/briefing.pdf --up` | the layers upstream, nearest first (--depth N, --all for every layer) |
| Which environment keys and externals this component needs | `impact <path\|id> --up --kinds env,ext --all` | the env and ext nodes by distance |
| What realises this requirement | `brief req:<path>#<item>` | "realised by", each line with the state of that part and of the requirement |
| Which MCP tools this agent can call and which code serves them | `brief agent:<name>`, then `brief mcp:<server> --all` | "uses" (its servers); then "runtime wiring (out)": the tools offered and the file the server is served by |

`brief mcptool:<path>::<tool>` names the function that exposes a tool. Whether the owner still maintains a part
stands in the first lines of `brief`. A negative answer is the graph's, not the system's: "the graph has no carry
walk from A to B" says nothing of the system (S60).

### 4.2 How a path is asked

- `path A B --flow`: a walk in the direction of flow as the column `flow` states it: caller to callee, an entry point
  to the code that exposes it, a flow node to the next and to the agent it runs, writer to artefact to reader, a
  prompt into its agent, a law document to the rule. Use it for a chain through calls, flows, tools and
  writer -> artefact -> reader.
- `path A B --carry`: the chain by which a change of A is carried to B, as `impact A` reaches B. Use it where content
  comes back by a return (a callee that reads and returns, the evaluator to the optimizer, a server to the agent):
  there is a carry walk and no flow walk.
- `path A B C ...`: the walk goes through the stations in order, leg by leg. For a long chain give stations, which are
  symbols and artefacts (the function, the file or pattern written and read), not `cmd` nodes: the shortest walk
  between two far ends need not be the mechanism, and inside the core of the carrying relation one always exists.
- `path A B` without either: edges in either direction; it only says how two nodes are related.

Among walks of one length the one that ends on the node asked for comes before one that ends inside it (S92).

### 4.3 How the walks read the edges

- The start stands for itself and everything inside it (a file for its symbols, sections and tables, a class for its
  methods, a section for its subsections); a node the walk reaches stands for itself.
- An edge that ends on `repo:.`, a directory, a set or a folder pattern applies to what is inside. For `generates` and
  `writes` the nearest producer decides: the folder's edge stands for a node inside only when the node has no
  producing edge of its own and no folder between has one (S78); `brief` lists the other folders' producers apart,
  `impact` names such a folder with the number of nodes inside it does not stand for.
- A `reads` or `writes` edge at a class applies to its methods (S55).
- A code file that a change reaches as code does not pass it to the readers of its bytes: at a file that is not the
  start and was not reached through `writes` or `generates`, the `reads` and `serves` edges ending on it or on a
  folder around it are not followed (S59, S91). A flow walk has no such rule.
- A notifying edge bound to a container of a node (its file, its class) is listed for the node; nothing is carried on
  from there.

## 5. Maintenance

The graph is rebuilt after every change of the repository: `build.py --check` on the working tree, the plain build by
the supervisor to publish the snapshot. Nothing the program can see is stored by hand, so the mechanical layer
follows every change by itself; the curated layer is kept by its block.

### 5.1 After a change of code

Run `build.py --check --block <B>`. An evidence quote that no longer stands in its file fails (§5.4): open the code,
then move the quote to the new line or change or remove the edge. A new script, route, MCP tool, environment read,
data-file name, process launch or function opens a candidate: write the node or edge, or dismiss it with a reason.
A curated `calls` that the program now finds itself is warned `edge.redundant`: delete the row. Then ask
`query.py impact <changed node>` on a test build for what is to be run or re-read. A change can be tried first
without touching the tree (§5.6).

### 5.2 After a change of a spec

Sections are extracted anew: a citation `§n` in code that no longer resolves appears in `STATUS.md` (§5.5); a
`specifies`, `governs`, `realised_by` or `documents` edge whose quote changed fails as a stale evidence. Re-read what
`brief <spec section>` lists under "specifies" and "implemented by", and change the translation that "translations"
names (the master decides).

### 5.3 After a change of a table

A law or rule table: the D7 edges follow by themselves; `impact table:<path>` or `impact lawdoc:<id>` lists what is
affected. A schema table of `sysgraph/schema/`: the supervisor's; the tools read its columns by name, and a table that
lacks one ends the build with the table's name. Lists in the tools that restate kinds, types or roles carry `mirrors`
edges: `brief` of the table lists them under "kept consistent by hand with".

### 5.4 What shows a stale evidence, an uncovered file, a new entry point

| event | what the build prints |
|---|---|
| a line under an evidence quote changed | `error G3 evidence.bad`: "is not in the file" (or "differs in blanks", "is spread over several lines") with the row's `file:line`, when the quote stood on that line only; a quote that also stands on other lines of the file is still found there: nothing is printed and the edge's place moves to the next hit (§6, item 14) |
| a new file of the universe | `error G2 attrs.missing`: "a file of the universe that no source covers"; its block adds the role in `file_attrs.jsonl` or a set |
| a declared file removed | `error G2 attrs.nofile` on its row, and `edge.dangling` on the edges at its node |
| a new entry point | an open candidate: `cli:<script>[ <sub>]` (a `__main__` guard, a subcommand, an npm script), `route:<METHOD> <route>`, `mcptool:<module>::<tool>`, `mcpserver:<json>:<name>`; a new function nothing calls: `nocaller:<path>::<qualname>` |
| a signed edge changed | `warning G7 sign.stale`: the edge counts as unsigned until signed again with the new `sig` |

### 5.5 Candidates, dismissals, countersignatures

The candidate lists and what accounts for each:

| list | key | accounted for by |
|---|---|---|
| `cli` | `cli:<script>`, `cli:<script> <sub>`, `cli:npm:<script>@<dir>` | a `cmd` node of that text with an `exposes` edge into it |
| `env` | `env:<file>:<NAME>` (a read), `env:<file>:<NAME>:set` (a write) | a `reads` (a write: `writes`) edge from a node of that file to `env:<NAME>` |
| `data` | `data:<file>:<name>` | a curated edge (or a mechanical import) between a node of that file and a node whose path or pattern ends in `<name>` |
| `proc` | `proc:<file>::<symbol>:<callee>:<hash>` | an `invokes` edge from the symbol around the launch |
| `dynload` | same form, for `importlib`, `runpy`, `__import__` | a curated `imports` (`dynamic=yes`) with a quote inside that symbol |
| `mcptool` | `mcptool:<module>::<tool>` | that node with an `exposes` and an `offers` edge |
| `mcpserver` | `mcpserver:<json file>:<name>` | `mcp:<name>` with a `served_by` edge |
| `route` | `route:<METHOD> <route>` | `api:<METHOD> <route>` with `handled_by` |
| `call` | `call:<file>:<METHOD> <route>` | a `calls_api` edge from a node of that file to that endpoint |
| `nocaller` | `nocaller:<path>::<qualname>` | a curated `calls` (`dynamic=yes`) into the function; else a dismissal |

`nocaller` lists a Python function or method that no call the program resolves enters, apart from the code behind an
entry, the handler of a route and the methods the language calls (`__name__`). It lists an exported TypeScript
function or class (S134) that is used by name in its own file or in a file that imports it (under the name the
import gives it) and that no `calls` edge enters. A use is a call `name(`, a JSX element `<Name`, or the name handed
over as a value; the name in a comment, a string, an import statement, an export list or its own declaration is
none. The candidate shows the first use (`used at <file>:<line>`). An exported constant is data and is not listed;
the methods of an exported object (`api` in `apps/web/src/api.ts`) have no symbol. The program resolves no
TypeScript call, so every such symbol stays open until its block writes a `calls` from the exported symbol that holds
the calling line (`dynamic=yes` where the call goes through a value), or dismisses it.

A dismissal is a row of `dismissed.jsonl` of the candidate's block: `{"candidate": <key>, "reason": <what the
occurrence really is>}`, a reason of at least `REASON_MIN` characters (`sysgraph/tools/sg_base.py`: 10; a
countersignature's reason too). A reason that begins `dead:` says that nothing calls the
function; `STATUS.md` lists it among the defects. Two more keys explain a defect without closing a gate:

- `stale:<mentioning file>:<path as mentioned>` explains a stale path mention (`build.py --check --block B --stale`
  lists the keys).
- `cite:<citing file>:<line>:§<n>` explains a section citation in code that names no spec of the repository (a
  statute, a law that a slicer cuts; S117). The key is shown beside such a citation in `STATUS.md`. One row explains
  every citation of that number on that line. A citation that may mean a spec section (one after a spec's name, or a
  bare `§n`) is explained instead by a curated `specifies` edge from the section meant onto the citing file, with the
  citing line as evidence; a `cite:` row for it is an error (`dismiss.cite`).

`STATUS.md` lists each explained item apart from those still to act on.

A cut edge carries a `sig`: the first 12 hex digits of the SHA-256 over its two ends, its type and the (path, quote)
pairs of its evidence, without line numbers. Each end block that did not write it signs with
`query.py cut --block B --jsonl`, after opening the evidence: `confirm`, or `dispute` with `ev`. A row whose `sig` is
no longer the edge's is stale (§5.4) and is listed by `cut` again; a row for an edge that is gone is `sign.gone`.
`cut` reads a snapshot: the published one is as old as the last plain build, so between two such builds the current
list is `build.py --check --block B --cut`, or `cut` on a test build (`build.py --out DIR`, then `--snapshot DIR`).

### 5.6 Trying a change before it is made

`build.py --check --try TRY` (or `--out DIR --try TRY` for a test build that `query.py --snapshot DIR` reads) reads
every file under `TRY`, a folder outside the repository, in place of the file at the same repository path; a file
under `TRY` that the repository lacks is taken as a new file of the universe, unless git would ignore it. Everything
else is read from the working tree, which stays untouched; the plain build refuses `--try`. The procedure:

1. Make an empty folder outside the repository, e.g. in your scratch folder: `TRY`.
2. Copy each file to change to its repository path under it (`TRY/agent/tools/sections.py`); this includes a block's
   source file (`TRY/sysgraph/blocks/A/edges.jsonl`) or a new file.
3. Change the copies.
4. Run `build.py --check --try TRY --block <B> --candidates`: the violations and open candidates of the changed
   state. For impact, `build.py --out DIR --try TRY`, then `query.py impact <node> --snapshot DIR`.
5. Delete `TRY` (and `DIR`) when done.

What `--try` cannot show: a file removed (the universe is git's list, extended by `TRY`), a change of git's history
(D8 is read from the repository's log) and an ignore rule (read from the working tree's `.gitignore`).

## 6. Limits

What the graph does not record, or records only in part:

1. **Calls not resolved**: a method called on a parameter without an annotation or on an attribute of one; a name
   bound by a loop, a `with`, a walrus or the unpacking of one value; an attribute that such an unpacking sets or that
   two assignments give different classes; a function handed over and called elsewhere
   (`guard(g, b, where, one_node, ...)`); a function taken from a table or by name; a function or bound method kept
   under another name; the values of a list or a dictionary (`_cases.setdefault(key, Case(...))`); a value inside a
   returned tuple; copied objects; an annotation naming two classes; decorators; TypeScript calls. The candidate list
   `nocaller` catches such a call only while the function has no other caller; for TypeScript, where no call is
   resolved, it lists every exported function or class used by name until a `calls` edge enters it (§5.5, S134). A
   block writes the call by hand (S124, S133: the curated edges stand until a mechanical edge replaces them).
2. **No self-loops**: a call of a function to itself is no edge, mechanical or curated; a function entered only by
   itself would look uncalled (R-R1-04).
3. **Calls resolved by name**: where the receiver's class is stated some lines away (`resolution=name`), the reader
   checks the statement, e.g. `database/tools/mcp_server.py:50` (an attribute set from a conditional expression) and
   `agent/tools/orchestrate.py:968` (`module.module.Class(...).m()`).
4. **A class edge onto the remote** (S86) states that the instances of the class hold the library read from the
   remote (`rule/tools/eval.py`, `RuleSet`: `self.lib = lib or Library(db)`); which method takes which table of the
   remote is not recorded, and a class only handed the library has no such edge (`Context` in the same file).
5. **A nested function registered as an entry** has no symbol node: its `exposes` runs from the function that
   declares it (S89, S115; `agent/tools/case_server.py`, the wrappers of `build_server`).
6. **A copy kept beside a file** (`<file>.prev`): no carry walk leads from the file to its copy (S106).
7. **A shared helper** knows no call site: an edge at a helper that every caller uses is reached from each caller
   through `calls`, without saying which caller hands which artefact (S107).
8. **Options a caller passes** are not carried to what its callee writes (S95): `review_says_full=True` at
   `agent/tools/orchestrate.py:859` changes what is written without an edge from the caller.
9. **The place of an edge** (S97, S109): a quote on a decorator line counts as outside the symbol; a TypeScript symbol
   has only its first line, so a quote in its body is shown at its first hit in the file. Only exported TypeScript
   declarations have a symbol node: a call whose line lies in a function the file does not export, or outside any
   function, starts at the file node (`calls` from a file is allowed), e.g. `apps/web/src/main.tsx:13`
   (`<LocaleProvider>`) and the inner components of `apps/web/src/components/CountryPage.tsx`. Such an edge says
   which file calls, not which function.
10. **Outputs at a place the user names** or outside the checkout are no artefacts (S119); each block lists them
    in its `NOTES.md` under "Not modelled".
11. **Objects handed over** (S122): where the class of an object varies with the caller, the edge stands at each
    caller, not at the function that receives the object.
12. **The candidate lists are a lower bound**: scripts without a `__main__` guard, manual `sys.argv` parsing, SQL
    table names inside queries, an environment handed over as a parameter or inside a container, the keys of
    `dict(os.environ, KEY=...)`, an environment a test patches, `href` and `window.open` addresses are not seen.
13. **What the tools read**: the extractors read every file of the universe; that is no `reads` edge (it would put
    the tools into the impact of every file). The tools hold `reads` edges onto the files whose form they depend on.
14. **Quotes on two or three lines**: the build finds a quote by its text, not by a line number (a row states
    none). Where a quote stands on several lines of its file, a change of the line meant leaves the quote found on
    another: no error, and the edge's place moves to that line, maybe outside the source symbol. A quote on more than
    `VAGUE` lines is warned (§2.3); one on two or three lines is not: write a quote that stands on one line only.
    A warning when a quote has no hit inside its source symbol would not single out such a change: many edges from a
    symbol rightly quote a line of the same file outside it (an `exposes` quoted at the registration).
15. **The browser's storage**: what a page of the repository keeps in the browser's `localStorage` lies outside the
    checkout like the outputs of S119 and is not modelled (S129). The pages that do: `apps/web/src/locale.tsx` (the
    key `taxrora.language`), `apps/web/src/components/RunPanel.tsx` (`run-view`), `apps/web/src/auth.tsx`
    (`taxora.auth-change`) and the library viewer `database/viewer/index.html`, a local-only file (`libmap-lang`).
    Each key is read and written in its own file only.

## 7. Numbers

Every count of the graph is printed by the build: the summary line (§3.1), `STATUS.md` (each table says what it
counts and from which table of `out/`), `MAP.md` and `query.py stats`. The numbers in this spec are constants of the
tools, each named with its file: `MIN_COMMITS`, `MAX_FILES` (`sg_history.py`), `QUOTE_MIN`, `QUOTE_MAX`, `VAGUE`
(`sg_curated.py`), `REASON_MIN` (`sg_base.py`), `CAP` (`query.py`), `LIMIT` (`sg_map.py`), the default of `--max`
(`build.py`), the length of a `sig` and of the hash (`sg_curated.py`, `sg_out.py`), the default depth of `impact`
(`query.py`).

"""The outputs of the build (sysgraph/process/CHARTER.md §6): the five tables of sysgraph/out, STATUS.md and MAP.md (sg_map.py), sorted
and without clock time, so the same sources give the same bytes; the hash is taken over nodes.csv and edges.csv.
STATUS.md also reports what the graph shows without being a gate: what the owner no longer maintains, the defects of
the system (those in such a part apart from those to act on) and the strongly connected core of the carrying relation
(§4.1, §4.3).

Python 3.11, standard library only. Imported by build.py.
"""
import collections
import csv
import hashlib
import io
import json

import sg_scope
from sg_base import BLOCK_IDS, OUT, OWN_OUTPUTS, OWN_TABLES, SCOPE_TABLE, SG, VIOL_COLS, Graph, edge_name, git, is_group, owing, path_of_id
from sg_cand import ACCOUNT, LISTS, cite_key, stale_key
from sg_walk import PRODUCING, Walk

GATES = ("G1", "G2", "G3", "G4", "G5", "G6", "G7")
GATE_TEXT = {"G0": "secrets", "G1": "schema, ids, ends, duplicates", "G2": "coverage and roles", "G3": "evidence, nothing unverified",
             "G4": "tree, generators, translations", "G5": "candidates reconciled", "G6": "tests and specs have targets",
             "G7": "cut edges countersigned"}


def cell(v):
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(",", ":")) if v else ""
    return "" if v is None else str(v)


def table(cols, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(cols)
    for r in rows:
        w.writerow([cell(r.get(c, "")) for c in cols])
    return buf.getvalue()


def tables(g: Graph):
    """{repository path: text} of the five tables."""
    for (src, _t, _d), e in g.edges.items():
        e["block"] = e["block"] or g.block_of_id(src).split("+")[0]
    nodes = sorted(g.nodes.values(), key=lambda n: n["id"])
    edges = [g.edges[k] for k in sorted(g.edges)]
    viol = sorted(g.viol, key=lambda v: tuple(v[c] for c in VIOL_COLS))
    rows = dict(zip(OWN_TABLES, (nodes, edges, g.candidates, sorted(g.cut, key=lambda c: c["edge"]), viol)))
    return {path: table(cols, rows[path]) for path, cols in OWN_TABLES.items()}


def summary(g: Graph, texts):
    """The numbers of the summary line, in its order."""
    digest = hashlib.sha256((texts["sysgraph/out/nodes.csv"] + texts["sysgraph/out/edges.csv"]).encode("utf-8")).hexdigest()[:16]
    count = collections.Counter(v["severity"] for v in g.viol)
    return {"nodes": len(g.nodes), "edges": len(g.edges), "errors": count["error"], "warnings": count["warning"],
            "open_candidates": sum(c["state"] == "open" for c in g.candidates),
            "uncountersigned": sum(c["state"] != "confirmed" for c in g.cut),
            "unverified": sum(u[3] == "open" for u in g.notes.get("unverified", ())), "hash": digest}


def summary_line(s):
    return " ".join("%s=%s" % kv for kv in s.items())


def green(s):
    return not (s["errors"] or s["open_candidates"] or s["uncountersigned"] or s["unverified"])


def per_block(g: Graph):
    """{block: [errors, warnings, open candidates, cut edges of others it has still to sign, its own cut edges that
    another block disputes, unverified]}. The two cut columns sum to what `uncountersigned` counts (S125)."""
    out = {b: [0, 0, 0, 0, 0, 0] for b in BLOCK_IDS + ("",)}
    for v in g.viol:
        out[v["block"] if v["block"] in out else ""][0 if v["severity"] == "error" else 1] += 1
    for c in g.candidates:
        out[c["block"]][2] += c["state"] == "open"
    for c in g.cut:
        for b in owing(c):
            out[b][4 if c["state"] == "disputed" else 3] += 1
    for _name, block, _note, state in g.notes.get("unverified", ()):
        for b in block.split("+"):           # an environment key or external several blocks declare is each one's
            out[b if b in out else ""][5] += state == "open"
    return out


def write(texts, status, folder=None, atlas=None):
    """The plain full build writes sysgraph/out, sysgraph/STATUS.md and sysgraph/MAP.md; with a folder (a test build)
    every output goes into it, flat, and nothing under sysgraph/ is touched."""
    tables_dir, status_dir = (folder, folder) if folder else (OUT, SG)
    tables_dir.mkdir(parents=True, exist_ok=True)
    keep = {p.rsplit("/", 1)[-1] for p in texts}
    for old in OUT.iterdir() if not folder else ():
        if old.is_file() and old.name not in keep:
            old.unlink()
    for path, text in texts.items():
        (tables_dir / path.rsplit("/", 1)[-1]).write_text(text, encoding="utf-8", newline="\n")
    (status_dir / "STATUS.md").write_text(status, encoding="utf-8", newline="\n")
    if atlas is not None:
        (status_dir / "MAP.md").write_text(atlas, encoding="utf-8", newline="\n")


# ---------------------------------------------------------------- STATUS.md
def md_table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c).replace("|", "\\|") for c in r) + " |" for r in rows]
    return out


def cross(items, row_key, col_key, cols):
    """Rows of a count table: one row per row_key, one column per col in cols, and the total."""
    count = collections.Counter((row_key(x), col_key(x)) for x in items)
    names = sorted({r for r, _c in count})
    return [[r] + [count[(r, c)] or "" for c in cols] + [sum(count[(r, c)] for c in cols)] for r in names]


def status(g: Graph, s):
    head = git("rev-parse", "--short", "HEAD").strip()
    branch = git("rev-parse", "--abbrev-ref", "HEAD").strip()
    L = ["# System graph: status", "",
         "Written by `python sysgraph/tools/build.py`; every build overwrites it. Every number here is counted by the build",
         "from the working tree at the time of the run (HEAD `%s`, branch `%s`); each table says what it counts." % (head, branch), "",
         "```", summary_line(s), "```", "",
         "`nodes`, `edges`: rows of `out/nodes.csv`, `out/edges.csv`. `errors`, `warnings`: rows of `out/violations.csv` by severity.",
         "`open_candidates`: rows of `out/candidates.csv` with state `open`. `uncountersigned`: rows of `out/cut.csv` whose state is",
         "not `confirmed`. `unverified`: nodes and edges with status `unverified` that `schema/waivers.csv` does not name.",
         "`hash`: first 16 hex digits of the SHA-256 of `out/nodes.csv` followed by `out/edges.csv`.", ""]
    L += gates(g, s) + universe(g) + by_kind(g) + by_type(g) + candidates(g) + cuts(g) + violations(g) + mechanical(g) + unverified(g)
    walk = Walk(g.schema, {nid: n["kind"] for nid, n in g.nodes.items()}, [g.edges[k] for k in sorted(g.edges)])
    parts = Parts(g, walk)
    L += scope(g, parts) + defects(g, parts) + relation(g, walk) + metrics(g, walk)
    return "\n".join(L) + "\n"


def gates(g: Graph, s):
    errors = collections.Counter(v["gate"] for v in g.viol if v["severity"] == "error")
    extra = {"G3": ("unverified", s["unverified"]), "G5": ("open candidates", s["open_candidates"]), "G7": ("cut edges not confirmed", s["uncountersigned"])}
    rows = []
    for gate in GATES:
        more = extra.get(gate)
        fail = errors[gate] or (more and more[1])
        rows.append([gate, GATE_TEXT[gate], "FAIL" if fail else "pass", errors[gate], "%s: %d" % more if more else ""])
    if errors["G0"]:
        rows.insert(0, ["G0", GATE_TEXT["G0"], "FAIL", errors["G0"], ""])
    return ["## Gates the build checks", "", "`errors` = rows of `out/violations.csv` with severity `error` and that gate. G0 and G8 to G11 are judged by the auditors.", ""] \
        + md_table(["gate", "what", "state", "errors", "also"], rows) + [""]


def universe(g: Graph):
    files = [n for n in g.nodes.values() if n["kind"] == "file"]
    sets = [n for n in g.nodes.values() if n["kind"] == "set"]
    tracked = collections.Counter(n["tracked"] for n in files)
    pats = g.notes.get("patterns", (0, 0, 0, 0))
    rows = [["files of the universe (`git ls-files -co --exclude-standard` without `sysgraph/process/`; the %d outputs of the build count whether written yet or not)" % len(OWN_OUTPUTS), len(g.universe)],
            ["of them tracked by git", len(g.tracked)],
            ["file nodes: tracked / new and not ignored / local-only (declared in `local_files.jsonl`)", "%d / %d / %d" % (tracked["yes"], tracked["new"], tracked["no"])],
            ["sets (declared in `sets.jsonl`) and the universe files they cover", "%d / %d" % (len(sets), len(g.set_of))],
            ["file nodes without a role", sum(not n["role"] for n in files)],
            ["roles stated ahead in `file_attrs.jsonl` for source files of the blocks that are not written yet", sum(bool(n["role"]) for n in g.notes.get("roles_ahead", {}).values())],
            ["patterns / folder patterns among them / patterns outside every folder pattern that hang under a directory node / roots (under neither)", "%d / %d / %d / %d" % pats],
            ["requirements (`req`) / of them under a section of their file, the rest under the file (S123)",
             "%d / %d" % (sum(n["kind"] == "req" for n in g.nodes.values()), g.notes.get("requirements", 0))]]
    out = ["## Universe and coverage (G2)", ""] + md_table(["what", "count"], rows) + [""]
    if sets:
        out += md_table(["set", "block", "members", "extensions"], [[n["id"], n["block"], n["attrs"]["members"], n["attrs"]["extensions"]] for n in sorted(sets, key=lambda n: n["id"])]) + [""]
    return out


def by_kind(g: Graph):
    cols = list(BLOCK_IDS) + ["shared", "none"]

    def col(n):
        return "shared" if "+" in n["block"] else n["block"] or "none"
    rows = cross(g.nodes.values(), lambda n: n["kind"], col, cols)
    return ["## Nodes by kind and block", "", "Rows of `out/nodes.csv`. `shared`: an `env` or `ext` node several blocks declare; `none`: the repository root.", ""] \
        + md_table(["kind"] + cols + ["all"], rows) + [""]


def by_type(g: Graph):
    cols = ["mech", "curated", "mech+curated"]
    rows = cross(g.edges.values(), lambda e: "%s %s" % (e["dim"], e["type"]), lambda e: e["source"], cols)
    return ["## Edges by dimension, type and source", "", "Rows of `out/edges.csv`. `mech+curated`: a curated row the program also extracts.", ""] \
        + md_table(["dimension and type"] + cols + ["all"], rows) + [""]


def candidates(g: Graph):
    cols = ["open", "accounted", "dismissed"]
    out = ["## Candidates (G5)", "", "Rows of `out/candidates.csv` by list and state; then the open ones by block. A candidate is accounted for by:", ""]
    out += ["- `%s`: %s" % (k, ACCOUNT[k]) for k in LISTS] + [""]
    out += md_table(["list"] + cols + ["all"], cross(g.candidates, lambda c: c["list"], lambda c: c["state"], cols)) + [""]
    opened = [c for c in g.candidates if c["state"] == "open"]
    if opened:
        out += md_table(["open, by list"] + list(BLOCK_IDS) + ["all"], cross(opened, lambda c: c["list"], lambda c: c["block"], BLOCK_IDS)) + [""]
    return out


def cuts(g: Graph):
    cols = ["unsigned", "disputed", "confirmed"]
    out = ["## Cut edges (G7)", "", "Rows of `out/cut.csv`: curated edges whose ends share no block, by writer and the blocks that must confirm.",
           "A signature counts when it carries the edge's current `sig` (a digest of its ends, type and evidence); `unsigned` includes",
           "the edges whose signature went stale: %d." % sum("stale" in c["detail"] for c in g.cut), ""]
    return out + md_table(["writer -> signers"] + cols + ["all"], cross(g.cut, lambda c: "%s -> %s" % (c["writer"], c["signers"]), lambda c: c["state"], cols)) + [""]


def violations(g: Graph):
    cols = list(BLOCK_IDS) + [""]
    rows = cross(g.viol, lambda v: "%s %s %s" % (v["severity"], v["gate"], v["code"]), lambda v: v["block"] if v["block"] in BLOCK_IDS else "", cols)
    return ["## Violations by code and block", "", "Rows of `out/violations.csv`; the last block column holds rows without a block.", ""] \
        + md_table(["severity, gate, code"] + list(BLOCK_IDS) + ["-", "all"], rows) + [""]


def mechanical(g: Graph):
    def by(etype, attr):
        c = collections.Counter(e["attrs"].get(attr, "") for e in g.edges.values() if e["type"] == etype and e["source"] != "curated")
        return ", ".join("%s %d" % kv for kv in sorted(c.items())) or "none"
    notes = g.notes
    out = ["## The mechanical layer", "",
           "- `imports` by resolution: %s." % by("imports", "resolution"),
           "- `calls` by resolution: %s." % by("calls", "resolution"),
           "- `implements` by resolution: %s." % by("implements", "resolution"),
           "- `refers_to` by resolution: %s." % by("refers_to", "resolution"),
           "- `.env.example` keys (names only): %s." % (", ".join(notes.get("env_example_keys", [])) or "none"),
           "- UI fetch wrappers: %s." % ("; ".join(notes.get("ts_wrappers", [])) or "none"), ""]
    outside = notes.get("cites_outside", [])
    out[-1:-1] = ["- Section citations that name a working paper under `sysgraph/process/` (outside the graph: no edge, no defect): %d in %d files."
                  % (sum(n for _p, n in outside), len(outside))]
    lists = (("sys.path statements whose folder the program cannot compute", "syspath_unresolved"),
             ("Imports of a repository module name that no path statement decides", "imports_unresolved"),
             ("TypeScript relative imports without a target", "ts_unresolved"),
             ("Tables not opened", "tables_skipped"))
    for title, key in lists:
        rows = notes.get(key, [])
        out += ["### %s (%d)" % (title, len(rows)), ""] + ["- " + " · ".join("`%s`" % x if i == 0 else str(x) for i, x in enumerate(r if isinstance(r, (tuple, list)) else (r,))) for r in rows] + [""]
    for title, key in (("Law content (D7)", "law"), ("History (D8)", "history")):
        if notes.get(key):
            out += ["### %s" % title, ""] + ["- " + x for x in notes[key]] + [""]
    return out


def unverified(g: Graph):
    rows = g.notes.get("unverified", [])
    return ["## Unverified (%d)" % len(rows), ""] + md_table(["item", "block", "state", "reason"], [[n, b, st, note] for n, b, note, st in rows]) + [""] if rows else []


# ---------------------------------------------------------------- what the graph shows (a report, not a gate)
def bullets(rows, cap=200):
    out = ["- " + " · ".join("`%s`" % x if i == 0 else str(x) for i, x in enumerate(r if isinstance(r, (tuple, list)) else (r,))) for r in rows[:cap]]
    return out + (["- ... %d more" % (len(rows) - cap)] if len(rows) > cap else []) + [""]


def reached_code(g: Graph, types):
    """({paths reached directly}, {folder: the sources of the edges that end on it}) for the edges of the given types.
    Directly: on the file, on a node inside it, or on a runtime node bound to it (the server it is the module of,
    the endpoint it handles, the entry point or flow node it exposes)."""
    bound = collections.defaultdict(set)
    for (src, etype, dst) in g.edges:
        if etype in ("served_by", "handled_by"):
            bound[src].add(path_of_id(dst))
        elif etype == "exposes":
            bound[dst].add(path_of_id(src))
    paths, folders = set(), collections.defaultdict(set)
    for (src, etype, dst) in g.edges:
        if etype in types:
            paths |= {path_of_id(dst)} | bound[dst]
            if dst.startswith(("repo:", "dir:")):
                folders["" if dst == "repo:." else dst[4:]].add(src)
    return paths, folders


def code_without(g: Graph, types, also=()):
    """(path, what covers it) for the files with role code that no edge of the types reaches directly; `also`: types
    that count when they leave the file. A file that only an edge on a directory above it covers is listed with that
    edge: the folder rule applies to it, nothing names it."""
    paths, folders = reached_code(g, types)
    own = {path_of_id(src) for (src, etype, _dst) in g.edges if etype in also}
    rows = []
    for n in g.nodes.values():
        if n["kind"] == "file" and n["role"] == "code" and n["path"] not in paths and n["path"] not in own:
            over = sorted("%s on dir:%s" % (src, f) if f else "%s on repo:." % src for f in folders if n["path"].startswith(f) for src in folders[f])
            rows.append((n["path"], "only through its folder: " + ", ".join(over) if over else "nothing"))
    return sorted(rows, key=lambda r: (r[1] != "nothing", r[0]))


class Parts:
    """Which places lie in a part the owner no longer maintains (schema/scope.csv): a node that a rule with state
    not_maintained binds, itself or through a container; a line of a file also through the section or symbol around
    it."""

    def __init__(self, g: Graph, walk: Walk):
        self.g, self.walk, self.rules = g, walk, sg_scope.unkept(g.nodes)
        self.spans = collections.defaultdict(list)
        for nid, n in g.nodes.items():
            if n["kind"] in ("sym", "sec") and n["line"]:
                self.spans[n["path"]].append((n["line"], n["attrs"].get("end_line", n["line"]), nid))

    def at(self, path, line):
        """The nodes a line of a file lies in: the file (or its set) and the sections or symbols around the line."""
        return [self.g.set_of.get(path, "file:" + path)] + [nid for a, b, nid in self.spans.get(path, ()) if a <= line <= b]

    def bound(self, nodes):
        return sorted({e["src"] for n in nodes if n in self.walk.kind for e in self.walk.bound(n, self.rules)})

    def off(self, sites):
        """The rules, as text, when every site of an item lies in such a part (a site: the nodes its place lies in);
        else ''."""
        found = [self.bound(nodes) for nodes in sites]
        return ", ".join(sorted({r for f in found for r in f})) if found and all(found) else ""


def scope(g: Graph, parts: Parts):
    rules = sorted((nid, n) for nid, n in g.nodes.items() if n["kind"] == "conv" and n["source"] == "mech")
    binds = collections.defaultdict(list)
    for (src, etype, dst), e in sorted(g.edges.items()):
        if etype == "governs" and e["source"] == "mech":
            binds[src].append((dst, e))
    inside = collections.Counter(r for nid in g.nodes for r in parts.bound([nid]))
    out = ["## Scope: what the owner no longer maintains", "",
           "`%s`, the supervisor's table: a row without `target` states a rule (a `conv:scope.<name>` node), a row with a `target`" % SCOPE_TABLE,
           "binds that node (a `governs` edge from the rule). A bound part stays in the graph and is marked: `query.py brief` says so",
           "first, and its defects are listed apart below. `inside`: the nodes a rule with state `%s` binds, the targets and" % sg_scope.NOT_MAINTAINED,
           "everything they contain.", ""]
    out += md_table(["rule", "state", "since", "bindings", "inside"],
                    [[nid, n["attrs"]["state"], n["attrs"]["since"], len(binds[nid]), inside[nid]] for nid, n in rules]) + [""]
    for nid, n in rules:
        out += ["- `%s`: %s" % (nid, n["label"])] + ["  - `%s` (%s): %s" % (dst, e["where"], e["attrs"].get("text", "")) for dst, e in binds[nid]]
    return out + [""] if rules else out[:2] + ["`%s` states no rule." % SCOPE_TABLE, ""]


def cites_explained(g: Graph):
    """{(path, line, '§n'): edge} for the citations the program cannot resolve that their block has explained: a
    curated specifies edge from a section of that number ends on the citing file, or on a node inside it, and the
    citing line is among its evidence."""
    by_place = {}
    for (src, etype, dst), e in sorted(g.edges.items()):
        if etype == "specifies" and e["source"] != "mech" and src.startswith("sec:"):
            for path, lines in e.get("ev_at", ()):
                for line in lines if path == path_of_id(dst) else ():
                    by_place.setdefault((path, line, "§" + src.split("#", 1)[1]), edge_name(src, etype, dst))
    return {r[:3]: by_place[r[:3]] for r in g.notes.get("cites_unresolved", ()) if r[:3] in by_place}


def env_keys(g: Graph):
    """(keys nothing reads or sets, keys the code sets and nothing reads): each (id, block, what else the graph knows)."""
    into = collections.defaultdict(lambda: collections.defaultdict(set))
    for (src, etype, dst) in g.edges:
        if etype in ("reads", "writes"):
            into[dst][etype].add(src)
        elif etype == "configures":
            into[src][etype].add(dst)
    idle, child = [], []
    for nid, n in sorted(g.nodes.items()):
        if n["kind"] == "env" and not into[nid]["reads"]:
            also = ["configures " + d for d in sorted(into[nid]["configures"])]
            sets = ["set by " + ", ".join(sorted(into[nid]["writes"]))] if into[nid]["writes"] else []
            (child if sets else idle).append(((nid, "block " + n["block"], "; ".join(sets + also) or "named, never read"), [[nid]]))
    return idle, child


def defects(g: Graph, parts: Parts):
    notes, explained = g.notes, g.notes.get("stale_explained", {})
    stale = [(p, line, t, stale_key(p, t)) for p, line, t in notes.get("stale_mentions", [])]
    sites = collections.defaultdict(list)
    for p, line, _t, k in stale:
        sites[k].append(parts.at(p, line))
    open_stale = [(("%s:%d" % (p, line), t, "key `%s`" % k), [parts.at(p, line)]) for p, line, t, k in stale if k not in explained]
    told = [((k, explained[k]), sites[k]) for k in sorted(sites) if k in explained]
    unread, child = env_keys(g)
    unnamed = [(k, []) for k in sorted(notes.get("env_example_keys", [])) if "env:" + k not in g.nodes]
    absent = [((nid, "block " + n["block"], "called by " + ", ".join(sorted(s for (s, t, d) in g.edges if t == "calls_api" and d == nid))), [[nid]])
              for nid, n in sorted(g.nodes.items()) if n["kind"] == "api" and n["attrs"].get("declared") == "no"]
    meant, said = cites_explained(g), notes.get("cites_dismissed", {})
    nospec = notes.get("cites_nospec", set())
    cites = [(r + (("key `%s`" % cite_key(*r[:3])) if r[:3] in nospec else "explain with a `specifies` edge",), [parts.at(r[0], r[1])])
             for r in notes.get("cites_unresolved", []) if r[:3] not in meant and cite_key(*r[:3]) not in said]
    named_none = [((cite_key(*r[:3]), said[cite_key(*r[:3])]), [parts.at(r[0], r[1])])
                  for r in notes.get("cites_unresolved", []) if cite_key(*r[:3]) in said]
    cited = [(r[:3] + ("explained by " + meant[r[:3]],), [parts.at(r[0], r[1])]) for r in notes.get("cites_unresolved", []) if r[:3] in meant]
    rules = [(r, [["rule:" + r]]) for r in notes.get("rules_untested", [])]
    dead = [((nid, "block " + g.block_of_id(nid), why), [[nid]]) for nid, why in sorted(notes.get("dead", []))]
    untested = [(r, [["file:" + r[0]]]) for r in code_without(g, ("tests", "checks", "expects"))]
    unspecified = [(r, [["file:" + r[0]]]) for r in code_without(g, ("specifies",), also=("implements",))]
    lists = (
        ("Stale path mentions, not explained", "A path written in a text file that is neither a node nor on disk nor ignored by git. "
         "Its owner explains one in `dismissed.jsonl` with the key shown and a reason; that closes no gate.", open_stale),
        ("Stale path mentions, explained by their block", "", told),
        ("Section citations that do not resolve", "A `§n` in a comment or docstring for which the program finds no section "
         "(the reason is given; citations of the working papers under `sysgraph/process/` are not counted). Its owner explains one "
         "that means a spec section with a `specifies` edge from the section meant onto the citing file, the citing line as evidence; "
         "one that names no spec of the repository (a statute, a law a slicer cuts: the key is shown) in `dismissed.jsonl` with that "
         "key and a reason (S117), which closes no gate.", cites),
        ("Section citations the program cannot resolve, explained by a `specifies` edge", "", cited),
        ("Section citations that name no spec, explained by their block", "", named_none),
        ("Environment keys nothing reads or sets", "`env` nodes that neither a `reads` nor a `writes` edge enters (beside each what else the graph knows of the key).", unread),
        ("Environment keys the code sets and nothing in the repository reads", "`env` nodes that a `writes` edge enters and no `reads` edge: the code sets or "
         "removes the key for a process it starts, whose reader lies outside the repository. Listed apart from the keys above: to act on "
         "only when the key is set in vain.", child),
        ("Keys of the environment template without a node", "Names in `.env.example` (names only) for which no block declared `env:<NAME>`.", unnamed),
        ("Calls without an endpoint", "`api` nodes with `declared=no`: a client calls the route and no server of the system declares it.", absent),
        ("Rules without a golden test", "`rule` nodes that read a variable or a predicate (a `uses_var` or `uses_pred` edge) and that no `tests` edge "
         "from `table:rule/rule_test.csv` enters (no test_id `<rule_id>.<n>`): the rule layer's own criterion. The rules without a test that read "
         "neither are counted under \"Law content (D7)\".", rules),
        ("Functions and methods that nothing calls", "Functions and methods (Python; exported TypeScript functions and classes, S134) their block dismissed from the candidate list `nocaller` with a "
         "reason that begins `dead:`: the block looked for a caller and found none (the reason says how).", dead),
        ("Code without a test or check", "Files with role `code` that no `tests`, `checks` or `expects` edge reaches directly: on the file, "
         "on a node inside it, or on a runtime node bound to it by `served_by`, `handled_by` or `exposes`. A file that only an edge on a "
         "directory above it covers is listed with that edge.", untested),
        ("Code without a spec", "Files with role `code` that no `specifies` edge reaches directly (same sense) and that name no spec section "
         "themselves (no `implements` edge). A file that only an edge on a directory above it covers is listed with that edge.", unspecified),
    )
    out = ["## Defects the graph shows", "", "A report, not a gate. What is listed here is a property of the system or of its documents as the graph records it:",
           "a relation that exists and that no block has curated shows up here as well. Each list states what it counts.",
           "An item that lies in a part the owner no longer maintains (the section above: its node, a container of it, or for a line of a",
           "file the section or symbol around it is bound) is counted apart and listed last: it is not to be fixed.", ""]
    split = []
    for title, what, rows in lists:
        marked = [(r if isinstance(r, tuple) else (r,), parts.off(s)) for r, s in rows]
        split.append((title, what, [r for r, off in marked if not off], [r + (off,) for r, off in marked if off]))
    out += md_table(["defect", "to act on", "in parts no longer maintained"], [[title, len(act), len(off)] for title, _what, act, off in split]) + [""]
    for title, what, act, _off in split:
        if act:
            out += ["### %s (%d)" % (title, len(act)), ""] + ([what, ""] if what else []) + bullets(act)
    apart = sum(len(off) for _t, _w, _a, off in split)
    if apart:
        out += ["### In parts the owner no longer maintains: not to be fixed (%d)" % apart, "", "The last cell of a line names the rule that binds the place.", ""]
        for title, _what, _act, off in split:
            out += ["%s (%d):" % (title, len(off)), ""] + bullets(off) if off else []
    return out


def relation(g: Graph, walk: Walk):
    """The strongly connected components of the carrying relation: the map of the system's feedback."""
    arcs, touched, parts = walk.components()
    carrying = sorted(t for t, row in g.schema.types.items() if row["impact"] in ("src>dst", "dst>src"))
    out = ["## The carrying relation and its core", "",
           "An arc a -> b: a change of a is carried to b by one edge of a carrying type (`schema/edge_types.csv`, column `impact`: %s)," % ", ".join(carrying),
           "an edge that ends on a directory, a set or a folder pattern counting for the files, sets and patterns inside it (a `generates` or",
           "`writes` edge only for those without such an edge of their own and outside every folder between that has one: the nearest producer),",
           "a `reads` or `writes` edge at a class for its methods. %d arcs; %d of the %d nodes" % (arcs, touched, len(g.nodes)),
           "have one. A strongly connected component is a set of nodes each of which is carried to every other by a walk as `query.py impact`",
           "takes it: a code file that the change reached as code does not pass it to the readers of its bytes (charter §4.1). Inside one, the",
           "closure of every node is the same set, which is why `impact` lists layers by distance and not the closure.", "",
           "Components of more than one node: %d, holding %d nodes; the largest has %d." % (len(parts), len({n for p in parts for n in p}), len(parts[0]) if parts else 0), ""]
    for k, part in enumerate(parts[:8], 1):
        inside = set(part)
        degree = collections.Counter()
        for n in part:
            for to, _e, _v, _i in walk.carried(n):
                if to in inside and to != n:
                    degree[n] += 1
                    degree[to] += 1
        kinds = collections.Counter(g.nodes[n]["kind"] for n in part)
        blocks = collections.Counter(g.nodes[n]["block"] or "-" for n in part)
        out += ["### Component %d: %d nodes" % (k, len(part)), "",
                "- by kind: %s" % ", ".join("%s %d" % kv for kv in sorted(kinds.items())),
                "- by block: %s" % ", ".join("%s %d" % kv for kv in sorted(blocks.items())),
                "- %s: %s" % ("its nodes" if len(part) <= 12 else "the 12 nodes with the most arcs inside it (arcs in and out)",
                               ", ".join("`%s` %d" % kv for kv in sorted(degree.items(), key=lambda kv: (-kv[1], kv[0]))[:12])), ""]
    if len(parts) > 8:
        out += ["%d smaller components (sizes %s) are not listed." % (len(parts) - 8, ", ".join(str(len(p)) for p in parts[8:])), ""]
    return out


def metrics(g: Graph, walk: Walk):
    """Graph metrics (sysgraph/process/CHARTER.md §8, phase 3): who wrote the curated layer, where the reads and
    writes edges sit (§7), what the producing edges on folders stand for (§4.1), the widest first layers of impact,
    and the nodes no edge but contains touches."""
    cur = [e for e in g.edges.values() if e["source"] in ("curated", "mech+curated")]
    cols = list(BLOCK_IDS)
    out = ["## Graph metrics", "",
           "### Curated edges by type and by the block that wrote them", "",
           "Rows of `out/edges.csv` with source `curated` or `mech+curated`; the block is the writer (the block of the first evidence file).", ""]
    out += md_table(["type"] + cols + ["all"], cross(cur, lambda e: e["type"], lambda e: e["block"], cols)) + [""]
    out += held(g, cur, cols) + folder_producers(g, walk) + widest(g, walk)
    touched = {n for (src, etype, dst) in g.edges if etype != "contains" for n in (src, dst)}
    lone = collections.Counter(n["kind"] for nid, n in g.nodes.items() if nid not in touched)
    out += ["### Nodes that no edge but `contains` touches", "",
            "Rows of `out/nodes.csv` that are the end of no edge of another type, by kind: %s; %d in all." % (
                ", ".join("%s %d" % kv for kv in sorted(lone.items())) or "none", sum(lone.values())), ""]
    return out


def held(g: Graph, cur, cols):
    """Where the curated reads and writes edges sit: the kind of their source, a symbol by its sym_kind."""
    def holder(e):
        n = g.nodes.get(e["src"], {})
        kind = n.get("kind", "")
        return "%s, held by: %s" % (e["type"], n["attrs"].get("sym_kind", "symbol") if kind == "sym" else kind)
    rw = [e for e in cur if e["type"] in ("reads", "writes")]
    return ["### Where the curated `reads` and `writes` edges sit", "",
            "By the kind of their source (charter §7: at the symbol that does the access, builds the path or hands down the content;",
            "at a class whose instances hold the data; from a `cmd` what the command declares; from an agent the case files it reads itself).", ""] \
        + md_table(["type and holder"] + cols + ["all"], cross(rw, holder, lambda e: e["block"], cols)) + [""]


def folder_producers(g: Graph, walk: Walk):
    """The generates and writes edges that end on a directory, a set or a folder pattern, and how many of the nodes
    inside each stands for by the nearest producer (sysgraph/process/CHARTER.md §4.1)."""
    edges = [e for e in g.edges.values() if e["type"] in PRODUCING and is_group(e["dst"])]
    rows, kinds = [], collections.Counter()
    for dst in sorted({e["dst"] for e in edges}):
        inside = len(walk.members(dst))
        stands = inside - walk.unreached(dst)
        on = [e for e in edges if e["dst"] == dst]
        kinds["no node inside" if not inside else "stands for every node inside" if stands == inside
              else "stands for none of the nodes inside" if not stands else "stands for some of the nodes inside"] += len(on)
        rows.append([dst, inside, stands, ", ".join("%s %s %d" % (t, b, k) for (t, b), k in sorted(collections.Counter((e["type"], e["block"]) for e in on).items()))])
    return ["### Producing edges that end on a folder", "",
            "`generates` and `writes` edges that end on a directory, a set or a folder pattern: %d, on %d folders. By the nearest producer" % (len(edges), len(rows)),
            "(charter §4.1) such an edge stands for a node inside only when the node has no producing edge of its own and no folder between",
            "has one; one that stands for none is written for the folder as a whole or for files inside that have no node. By what they stand",
            "for: %s." % ", ".join("%s %d" % kv for kv in sorted(kinds.items())), ""] \
        + md_table(["folder", "nodes inside", "the edges stand for", "edges by type and writer"], rows) + [""]


def widest(g: Graph, walk: Walk, n=10):
    """The nodes whose change is carried to the most nodes in one step, and those that the most nodes carry a change to."""
    down = {nid: {to for to, _e, _v, _i in walk.carried(nid)} - {nid} for nid in sorted(g.nodes)}
    up = collections.Counter(to for v in down.values() for to in v)
    top = sorted(((len(v), nid) for nid, v in down.items() if v), key=lambda kv: (-kv[0], kv[1]))[:n]
    dep = sorted(((k, nid) for nid, k in up.items()), key=lambda kv: (-kv[0], kv[1]))[:n]
    return ["### The widest first layers", "",
            "A step is one arc of the carrying relation (the section above): the nodes a change of a node reaches at distance 1 of",
            "`query.py impact`, members of a folder and methods of a class included, without the rule of the code file reached as code.", "",
            "The %d nodes whose change is carried to the most nodes in one step: %s." % (n, ", ".join("`%s` %d" % (nid, k) for k, nid in top)), "",
            "The %d nodes that the most nodes carry a change to in one step: %s." % (n, ", ".join("`%s` %d" % (nid, k) for k, nid in dep)), ""]

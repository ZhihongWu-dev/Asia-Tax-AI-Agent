"""Merge and validation of the curated sources (sysgraph/sysgraph_spec.md §1.4, §2.1, §2.3, §5.5 and the gates G1, G3,
G4, G6, G7 of sysgraph/process/CHARTER.md §9): nodes.jsonl, edges.jsonl and countersign.jsonl of the five blocks, the
evidence of every row, the place of the patterns in the tree, the scope rules, the cut edges with the digest a
signature is bound to, and the invariants of the whole graph.

A row with a defect is reported with its file and line and left out; nothing here stops the build.

Python 3.11, standard library only. Imported by build.py.
"""
import collections
import difflib
import hashlib
import json
import re

import sg_scope
from sg_base import (BLOCK_IDS, CLOSED, ID_PATH_KINDS, OWN_OUTPUTS, PLACEHOLDERS, REASON_MIN, Graph, edge_name, guard,
                     kind_of, parent_dir, path_of_id, read_jsonl, text_field)

SHARED_KINDS = ("env", "ext")                # several blocks may declare the same id: one node, every evidence kept
SLUG = r"[a-z0-9][a-z0-9._\-]*\Z"
ID_FORM = {"mcp": r"[A-Za-z0-9][\w.\-]*\Z", "agent": r"[A-Za-z][\w\-]*\Z", "flow": r"[A-Za-z_]\w*\.[\w.\-]+\Z",
           "api": r"[A-Z]+ /\S*\Z", "env": r"[A-Za-z_][A-Za-z0-9_]*\Z", "ext": SLUG, "conv": SLUG, "dec": SLUG}
TREE_KINDS = ("dir", "file", "set", "sym", "sec", "table", "rule", "param", "lawdoc", "lawdec", "var", "pred", "req")
TARGETS = {"test": ("tests", "checks", "expects"), "expected": ("expects",), "spec": ("specifies",)}
QUOTE_MIN, QUOTE_MAX, VAGUE = 10, 240, 3
SIGN = re.compile(r"(.+?) --([a-z_]+)--> (.+)\Z")


def load(g: Graph):
    for name, line, message in g.schema.problems:
        g.bad("error", "G1", "schema.value", "", "sysgraph/schema/%s:%d" % (name, line), message)
    sg_scope.rules(g)                        # before the blocks' nodes: a block that declares one is told so on its row
    load_nodes(g)
    hang_patterns(g)
    hang_requirements(g)
    sg_scope.bind(g, Nearest(g))
    load_edges(g)
    check_api(g)
    check_mechanical(g)
    cut_edges(g, load_signatures(g))
    check_tree(g)
    check_generated(g)
    check_translations(g)
    check_targets(g)
    check_isolated(g)
    count_unverified(g)


# ---------------------------------------------------------------- evidence
def norm(s):
    return " ".join(s.split())


def find_quote(g: Graph, path, quote):
    """(lines where the quote stands, reason when there is none)."""
    text = g.files.text(path)
    if text is None:
        return [], "the file cannot be read (%s)" % g.files.why(path)
    lines = [i for i, line in enumerate(text.splitlines(), 1) if quote in line] if quote in text else []
    if lines:
        return lines, ""
    flat = norm(quote)
    near = next((i for i, line in enumerate(text.splitlines(), 1) if flat in norm(line)), 0)
    if near:
        return [], "differs in blanks from line %d: copy the piece verbatim" % near
    if flat in norm(text):
        return [], "is spread over several lines: quote a piece of one line"
    return [], "is not in the file"


def evidence_path_problem(g: Graph, path):
    if not path or "\\" in path:
        return "needs a POSIX path relative to the repository root"
    if g.files.is_secret(path):
        return "is a secret: never opened, never evidence"
    if path.startswith(CLOSED):
        return "lies in a folder that is never opened (%s): never evidence" % ", ".join(CLOSED)
    if path in OWN_OUTPUTS:
        return "is an output of the build, not an original"
    if "file:" + path not in g.nodes and path not in g.set_of:
        return "is not a file of the universe or a declared local-only file"
    return ""


def evidence(g: Graph, block, where, what, ev):
    """Checks a row's ev list. Returns (path of the first evidence, [(path, lines)], the well-formed items)."""
    if not isinstance(ev, list) or not ev:
        g.bad("error", "G3", "evidence.none", block, where, "%s has no evidence (ev: one or more {path, quote})" % what)
        return "", [], []
    first, at, kept = "", [], []
    for k, item in enumerate(ev):
        path = text_field(item, "path") if isinstance(item, dict) else ""
        quote = text_field(item, "quote") if isinstance(item, dict) else ""
        problem = evidence_path_problem(g, path)
        if k == 0 and not problem:
            first = path
        if not problem and not QUOTE_MIN <= len(quote) <= QUOTE_MAX:
            problem = "its quote has %d characters (%d to %d)" % (len(quote), QUOTE_MIN, QUOTE_MAX)
        lines = []
        if not problem:
            lines, problem = find_quote(g, path, quote)
        if problem:
            g.bad("error", "G3", "evidence.bad", block, where, "%s: evidence %d (%s) %s: %r" % (what, k + 1, path or "no path", problem, quote[:80]))
            continue
        if len(lines) > VAGUE:
            g.bad("warning", "G3", "evidence.vague", block, where, "%s: evidence %d stands on %d lines of %s: not specific enough to find the place: %r"
                  % (what, k + 1, len(lines), path, quote[:80]))
        at.append((path, lines))
        kept.append({"path": path, "quote": quote, "line": lines[0]})
    return first, at, kept


def status_of(g: Graph, block, where, what, row):
    status, note = text_field(row, "status") or "verified", text_field(row, "note")
    if status not in ("verified", "unverified"):
        g.bad("error", "G1", "status.value", block, where, "%s: status is verified or unverified, not %r" % (what, status))
        status = "unverified"
    if status == "unverified" and not note:
        g.bad("error", "G3", "status.note", block, where, "%s is unverified without a note that gives the reason" % what)
    return status, note


# ---------------------------------------------------------------- nodes
def id_problem(g: Graph, kind, nid):
    """Why the id is not well formed for its kind, or ''."""
    rest = nid[len(kind) + 1:]
    if not nid.startswith(kind + ":") or not rest or rest != rest.strip():
        return "the id of a %s node has the form %s" % (kind, g.schema.kinds[kind]["id_form"])
    if kind == "conv" and rest.startswith("scope."):
        return "conv:scope.<name> is a scope rule: the program writes it from schema/scope.csv, the supervisor's table"
    if kind in ID_FORM:
        return "" if re.match(ID_FORM[kind], rest) else "the id of a %s node has the form %s" % (kind, g.schema.kinds[kind]["id_form"])
    if kind == "pat":
        return pattern_problem(g, rest)
    if kind not in ID_PATH_KINDS:                            # a kind the schema adds: its form is the schema's word
        return ""
    path = path_of_id(nid)
    if "file:" + path not in g.nodes:
        member = " (it is a member of %s)" % g.set_of[path] if path in g.set_of else ""
        return "its path %r is no file node%s" % (path, member)
    if kind in ("mcptool", "req") and not rest.partition("::" if kind == "mcptool" else "#")[2]:
        return "the id of a %s node has the form %s" % (kind, g.schema.kinds[kind]["id_form"])
    return ""


def pattern_problem(g: Graph, path):
    if "\\" in path or path.startswith("/") or "//" in path or ".." in path.split("/"):
        return "a pattern is a POSIX path relative to the repository root"
    unknown = sorted(set(re.findall(r"<([^<>]*)>", path)) - set(PLACEHOLDERS))
    if unknown or "<" in re.sub(r"<[^<>]*>", "", path) or ">" in re.sub(r"<[^<>]*>", "", path):
        return "placeholders are fixed (%s); found %s" % (", ".join("<%s>" % p for p in PLACEHOLDERS), ", ".join(unknown) or "a stray bracket")
    if "<" not in path and ("file:" + path in g.nodes or path in g.set_of or "dir:" + path in g.nodes):
        return "%s is in the universe: use its file, set or dir id (a pattern is a runtime artefact that is not in git)" % path
    return ""


def load_nodes(g: Graph):
    for b in BLOCK_IDS:
        seen = set()
        for i, row in read_jsonl(g, b, "nodes.jsonl"):
            where = "sysgraph/blocks/%s/nodes.jsonl:%d" % (b, i)
            guard(g, b, where, one_node, g, b, where, row, seen)


def one_node(g: Graph, b, where, row, seen):
    nid, kind = text_field(row, "id"), text_field(row, "kind")
    if kind not in g.schema.kinds or kind not in g.schema.curated:
        how = "is not a kind of schema/node_kinds.csv" if kind not in g.schema.kinds else \
            "is not written in nodes.jsonl (sets: sets.jsonl; local files: local_files.jsonl; the rest: the program)"
        g.bad("error", "G1", "node.kind", b, where, "%s: kind %r %s" % (nid or "(no id)", kind, how))
        return
    problem = id_problem(g, kind, nid)
    if problem:
        g.bad("error", "G1", "node.id", b, where, "%s: %s" % (nid or "(no id)", problem))
        return
    if nid in seen or (nid in g.nodes and kind not in SHARED_KINDS):
        g.bad("error", "G1", "node.duplicate", b, where, "%s is declared twice (first at %s)"
              % (nid, (g.nodes.get(nid, {}).get("decl") or ["a row above"])[0]))
        return
    seen.add(nid)
    add_node(g, b, where, nid, kind, row)


def add_node(g: Graph, b, where, nid, kind, row):
    first, _at, kept = evidence(g, b, where, nid, row.get("ev"))
    status, note = status_of(g, b, where, nid, row)
    path = "" if kind == "pat" else path_of_id(nid)
    home = g.schema.block_of(path or first) if (path or first) else b
    if home != b:
        why = "its path lies in block %s" % home if path else "its first evidence is a file of block %s" % home
        g.bad("error", "G1", "node.block", b, where, "%s: %s, so block %s declares it and the others use its id" % (nid, why, home))
        return
    attrs = row.get("attrs") if isinstance(row.get("attrs"), dict) else {}
    old = g.nodes.get(nid)
    if old:                                                  # env or ext shared by several blocks
        old["block"] = "+".join(x for x in BLOCK_IDS if x in old["block"].split("+") + [b])
        old["ev"] += kept
        old["decl"].append(where)
        old["attrs"].update({k: v for k, v in attrs.items() if k not in old["attrs"]})
        old["status"] = "unverified" if "unverified" in (status, old["status"]) else "verified"
        old["note"] = "; ".join(x for x in (old["note"], note) if x)
        return
    g.node(nid, kind, b, source="curated", path=path, label=text_field(row, "label"), attrs=dict(attrs), ev=kept,
           status=status, note=note, decl=[where])


def hang_patterns(g: Graph):
    """contains from the nearest folder pattern that prefixes a pattern's path, or else from the nearest directory
    node that does: an edge bound to the folder then applies to the pattern. A pattern with neither is a root."""
    pats = sorted(nid for nid, n in g.nodes.items() if n["kind"] == "pat")
    folders = [nid for nid in pats if nid.endswith("/")]
    in_dir = roots = 0
    for nid in pats:
        above = [f for f in folders if f != nid and nid.startswith(f)]
        home = max(above, key=len) if above else nearest_dir(g, nid[4:])
        if home:
            g.edge(home, "contains", nid)
        in_dir += bool(home) and not above
        roots += not home
    g.notes["patterns"] = (len(pats), len(folders), in_dir, roots)


def hang_requirements(g: Graph):
    """S123: contains from the innermost section of a requirement's file whose lines hold the first evidence line in
    that file, or else from the file: a query from the document then reaches its items (sysgraph/sysgraph_spec.md §4.3)."""
    secs = collections.defaultdict(list)
    for nid, n in g.nodes.items():
        if n["kind"] == "sec" and n["line"]:
            secs[n["path"]].append((n["line"], n["attrs"].get("end_line", n["line"]), nid))
    in_sec = 0
    for nid, n in sorted(g.nodes.items()):
        if n["kind"] != "req":
            continue
        line = next((e["line"] for e in n["ev"] if e["path"] == n["path"]), 0)
        around = [(a, nid2) for a, b, nid2 in secs[n["path"]] if line and a <= line <= b]
        home = max(around)[1] if around else "file:" + n["path"]
        g.edge(home, "contains", nid)
        in_sec += bool(around)
    g.notes["requirements"] = in_sec


def nearest_dir(g: Graph, path):
    """The id of the deepest directory node above a path, or '' (the repository root is no directory node)."""
    folder = parent_dir(path)
    while folder and "dir:" + folder not in g.nodes:
        folder = parent_dir(folder)
    return "dir:" + folder if folder else ""


# ---------------------------------------------------------------- edges
class Nearest:
    """The existing ids closest to a dangling one, to help its owner."""

    def __init__(self, g: Graph):
        self.g, self.by_kind, self.memo = g, collections.defaultdict(list), {}
        for nid in g.nodes:
            self.by_kind[kind_of(nid)].append(nid)

    def of(self, nid):
        if nid not in self.memo:
            self.memo[nid] = self.find(nid)
        return self.memo[nid]

    def find(self, nid):
        g, kind, path = self.g, kind_of(nid), path_of_id(nid)
        if kind not in g.schema.kinds:
            return "no kind %r in schema/node_kinds.csv" % kind
        if path and path in g.set_of:
            return "%s is a member of %s: use the set" % (path, g.set_of[path])
        pool = self.by_kind[kind]
        if kind in ("sym", "sec", "table", "mcptool", "req", "cmd") and "file:" + path in g.nodes:
            pool = [x for x in pool if path_of_id(x) == path] or pool
        elif path and "file:" + path not in g.nodes and kind != "dir":
            close = difflib.get_close_matches("file:" + path, self.by_kind["file"], 2, 0.75)
            return "no file %s%s" % (path, "; nearest: " + ", ".join(close) if close else "")
        close = difflib.get_close_matches(nid, pool, 3, 0.6)
        return "nearest: " + ", ".join(close) if close else "no %s node is close to it" % kind


def edge_problem(g: Graph, near: Nearest, src, etype, dst, attrs):
    """Why the row cannot become an edge, as (code, message), or None."""
    t = g.schema.types.get(etype)
    if t is None:
        return "edge.type", "%r is not a type of schema/edge_types.csv" % etype
    if "curated" not in t["source"]:
        return "edge.mech", "%s edges are extracted by the program: file a finding on the extractor instead of writing one" % etype
    for end in (src, dst):
        if end not in g.nodes:
            return "edge.dangling", "no node %s (%s)" % (end or "(empty)", near.of(end))
    if etype == "governs" and g.nodes[src]["kind"] == "conv" and g.nodes[src]["source"] == "mech":
        return "edge.scope", "%s is a scope rule: what it binds are the rows of schema/scope.csv, the supervisor's table" % src
    if not g.schema.ends_ok(etype, g.nodes[src]["kind"], g.nodes[dst]["kind"]):
        return "edge.kinds", "%s goes from [%s] to [%s], not from %s to %s" % (
            etype, t["src_kinds"], t["dst_kinds"], g.nodes[src]["kind"], g.nodes[dst]["kind"])
    if etype in ("imports", "calls") and attrs.get("dynamic") != "yes":
        return "edge.dynamic", "a curated %s edge is one the extractor cannot see: attrs {\"dynamic\": \"yes\"}" % etype
    if src == dst and etype not in ("flows_to",):
        return "edge.loop", "the edge goes from a node to itself"
    return None


def load_edges(g: Graph):
    near = Nearest(g)
    for b in BLOCK_IDS:
        for i, row in read_jsonl(g, b, "edges.jsonl"):
            where = "sysgraph/blocks/%s/edges.jsonl:%d" % (b, i)
            guard(g, b, where, one_edge, g, near, b, where, row)


def one_edge(g: Graph, near: Nearest, b, where, row):
    src, etype, dst = text_field(row, "src"), text_field(row, "type"), text_field(row, "dst")
    name = edge_name(src, etype, dst)
    attrs = row.get("attrs") if isinstance(row.get("attrs"), dict) else {}
    problem = edge_problem(g, near, src, etype, dst, attrs)
    old = g.edges.get((src, etype, dst))
    if not problem and old and old["source"] != "mech":
        problem = "edge.duplicate", "written twice (first at %s): an edge is unique, several evidences go into one ev list" % old["decl"]
    if problem:
        g.bad("error", "G1", problem[0], b, where, "%s: %s" % (name, problem[1]))
        return
    add_edge(g, b, where, name, (src, etype, dst), row, attrs, old)


def add_edge(g: Graph, b, where, name, key, row, attrs, old):
    first, at, kept = evidence(g, b, where, name, row.get("ev"))
    status, note = status_of(g, b, where, name, row)
    if first and g.schema.block_of(first) != b:
        g.bad("error", "G1", "edge.writer", b, where, "%s: its first evidence file %s belongs to block %s, which writes the edge"
              % (name, first, g.schema.block_of(first)))
    if old:
        g.bad("warning", "G1", "edge.redundant", b, where, "%s: the program extracts this edge itself (%s): the row can go" % (name, old["where"]))
    if kept:
        kept[0]["line"] = own_line(g.nodes[key[0]], *at[0]) or kept[0]["line"]
    e = g.edge(*key, source="curated", block=b, ev=kept, status=status, note=note, decl=where, attrs=dict(attrs))
    e["source"] = "mech+curated" if old else "curated"
    e["ev_at"], e["sig"] = at, sig_of(key, row.get("ev"))
    if not e["where"] and kept:
        e["where"] = "%s:%d" % (kept[0]["path"], kept[0]["line"])


def own_line(n, path, lines):
    """The first of the lines of a quote that lies inside a symbol of that file, or 0. The place of an edge from a
    symbol is the hit of its first quote in the symbol's own lines, where there is one, not the first hit in the
    file: a sibling may hold the same text. The lines of a symbol are those of its node, `line` to `end_line`; a
    symbol the program knows no end of (TypeScript) has its first line only, and decorators stand above `line`."""
    if n["kind"] != "sym" or n["path"] != path:
        return 0
    first = n["line"] or 0
    return next((i for i in lines if first <= i <= n["attrs"].get("end_line", first)), 0)


def sig_of(key, ev):
    """The digest a countersignature is bound to: the edge's ends and type and its evidence as the row states it
    (path and quote of every item, in any order, without line numbers). It changes when any of them changes."""
    items = sorted({(text_field(i, "path"), text_field(i, "quote")) for i in ev if isinstance(i, dict)}) if isinstance(ev, list) else []
    raw = json.dumps([list(key), items], ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:12]


def check_api(g: Graph):
    """An endpoint the system offers has its handler. A route that a client calls and no server declares is a node
    with attrs declared=no: it has no handler, and it is a node only because a calls_api edge reaches it."""
    into, outof = collections.defaultdict(set), collections.defaultdict(set)
    for (src, etype, dst) in g.edges:
        into[dst].add(etype)
        outof[src].add(etype)
    for nid, n in sorted(g.nodes.items()):
        if n["kind"] != "api":
            continue
        handled = bool(outof[nid] & {"handled_by", "serves"})
        if n["attrs"].get("declared") in ("no", False):
            n["attrs"]["declared"] = "no"
            if handled:
                g.bad("error", "G1", "api.declared", n["block"], nid, "declared=no, yet a handled_by or serves edge leaves it: a route with a handler is declared")
            if "calls_api" not in into[nid]:
                g.bad("error", "G1", "api.uncalled", n["block"], nid, "declared=no and no calls_api edge reaches it: a route no server declares is a node only for the call that needs it")
        elif not handled:
            g.bad("error", "G1", "api.handler", n["block"], nid, "no handled_by edge (serves, for a mount): an endpoint has its handler; "
                  "a route that a client calls and no server declares carries attrs {\"declared\": \"no\"}")


def check_mechanical(g: Graph):
    """The extractors obey the schema too."""
    for (src, etype, dst), e in g.edges.items():
        if e["source"] != "mech":
            continue
        ok = etype in g.schema.types and src in g.nodes and dst in g.nodes and g.schema.ends_ok(etype, g.nodes[src]["kind"], g.nodes[dst]["kind"])
        if not ok:
            g.bad("error", "G1", "mech.schema", "T", e["where"] or src, "the extractor wrote %s outside the schema" % edge_name(src, etype, dst))


# ---------------------------------------------------------------- cut edges and signatures (G7)
def blocks_of(g: Graph, nid):
    return {b for b in g.nodes[nid]["block"].split("+") if b}


def load_signatures(g: Graph):
    signs = collections.defaultdict(dict)                   # edge key -> {block: (verdict, place)}
    for b in BLOCK_IDS:
        for i, row in read_jsonl(g, b, "countersign.jsonl"):
            where = "sysgraph/blocks/%s/countersign.jsonl:%d" % (b, i)
            guard(g, b, where, one_signature, g, b, where, row, signs)
    return signs


def one_signature(g: Graph, b, where, row, signs):
    name, verdict, reason, sig = (text_field(row, k) for k in ("edge", "verdict", "reason", "sig"))
    m = SIGN.match(name)
    key = (m.group(1), m.group(2), m.group(3)) if m else None
    e = g.edges.get(key) if key else None
    if e is None or e["source"] == "mech":
        g.bad("warning", "G7", "sign.gone", b, where, "no curated edge %r (any more): the row can go" % name)
    elif verdict not in ("confirm", "dispute") or len(reason) < REASON_MIN or not sig:
        g.bad("error", "G7", "sign.form", b, where, "%s: a signature is confirm or dispute, with a reason and the sig the cut list prints for the edge" % name)
    elif b in signs[key]:
        g.bad("error", "G7", "sign.duplicate", b, where, "%s is signed twice by block %s" % (name, b))
    elif sig != e["sig"]:
        g.bad("warning", "G7", "sign.stale", b, where, "%s: signed as %s, the edge is now %s (an end, the type or the evidence changed): "
              "the signature counts as missing; open the evidence again and sign with the new sig" % (name, sig, e["sig"]))
        signs[key][b] = ("stale", where)
    else:
        if verdict == "dispute" or row.get("ev"):
            evidence(g, b, where, "signature of " + name, row.get("ev"))
        signs[key][b] = (verdict, where)


def cut_edges(g: Graph, signs):
    """A curated edge whose ends share no block needs every end block that did not write it to confirm."""
    for key, e in sorted(g.edges.items()):
        if e["source"] == "mech":
            continue
        sides = [blocks_of(g, key[0]), blocks_of(g, key[2])]
        given = signs.get(key, {})
        if not sides[0] or not sides[1] or sides[0] & sides[1]:
            for b, (_v, where) in given.items():
                g.bad("warning", "G7", "sign.notcut", b, where, "%s is not a cut edge: no signature is needed" % edge_name(*key))
            continue
        e["cut"] = "yes"
        need = [s for s in sides if e["block"] not in s]
        for b, (_v, where) in given.items():
            if not any(b in s for s in need):
                g.bad("error", "G7", "sign.block", b, where, "%s: block %s wrote the edge or owns neither end; the signature is due from %s"
                      % (edge_name(*key), b, " and ".join("|".join(sorted(s)) for s in need)))
        verdicts = [[given[b][0] for b in sorted(s) if b in given] for s in need]
        state = "disputed" if any("dispute" in v for v in verdicts) else "confirmed" if all("confirm" in v for v in verdicts) else "unsigned"
        detail = "; ".join("%s: %s" % ("|".join(sorted(s)), ", ".join(v) or "missing") for s, v in zip(need, verdicts))
        g.cut.append({"edge": edge_name(*key), "sig": e["sig"], "writer": e["block"], "src_block": "+".join(sorted(sides[0])),
                      "dst_block": "+".join(sorted(sides[1])), "signers": " ".join("|".join(sorted(s)) for s in need),
                      "state": state, "detail": detail})


# ---------------------------------------------------------------- invariants (G4, G6)
def check_tree(g: Graph):
    parents, children = collections.Counter(), collections.defaultdict(list)
    for (src, etype, dst) in g.edges:
        if etype == "contains":
            parents[dst] += 1
            children[src].append(dst)
    reached, stack = {"repo:."}, ["repo:."]
    while stack:
        for c in children[stack.pop()]:
            if c not in reached:
                reached.add(c)
                stack.append(c)
    for nid, n in sorted(g.nodes.items()):
        if n["kind"] in TREE_KINDS and (parents[nid] != 1 or nid not in reached):
            how = "has %d parents" % parents[nid] if parents[nid] != 1 else "is not reached from the repository root"
            g.bad("error", "G4", "tree", n["block"], nid, "contains is a tree under the repository: the node %s" % how)


def is_generated(n):
    """True, False, or None when the block has not said yet (a file without attributes)."""
    if n["kind"] == "file":
        return None if not n["role"] else n["generated"] == "yes"
    return n["attrs"].get("generated") in (True, "yes", "true")


def script_of(nid):
    return "file:" + path_of_id(nid) if kind_of(nid) == "cmd" else nid


def check_generated(g: Graph):
    gens, chain = collections.defaultdict(list), collections.defaultdict(set)
    for (src, etype, dst), e in g.edges.items():
        if etype == "generates":
            gens[dst].append(src)
            chain[script_of(src)].add("file:" + path_of_id(dst) if kind_of(dst) == "table" else dst)
    for nid, n in sorted(g.nodes.items()):
        if n["kind"] in ("file", "set", "pat"):
            flag, count = is_generated(n), len(gens.get(nid, ()))
            if flag and count != 1:
                g.bad("error", "G4", "gen.count", n["block"], nid, "generated, with %d generates edges: exactly one generator per artefact" % count)
            elif flag is False and count:
                g.bad("error", "G4", "gen.unflagged", n["block"], nid, "has a generator (%s) but is not declared generated" % ", ".join(sorted(gens[nid])))
        elif n["kind"] == "table" and nid in gens:
            check_table_generator(g, nid, n, gens)
    for loop in cycles(chain):
        g.bad("error", "G4", "gen.cycle", g.block_of_id(loop[0]), loop[0], "the generation chain has a cycle: %s" % " -> ".join(loop))


def check_table_generator(g: Graph, nid, n, gens):
    home = g.nodes.get("file:" + n["path"])
    of_file = {script_of(s) for s in gens.get("file:" + n["path"], ())}
    mine = {script_of(s) for s in gens[nid]}
    if home is None or is_generated(home) is False:
        g.bad("error", "G4", "gen.unflagged", n["block"], nid, "has a generator but its file is not declared generated")
    elif len(gens[nid]) > 1 or (of_file and mine != of_file):
        g.bad("error", "G4", "gen.count", n["block"], nid, "its generator (%s) is not the one generator of its file (%s)"
              % (", ".join(sorted(mine)), ", ".join(sorted(of_file)) or "none"))


def cycles(chain):
    """One cycle per strongly connected part of the generation chain that has one."""
    state, found = {}, []

    def visit(start):
        stack = [(start, iter(sorted(chain.get(start, ()))))]
        path = [start]
        state[start] = 1
        while stack:
            node, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                state[node] = 2
                stack.pop()
                path.pop()
            elif state.get(nxt) == 1:
                found.append(path[path.index(nxt):] + [nxt])
            elif nxt not in state:
                state[nxt] = 1
                path.append(nxt)
                stack.append((nxt, iter(sorted(chain.get(nxt, ())))))

    for n in sorted(chain):
        if n not in state:
            visit(n)
    return found


def check_translations(g: Graph):
    masters = collections.defaultdict(list)
    for (src, etype, dst) in g.edges:
        if etype == "translates":
            masters[dst].append(src)
    for dst, srcs in sorted(masters.items()):
        if len(srcs) > 1:
            g.bad("error", "G4", "trans.masters", g.block_of_id(dst), dst, "a translation has one master, this one %d: %s" % (len(srcs), ", ".join(sorted(srcs))))
    for nid, n in sorted(g.nodes.items()):
        if n["kind"] == "file" and n["role"] == "spec_translation" and nid not in masters:
            g.bad("error", "G4", "trans.master", n["block"], nid, "role spec_translation, but no translates edge names its master")
        if n["kind"] == "file" and n["role"] == "spec" and nid in masters:
            g.bad("error", "G4", "trans.role", n["block"], nid, "role spec (a master text), yet it is the translation of %s" % ", ".join(sorted(masters[nid])))


def check_targets(g: Graph):
    """G6: a test has a target, an expected output says of what, a spec specifies something."""
    leaving = collections.defaultdict(set)
    for (src, etype, _dst) in g.edges:
        leaving[path_of_id(src) or src].add(etype)
    for nid, n in sorted(g.nodes.items()):
        role = n["role"] if n["kind"] == "file" else n["attrs"].get("role", "") if n["kind"] == "set" else ""
        need = TARGETS.get(role)
        if need and not leaving[n["path"] if n["kind"] == "file" else nid] & set(need):
            g.bad("error", "G6", "target." + role, n["block"], nid, "role %s, but no %s edge leaves it or a node inside it" % (role, " / ".join(need)))


def check_isolated(g: Graph):
    """A declared node that nothing uses. The place of a pattern in the pattern forest (contains) is no use of it."""
    touched = {x for (src, etype, dst) in g.edges if etype != "contains" for x in (src, dst)}
    for nid, n in sorted(g.nodes.items()):
        if n["source"] == "curated" and n["kind"] in g.schema.curated and nid not in touched:
            g.bad("warning", "G1", "node.isolated", n["block"], nid, "no edge touches this node")


def count_unverified(g: Graph):
    rows = [(nid, n["block"], n["note"]) for nid, n in g.nodes.items() if n["status"] == "unverified"]
    rows += [(edge_name(*k), e["block"], e["note"]) for k, e in g.edges.items() if e["status"] == "unverified"]
    g.notes["unverified"] = sorted((name, block, note, "waived" if name in g.schema.waivers else "open") for name, block, note in rows)

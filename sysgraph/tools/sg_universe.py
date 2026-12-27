"""Universe and structure, dimension D1 (sysgraph/sysgraph_spec.md §1.4, §2.1): the files git tracks or would track
(without the working papers under sysgraph/process/), the sets and local-only files the blocks declare, the directory
tree, the block of every node, the file roles and the coverage check of gate G2.

Python 3.11, standard library only. Imported by build.py.
"""
import collections

from sg_base import (BLOCK_IDS, CLOSED, OUTSIDE, OWN_OUTPUTS, SECRET, SOURCES, Graph, ext_of, git, git_ignored, glob_re,
                     guard, on_disk, parent_dir, read_jsonl, text_field, tried_files)

NEVER_IN_SET = {"py", "ts", "tsx", "js", "jsx", "mjs", "cjs", "ps1", "sh", "bat", "cmd", "csv", "sqlite"}


def load(g: Graph):
    list_universe(g)
    load_sets(g)
    load_local(g)
    make_tree(g)
    load_attrs(g)
    check_coverage(g)


def list_universe(g: Graph):
    tracked = [p for p in git("ls-files", "-z", "-c").split("\0") if p and not p.startswith(OUTSIDE)]
    new = [p for p in git("ls-files", "-z", "-o", "--exclude-standard").split("\0") if p and not p.startswith(OUTSIDE)]
    tried = sorted(set(p for p in tried_files() if not p.startswith(OUTSIDE)) - set(tracked) - set(new))
    new += sorted(set(tried) - git_ignored(tried)) if tried else []     # a new file tried before it exists
    g.tracked = set(tracked)
    g.universe = sorted(set(tracked) | set(new) | set(OWN_OUTPUTS))


def set_parent(glob):
    """The directory a set hangs under: the literal part of its glob before the first wildcard."""
    cut = min((glob.index(c) for c in "*?[" if c in glob), default=len(glob))
    return parent_dir(glob[:cut] + "x")


def load_sets(g: Graph):
    covered = collections.defaultdict(list)
    for b in BLOCK_IDS:
        for i, row in read_jsonl(g, b, "sets.jsonl"):
            where = "sysgraph/blocks/%s/sets.jsonl:%d" % (b, i)
            guard(g, b, where, one_set, g, b, where, row, covered)
    for p, sids in covered.items():
        g.set_of[p] = sids[0]
        if len(sids) > 1:
            g.bad("error", "G2", "set.overlap", g.schema.block_of(p), p, "the file is a member of %d sets: %s" % (len(sids), ", ".join(sids)))


def one_set(g: Graph, b, where, row, covered):
    sid, glob = text_field(row, "id"), text_field(row, "glob")
    if not glob or sid != "set:" + glob:
        g.bad("error", "G1", "set.id", b, where, "a set needs glob and id = 'set:' + glob (got id %r, glob %r)" % (sid, glob))
        return
    if sid in g.nodes:
        g.bad("error", "G1", "set.duplicate", b, where, "%s is declared twice (first at %s)" % (sid, g.nodes[sid]["decl"][0]))
        return
    if not text_field(row, "reason"):
        g.bad("error", "G3", "set.reason", b, where, "%s has no reason: a set is justified by homogeneity" % sid)
    rx = glob_re(glob)
    members = [p for p in g.universe if rx.match(p)]
    add_set(g, b, where, sid, glob, row, members)
    for p in members:
        covered[p].append(sid)


def add_set(g: Graph, b, where, sid, glob, row, members):
    exts = collections.Counter(ext_of(p) or "(none)" for p in members)
    attrs = {"glob": glob, "members": len(members), "reason": text_field(row, "reason"),
             "extensions": " ".join("%s:%d" % kv for kv in sorted(exts.items()))}
    if text_field(row, "role"):
        attrs["role"] = text_field(row, "role")
        if attrs["role"] not in g.schema.roles:
            g.bad("error", "G1", "set.role", b, where, "%s: role %r is not in schema/roles.csv" % (sid, attrs["role"]))
    if isinstance(row.get("generated"), bool):
        attrs["generated"] = "yes" if row["generated"] else "no"
    g.node(sid, "set", b, source="curated", label=text_field(row, "label") or glob, attrs=attrs, decl=[where])
    if not members:
        g.bad("error", "G2", "set.empty", b, where, "%s matches no file of the universe" % sid)
    foreign = sorted({g.schema.block_of(p) for p in members} - {b})
    if foreign:
        g.bad("error", "G1", "set.block", b, where, "%s has members in block %s; a set belongs to one block" % (sid, ", ".join(foreign)))
    code = [p for p in members if ext_of(p) in NEVER_IN_SET]
    if code:
        g.bad("error", "G2", "set.kind", b, where, "%s holds %d code or table file(s), which are never put in a set, e.g. %s"
              % (sid, len(code), code[0]))


def load_local(g: Graph):
    universe = set(g.universe)
    for b in BLOCK_IDS:
        for i, row in read_jsonl(g, b, "local_files.jsonl"):
            where = "sysgraph/blocks/%s/local_files.jsonl:%d" % (b, i)
            guard(g, b, where, one_local, g, b, where, row, universe)


def one_local(g: Graph, b, where, row, universe):
    path = text_field(row, "path")
    problem = local_problem(g, b, path, universe)
    if problem:
        g.bad("error", "G2", "local." + problem[0], b, where, "%s: %s" % (path or "(no path)", problem[1]))
        return
    if not text_field(row, "reason"):
        g.bad("error", "G3", "local.reason", b, where, "%s has no reason" % path)
    g.local[path] = b
    g.node("file:" + path, "file", b, source="curated", path=path, tracked="no", label=path.rsplit("/", 1)[-1],
           attrs={"local_reason": text_field(row, "reason")}, decl=[where])


def local_problem(g: Graph, b, path, universe):
    if not path or path.endswith("/") or "\\" in path:
        return "path", "a local-only file is one POSIX path of a file, not a directory"
    if path.startswith(CLOSED):
        return "closed", "lies under %s: no file there is opened, so none is declared (a pattern node names such a place)" % " or ".join(CLOSED)
    if path in universe:
        return "tracked", "is a file of the universe already (git tracks it or would track it)"
    if path.startswith(OUTSIDE):
        return "outside", "is a working paper of the construction: %s stays outside the graph" % OUTSIDE
    if path in g.local:
        return "duplicate", "is declared twice"
    if g.schema.block_of(path) != b:
        return "block", "belongs to block %s by its path" % g.schema.block_of(path)
    if not on_disk(path).is_file():
        return "missing", "is not a file on this machine"
    return None


def make_tree(g: Graph):
    g.node("repo:.", "repo", "", label="the repository root")
    for b, prefixes in g.schema.blocks.items():
        g.node("block:" + b, "block", b, label=g.schema.block_names[b], attrs={"prefixes": ";".join(prefixes)})
    for p in g.universe:
        if p in g.set_of:
            continue
        n = g.node("file:" + p, "file", g.schema.block_of(p), path=p, label=p.rsplit("/", 1)[-1],
                   tracked="yes" if p in g.tracked else "new")
        if p not in OWN_OUTPUTS and not on_disk(p).is_file():
            n["attrs"]["missing"] = "yes"
            g.bad("warning", "G2", "file.missing", n["block"], p, "git lists the file but it is not on disk")
    for nid in [k for k, n in g.nodes.items() if n["kind"] in ("file", "set")]:
        n = g.nodes[nid]
        hang(g, nid, parent_dir(n["path"]) if n["kind"] == "file" else set_parent(n["attrs"]["glob"]))


def hang(g: Graph, child, folder):
    """contains edges from the root down to child, creating the directories on the way."""
    while True:
        parent = "dir:" + folder if folder else "repo:."
        if folder and parent not in g.nodes:
            g.node(parent, "dir", g.schema.block_of(folder), path=folder, label=folder)
        known = (parent, "contains", child) in g.edges
        g.edge(parent, "contains", child)
        if not folder or known:
            return
        child, folder = parent, parent_dir(folder)


def load_attrs(g: Graph):
    for b in BLOCK_IDS:
        for i, row in read_jsonl(g, b, "file_attrs.jsonl"):
            where = "sysgraph/blocks/%s/file_attrs.jsonl:%d" % (b, i)
            guard(g, b, where, one_attr, g, b, where, row)
    for nid, n in sorted(g.nodes.items()):
        if n["kind"] == "file" and not n["role"]:
            g.bad("error", "G2", "attrs.missing", n["block"], n["path"],
                  "a file of the universe that no source covers: no role in file_attrs.jsonl of block %s, and in no set" % n["block"])


def later_source(path):
    """A source file of the contract (sysgraph/sysgraph_spec.md §2.1) that its block has not written yet: its role may be stated ahead,
    so that the first signature or set of a block does not leave a file of the universe without a role."""
    parts = path.split("/")
    return len(parts) == 4 and parts[:2] == ["sysgraph", "blocks"] and parts[2] in BLOCK_IDS and parts[3] in SOURCES


def one_attr(g: Graph, b, where, row):
    path = text_field(row, "path")
    n = g.nodes.get("file:" + path)
    if n is None and later_source(path) and path not in g.set_of:      # checked like a file, on a stand-in of the node
        n = g.notes.setdefault("roles_ahead", {}).setdefault(path, {"path": path, "block": g.schema.block_of(path), "role": "", "decl": []})
    if n is None:
        why = "is a member of %s" % g.set_of[path] if path in g.set_of else "is no file node (not in the universe and not declared local-only)"
        g.bad("error", "G2", "attrs.nofile", b, where, "%s %s" % (path or "(no path)", why))
    elif n["block"] != b:
        g.bad("error", "G1", "attrs.block", b, where, "%s belongs to block %s" % (path, n["block"]))
    elif n["role"]:
        g.bad("error", "G1", "attrs.duplicate", b, where, "%s has its attributes twice" % path)
    else:
        set_attrs(g, b, where, n, row)


def set_attrs(g: Graph, b, where, n, row):
    role, gen = text_field(row, "role"), row.get("generated")
    if role not in g.schema.roles:
        g.bad("error", "G1", "attrs.role", b, where, "%s: role %r is not in schema/roles.csv" % (n["path"], role))
        return
    if not isinstance(gen, bool):
        g.bad("error", "G1", "attrs.generated", b, where, "%s: generated must be true or false" % n["path"])
        return
    if SECRET.search(n["path"]) and role != "secret":
        g.bad("error", "G0", "attrs.secret", b, where, "%s is a credential file by its name: its role is secret" % n["path"])
        role = "secret"
    n.update(role=role, generated="yes" if gen else "no", note=text_field(row, "note"))
    n["decl"].append(where)
    if role == "secret":
        g.files.secret_roles.add(n["path"])


def check_coverage(g: Graph):
    """G2: every file of the universe is its own node or the member of exactly one set."""
    for p in g.universe:
        own = "file:" + p in g.nodes and g.nodes["file:" + p]["tracked"] != "no"
        if own == (p in g.set_of):
            g.bad("error", "G2", "coverage", g.schema.block_of(p), p, "covered %s" % ("twice" if own else "by nothing"))

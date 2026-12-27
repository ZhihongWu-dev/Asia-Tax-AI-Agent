"""Shared pieces of the system-graph tools (sysgraph/sysgraph_spec.md §1.1, §1.4, §2.1): the schema tables, the partition,
guarded file access, JSON Lines reading, the graph container and the violation list.

Python 3.11, standard library only. Imported by every other tool; not run directly.
"""
import csv
import errno
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SG = HERE.parent
ROOT = SG.parent
SCHEMA = SG / "schema"
BLOCKS = SG / "blocks"
OUT = SG / "out"
ENC = "utf-8-sig"
csv.field_size_limit(10 ** 9)

BLOCK_IDS = ("T", "L", "R", "A", "W")
SOURCES = ("sets.jsonl", "local_files.jsonl", "file_attrs.jsonl", "nodes.jsonl", "edges.jsonl", "dismissed.jsonl",
           "countersign.jsonl")
OWN_SOURCE = ("file", "set")             # kinds a block declares in a file of their own (local_files.jsonl, sets.jsonl)
# What the build writes. It never reads these back: their nodes come from this list, so the first build and the
# second give the same graph.
NODE_COLS = ["id", "kind", "block", "source", "path", "line", "label", "role", "generated", "tracked", "status",
             "attrs", "ev", "note"]
EDGE_COLS = ["src", "type", "dst", "dim", "source", "block", "cut", "status", "where", "attrs", "ev", "note"]
CAND_COLS = ["key", "list", "block", "path", "line", "state", "by", "text", "hint"]
CUT_COLS = ["edge", "sig", "writer", "src_block", "dst_block", "signers", "state", "detail"]
VIOL_COLS = ["severity", "gate", "code", "block", "where", "message"]
OWN_TABLES = {"sysgraph/out/nodes.csv": NODE_COLS, "sysgraph/out/edges.csv": EDGE_COLS,
              "sysgraph/out/candidates.csv": CAND_COLS, "sysgraph/out/cut.csv": CUT_COLS,
              "sysgraph/out/violations.csv": VIOL_COLS}
OWN_OUTPUTS = tuple(OWN_TABLES) + ("sysgraph/STATUS.md", "sysgraph/MAP.md")
SCOPE_TABLE = "sysgraph/schema/scope.csv"
# The columns the tools read in each table of sysgraph/schema, and the values they branch on.
COLUMNS = {"dims.csv": ("dim", "name"), "node_kinds.csv": ("kind", "id_form", "source"),
           "edge_types.csv": ("type", "dim", "impact", "notify", "flow", "source", "src_kinds", "dst_kinds"),
           "roles.csv": ("role",), "blocks.csv": ("block", "name", "prefixes"), "waivers.csv": ("item",),
           "scope.csv": ("rule", "target", "state", "since", "text")}
ORIGINS = ("mech", "curated", "mech+curated")
VALUES = {"impact": ("src>dst", "dst>src", "none"), "notify": ("src>dst", "dst>src", "both", "none"),
          "flow": ("src>dst", "dst>src", "none"), "source": ORIGINS}
OUTSIDE = "sysgraph/process/"            # the working papers of the construction: records about the graph, not part of it

# Names that hold credentials (.gitignore, "Environment and secrets"): never opened, whatever a block declares.
SECRET = re.compile(r"(?:^|/)(?:\.env(?:\.(?!example$)[^/]*)?|key\.md|[^/]*\.pem|[^/]*\.key)$|(?:^|/)secrets/")
# The homes of the two CLIs, listed in .gitignore with the secrets (sysgraph/sysgraph_spec.md §1.4, §2.3): no file under
# them is opened, none is declared local-only, none is evidence. A pattern node may name a place there.
CLOSED = (".codex/runtime/", ".codex/claude-runtime/")
BINARY_EXT = {"pdf", "png", "jpg", "jpeg", "gif", "webp", "ico", "xls", "xlsx", "doc", "docx", "sqlite", "db", "npy",
              "zip", "gz", "woff", "woff2", "ttf", "otf", "pyc", "exe", "dll"}
REASON_MIN = 10                          # characters: the least reason of a dismissal or a countersignature
READ_CAP = 8 * 1024 * 1024               # bytes: a larger file is not read (database/clause.csv is 67 MB)
PLACEHOLDERS = ("case", "run", "round", "agent", "node", "id", "name", "ext")
ID_PATH_KINDS = ("file", "dir", "sym", "sec", "table", "cmd", "mcptool", "req")
GROUP_KINDS = ("repo", "dir", "set")     # with the folder patterns: an edge that ends on one applies to what is inside it
MEMBER_KINDS = ("dir", "file", "set", "pat")


TRY = None                               # build.py --try DIR: changed files at their repository paths, read in place of the originals


def on_disk(path, original=None):
    """Where the build reads a file of the repository (path relative to the root): its copy in the --try folder when
    there is one, else the original (ROOT / path unless the caller names it)."""
    if TRY is not None and (TRY / path).is_file():
        return TRY / path
    return original if original is not None else ROOT / path


def tried_files():
    """The files of the --try folder as repository paths."""
    return sorted(p.relative_to(TRY).as_posix() for p in TRY.rglob("*") if p.is_file()) if TRY is not None else []


def read_csv(path):
    with open(path, encoding=ENC, newline="") as f:
        return list(csv.DictReader(f))


def git(*args):
    """stdout of a read-only git command at the repository root, as text."""
    return subprocess.run(["git", "-c", "core.quotepath=false", *args], cwd=ROOT, capture_output=True,
                          check=True).stdout.decode("utf-8", errors="replace")


def git_ignored(paths):
    """The paths git ignores (exit code 1 only says that none is)."""
    r = subprocess.run(["git", "-c", "core.quotepath=false", "check-ignore", "--stdin", "-z"], cwd=ROOT,
                       input="\0".join(paths).encode("utf-8"), capture_output=True)
    return {p for p in r.stdout.decode("utf-8", errors="replace").split("\0") if p}


def ext_of(path):
    name = path.rsplit("/", 1)[-1]
    return name.rsplit(".", 1)[-1].lower() if "." in name[1:] else ""


def parent_dir(path):
    """'a/b/c.py' -> 'a/b/', 'c.py' -> '' (the root); a directory path keeps its trailing slash."""
    head = path.rstrip("/").rpartition("/")[0]
    return head + "/" if head else ""


def glob_re(glob):
    """** crosses directories, * and ? stay inside one path segment."""
    out, i = [], 0
    while i < len(glob):
        if glob.startswith("**/", i):
            out.append("(?:.*/)?")
            i += 3
        elif glob.startswith("**", i):
            out.append(".*")
            i += 2
        elif glob[i] == "*":
            out.append("[^/]*")
            i += 1
        elif glob[i] == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(glob[i]))
            i += 1
    return re.compile("".join(out) + r"\Z")


class Schema:
    """The seven tables of sysgraph/schema, as the supervisor wrote them. A value the tools do not know is kept in
    `problems` as (table, line, message) for the build to report: a direction misspelt would silently read as none."""

    def __init__(self):
        self.problems = []
        self.dims = {d: r["name"] for d, r in self.table("dims.csv", "dim").items()}
        self.kinds = self.table("node_kinds.csv", "kind")
        self.curated = tuple(k for k, r in self.kinds.items() if "curated" in r["source"].split("+") and k not in OWN_SOURCE)
        self.types = self.table("edge_types.csv", "type")
        for t in self.types.values():
            t["src"], t["dst"] = set(t["src_kinds"].split()), set(t["dst_kinds"].split())
        self.roles = set(self.table("roles.csv", "role"))
        blocks = self.table("blocks.csv", "block")
        self.blocks = {b: [p for p in r["prefixes"].split(";") if p] for b, r in blocks.items()}
        self.block_names = {b: r["name"] for b, r in blocks.items()}
        self.waivers = self.table("waivers.csv", "item")
        self.scope = self.rows("scope.csv")
        self.check()

    def rows(self, name):
        """(line, row) of one table, every cell as text. A table that cannot be read or lacks a column the tools read
        ends the run with its name: nothing true is built on it."""
        try:
            with open(on_disk("sysgraph/schema/" + name, SCHEMA / name), encoding=ENC, newline="") as f:
                reader = csv.DictReader(f)
                found, head = [(reader.line_num, row) for row in reader], reader.fieldnames or []
        except (OSError, UnicodeError, csv.Error) as ex:
            sys.exit("sysgraph/schema/%s cannot be read: %s" % (name, ex))
        lacking = [c for c in COLUMNS[name] if c not in head]
        if lacking:
            sys.exit("sysgraph/schema/%s has no column %s" % (name, ", ".join(lacking)))
        return [(i, {c: (row.get(c) or "").strip() for c in head if c}) for i, row in found]

    def table(self, name, key):
        """{key: row} of one table, each row with its line."""
        out = {}
        for i, r in self.rows(name):
            if not r[key] or r[key] in out:
                self.problems.append((name, i, "%s %r is %s" % (key, r[key], "stated twice" if r[key] else "empty")))
            else:
                out[r[key]] = dict(r, line=i)
        return out

    def check(self):
        say = self.problems.append
        for name, t in self.types.items():
            for col, allowed in VALUES.items():
                if t[col] not in allowed:
                    say(("edge_types.csv", t["line"], "%s: %s is %r, not one of %s" % (name, col, t[col], ", ".join(allowed))))
            unknown = sorted((t["src"] | t["dst"]) - set(self.kinds) - {"*"})
            if t["dim"] not in self.dims or unknown or not (t["src"] and t["dst"]):
                say(("edge_types.csv", t["line"], "%s: dimension %r and end kinds [%s] -> [%s] must be registered (unknown: %s)"
                     % (name, t["dim"], t["src_kinds"], t["dst_kinds"], ", ".join(unknown) or "none")))
        for name, k in self.kinds.items():
            if k["source"] not in ORIGINS:
                say(("node_kinds.csv", k["line"], "%s: source is %r, not one of %s" % (name, k["source"], ", ".join(ORIGINS))))
        if set(self.blocks) != set(BLOCK_IDS):
            say(("blocks.csv", 1, "the blocks are %s; the tools know %s (BLOCK_IDS in sg_base.py)" % (" ".join(self.blocks), " ".join(BLOCK_IDS))))

    def block_of(self, path):
        """Longest prefix wins; a prefix ending in / is a directory, another one a single file, * the catch-all."""
        best, size = None, -1
        for block, prefixes in self.blocks.items():
            for p in prefixes:
                if p == "*":
                    hit = 0
                elif p.endswith("/"):
                    hit = len(p) if path.startswith(p) else -1
                else:
                    hit = len(p) if path == p else -1
                if hit > size:
                    best, size = block, hit
        return best

    def ends_ok(self, etype, src_kind, dst_kind):
        t = self.types[etype]
        return ("*" in t["src"] or src_kind in t["src"]) and ("*" in t["dst"] or dst_kind in t["dst"])


class Files:
    """Guarded, cached reading: never a secret, never a file under a closed folder, never a binary, never more than
    READ_CAP bytes."""

    def __init__(self):
        self.cache = {}
        self.secret_roles = set()            # paths a block declared with role secret

    def is_secret(self, path):
        return bool(SECRET.search(path)) or path in self.secret_roles

    def sealed(self, path):
        """Why the file is never opened, or '': a secret, or a file under one of the closed folders."""
        if self.is_secret(path):
            return "a secret is never opened"
        return "no file under %s is opened" % " or ".join(CLOSED) if path.startswith(CLOSED) else ""

    def text(self, path):
        """The file's text, or None with the reason in self.why[path]."""
        if path not in self.cache:
            self.cache[path] = self._read(path)
        return self.cache[path][0]

    def why(self, path):
        self.text(path)
        return self.cache[path][1]

    def _read(self, path):
        if self.sealed(path):
            return None, self.sealed(path)
        p = on_disk(path)
        if not p.is_file():
            return None, "not on disk"
        if ext_of(path) in BINARY_EXT:
            return None, "binary file"
        size = p.stat().st_size
        if size > READ_CAP:
            return None, "larger than %d bytes" % READ_CAP
        raw = p.read_bytes()
        if b"\0" in raw[:4096]:
            return None, "binary file"
        for enc in ("utf-8-sig", "gb18030"):
            try:
                return raw.decode(enc), ""
            except UnicodeDecodeError:
                continue
        return raw.decode("utf-8", errors="replace"), ""

    def lines(self, path):
        text = self.text(path)
        return text.splitlines() if text is not None else None


class Graph:
    """Nodes by id, edges by (src, type, dst), and everything the build found wrong."""

    def __init__(self, schema: Schema):
        self.schema = schema
        self.files = Files()
        self.nodes = {}
        self.edges = {}
        self.viol = []
        self.universe = []                   # every file of the universe
        self.tracked = set()
        self.set_of = {}                     # member path -> set id
        self.local = {}                      # local-only path -> declaring block
        self.candidates = []
        self.cut = []
        self.notes = {}                      # lists for STATUS.md, by name

    def bad(self, severity, gate, code, block, where, message):
        self.viol.append({"severity": severity, "gate": gate, "code": code, "block": (block or "").split("+")[0], "where": where,
                          "message": message})

    def node(self, nid, kind, block, source="mech", **kw):
        n = self.nodes.get(nid)
        if n is None:
            n = self.nodes[nid] = {"id": nid, "kind": kind, "block": block or "", "source": source, "path": "",
                                   "line": "", "label": "", "role": "", "generated": "", "tracked": "",
                                   "status": "verified", "attrs": {}, "ev": [], "note": "", "decl": []}
        for k, v in kw.items():
            if k == "attrs":
                n["attrs"].update(v)
            else:
                n[k] = v
        return n

    def edge(self, src, etype, dst, source="mech", **kw):
        key = (src, etype, dst)
        e = self.edges.get(key)
        if e is None:
            t = self.schema.types.get(etype, {})
            e = self.edges[key] = {"src": src, "type": etype, "dst": dst, "dim": t.get("dim", ""), "source": source,
                                   "block": "", "cut": "", "status": "verified", "where": "", "attrs": {}, "ev": [],
                                   "note": "", "decl": ""}
        for k, v in kw.items():
            if k == "attrs":
                e["attrs"].update(v)
            else:
                e[k] = v
        return e

    def block_of_id(self, nid):
        n = self.nodes.get(nid)
        return n["block"] if n else ""


def edge_name(src, etype, dst):
    return "%s --%s--> %s" % (src, etype, dst)


def kind_of(nid):
    return nid.split(":", 1)[0] if ":" in nid else ""


def is_group(nid):
    """A directory, a set, a folder pattern or the repository root: a node that stands for the files inside it."""
    kind = kind_of(nid)
    return kind in GROUP_KINDS or (kind == "pat" and nid.endswith("/"))


def owing(cut):
    """The blocks whose confirmation a row of the cut list still lacks (a disputed edge is owed by its writer: it must
    be settled). The detail reads '<blocks>: <verdicts>; ...', a verdict being confirm, dispute, stale or missing."""
    if cut["state"] == "confirmed":
        return []
    if cut["state"] == "disputed":
        return [cut["writer"]]
    parts = [part.split(": ", 1) for part in cut["detail"].split("; ") if ": " in part]
    return sorted({b for blocks, verdicts in parts if "confirm" not in verdicts for b in blocks.split("|")})


def path_of_id(nid):
    """The repository path an id carries, or '' (cmd:npm:<script>@<dir> carries <dir>/package.json)."""
    kind, _, rest = nid.partition(":")
    if kind in ("file", "dir"):
        return rest
    if kind in ("sym", "mcptool"):
        return rest.split("::", 1)[0]
    if kind == "table":
        return rest.split("::", 1)[0]
    if kind in ("sec", "req"):
        return rest.split("#", 1)[0]
    if kind == "cmd":
        if rest.startswith("npm:"):
            folder = rest.rpartition("@")[2].strip("/") if "@" in rest else None
            return "" if folder is None else "package.json" if folder in ("", ".") else folder + "/package.json"
        return rest.split(" ", 1)[0]
    return ""


def read_jsonl(g: Graph, block, name):
    """(line number, object) of blocks/<block>/<name>. A missing or empty file gives nothing; a line that is not one
    JSON object is a violation with its place, never a crash (the file may be half written while the build runs)."""
    rel = "sysgraph/blocks/%s/%s" % (block, name)
    path = on_disk(rel, BLOCKS / block / name)
    try:
        raw = path.read_bytes()
    except OSError:
        return []
    rows = []
    for i, line in enumerate(raw.decode("utf-8-sig", errors="replace").splitlines(), 1):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except ValueError as ex:
            g.bad("error", "G1", "source.json", block, "%s:%d" % (rel, i), "not a JSON object on one line: %s" % ex)
            continue
        if not isinstance(obj, dict):
            g.bad("error", "G1", "source.json", block, "%s:%d" % (rel, i), "the line is JSON but not an object")
            continue
        rows.append((i, obj))
    return rows


def guard(g: Graph, block, where, fn, *args):
    """Run fn for one source row: a row the program cannot process is reported with its place, never fatal."""
    try:
        return fn(*args)
    except (KeyError, TypeError, AttributeError, IndexError, ValueError) as ex:
        g.bad("error", "G1", "source.row", block, where, "the row could not be processed (%s: %s)" % (type(ex).__name__, ex))
        return None


def text_field(obj, key):
    """A string field of a source row; anything else reads as empty (the validation then reports it)."""
    v = obj.get(key)
    return v.strip() if isinstance(v, str) else ""


def run_main(main):
    """Run a command-line entry point and exit with its code; a reader that closes the pipe early (| head) ends the
    output quietly."""
    code = 0
    try:
        code = main()
        sys.stdout.flush()
    except OSError as ex:
        if ex.errno not in (errno.EPIPE, errno.EINVAL) or ex.filename is not None:
            raise
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
    sys.exit(code)

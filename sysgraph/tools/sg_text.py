"""What the program reads out of text (sysgraph/process/CHARTER.md §7): TypeScript imports and exports, Markdown
sections, CSV and sqlite tables (D1, D2), and the mechanical part of governance D4: `implements` from the section
citations in comments and docstrings, `refers_to` from repository paths written in text, `translates` by the naming
convention of AGENTS.md.

Python 3.11, standard library only. Imported by build.py.
"""
import collections
import csv
import io
import re
import sqlite3

from sg_base import CLOSED, OUTSIDE, OWN_OUTPUTS, OWN_TABLES, Graph, ext_of, git_ignored, on_disk, parent_dir

TS_EXT = ("ts", "tsx")
TS_IMPORT = re.compile(r"""(?m)^[ \t]*(?:import|export)\b[^;'"`]*?\bfrom\s*["']([^"']+)["']|^[ \t]*import\s*["']([^"']+)["']|\bimport\(\s*["']([^"']+)["']\s*\)""")
TS_EXPORT = re.compile(r"""(?m)^export\s+(default\s+)?(?:(?:async\s+)?function\*?\s+([A-Za-z_$][\w$]*)|class\s+([A-Za-z_$][\w$]*)|(?:const|let|var)\s+([A-Za-z_$][\w$]*)([^\n]*))""")
TS_TRY = ("", ".ts", ".tsx", ".js", ".jsx", "/index.ts", "/index.tsx")
HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.+?)[ \t]*#*[ \t]*$")
FENCE = re.compile(r"^ {0,3}(```|~~~)")
NUMBERED = re.compile(r"^(\d+(?:\.\d+)*[a-z]?)\.?(?=\s|$)")
CSV_CAP = 16 * 1024 * 1024               # a larger CSV is not opened, not even for its header
SCAN_EXT = {"md", "py", "ts", "tsx", "json", "ps1", "mmd", "toml", "yaml", "yml", "txt", "html", "example"}
SCAN_CAP = 1024 * 1024
URL = re.compile(r"[A-Za-z][A-Za-z0-9+.\-]*://[^\s)\"'>]+")
TOKEN = re.compile(r"[\w.\-/]+")
PLACEHOLDER = set("<>{}*$%~")
CITE = re.compile(r"§\s?(\d+(?:\.\d+)*[a-z]?)")
DOC_BEFORE = re.compile(r"([\w./\-]+\.md)[`'\")\]]*,?$")
DOC_ANY = re.compile(r"[\w./\-]+\.md\b")
SPEC_BEFORE = re.compile(r"(?<![A-Za-z])((?:[A-Za-z]+[ _\-]){0,3})spec$", re.I)
SPEC_AFTER = re.compile(r"^\s+of\s+(?:the\s+)?((?:[A-Za-z]+[ _\-]){0,3})spec\b", re.I)
LIST_GAP = re.compile(r"^[\s,;&]*(?:and|or|to)?\s*$")
RANGE_GAP = re.compile(r"^\s*[-–—]\s*$")
STOP = {"the", "a", "an", "of", "in", "to", "by", "per", "see", "this", "that", "our", "its", "and", "or", "as", "from",
        "with", "under", "at", "on", "is", "are", "which", "when", "where", "all", "every", "everything", "each", "both",
        "item", "items", "rule", "rules", "step", "steps", "section", "sections"}


# ---------------------------------------------------------------- TypeScript (regular expressions, best effort)
def typescript(g: Graph):
    files = {n["path"] for n in g.nodes.values() if n["kind"] == "file"}
    missing = []
    for path in sorted(p for p in files if ext_of(p) in TS_EXT):
        text = g.files.text(path)
        if text is None:
            continue
        block = g.schema.block_of(path)
        for m in TS_EXPORT.finditer(text):
            for name, kind in ts_names(m):
                sid = "sym:%s::%s" % (path, name)
                attrs = {"language": "typescript", "sym_kind": kind, "extractor": "regex"}
                if m.group(1):
                    attrs["default"] = "yes"
                g.node(sid, "sym", block, path=path, line=text.count("\n", 0, m.start()) + 1, label=name, attrs=attrs)
                g.edge("file:" + path, "contains", sid)
        for m in TS_IMPORT.finditer(text):
            spec = (m.group(1) or m.group(2) or m.group(3)).split("?")[0]
            if not spec.startswith("."):
                continue
            line = text.count("\n", 0, m.start(m.lastindex)) + 1
            target = ts_target(files, path, spec)
            if target:
                g.edge("file:" + path, "imports", "file:" + target, where="%s:%d" % (path, line),
                       attrs={"resolution": "relative", "extractor": "regex"})
            else:
                missing.append((path, line, spec))
    g.notes["ts_unresolved"] = missing


def ts_names(m):
    if m.group(2):
        return [(m.group(2), "function")]
    if m.group(3):
        return [(m.group(3), "class")]
    rest = m.group(5) or ""
    out = [(m.group(4), "function" if "=>" in rest.split("{")[0] or re.match(r"\s*(?::[^=]+)?=\s*(?:async\s+)?function\b", rest) else "const")]
    if not re.search(r"[({\[\"'`]|=>", rest):                 # export const W = 960, H = 500;
        out += [(n, "const") for n in re.findall(r",\s*([A-Za-z_$][\w$]*)\s*=", rest)]
    return out


def ts_target(files, path, spec):
    segs = parent_dir(path).rstrip("/").split("/") if parent_dir(path) else []
    for s in spec.split("/"):
        if s == "..":
            if not segs:
                return None
            segs.pop()
        elif s not in ("", "."):
            segs.append(s)
    base = "/".join(segs)
    return next((base + t for t in TS_TRY if base + t in files), None)


# ---------------------------------------------------------------- Markdown sections
def slug(title):
    s = re.sub(r"[^\w\- ]", "", title.lower())
    return re.sub(r" +", "-", s.strip()) or "section"


def headings(text):
    """(line, level, title, anchor) of every heading outside fenced code; the anchor is the section number when the
    heading starts with one, else its slug; a repeated anchor gets -2, -3 in order of appearance."""
    out, fence, seen = [], None, collections.Counter()
    for i, line in enumerate(text.splitlines(), 1):
        f = FENCE.match(line)
        if f:
            fence = None if fence == f.group(1) else (fence or f.group(1))
            continue
        m = None if fence else HEADING.match(line)
        if not m:
            continue
        title = m.group(2).strip()
        num = NUMBERED.match(title)
        anchor = num.group(1) if num else slug(title)
        seen[anchor] += 1
        out.append((i, len(m.group(1)), title, anchor if seen[anchor] == 1 else "%s-%d" % (anchor, seen[anchor])))
    return out


def markdown(g: Graph):
    """sec nodes; returns {path: [(line, anchor)]} for the mentions and {path: {anchor: sec id}} for the citations."""
    places, anchors = {}, {}
    nest = "sec" in g.schema.types["contains"]["src"]        # the schema decides whether a section contains its subsections
    for n in sorted((n for n in g.nodes.values() if n["kind"] == "file" and ext_of(n["path"]) == "md"), key=lambda n: n["path"]):
        path = n["path"]
        text = None if path in OWN_OUTPUTS else g.files.text(path)
        if text is None:
            continue
        heads, stack = headings(text), []
        places[path], anchors[path] = [(h[0], h[3]) for h in heads], {}
        for k, (line, level, title, anchor) in enumerate(heads):
            while stack and stack[-1][0] >= level:
                stack.pop()
            end = next((h[0] - 1 for h in heads[k + 1:] if h[1] <= level), text.count("\n") + 1)
            sid = "sec:%s#%s" % (path, anchor)
            attrs = {"level": level, "end_line": end}
            if stack:
                attrs["parent"] = stack[-1][1]
            g.node(sid, "sec", n["block"], path=path, line=line, label=title[:120], attrs=attrs)
            g.edge(stack[-1][2] if nest and stack else "file:" + path, "contains", sid)
            anchors[path][anchor] = sid
            stack.append((level, anchor, sid))
    return places, anchors


# ---------------------------------------------------------------- tables
def tables(g: Graph):
    for n in sorted((n for n in g.nodes.values() if n["kind"] == "file"), key=lambda n: n["path"]):
        path, ext = n["path"], ext_of(n["path"])
        if g.files.sealed(path):                             # neither the header nor the schema of such a file is read
            continue
        if ext == "csv":
            cols, note = csv_header(g, path)
            tid = "table:" + path
            attrs = {"columns": "|".join(cols), "n_columns": len(cols), "format": "csv"}
            if note:
                attrs["note"] = note
            g.node(tid, "table", n["block"], path=path, label=path.rsplit("/", 1)[-1], attrs=attrs)
            g.edge("file:" + path, "contains", tid)
        elif ext in ("sqlite", "db"):
            for name, kind, cols in sqlite_tables(g, path):
                tid = "table:%s::%s" % (path, name)
                g.node(tid, "table", n["block"], path=path, label=name,
                       attrs={"columns": "|".join(cols), "n_columns": len(cols), "format": "sqlite", "sql_kind": kind})
                g.edge("file:" + path, "contains", tid)


def csv_header(g: Graph, path):
    if path in OWN_TABLES:
        return OWN_TABLES[path], ""
    p = on_disk(path)
    if not p.is_file():
        return [], "not on disk"
    if p.stat().st_size > CSV_CAP:
        return [], "header not read: the file is larger than %d bytes" % CSV_CAP
    try:
        with open(p, encoding="utf-8-sig", newline="") as f:
            return next(csv.reader(io.StringIO(f.readline(1 << 20))), []), ""
    except (OSError, UnicodeDecodeError, csv.Error) as ex:
        return [], "header not read: %s" % type(ex).__name__


def sqlite_tables(g: Graph, path):
    """(name, table|view|virtual, columns) from the schema only: no row of a table is read."""
    p = on_disk(path)
    if not p.is_file():
        return []
    out = []
    try:
        con = sqlite3.connect(p.as_uri() + "?mode=ro&immutable=1", uri=True)
        try:
            rows = con.execute("SELECT name, type, sql FROM sqlite_master WHERE type IN ('table', 'view') ORDER BY name").fetchall()
            for name, kind, sql in rows:
                if (sql or "").upper().startswith("CREATE VIRTUAL"):
                    kind = "virtual"
                try:
                    cols = [r[1] for r in con.execute('PRAGMA table_info("%s")' % name.replace('"', '""'))]
                except sqlite3.Error:
                    cols = []
                out.append((name, kind, cols))
        finally:
            con.close()
    except sqlite3.Error as ex:
        g.bad("warning", "G1", "sqlite.open", g.schema.block_of(path), path, "schema not read: %s" % ex)
    return out


# ---------------------------------------------------------------- implements: section citations in code
class Specs:
    """The Markdown documents a citation can mean, and how words and file names lead to them."""

    def __init__(self, anchors):
        self.anchors = anchors                               # path -> {anchor: sec id}
        self.by_name = collections.defaultdict(list)
        self.stems = {}                                      # spec path -> its name words, e.g. ("optimization", "layer")
        for p in anchors:
            name = p.rsplit("/", 1)[-1]
            self.by_name[name].append(p)
            m = re.match(r"(.+)_spec(?:\.en)?\.md$", name)
            if m and re.fullmatch(r"[a-z_]+", m.group(1)):
                self.stems[p] = tuple(m.group(1).split("_"))

    def doc(self, token, folder):
        """A document named by path, by a path relative to the citing file, or by a file name that is unique."""
        token = token.lstrip("./") if token.startswith("./") else token
        for cand in (token, folder + token):
            if cand in self.anchors:
                return cand
        named = self.by_name.get(token.rsplit("/", 1)[-1], []) if "/" not in token else []
        return named[0] if len(named) == 1 else None

    def outside(self, token, folder):
        """Is the document a working paper of the construction (sysgraph/process/: on disk, outside the graph)?"""
        token = token.lstrip("./") if token.startswith("./") else token
        return any(c.startswith(OUTSIDE) and on_disk(c).is_file() for c in (token, folder + token))

    def by_words(self, words):
        """Specs whose name carries every word (the same word, or one sharing its first six letters)."""
        def same(w, v):
            n = next((i for i, (a, b) in enumerate(zip(w, v)) if a != b), min(len(w), len(v)))
            return w == v or n >= 6
        hits = [p for p, stem in self.stems.items() if all(any(same(w, v) for v in stem) for w in words)]
        exact = [p for p in hits if set(self.stems[p]) == set(words)]
        return exact or hits

    def section(self, doc, number):
        """(sec id, exact|ancestor) of a cited number in a document, or None."""
        known = self.anchors.get(doc, {})
        if number in known:
            return known[number], "exact"
        m = re.match(r"(\d+(?:\.\d+)*)", number)
        parts = m.group(1).split(".") if m else []
        if not re.fullmatch(r"[\d.]+", number):
            parts.append("")                                 # 4.7a -> 4.7 -> 4
        for k in range(len(parts) - 1, 0, -1):
            parent = ".".join(parts[:k])
            if parent in known:
                return known[parent], "ancestor"
        return None


def code_units(g: Graph, mods):
    """{path: [(line, text, source id, is the head of the file)]}: docstrings and comments, in line order."""
    out = {}
    for p, mod in mods.items():
        units = [(line, text, mod.sym_at(line), i == 0 and line < 6) for i, (line, text) in enumerate(sorted(mod.docs))]
        units += [(line, text, mod.sym_at(line), False) for line, text in mod.comments()]
        out[p] = [(line, text, "sym:%s::%s" % (p, q) if q else "file:" + p, head) for line, text, q, head in sorted(units, key=lambda u: u[0])]
    for n in g.nodes.values():
        if n["kind"] == "file" and ext_of(n["path"]) in TS_EXT:
            text = g.files.text(n["path"])
            if text is not None:
                out[n["path"]] = [(line, t, "file:" + n["path"], i == 0 and line < 6) for i, (line, t) in enumerate(ts_comments(text))]
    return out


def ts_comments(text):
    """(line, text) of // runs and /* */ blocks. Best effort: a // inside a string literal is taken as a comment."""
    out = []
    for m in re.finditer(r"/\*.*?\*/|(?:^[ \t]*//[^\n]*\n?)+|(?<![:\"'`])//[^\n]*", text, re.S | re.M):
        out.append((text.count("\n", 0, m.start()) + 1, m.group(0)))
    return out


def citations(g: Graph, specs: Specs, units):
    unresolved, outside, nospec = [], collections.Counter(), set()
    for path in sorted(units):
        found, before = cites_of_file(specs, path, units[path]), False
        for line, src, number, hit, how, why, context in found:
            if hit is None and how == "outside":
                outside[path] += 1
                continue
            if hit is None:
                unresolved.append((path, line, "§" + number, why, context))
                before = names_no_spec(how, before)
                if before:
                    nospec.add((path, line, "§" + number))
                continue
            before = False
            sec, match = hit
            if src not in g.nodes:
                src = "file:" + path
            e = g.edges.get((src, "implements", sec))
            if e is None:
                g.edge(src, "implements", sec, where="%s:%d" % (path, line),
                       attrs={"cited": number, "resolution": how, "match": match, "count": 1})
            else:
                e["attrs"]["count"] += 1
    g.notes["cites_unresolved"] = unresolved
    g.notes["cites_nospec"] = nospec
    g.notes["cites_outside"] = sorted(outside.items())


def cites_of_file(specs: Specs, path, units):
    """Every citation of a file as (line, source id, number, (sec id, match) or None, how, why not, context)."""
    folder = parent_dir(path)
    raw, home = [], None
    for line, text, src, head in units:
        if head and home is None:
            names = [m.group(0) for m in DOC_ANY.finditer(text)]
            home = next((d for d in (specs.doc(t, folder) for t in names) if d), None)
            if home is None and any(specs.outside(t, folder) for t in names):
                home = OUTSIDE
        cites, prev_end = [], None
        for m in CITE.finditer(text):
            kind, payload = qualifier(specs, folder, text, m, prev_end)
            at = line + text.count("\n", 0, m.start())
            context = " ".join(text[max(0, m.start() - 50):m.end() + 20].split())
            cites.append([at, src, m.group(1), kind, payload, context])
            prev_end = m.end()
        raw.append((head, expand_ranges(text, cites)))
    if home is None:                                         # the head names its spec in words only
        for head, cites in raw:
            for c in cites if head else []:
                docs = [d for d in (c[4] if c[3] in ("named", "words") else []) if specs.section(d, c[2])]
                if len(docs) == 1 and home is None:
                    home = docs[0]
    named = set()
    for _head, cites in raw:
        for c in cites:
            got = pick(specs, c[4], c[2], home) if c[3] in ("named", "words") else None
            if got:
                named.add(got[1])
    return [r for _head, cites in raw for r in resolve_unit(specs, cites, home, named)]


def names_no_spec(how, before):
    """S117: the citation names no spec of the repository: it names something the program does not know (a statute,
    a law a slicer cuts), or it is the next item of a list whose citation before it named none. Its block explains it
    in dismissed.jsonl (sg_cand.cite_key). A bare §n may mean a spec section: it wants a specifies edge, as the rest."""
    return how == "other" or (how == "list" and before)


def qualifier(specs: Specs, folder, text, m, prev_end):
    """What the words around a §n say about its document: ('named', [path]) for a file name, ('words', [paths]) for
    a spec named in words, ('list', None) for the next item of a list of citations, ('bare', None), ('outside', None)
    for a working paper of the construction, or ('other', reason) when something the program does not know is named."""
    pre = text[:m.start()].rstrip()
    doc = DOC_BEFORE.search(pre)
    if doc:
        d = specs.doc(doc.group(1), folder)
        if not d and specs.outside(doc.group(1), folder):
            return "outside", None
        return ("named", [d]) if d else ("other", "names %s, which is no Markdown file node" % doc.group(1))
    if prev_end is not None and (LIST_GAP.match(text[prev_end:m.start()]) or RANGE_GAP.match(text[prev_end:m.start()])):
        return "list", None
    spec = SPEC_BEFORE.search(pre) or SPEC_AFTER.match(text[m.end():])
    if spec:
        words = [w for w in re.split(r"[ _\-]+", spec.group(1).lower()) if w and w not in STOP]
        if not words:
            return "bare", None
        docs = specs.by_words(words)
        return ("words", docs) if docs else ("other", "names '%s spec', which the program cannot match to a spec file" % " ".join(words))
    last = re.search(r"([^\s(\[{,;:#\"'`]+)$", pre)
    word = last.group(1) if last else ""
    if not word or word.lower() in STOP or not re.search(r"\w$", word):
        return "bare", None
    return "other", "preceded by '%s': not recognised as a reference to a spec of the repository" % word


def expand_ranges(text, cites):
    """A range of two whole-numbered citations joined by a dash stands for every section between them as well."""
    out = []
    for k, c in enumerate(cites):
        out.append(c)
        nxt = cites[k + 1] if k + 1 < len(cites) else None
        if nxt and c[2].isdigit() and nxt[2].isdigit() and 0 < int(nxt[2]) - int(c[2]) <= 30 and re.search(
                r"§\s?%s\s*[-–—]\s*§\s?%s(?!\d)" % (c[2], nxt[2]), text):
            out += [[c[0], c[1], str(n), "list", None, c[5]] for n in range(int(c[2]) + 1, int(nxt[2]))]
    return out


def resolve_unit(specs: Specs, cites, home, named):
    """A list item follows the citation before it; a bare §n means the document named last in the same comment, else
    the file's own spec (named at its head), else the one document the file names that has such a section. A citation
    of a working paper of the construction (how = outside) is no edge and no defect."""
    out, last_doc, prev = [], None, None
    for at, src, number, kind, payload, context in cites:
        hit, how, why = None, kind, ""
        if kind == "other":
            why = payload
        elif kind == "list":
            if prev and prev[0]:
                hit, how = specs.section(prev[1], number), "list"
                hit = (hit, prev[1]) if hit else None
            elif prev and prev[1] == OUTSIDE:
                how = "outside"
            why = "the citation before it in the list did not resolve" if not prev or not prev[0] else "no section %s there" % number
        elif kind in ("named", "words"):
            hit, why = pick(specs, payload, number, home), "no section %s in %s" % (number, ", ".join(payload))
        elif kind == "bare":
            hit, how, why = bare(specs, number, last_doc, home, named)
            how = "outside" if not hit and home == OUTSIDE else how
        if hit:
            (sec, match), doc = hit
            last_doc = doc if kind in ("named", "words", "list") else last_doc
            prev = (True, doc)
            out.append((at, src, number, (sec, match), how, "", context))
        else:
            prev = (False, OUTSIDE if how == "outside" else None)
            out.append((at, src, number, None, how, why, context))
    return out


def pick(specs: Specs, docs, number, home):
    """Among candidate documents: the one that has the section; several have it: the file's own spec if among them."""
    exact = [d for d in docs if (specs.section(d, number) or (None, ""))[1] == "exact"]
    loose = [d for d in docs if specs.section(d, number)]
    for group in (exact, loose):
        if len(group) == 1:
            return specs.section(group[0], number), group[0]
        if home in group:
            return specs.section(home, number), home
        if group:
            return None
    return None


def bare(specs: Specs, number, last_doc, home, named):
    """Only a section that exists under exactly that number counts: a bare citation is never bent to a parent."""
    def exact(doc):
        return (specs.section(doc, number) or (None, ""))[1] == "exact"
    for doc, how in ((last_doc, "same-comment"), (home, "home")):
        if doc and exact(doc):
            return (specs.section(doc, number), doc), how, ""
    others = sorted(d for d in named if d != home and exact(d))
    if len(others) == 1:
        return (specs.section(others[0], number), others[0]), "file-unique", ""
    if not home and not named:
        return None, "bare", "the file names no spec"
    return None, "bare", "no section %s in the spec the file names (%s)%s" % (
        number, home or "none at its head", "; %d other documents it names have one" % len(others) if others else "")


# ---------------------------------------------------------------- refers_to: repository paths in text
def mentions(g: Graph, places):
    nodes = {n["path"]: nid for nid, n in g.nodes.items() if n["kind"] in ("file", "dir")}
    by_name = collections.defaultdict(list)
    for p, nid in nodes.items():
        if nid.startswith("file:"):
            by_name[p.rsplit("/", 1)[-1]].append(p)
    top = {p.split("/", 1)[0] for p in g.universe} | {p.split("/", 1)[0] for p in g.local}
    maybe_stale = []
    for n in sorted((n for n in g.nodes.values() if n["kind"] == "file"), key=lambda n: n["path"]):
        path = n["path"]
        if ext_of(path) not in SCAN_EXT or path in OWN_OUTPUTS or path.endswith("package-lock.json"):
            continue
        text = g.files.text(path)
        if text is None or len(text) > SCAN_CAP:
            continue
        for i, line in enumerate(text.splitlines(), 1):
            if "/" not in line and "." not in line:
                continue
            for m in TOKEN.finditer(URL.sub(" ", line)):
                tok = m.group(0)
                hit = locate(tok, path, nodes, by_name)
                if hit and hit[0] != path:
                    refer(g, places, path, i, nodes[hit[0]], hit[1])
                elif not hit and looks_stale(tok, line, m, top):
                    maybe_stale.append((path, i, clean(tok)))
    g.notes["stale_mentions"] = drop_existing(maybe_stale)


def clean(tok):
    t = tok.rstrip(".")
    return t[2:] if t.startswith("./") else t


def locate(tok, path, nodes, by_name):
    """(node path, how) for a token that names a file or directory node: by its path from the root, by a path
    relative to the mentioning file, or (a bare file name) by a name only one file has."""
    t = clean(tok)
    if len(t) < 3 or t.startswith(("/", "..")) or ("/" not in t and "." not in t[1:] and t not in nodes):
        return None
    folder = parent_dir(path)
    if "/" in t:
        for cand, how in ((t, "path"), (folder + t, "relative")):
            for c in (cand, cand.rstrip("/") + "/"):
                if c in nodes and (c.endswith("/") or not cand.endswith("/")):
                    return c, how
        return None
    if folder + t in nodes:
        return folder + t, "relative"
    if t in nodes:
        return t, "path"
    return (by_name[t][0], "basename") if len(by_name.get(t, [])) == 1 else None


def refer(g: Graph, places, path, line, dst, how):
    src = "file:" + path
    for at, anchor in places.get(path, []):
        if at > line:
            break
        src = "sec:%s#%s" % (path, anchor)
    e = g.edges.get((src, "refers_to", dst))
    if e is None:
        g.edge(src, "refers_to", dst, where="%s:%d" % (path, line), attrs={"resolution": how, "count": 1})
    else:
        e["attrs"]["count"] += 1


def looks_stale(tok, line, m, top):
    """A path under a top-level entry of the repository, written as a file (with an extension) or a folder (with a
    trailing slash), and not part of a pattern with placeholders."""
    t = clean(tok)
    if "/" not in t.rstrip("/") or t.startswith("/") or ".." in t.split("/") or t.split("/", 1)[0] not in top:
        return False
    if t.startswith(CLOSED):                                 # a place in a closed folder is never looked up on disk
        return False
    if not (t.endswith("/") or re.search(r"\.[A-Za-z0-9]{1,8}$", t.rsplit("/", 1)[-1])):
        return False
    around = line[max(0, m.start() - 1):m.start()] + line[m.end():m.end() + 1]
    return not (set(around) & PLACEHOLDER)


def drop_existing(maybe):
    """Keep the mentions whose path is neither on disk nor ignored by git (a run-time place)."""
    missing = sorted({t for _p, _l, t in maybe if not on_disk(t).exists()})
    if not missing:
        return []
    ignored = git_ignored(missing)
    return sorted((p, line, t) for p, line, t in maybe if t in missing and t not in ignored)


# ---------------------------------------------------------------- translates: the naming convention of AGENTS.md
def translations(g: Graph):
    """AGENTS.md, Conventions: in agent/, rule/ and optimization/ the master is <name>_spec.md and the translation
    <name>_spec.zh.md. Pairs the convention does not name by file name (database/, the goals, READMEs) are curated."""
    files = {n["path"] for n in g.nodes.values() if n["kind"] == "file"}
    for p in sorted(files):
        if p.startswith(("agent/", "rule/", "optimization/")) and p.endswith("_spec.zh.md"):
            master = p[:-len(".zh.md")] + ".md"
            if master in files:
                g.edge("file:" + master, "translates", "file:" + p, where="AGENTS.md", attrs={"rule": "<name>_spec.md -> <name>_spec.zh.md"})

"""Who answers for a row (database_spec.en.md §4.5), shared by build, merge, upload and pull.

Every row belongs to one jurisdiction, the one whose collector writes it: a jurisdiction row to its code, a document to
its jur, a parameter to its scope, an absence record to its jur, a treaty row to its pair, a treaty-list row to its jur,
a clause and a superseded row to their document, a file to the document it holds, a scope.csv row to its code, a
leads.csv or blocked.csv row to its jur. A pair belongs to the side added later (jurisdiction.added_on); of two added on
the same date, to the alphabetically first. intl documents form the group "intl".

Standard library only: pull.py loads this file before anything is installed.
"""
import hashlib

FIELD = {"jurisdiction": "code", "doc": "jur", "param": "scope", "decision": "jur", "treaty": "pair", "treaty_list": "jur",
         "scope": "code", "leads": "jur", "blocked": "jur"}
BY_DOC = ("clause", "superseded")                     # owned through their doc_id


def pair_owner(pair, juris):
    """The jurisdiction that answers for a pair: the one added to jurisdiction.csv later (added_on), since it is the one
    that brought the pair in; on the same date, the alphabetically first (the rule before 2026-11-20). juris: code -> row."""
    a, _, b = pair.partition("-")
    da, db = ((juris.get(x) or {}).get("added_on") or "" for x in (a, b))
    return a if da > db else b if db > da else min(a, b)


class Owners:
    """Owners of the rows of one or more folders. juris_rows and doc_rows: every jurisdiction and doc row known (the
    remote's and the folder's), so that a pair or a document is placed the same way on both sides."""

    def __init__(self, juris_rows, doc_rows):
        self.juris = {}
        for j in juris_rows:
            self.juris[j["code"]] = j
        self.doc, self.path = {}, {}
        for d in doc_rows:
            o = self.code(d.get("jur"))
            self.doc[d["id"]] = o
            for p in (d.get("file"), "text/%s.txt" % d["id"], "ocr/%s.txt" % d["id"]):
                if p:
                    self.path[p] = o

    def code(self, value):
        v = (value or "").strip()
        return pair_owner(v, self.juris) if "-" in v else v

    def of(self, table, row):
        if table in FIELD:
            return self.code(row.get(FIELD[table]))
        if table in BY_DOC:
            d = row.get("doc_id") or ""
            if d in self.doc:
                return self.doc[d]
            parts = d.split(".")
            return self.code(parts[1] if d.startswith("treaty.") and len(parts) > 1 else parts[0])
        if table == "files":
            return self.path.get(row.get("path"), "")
        raise KeyError(table)

    def rows(self, table, rows, groups):
        return [r for r in rows if self.of(table, r) in groups]

    def groups(self, table, rows):
        return {self.of(table, r) for r in rows} - {""}


def fingerprint(rows):
    """Order-free fingerprint of a list of rows (dicts of strings; an empty value equals a missing one)."""
    lines = sorted("\x1f".join("%s=%s" % (k, r[k]) for k in sorted(r) if r.get(k)) for r in rows)
    return hashlib.sha256("\x1e".join(lines).encode("utf-8")).hexdigest()


def by_group(owners, tables):
    """{group: fingerprint of its rows over every table} for tables {name: rows}."""
    acc = {}
    for name, rows in tables.items():
        for r in rows:
            acc.setdefault(owners.of(name, r), {}).setdefault(name, []).append(r)
    return {g: fingerprint([dict(r, _t=t) for t, rs in sorted(v.items()) for r in rs]) for g, v in acc.items() if g}


def splice(owners, table, base, mine, groups):
    """The rows of base with those of the groups replaced by mine's: each group's rows where its first row was, a group
    new to base at the end."""
    take = {g: [] for g in groups}
    for r in mine:
        g = owners.of(table, r)
        if g in take:
            take[g].append(r)
    out, done = [], set()
    for r in base:
        g = owners.of(table, r)
        if g not in take:
            out.append(r)
        elif g not in done:
            out.extend(take[g])
            done.add(g)
    for g in sorted(set(take) - done):
        out.extend(take[g])
    return out


def cited_docs(tables):
    """Document ids the rows of tables {name: rows} cite."""
    out = set()
    for t, rs in tables.items():
        for r in rs:
            for k in ("cite_id", "by"):
                if r.get(k):
                    out.add(r[k].split("#")[0])
            for k in ("doc_id", "mli_doc_id"):
                if t in ("treaty", "superseded") and r.get(k):
                    out.add(r[k])
    return out


def added_lines(base, mine):
    """The lines of mine that base does not have, as blocks of text, in mine's order (difflib on the two texts)."""
    import difflib
    a, b = base.splitlines(), mine.splitlines()
    blocks = []
    for op, _, _, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op in ("insert", "replace") and any(ln.strip() for ln in b[j1:j2]):
            blocks.append("\n".join(b[j1:j2]).strip("\n"))
    return blocks


def append_lines(text, blocks):
    """text with the blocks appended, each after a blank line."""
    if not blocks:
        return text
    return text.rstrip("\n") + "\n\n" + "\n\n".join(blocks) + "\n"

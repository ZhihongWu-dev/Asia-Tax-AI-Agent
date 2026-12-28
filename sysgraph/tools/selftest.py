"""Self-test of the system-graph tools (sysgraph/sysgraph_spec.md §3.2; gate G1 of sysgraph/process/CHARTER.md §9):
every check of the build is made to fail once, and what the walks, the scope marks and the candidate rules promise
is tried on files and rows the test controls.

  python sysgraph/tools/selftest.py [--scratch DIR] [--quiet]

blocks/ and schema/ are copied into a scratch folder outside the repository and the build is pointed at the copy. The
test adds rows to the copy and files to the universe. The files exist in memory only: the universe names them and the
build's file cache holds their text, so no case depends on what a block has written. The exception are the cases a
ruling names on the blocks' own rows (named_cases): each is tried on synthetic rows as well, and is passed over, with
a line that says so, once its rows are gone from the sources. Every build is in memory; the one snapshot the query
cases read goes into the scratch folder. One line per case. Exit 0 only when every case behaved as designed and every
violation code the tools can raise was met by a case. Nothing is written into the repository; the scratch folder is
removed at the end.

Python 3.11, standard library only.
"""
import argparse
import ast
import collections
import contextlib
import copy
import csv
import io
import json
import os
import random
import re
import shutil
import sqlite3
import sys
import tempfile
import threading
import time
from pathlib import Path

sys.dont_write_bytecode = True               # the tools leave nothing beside themselves, whoever runs them

import build
import query
import sg_base
import sg_cand
import sg_curated
import sg_history
import sg_law
import sg_map
import sg_out
import sg_python
import sg_scope
import sg_text
import sg_universe
from sg_base import edge_name
from sg_walk import Walk

HERE = Path(__file__).resolve().parent
REAL_BLOCKS, REAL_SCHEMA = sg_base.BLOCKS, sg_base.SCHEMA
HOME = "/".join(("sysgraph", "selftest", ""))        # the synthetic files of block T: no such folder exists
FAR = "zz_selftest/"                                  # and those of another block, by the catch-all of blocks.csv
SRC = dict(zip(("sets", "local", "attrs", "nodes", "edges", "dismissed", "signs"), sg_base.SOURCES))
QUOTE, FAR_QUOTE = "alpha line of the self-test evidence", "far line of the self-test evidence"
EVIDENCE = """alpha line of the self-test evidence
beta line of the self-test evidence
gamma   line   with wide blanks in it
delta line, the first half
of a quote spread over two lines
a line that stands four times
a line that stands four times
a line that stands four times
a line that stands four times
"""
TOOL = '''"""A synthetic tool: one site for every candidate list of the Python extractor."""
import importlib
import os
import subprocess

import ghost_helper
from fastapi import FastAPI
from mcp.server.fastmcp import FastMCP

# The contract of this tool is @SPEC@ §2.1 and §9.
app = FastAPI()
mcp = FastMCP("selftest")


@app.get("/selftest/declared")
def declared():
    return os.environ.get("SELFTEST_KEY")


@mcp.tool()
def ghost_tool():
    os.environ["SELFTEST_SET"] = "1"
    return open("ghost_data.json").read()


def launch():
    subprocess.run(["git", "status"])
    return importlib.import_module("ghost_plugin")


if __name__ == "__main__":
    launch()
'''
HELPER = '''"""A synthetic module the tool imports."""


def help():
    return 1


class Kit:
    def use(self):
        return help()

    def __len__(self):
        return 0


def unused():
    return 2


def hook():
    return 3
'''
SAME = "shared = 1 + 1"                               # the line TWICE holds three times
TWICE = '''"""A synthetic module: one line in two functions and once outside them. The file has two commands."""


def early():
    shared = 1 + 1
    return shared


def late():
    shared = 1 + 1
    return shared


def apart():
    return 0


shared = 1 + 1
early(), late(), apart()
'''
CITING = ('"""A synthetic module whose comments cite sections without naming their document."""\n'
          'FIRST = 1   # the rule of (§1), which the block explains\nSECOND = 2  # the rule of (§2.1), which nobody explains\n'
          'THIRD = 3   # the rate tables of 소득세법 §55, 법인세법 §55, a statute its block explains\n'
          'FOURTH = 4  # the rate of statute §7, §8, which nobody explains\n')
FORMS = '''"""A synthetic module: the forms in which code holds an environment it sets keys in."""
import os
import os as system


def made():
    return dict(os.environ)


def passed_on():
    return made()


def in_a_pair():
    return dict(os.environ), 1


def forms():
    a = dict(os.environ)
    a["FORM_DICT"] = "1"
    b = os.environ.copy()
    b["FORM_COPY"] = "1"
    c = {**os.environ}
    c["FORM_SPLAT"] = "1"
    d = os.environ | {"X": "1"}
    d["FORM_UNION"] = "1"
    e = {k: v for k, v in os.environ.items()}
    e["FORM_COMPREHENSION"] = "1"
    f = system.environ.copy()
    f["FORM_ALIAS"] = "1"
    g = passed_on()
    g["FORM_CHAIN"] = "1"

    def inner():
        h = dict(os.environ)
        h["FORM_NESTED"] = "1"
    p = {"home": os.environ.get("HOME")}
    p["FORM_VALUES"] = "1"
    q = {"A": "1"}
    q["FORM_PLAIN"] = "1"
    r, _n = in_a_pair()
    r["FORM_PAIR"] = "1"
    return a, b, c, d, e, f, g, inner, p, q, r
'''
SEEN = {"DICT": "dict(os.environ)", "COPY": "os.environ.copy()", "SPLAT": "{**os.environ}", "UNION": "os.environ | {...}",
        "COMPREHENSION": "a dict comprehension over os.environ", "ALIAS": "the module under another name", "CHAIN": "what a function returns that took it from another",
        "NESTED": "a variable of a nested function"}
UNSEEN = {"VALUES": "a dictionary of environment values is no environment", "PLAIN": "a plain dictionary is no environment",
          "PAIR": "known limit: an environment returned inside a tuple is not seen"}
SCRIPT = 'if __name__ == "__main__":\n    pass\n'
STATED = '''"""A synthetic module: where the code states the class of a name, and where it does not."""


class A:
    def m(self):
        pass


class B:
    def m(self):
        pass

    def n(self):
        pass


class Holder:
    def __init__(self, a: A, other):
        self.a, self.b, self.other = a, B(), other
        self.late = None
        self.torn = A()
        self.twice = A()

    def fill(self, late: A, pair):
        self.late = late
        self.torn, self.size = pair
        self.twice = B()

    def first(self):
        self.a.m()

    def second(self):
        self.b.n()

    def third(self):
        self.late.m()

    def fourth(self):
        self.other.m()

    def fifth(self):
        self.torn.m()

    def sixth(self):
        self.twice.m()


def make() -> A:
    return object()


def build():
    return B()


def made():
    x = A()
    x.m()


def plain(a):
    a.m()


def named(a: A):
    a.m()


def quoted(b: "B"):
    b.n()


def maybe(a: "A | None" = None):
    a.m()


def either(a: "A | B"):
    a.m()


def looped(a: A, rows):
    for a in rows:
        a.m()


def swapped():
    x, y = A(), B()
    x, y = y, x
    x.n()
    y.m()


def unpacked(pair):
    x = A()
    x, y = pair
    x.m()


def starred(rest):
    x = A()
    x, *y = A(), rest
    x.m()


def returned():
    make().m()
    build().n()


def leak():
    x = A()

    def helper():
        x = B()
        return x
    x.m()


def outside():
    def helper():
        here = B()
        here.n()
    here.m()


def closure():
    x = A()

    def helper():
        x.m()


def shared():
    x = None

    def helper():
        nonlocal x
        x = B()
    helper()
    x.n()


class Outer:
    def send(self):
        pass

    def serve(self):
        class Handler:
            def handle(self):
                self.send()
        return Handler


def online():
    return True


class Keeper:
    def __init__(self):
        self.b = build() if online() else None
        self.c = A() if online() else B()

    def go(self):
        self.b.n()

    def stop(self):
        self.c.m()


def again(n):
    return again(n - 1) if n else 0


def store():
    return {}.setdefault("k", A())


def stored():
    store().m()
'''
CHAIN = '''"""A synthetic module: a class reached through two modules."""
import ghost_taken


def chained():
    ghost_taken.ghost_stated.A().m()
'''
TAKEN = '''"""A synthetic module: an imported name that the scope of the import binds again."""
import ghost_stated
from ghost_stated import build, make


def kit():
    return ghost_stated


def through():
    kit().build()


def kept():
    k = kit()
    k.make()


def other():
    pass


def assigned():
    from ghost_stated import made as again
    again = other
    again()


def emptied():
    from ghost_stated import made as later
    later = None
    later()


def looped(rows):
    from ghost_stated import made as each
    for each in rows:
        each()


def untouched():
    build()


def searched(rows, key=lambda row: build(row)):
    return [key(r) for r in rows]


make = other
make()
'''
CALLED = (("an assignment from a constructor", "made", "A.m", True), ("a parameter without annotation: no guess", "plain", "A.m", False),
          ("a parameter annotated with the class", "named", "A.m", True), ("an annotation written as a string", "quoted", "B.n", True),
          ("an annotation Class | None", "maybe", "A.m", True), ("an annotation of two classes states no one class", "either", "A.m", False),
          ("a loop binds the name anew", "looped", "A.m", False), ("a tuple of names takes a tuple of values, piece by piece", "swapped", "B.n", True),
          ("the values of a tuple assignment are read before any name is bound", "swapped", "A.m", True),
          ("an unpacking of a value the code does not state piece by piece ends what was known", "unpacked", "A.m", False),
          ("an unpacking with a starred piece ends what was known", "starred", "A.m", False),
          ("an attribute set from an annotated parameter in a tuple assignment", "Holder.first", "A.m", True),
          ("an attribute set from a constructor in a tuple assignment", "Holder.second", "B.n", True),
          ("an attribute first set to None, then from an annotated parameter", "Holder.third", "A.m", True),
          ("an attribute set from a parameter without annotation", "Holder.fourth", "A.m", False),
          ("an attribute that an unpacking of an unknown value also sets", "Holder.fifth", "A.m", False),
          ("an attribute set from two classes", "Holder.sixth", "A.m", False),
          ("a function whose return annotation states the class", "returned", "A.m", True),
          ("a function whose every return gives the class", "returned", "B.n", True),
          ("a name that a nested function binds as its own does not replace the variable of the function around it", "leak", "B.m", False),
          ("a name bound in a nested function is known inside it", "outside", "B.n", True),
          ("a name bound in a nested function is not known outside it", "outside", "B.m", False),
          ("a nested function sees the variable of the function around it", "closure", "A.m", True),
          ("a name that a nested function declares nonlocal is the variable of the function around it", "shared", "B.n", True),
          ("the self of a method of a class defined inside a method is not the method's self", "Outer.serve", "Outer.send", False),
          ("L-R1-03 an attribute set from a conditional expression whose arms give one class or None", "Keeper.go", "B.n", True),
          ("L-R1-03 an attribute set from a conditional expression of two classes", "Keeper.stop", "A.m", False),
          ("R-R1-04 a call of a function to itself is no edge (no self-loops)", "again", "again", False),
          ("A-R1-03 not resolved: the value a dictionary holds (setdefault)", "stored", "A.m", False))
UI = ('import { lib } from "./ghost_lib";\nexport function ping() {\n  return fetch("/api/selftest/gone", { method: "POST" });\n}\n'
      'export const key = import.meta.env.VITE_SELFTEST;\n')
KIT = ('export function shout(x: string) {\n  return x.toUpperCase();\n}\nexport function quiet() {\n  return "quiet";\n}\n'
       'export function inner() {\n  return shout("a");\n}\nexport default function Panel() {\n  return null;\n}\n'
       'export function handed() {\n  return 1;\n}\nexport function curated() {\n  return 2;\n}\nexport const LIMIT = 3;\n// quiet, in a comment\n')
PAGE = ('import Board, { handed as h, curated, LIMIT } from "./ghost_kit";\nexport function Page() {\n  setTimeout(h, LIMIT);\n'
        '  curated();\n  return <Board />;\n}\n')
SPEC = """# Ghost spec

## 1 Kept

It names %(home)sghost_nowhere.dat, which is no file.
It describes %(home)sghost_tool.py.

## 2 Dropped

It names %(home)sghost_nowhere.dat as well.

### 2.1 Inside the dropped section

It names %(home)sghost_missing.dat.
"""


def ghost(stem, ext, home=HOME):
    return "%s%s.%s" % (home, stem, ext)


FAR_EV, IN_SET = ghost("far_ev", "txt", FAR), ghost("raw/a", "pdf")
ELSEWHERE = "It names " + ghost("ghost_nowhere", "dat")        # a piece of two lines of SPEC
PAIR = ["/".join(("rule", "zz_selftest_spec%s.md" % tail)) for tail in ("", ".zh")]      # a master and its translation by the naming convention


def ev(path=None, quote=QUOTE):
    return [{"path": path or ghost("ghost_ev", "txt"), "quote": quote}]


class Run:
    """The cases of one run: a printed line each, and the violation codes the cases met."""

    def __init__(self, quiet):
        self.quiet, self.count, self.failed, self.met, self.skipped = quiet, 0, [], set(), 0

    def skip(self, name, why):
        """A case on the blocks' own rows that cannot be tried: said in every mode, counted apart, no failure."""
        self.skipped += 1
        print("skip %s  [%s]" % (name, why))

    def case(self, name, ok, detail=""):
        self.count += 1
        self.failed += [] if ok else [name]
        if not (ok and self.quiet):
            print("%-4s %s%s" % ("ok" if ok else "FAIL", name, "  [%s]" % detail if detail and not ok else ""))
        return ok

    def said(self, g: sg_base.Graph, expect, where, name):
        """One case: the build said `<severity> <gate> <code>[|part of the message]` at the place; '' = said nothing."""
        there = [v for v in g.viol if v["where"] == where]
        if not expect:
            return self.case("accepted: " + name, not there, "; ".join("%(code)s: %(message)s" % v for v in there)[:300])
        head, _, part = expect.partition("|")
        severity, gate, code = head.split()
        hit = [v for v in there if (v["severity"], v["gate"], v["code"]) == (severity, gate, code) and part in v["message"]]
        self.met |= {code} if hit else set()
        return self.case("%s: %s" % (head, name), hit, "at %s the build said: %s" % (where, "; ".join("%(code)s: %(message)s" % v for v in there)[:300] or "nothing"))


class World:
    """A copy of blocks/ and schema/ in the scratch folder, with the rows and the files the test adds to it. An
    added file exists in memory only. A second world is a copy of the first: the blocks write while the test runs."""

    def __init__(self, scratch, name, origin: "World | None" = None):
        self.dir = scratch / name
        shutil.copytree(origin.dir / "blocks" if origin else REAL_BLOCKS, self.dir / "blocks")
        shutil.copytree(origin.dir / "schema" if origin else REAL_SCHEMA, self.dir / "schema")
        self.files, self.hidden, self.expect = {}, set(), []

    def append(self, folder, name, text):
        """Add one line to a file of the copy; returns its line number."""
        path = self.dir / folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        old = path.read_text(encoding="utf-8-sig") if path.is_file() else ""
        old += "" if not old or old.endswith("\n") else "\n"
        path.write_text(old + text + "\n", encoding="utf-8", newline="\n")
        return old.count("\n") + 1

    def want(self, expect, where, name):
        self.expect.append((expect, where, name))
        return where

    def row(self, expect, block, source, obj, name):
        text = obj if isinstance(obj, str) else json.dumps({k: v for k, v in obj.items() if v is not None}, ensure_ascii=False)
        line = self.append("blocks/" + block, SRC[source], text)
        return self.want(expect, "sysgraph/blocks/%s/%s:%d" % (block, SRC[source], line), name)

    def node(self, expect, nid, kind, name="", **more):
        return self.row(expect, "T", "nodes", dict({"id": nid, "kind": kind, "label": "synthetic", "ev": ev()}, **more), name or nid)

    def edge(self, expect, src, etype, dst, name="", **more):
        return self.row(expect, "T", "edges", dict({"src": src, "type": etype, "dst": dst, "ev": ev()}, **more), name or edge_name(src, etype, dst))

    def schema(self, expect, stem, cells, name):
        buf = io.StringIO()
        csv.writer(buf, lineterminator="").writerow(cells)
        line = self.append("schema", "%s.csv" % stem, buf.getvalue())
        return self.want(expect, "sysgraph/schema/%s.csv:%d" % (stem, line), name)

    @contextlib.contextmanager
    def pointed(self):
        """The tools read this world: its sources, its schema and its files."""
        list_real = sg_universe.list_universe

        def with_files(g: sg_base.Graph):
            list_real(g)
            g.universe = sorted((set(g.universe) | set(self.files)) - self.hidden)
            g.tracked = (g.tracked | set(self.files)) - self.hidden
            g.files.cache.update({p: (text, "") for p, text in self.files.items() if text is not None})
        sg_base.BLOCKS, sg_base.SCHEMA, sg_universe.list_universe = self.dir / "blocks", self.dir / "schema", with_files
        try:
            yield
        finally:
            sg_base.BLOCKS, sg_base.SCHEMA, sg_universe.list_universe = REAL_BLOCKS, REAL_SCHEMA, list_real

    def build(self):
        with self.pointed():
            return build.build()


# ---------------------------------------------------------------- the synthetic world
def files(w: World):
    """The files of the world: {path: text}, text None for a file nothing reads."""
    texts = {("ghost_ev", "txt"): EVIDENCE, ("ghost_tool", "py"): TOOL.replace("@SPEC@", ghost("ghost_spec", "md")), ("ghost_helper", "py"): HELPER,
             ("ghost_plugin", "py"): '"""Loaded by name."""\n', ("ghost_lib", "ts"): "export const lib = 1;\n",
             ("ghost_open", "py"): SCRIPT, ("ghost_gone", "py"): SCRIPT, ("ghost_check", "py"): '"""A synthetic check."""\n', ("ghost_ui", "ts"): UI, ("ghost_kit", "ts"): KIT, ("ghost_page", "tsx"): PAGE,
             ("ghost_servers", "json"): json.dumps({"mcpServers": {"selftest": {"command": "python"}}}), ("ghost_data", "json"): "{}",
             ("ghost_spec", "md"): SPEC % {"home": HOME}, ("ghost_env", "py"): FORMS, ("ghost_cite", "py"): CITING, ("ghost_twice", "py"): TWICE}
    w.files.update({ghost(*k): v for k, v in texts.items()})
    silent = ("raw/a.pdf raw/b.pdf codeset/c.py more/m.pdf role/r.pdf ghost_t1.csv ghost_t2.csv ghost_gen0.dat ghost_gen2.dat ghost_plain.dat "
              "ghost_cyc_a.dat ghost_cyc_b.dat ghost_master_a.dat ghost_master_b.dat ghost_trans.dat ghost_lonely.dat ghost_wrong.dat ghost_test.dat "
              "ghost_expected.dat ghost_badrole.dat ghost_badgen.dat ghost_norole.dat")
    w.files.update({HOME + name: None for name in silent.split()})
    w.files[ghost("key", "md")] = None                   # composed: a line that spells the name would be a mention of the real file
    w.files.update({FAR + "far.dat": None, ghost("raw/x", "pdf", FAR): None, FAR + "far.py": SCRIPT, FAR_EV: FAR_QUOTE + "\n",
                    ghost("far", "md", FAR): "# Far\n\nIt names %snowhere.dat.\n" % FAR})
    w.files.update({path: "# Synthetic spec\n" for path in PAIR})
    w.hidden.add("sysgraph/blocks/W/" + SRC["signs"])


def roles(w: World):
    """file_attrs rows for the synthetic files, and the cases of the roles (G2, G0)."""
    role = {"py": "code", "ts": "code", "tsx": "code", "json": "config", "md": "doc"}
    special = {"ghost_check": "test", "ghost_test": "test", "ghost_expected": "expected", "ghost_wrong": "spec", "ghost_trans": "spec_translation",
               "ghost_lonely": "spec_translation"}
    made = ("ghost_gen0", "ghost_gen2", "ghost_cyc_a", "ghost_cyc_b", "ghost_t2")
    skip = ("key", "ghost_badrole", "ghost_badgen", "ghost_norole")
    for path in sorted(w.files):
        stem, ext = path.rsplit("/", 1)[-1].rsplit(".", 1)
        folder = path[len(HOME):].split("/")[0] if path.startswith(HOME) else ""
        if folder in ("raw", "codeset", "more", "role") or path == ghost("raw/x", "pdf", FAR) or stem in skip or path in PAIR:
            continue
        row = {"path": path, "role": special.get(stem, role.get(ext, "memo")), "generated": stem in made}
        w.row("", "T" if path.startswith(HOME) else "W", "attrs", row, "role of " + path)
    for path, kind in zip(PAIR, ("spec", "spec_translation")):
        w.row("", "R", "attrs", {"path": path, "role": kind, "generated": False}, "role of " + path)
    tool = ghost("ghost_tool", "py")
    w.row("error G1 attrs.duplicate", "T", "attrs", {"path": tool, "role": "code", "generated": False}, "a file with its attributes twice")
    w.row("error G2 attrs.nofile", "T", "attrs", {"path": HOME + "absent.bin", "role": "memo", "generated": False}, "attributes of a path that is no file")
    w.row("error G2 attrs.nofile|is a member of", "T", "attrs", {"path": IN_SET, "role": "asset", "generated": False}, "attributes of a member of a set")
    w.row("error G1 attrs.block", "T", "attrs", {"path": FAR + "far.dat", "role": "memo", "generated": False}, "attributes of another block's file")
    w.row("error G1 attrs.role", "T", "attrs", {"path": ghost("ghost_badrole", "dat"), "role": "nonsense", "generated": False}, "a role roles.csv lacks")
    w.row("error G1 attrs.generated", "T", "attrs", {"path": ghost("ghost_badgen", "dat"), "role": "memo", "generated": "yes"}, "generated that is no true or false")
    w.row("error G0 attrs.secret", "T", "attrs", {"path": ghost("key", "md"), "role": "doc", "generated": False}, "a credential file by its name with another role")
    ahead = {"path": "sysgraph/blocks/W/" + SRC["signs"], "role": "table", "generated": False}
    if not stated(w, ahead["path"]):
        w.row("", "T", "attrs", ahead, "the role of a source file stated ahead")
    w.row("error G1 attrs.duplicate", "T", "attrs", ahead, "the role of a source file stated ahead twice")
    w.row("error G1 attrs.block", "W", "attrs", ahead, "the role of a source file stated ahead by another block")
    w.want("error G2 attrs.missing", ghost("ghost_norole", "dat"), "a file of the universe without a role")
    w.want("warning G2 file.missing", tool, "a file git lists that is not on disk")


def stated(w: World, path):
    """Does block T's copy state the role of the path already (its own sources do, for the source files of the blocks)."""
    source = w.dir / "blocks" / "T" / SRC["attrs"]
    return source.is_file() and any('"%s"' % path in line for line in source.read_text(encoding="utf-8-sig").splitlines())


def sets_and_locals(w: World):
    def one(expect, glob, name, sid=None, **more):
        w.row(expect, "T", "sets", dict({"id": sid or "set:" + glob, "glob": glob, "reason": "synthetic members of one kind"}, **more), name)
    one("", HOME + "raw/**", "a set with a reason")
    one("error G1 set.duplicate", HOME + "raw/**", "a set declared twice")
    one("", HOME + "raw/a.*", "a second set over a member of the first")
    w.want("error G2 set.overlap", IN_SET, "a file in two sets")
    one("error G1 set.id", HOME + "raw/b.*", "a set whose id is not its glob", sid="set:something-else")
    one("error G3 set.reason", HOME + "more/**", "a set without a reason", reason=None)
    one("error G1 set.role", HOME + "role/**", "a set with a role roles.csv lacks", role="nonsense")
    one("error G2 set.empty", HOME + "none/**", "a set that matches no file")
    one("error G1 set.block", FAR + "raw/**", "a set with members in another block")
    one("error G2 set.kind", HOME + "codeset/**", "a set that holds code")
    for expect, path, name in (("error G2 local.path", HOME + "folder/", "a local-only path that is a folder"),
                               ("error G2 local.tracked", ghost("ghost_tool", "py"), "a local-only file that is in the universe"),
                               ("error G2 local.outside", sg_base.OUTSIDE + "paper", "a working paper as a local-only file"),
                               ("error G2 local.block", FAR + "local.bin", "a local-only file of another block"),
                               ("error G2 local.closed", ghost("selftest/config", "toml", sg_base.CLOSED[0]), "a local-only file in a folder that is never opened"),
                               ("error G2 local.missing", HOME + "absent.bin", "a local-only file that is not on this machine")):
        w.row(expect, "T", "local", {"path": path, "reason": "synthetic"}, name)


def nodes(w: World):
    tool = ghost("ghost_tool", "py")
    w.node("error G1 node.kind", "agent:selftest-x", "nokind", "a kind the schema lacks")
    w.node("error G1 node.kind", "file:" + tool, "file", "a kind the program writes")
    w.node("error G1 node.id", "env:9bad", "env", "an id that is not of the form of its kind")
    w.node("error G1 node.id|placeholders", "pat:%sout/<what>.dat" % HOME, "pat", "a pattern with a placeholder that is not fixed")
    w.node("error G1 node.id|is in the universe", "pat:" + tool, "pat", "a pattern that is a file of the universe")
    w.node("error G1 node.id|scope rule", "conv:scope.mine", "conv", "a scope rule declared by a block")
    w.node("error G1 node.id|is no file node", "cmd:%sabsent.py" % HOME, "cmd", "a command of a script that is no file")
    w.node("error G1 node.id", "mcptool:" + tool, "mcptool", "a tool id without the tool's name")
    w.node("", "conv:selftest-twice", "conv")
    w.node("error G1 node.duplicate", "conv:selftest-twice", "conv", "a node declared twice")
    w.node("error G1 node.block|its path lies in block W", "cmd:%sfar.py" % FAR, "cmd", "a node whose path lies in another block")
    w.node("error G1 node.block|first evidence", "conv:selftest-far", "conv", "a node whose first evidence is another block's file", ev=ev(FAR_EV, FAR_QUOTE))
    w.node("error G3 evidence.none", "conv:selftest-noev", "conv", "a node without evidence", ev=None)
    bad = (("needs a POSIX path", "a path with backslashes as evidence", ev("sysgraph\\tools\\x")), ("is a secret", "a secret as evidence", ev(ghost("key", "md"))),
           ("is an output of the build", "an output of the build as evidence", ev(next(iter(sg_base.OWN_TABLES)))),
           ("that is never opened", "a file of a closed folder as evidence", ev(ghost("selftest/settings", "json", sg_base.CLOSED[1]))),
           ("is not a file of the universe", "a working paper as evidence", ev(sg_base.OUTSIDE + "paper")),
           ("its quote has 5 characters", "a quote of 5 characters", ev(quote="alpha")), ("its quote has 241 characters", "a quote of 241 characters", ev(quote="x" * 241)),
           ("is not in the file", "a quote that is not in the file", ev(quote="this sentence is nowhere in the file")),
           ("differs in blanks from line 3", "a quote that differs from its line in blanks", ev(quote="gamma line with wide blanks in it")),
           ("is spread over several lines", "a quote spread over two lines", ev(quote="delta line, the first half of a quote spread over two lines")))
    for k, (part, name, evidence) in enumerate(bad):
        w.node("error G3 evidence.bad|" + part, "conv:selftest-ev-%d" % k, "conv", name, ev=evidence)
    w.node("warning G3 evidence.vague", "conv:selftest-vague", "conv", "a quote that stands on four lines", ev=ev(quote="a line that stands four times"))
    w.node("error G1 status.value", "conv:selftest-maybe", "conv", "a status that is neither verified nor unverified", status="maybe", note="synthetic")
    w.node("error G3 status.note", "conv:selftest-nonote", "conv", "unverified without a note", status="unverified")
    w.node("", "conv:selftest-doubt", "conv", status="unverified", note="synthetic: left open")
    w.node("", "conv:selftest-waived", "conv", status="unverified", note="synthetic: waived")
    w.node("", "conv:selftest-alone", "conv")
    w.want("warning G1 node.isolated", "conv:selftest-alone", "a declared node no edge touches")
    w.row("error G1 source.json|not a JSON object on one line", "T", "nodes", '{"id": "conv:selftest-half", "kind": "co', "a line that is cut off")
    w.row("error G1 source.json|not an object", "T", "nodes", "[1, 2]", "a line that is JSON and no object")
    for nid, kind, attrs in (("cmd:" + tool, "cmd", None), ("mcptool:%s::ghost_tool" % tool, "mcptool", None), ("mcp:selftest", "mcp", None),
                             ("api:GET /selftest/declared", "api", None), ("api:POST /api/selftest/gone", "api", {"declared": "no"}),
                             ("api:GET /selftest/nohandler", "api", None), ("api:GET /selftest/uncalled", "api", {"declared": "no"}),
                             ("api:GET /selftest/both", "api", {"declared": "no"}), ("env:SELFTEST_KEY", "env", None), ("env:SELFTEST_SET", "env", None),
                             ("env:VITE_SELFTEST", "env", None), ("env:SELFTEST_UNREAD", "env", None), ("ext:selftest-program", "ext", None),
                             ("flow:selftest.a", "flow", None), ("flow:selftest.b", "flow", None), ("agent:selftest", "agent", None),
                             ("conv:selftest-old", "conv", None), ("pat:%sout/<id>.dat" % HOME, "pat", None), ("pat:%swork/" % HOME, "pat", {"generated": True}),
                             ("pat:%swork/<id>.dat" % HOME, "pat", {"generated": True}), ("pat:zz_scratch/<name>.dat", "pat", None),
                             ("pat:%swork/<name>.tmp" % HOME, "pat", None), ("pat:%swork/<id>.log" % HOME, "pat", None),
                             ("req:%s#selftest" % ghost("ghost_spec", "md"), "req", {"state": "partial"}),
                             ("env:SELFTEST_CHILD", "env", None), ("env:SELFTEST_IDLE", "env", None),
                             ("cmd:%s run" % ghost("ghost_twice", "py"), "cmd", None), ("cmd:%s check" % ghost("ghost_twice", "py"), "cmd", None)):
        w.node("", nid, kind, attrs=attrs)
    w.node("", "req:%s#inner" % ghost("ghost_spec", "md"), "req", attrs={"state": "done"}, ev=ev(ghost("ghost_spec", "md"), "It names %sghost_missing.dat." % HOME))
    w.node("", "selftestown:thing", "selftestown", "S74 a node of a kind the schema adds with the source curated")
    w.node("error G1 node.kind|is not written in nodes.jsonl", "selftestmech:thing", "selftestmech", "S74 a node of a kind the schema gives to the program")
    w.want("error G1 api.handler", "api:GET /selftest/nohandler", "an endpoint without a handler")
    w.want("error G1 api.uncalled", "api:GET /selftest/uncalled", "a route no server declares and nothing calls")
    w.want("error G1 api.declared", "api:GET /selftest/both", "a route with a handler that is said to be undeclared")


def edges(w: World):
    tool, helper, ui = ("file:" + ghost(stem, ext) for stem, ext in (("ghost_tool", "py"), ("ghost_helper", "py"), ("ghost_ui", "ts")))
    sym = "sym:%s::" % ghost("ghost_tool", "py")
    w.edge("error G1 edge.type", tool, "nonsense", helper, "a type the schema lacks")
    w.edge("error G1 edge.mech", tool, "implements", helper, "a type only the program writes")
    w.edge("error G1 edge.dangling|nearest", tool, "reads", "file:" + ghost("ghost_tol", "py"), "an end that is no node")
    w.edge("error G1 edge.kinds", tool, "governs", helper, "end kinds the type does not allow")
    w.edge("error G1 edge.dynamic", helper, "imports", tool, "a curated import that is not marked dynamic")
    w.edge("error G1 edge.dynamic", sym + "launch", "calls", "sym:%s::help" % ghost("ghost_helper", "py"), "a curated call that is not marked dynamic")
    w.edge("", sym + "declared", "calls", "sym:%s::help" % ghost("ghost_helper", "py"), attrs={"dynamic": "yes"})
    w.edge("error G1 edge.loop", tool, "reads", tool, "an edge from a node to itself")
    w.edge("error G1 edge.scope", "conv:scope.selftest", "governs", tool, "a binding of a scope rule written by a block")
    w.edge("error G1 edge.writer", tool, "documents", helper, "an edge whose first evidence is another block's file", ev=ev(FAR_EV, FAR_QUOTE))
    page = ghost("ghost_page", "tsx")
    w.edge("", "sym:%s::Page" % page, "calls", "sym:%s::curated" % ghost("ghost_kit", "ts"), attrs={"dynamic": "yes"}, ev=ev(page, "  curated();"))
    w.edge("warning G1 edge.redundant", tool, "imports", helper, "a curated edge the program extracts itself", attrs={"dynamic": "yes"})
    quote = 'importlib.import_module("ghost_plugin")'
    for src, etype, dst, more in ((tool, "exposes", "cmd:" + tool[5:], {}), (sym + "ghost_tool", "exposes", "mcptool:%sghost_tool" % sym[4:], {}),
                                  ("mcp:selftest", "offers", "mcptool:%sghost_tool" % sym[4:], {}), ("mcp:selftest", "served_by", tool, {}),
                                  ("api:GET /selftest/declared", "handled_by", sym + "declared", {}), ("api:GET /selftest/both", "handled_by", sym + "declared", {}),
                                  (ui, "calls_api", "api:GET /selftest/both", {}), (ui, "calls_api", "api:POST /api/selftest/gone", {}),
                                  (tool, "reads", "env:SELFTEST_KEY", {}), (tool, "reads", "env:SELFTEST_SET", {}), (tool, "writes", "env:SELFTEST_SET", {}),
                                  (ui, "reads", "env:VITE_SELFTEST", {}), (sym + "ghost_tool", "reads", "file:" + ghost("ghost_data", "json"), {}),
                                  (sym + "launch", "invokes", "ext:selftest-program", {}),
                                  (tool, "imports", "file:" + ghost("ghost_plugin", "py"), {"attrs": {"dynamic": "yes"}, "ev": ev(tool[5:], quote)}),
                                  ("flow:selftest.a", "flows_to", "flow:selftest.b", {}), ("flow:selftest.b", "runs", "agent:selftest", {}),
                                  ("agent:selftest", "prompted_by", "file:" + ghost("ghost_spec", "md"), {}), (sym + "launch", "exposes", "flow:selftest.a", {}),
                                  ("conv:selftest-old", "governs", "dir:" + HOME, {}), ("file:" + ghost("ghost_check", "py"), "tests", helper, {})) + amended(tool, helper, sym) + closing():
        w.edge("", src, etype, dst, **more)
    w.edge("", tool, "writes", helper)
    w.edge("error G1 edge.duplicate", tool, "writes", helper, "an edge written twice")


def amended(tool, helper, sym):
    """The rows of charter amendment 3 and of the rulings of step 2b: a tool called by its name, a class that holds
    data, what a mirror mirrors, a caller the program cannot see, a key set for a child process, a citation explained;
    a folder with a generator and a writer of its own and three nodes inside (one with a generator, one with a writer,
    one with neither: S78); a requirement in one state realised by a part in another (S83)."""
    kit, data, cite = "sym:%s::Kit" % helper[5:], "file:" + ghost("ghost_data", "json"), ghost("ghost_cite", "py")
    return ((kit + ".use", "uses", "mcptool:%sghost_tool" % sym[4:], {}), (kit, "reads", data, {}),
            (tool, "mirrors", helper, {"attrs": {"what": "the names of the commands"}}), (helper, "mirrors", data, {"note": "the keys of the data file"}),
            (sym + "launch", "calls", kit + ".use", {"attrs": {"dynamic": "yes"}}), (tool, "writes", "env:SELFTEST_CHILD", {}),
            ("conv:selftest-twice", "governs", "env:SELFTEST_IDLE", {}),
            ("sec:%s#1" % ghost("ghost_spec", "md"), "specifies", "file:" + cite, {"ev": ev(cite, "the rule of (§1), which the block explains")}),
            (tool, "generates", "pat:%swork/" % HOME, {}), (helper, "generates", "pat:%swork/<id>.dat" % HOME, {}),
            (sym + "launch", "writes", "pat:%swork/" % HOME, {}), (sym + "launch", "writes", "pat:%swork/<id>.log" % HOME, {}),
            (sym + "ghost_tool", "reads", "pat:%swork/<name>.tmp" % HOME, {}),
            ("req:%s#selftest" % ghost("ghost_spec", "md"), "realised_by", tool, {"attrs": {"state": "done"}}),
            ("req:%s#inner" % ghost("ghost_spec", "md"), "realised_by", tool, {"attrs": {"state": "done"}}))


def closing():
    """The rows of the rulings that closed step 2b. A file with two commands generates a table that has a writer and a
    file that has none (S94). Two functions hold the same line and a third does not: an edge from each, and one
    from their file, with that line as the quote; and an edge from the second function whose quote stands in another
    file, first outside and then inside the line numbers of the function (S97)."""
    twice, table = ghost("ghost_twice", "py"), "table:" + ghost("ghost_t1", "csv")
    sym, same, needs = "sym:%s::" % twice, {"ev": ev(twice, SAME)}, ("depends_on", "ext:selftest-program")
    return (("file:" + twice, "exposes", "cmd:%s run" % twice, {}), ("file:" + twice, "exposes", "cmd:%s check" % twice, {}),
            ("file:" + twice, "generates", table, {}), (sym + "late", "writes", table, {}),
            ("file:" + twice, "generates", "file:" + ghost("ghost_plain", "dat"), {}),
            (sym + "early", *needs, same), (sym + "late", *needs, same), (sym + "apart", *needs, same), ("file:" + twice, *needs, same),
            (sym + "late", "invokes", "ext:selftest-program", {"ev": ev(ghost("ghost_spec", "md"), ELSEWHERE)}))


def invariants(w: World):
    """Generators, translations and targets (G4, G6)."""
    f = lambda stem, ext="dat": "file:" + ghost(stem, ext)
    tool, helper = f("ghost_tool", "py"), f("ghost_helper", "py")
    for src, etype, dst in ((tool, "generates", f("ghost_gen2")), (helper, "generates", f("ghost_gen2")), (tool, "generates", f("ghost_plain")),
                            (f("ghost_cyc_a"), "generates", f("ghost_cyc_b")), (f("ghost_cyc_b"), "generates", f("ghost_cyc_a")),
                            (tool, "generates", "table:" + ghost("ghost_t1", "csv")), (helper, "generates", f("ghost_t2", "csv")),
                            (tool, "generates", "table:" + ghost("ghost_t2", "csv")), (f("ghost_master_a"), "translates", f("ghost_trans")),
                            (f("ghost_master_b"), "translates", f("ghost_trans")), (f("ghost_master_a"), "translates", f("ghost_wrong"))):
        w.edge("", src, etype, dst)
    for expect, where, name in (("error G4 gen.count|with 0 generates", f("ghost_gen0"), "a generated file without a generator"),
                                ("error G4 gen.count|with 2 generates", f("ghost_gen2"), "a generated file with two generators"),
                                ("error G4 gen.unflagged", f("ghost_plain"), "a file with a generator that is not declared generated"),
                                ("error G4 gen.cycle", f("ghost_cyc_a"), "two files that generate each other"),
                                ("error G4 gen.unflagged", "table:" + ghost("ghost_t1", "csv"), "a table with a generator in a file that is not generated"),
                                ("error G4 gen.count", "table:" + ghost("ghost_t2", "csv"), "a table whose generator is not its file's"),
                                ("error G4 trans.masters", f("ghost_trans"), "a translation with two masters"),
                                ("error G4 trans.master", f("ghost_lonely"), "a translation without a master"),
                                ("error G4 trans.role", f("ghost_wrong"), "a master text that is a translation"),
                                ("error G6 target.spec", f("ghost_wrong"), "a spec that specifies nothing"),
                                ("error G6 target.test", f("ghost_test"), "a test without a target"),
                                ("error G6 target.expected", f("ghost_expected"), "an expected output of nothing")):
        w.want(expect, where, name)


def dismissals(w: World):
    def one(expect, key, name, reason="synthetic: what the self-test says of it"):
        w.row(expect, "T", "dismissed", {"candidate": key, "reason": reason}, name)
    spec = ghost("ghost_spec", "md")
    one("", "cli:" + ghost("ghost_gone", "py"), "a dismissal with a reason")
    one("warning G5 dismiss.duplicate", "cli:" + ghost("ghost_gone", "py"), "a candidate dismissed twice")
    one("warning G5 dismiss.redundant", "cli:" + ghost("ghost_tool", "py"), "a dismissal of a candidate that is accounted for")
    one("error G5 dismiss.block", "cli:%sfar.py" % FAR, "a dismissal of another block's candidate")
    one("warning G5 dismiss.stale", "cli:%snothing.py" % HOME, "a dismissal of a key no candidate has")
    one("error G5 dismiss.reason", "mcpserver:%s:selftest" % ghost("ghost_servers", "json"), "a dismissal without a reason", reason="short")
    one("", "stale:%s:%sghost_missing.dat" % (spec, HOME), "a stale mention explained by its block")
    one("warning G5 dismiss.duplicate", "stale:%s:%sghost_missing.dat" % (spec, HOME), "a stale mention explained twice")
    one("error G5 dismiss.block", "stale:%sfar.md:%snowhere.dat" % (FAR, FAR), "an explanation of another block's stale mention")
    one("warning G5 dismiss.stale", "stale:%s:%snever.dat" % (spec, HOME), "an explanation of a mention that is not stale")
    one("error G5 dismiss.reason", "stale:%s:%sghost_nowhere.dat" % (spec, HOME), "an explanation without a reason", reason="short")
    one("", "nocaller:%s::unused" % ghost("ghost_helper", "py"), "S71 a function nothing calls, dismissed as dead", reason="dead: a search of the name finds the definition only")
    one("", "nocaller:%s::hook" % ghost("ghost_helper", "py"), "S71 a function a framework calls, dismissed with that reason", reason="called by the plugin loader of a framework, by its name")
    cite = ghost("ghost_cite", "py")
    one("", "cite:%s:4:§55" % cite, "S117 a citation that names no spec, explained by its block", reason="the Korean income tax act and corporate tax act, not a spec")
    one("error G5 dismiss.cite", "cite:%s:3:§2.1" % cite, "S117 a citation that may mean a spec section is no dismissal", reason="a citation of a section of some spec")
    one("warning G5 dismiss.stale", "cite:%s:9:§55" % cite, "S117 a dismissal of a citation that is not there", reason="a citation that is not there")


CUTS = (("ghost_tool", "reads", "confirmed"), ("ghost_tool", "writes", "unsigned"), ("ghost_tool", "invokes", "unsigned"), ("ghost_tool", "mirrors", "disputed"),
        ("ghost_helper", "reads", "disputed"), ("ghost_helper", "writes", "confirmed"), ("ghost_helper", "mirrors", "unsigned"),
        ("ghost_helper", "invokes", "unsigned"), ("ghost_helper", "documents", "unsigned"))


def signatures(w: World):
    """Nine cut edges from block T to a file of block W, and what W, L and T sign (G7)."""
    far, reason = "file:%sfar.dat" % FAR, "synthetic: opened the evidence and both ends"
    key = lambda stem, etype: ("file:" + ghost(stem, "py"), etype, far)
    for stem, etype, _state in CUTS:
        w.edge("", *key(stem, etype))

    def sign(expect, block, stem, etype, name, sig=None, quote=QUOTE, **more):
        row = dict({"edge": edge_name(*key(stem, etype)), "sig": sg_curated.sig_of(key(stem, etype), ev(quote=quote)) if sig is None else sig,
                    "verdict": "confirm", "reason": reason}, **more)
        w.row(expect, block, "signs", row, name)
    sign("", "W", "ghost_tool", "reads", "a signature with the sig of the edge")
    sign("warning G7 sign.stale", "W", "ghost_tool", "writes", "a signature with another sig", sig="000000000000")
    sign("error G7 sign.form", "W", "ghost_tool", "invokes", "a signature without a sig", sig="")
    sign("", "W", "ghost_tool", "mirrors", "a dispute with evidence", verdict="dispute", ev=ev(FAR_EV, FAR_QUOTE))
    sign("error G3 evidence.none", "W", "ghost_helper", "reads", "a dispute without evidence", verdict="dispute")
    sign("", "W", "ghost_helper", "writes", "a first signature")
    sign("error G7 sign.duplicate", "W", "ghost_helper", "writes", "a second signature of the same block")
    sign("error G7 sign.block", "L", "ghost_helper", "mirrors", "a signature of a block that owns neither end")
    sign("error G7 sign.block", "T", "ghost_helper", "invokes", "a signature of the block that wrote the edge")
    sign("warning G7 sign.stale|the evidence changed", "W", "ghost_helper", "documents", "a signature given before the evidence changed", quote="beta line of the self-test evidence")
    w.row("warning G7 sign.gone", "W", "signs", {"edge": edge_name("file:" + ghost("ghost_tool", "py"), "reads", "file:%sgone.dat" % FAR), "sig": "000000000000",
                                                  "verdict": "confirm", "reason": reason}, "a signature of an edge that is gone")
    w.row("error G1 source.json|not a JSON object on one line", "W", "signs", '{"edge": "file:a --reads--> file:b", "sig": "0000', "a signature line that is cut off")
    inner = ("file:" + ghost("ghost_tool", "py"), "writes", "file:" + ghost("ghost_helper", "py"))
    w.row("warning G7 sign.notcut", "W", "signs", {"edge": edge_name(*inner), "sig": sg_curated.sig_of(inner, ev()), "verdict": "confirm", "reason": reason},
          "a signature of an edge inside one block")


def scope_and_schema(w: World):
    spec = ghost("ghost_spec", "md")
    w.schema("", "scope", ["scope.selftest", "", "not_maintained", "2026-01-01", "The self-test's part is not maintained"], "a scope rule")
    for target, text in (("sec:%s#2" % spec, "the dropped section"), ("conv:selftest-old", "a house rule no longer in force"),
                         ("env:SELFTEST_UNREAD", "a key of the dropped part"), ("api:POST /api/selftest/gone", "a route of the dropped part"),
                         ("dir:%smore/" % HOME, "a folder of the dropped part")):
        w.schema("", "scope", ["scope.selftest", target, "", "", text], "a binding of " + target)
    for expect, cells, name in (("error G1 scope.duplicate|is stated twice", ["scope.selftest", "", "not_maintained", "2026-01-02", "again"], "a rule stated twice"),
                                ("error G1 scope.form|a rule is", ["scope.selftest-nodate", "", "not_maintained", "", "no day"], "a rule without the day since when"),
                                ("error G1 scope.form|a rule is", ["scope.selftest-state", "", "unmaintained", "2026-01-01", "a state"], "a rule in a state the tools do not act on"),
                                ("error G1 scope.rule", ["scope.selftest-norule", "file:" + spec, "", "", "no rule row"], "a binding without its rule"),
                                ("error G1 scope.target|is no node", ["scope.selftest", "file:%sghost_spek.md" % HOME, "", "", "a typo"], "a target that is no node"),
                                ("error G1 scope.target|the rule itself", ["scope.selftest", "conv:scope.selftest", "", "", "itself"], "a rule that binds itself"),
                                ("error G1 scope.duplicate|is bound twice", ["scope.selftest", "conv:selftest-old", "", "", "again"], "a binding stated twice"),
                                ("error G1 scope.form|a binding says why", ["scope.selftest", "file:" + spec, "not_maintained", "", "a state"], "a binding that carries a state")):
        w.schema(expect, "scope", cells, name)
    w.schema("error G1 schema.value|flow is 'up'", "edge_types", ["selftest_bad", "D9", "sideways", "none", "up", "curated", "file", "nokind", "x"], "a direction of flow the tools do not know")
    w.want("error G1 schema.value|impact is 'sideways'", w.expect[-1][1], "a direction of impact the tools do not know")
    w.want("error G1 schema.value|dimension 'D9'", w.expect[-1][1], "a dimension and an end kind that are not registered")
    w.schema("error G1 schema.value|is stated twice", "edge_types", ["contains", "D1", "none", "none", "none", "mech", "repo", "dir", "x"], "a type stated twice")
    w.schema("error G1 schema.value|is empty", "edge_types", ["", "D1", "none", "none", "none", "mech", "repo", "dir", "x"], "a row without its type")
    w.schema("error G1 schema.value|source is 'nowhere'", "node_kinds", ["selftestkind", "selftestkind:<x>", "nowhere", "x"], "a kind with a source the tools do not know")
    w.schema("", "node_kinds", ["selftestown", "selftestown:<x>", "curated", "x"], "S74 a kind the schema adds with the source curated")
    w.schema("", "node_kinds", ["selftestmech", "selftestmech:<x>", "mech", "x"], "S74 a kind the schema adds with the source mech")
    w.schema("", "blocks", ["X", "extra", "zz_selftest_block/", "x"], "a sixth block")
    w.want("error G1 schema.value|the blocks are", "sysgraph/schema/blocks.csv:1", "blocks the tools do not know")
    w.schema("", "waivers", ["conv:selftest-waived", "synthetic", "2026-01-01"], "a waiver")


def make_world(scratch, base: World):
    w = World(scratch, "world", base)
    for part in (files, roles, sets_and_locals, nodes, edges, invariants, dismissals, signatures, scope_and_schema):
        part(w)
    return w


# ---------------------------------------------------------------- what the build made of the world
def state_cases(run: Run, g: sg_base.Graph, base: sg_base.Graph):
    """Candidates, cut edges, patterns, unverified items: the counters of G3, G5 and G7 and what S47 hangs where."""
    tool, ui, helper, kit = ghost("ghost_tool", "py"), ghost("ghost_ui", "ts"), ghost("ghost_helper", "py"), ghost("ghost_kit", "ts")
    cands = {c["key"]: c for c in g.candidates}
    find = lambda prefix: next((c for k, c in sorted(cands.items()) if k.startswith(prefix)), {"state": "no such candidate", "by": "", "list": ""})
    wanted = (("cli:" + tool, "accounted"), ("cli:" + ghost("ghost_open", "py"), "open"), ("cli:" + ghost("ghost_gone", "py"), "dismissed"),
              ("cli:%sfar.py" % FAR, "open"), ("env:%s:SELFTEST_KEY" % tool, "accounted"), ("env:%s:SELFTEST_SET:set" % tool, "accounted"),
              ("env:%s:VITE_SELFTEST" % ui, "accounted"), ("data:%s:ghost_data.json" % tool, "accounted"), ("proc:%s::launch:subprocess.run:" % tool, "accounted"),
              ("dynload:%s::launch:importlib.import_module:" % tool, "accounted"), ("mcptool:%s::ghost_tool" % tool, "accounted"),
              ("mcpserver:%s:selftest" % ghost("ghost_servers", "json"), "accounted"), ("route:GET /selftest/declared", "accounted"),
              ("call:%s:POST /api/selftest/gone" % ui, "accounted"), ("nocaller:%s::Kit.use" % helper, "accounted"),
              ("nocaller:%s::unused" % helper, "dismissed"), ("nocaller:%s::hook" % helper, "dismissed"), ("nocaller:%s::forms" % ghost("ghost_env", "py"), "open"),
              ("nocaller:%s::shout" % kit, "open"), ("nocaller:%s::Panel" % kit, "open"), ("nocaller:%s::handed" % kit, "open"),
              ("nocaller:%s::curated" % kit, "accounted"))
    for prefix, state in wanted:
        c = find(prefix)
        run.case("G5 candidate %s: %s" % (state, prefix), c["state"] == state, "it is %s (%s)" % (c["state"], c["by"]))
    for name, sym in (("a method the language calls", "%s::Kit.__len__" % helper), ("the handler of a route", "%s::declared" % tool),
                      ("the code behind an entry", "%s::ghost_tool" % tool), ("a function a call the program resolves enters", "%s::help" % helper),
                      ("S134 an exported TypeScript function named only in a comment and a string", "%s::quiet" % kit),
                      ("S134 an exported TypeScript function nothing uses", "%s::inner" % kit), ("S134 an exported TypeScript constant", "%s::LIMIT" % kit)):
        run.case("S71 no candidate: " + name, "sym:" + sym in g.nodes and "nocaller:" + sym not in cands)
    opened = accounting(g, [find(p) for p, state in wanted if find(p)["state"] == "accounted"])
    run.case("G5 every list: the candidate is open once what accounts for it is gone (%s)" % " ".join(sorted(opened)), set(opened) == set(sg_cand.LISTS),
             "lists not shown: %s" % " ".join(sorted(set(sg_cand.LISTS) - set(opened))))
    s = sg_out.summary(g, sg_out.tables(g))
    run.case("G5 open candidates are counted and the build is not green", s["open_candidates"] >= 2 and not sg_out.green(s), str(s))
    cuts = {c["edge"]: c for c in g.cut}
    for stem, etype, state in CUTS:
        name = edge_name("file:" + ghost(stem, "py"), etype, "file:%sfar.dat" % FAR)
        run.case("G7 cut edge %s: %s --%s--> a file of block W" % (state, stem, etype), cuts.get(name, {}).get("state") == state, str(cuts.get(name)))
    run.case("G7 unsigned and disputed cut edges are counted", s["uncountersigned"] >= sum(st != "confirmed" for _a, _b, st in CUTS))
    rows = sg_out.per_block(g)
    run.case("S125 per block, the cut edges of others still to sign and the own ones another block disputes are two columns that sum to uncountersigned",
             sum(r[3] + r[4] for r in rows.values()) == s["uncountersigned"] and rows["T"][4] >= sum(st == "disputed" for _a, _b, st in CUTS)
             and rows["W"][4] == 0, str(rows))
    shared = copy.copy(g)
    shared.notes = dict(g.notes, unverified=[("ext:selftest-shared", "L+W", "synthetic", "open")])
    run.case("AS-R1-04 an unverified node several blocks declare is counted in the column of each", [r[5] for b, r in sg_out.per_block(shared).items() if b] == [0, 1, 0, 0, 1],
             str(sg_out.per_block(shared)))
    doubt = {name: state for name, _block, _note, state in g.notes["unverified"]}
    run.case("G3 an unverified item is counted, a waived one is not", doubt.get("conv:selftest-doubt") == "open" and doubt.get("conv:selftest-waived") == "waived"
             and s["unverified"] >= 1, str({k: v for k, v in doubt.items() if "selftest" in k}))
    run.case("G2 a role stated ahead for a source file that is not written yet is no violation",
             bool(g.notes.get("roles_ahead", {}).get("sysgraph/blocks/W/" + SRC["signs"], {}).get("role")), str(g.notes.get("roles_ahead")))
    above = lambda nid: sorted(src for (src, etype, dst) in g.edges if etype == "contains" and dst == nid)
    run.case("S45 a method hangs under its class and the class under its file", above("sym:%s::Kit.use" % helper) == ["sym:%s::Kit" % helper]
             and above("sym:%s::Kit" % helper) == ["file:" + helper], str(above("sym:%s::Kit.use" % helper)))
    sets = lambda form: "env:%s:FORM_%s:set" % (ghost("ghost_env", "py"), form) in cands
    for form, name in SEEN.items():
        run.case("G5 a key set in an environment is a candidate: " + name, sets(form))
    for form, name in UNSEEN.items():
        run.case("G5 no candidate: " + name, not sets(form))
    spec = ghost("ghost_spec", "md")
    run.case("S123 a requirement hangs under the innermost section whose lines hold its evidence line in its file, else under its file",
             above("req:%s#inner" % spec) == ["sec:%s#2.1" % spec] and above("req:%s#selftest" % spec) == ["file:" + spec],
             "%s; %s" % (above("req:%s#inner" % spec), above("req:%s#selftest" % spec)))
    grew = tuple(a - b for a, b in zip(g.notes["patterns"], base.notes["patterns"]))
    run.case("S47 patterns: 6 more, 1 folder pattern, 2 under a directory node, 1 root", grew == (6, 1, 2, 1), "the counts grew by %s" % (grew,))
    up = {dst: src for (src, etype, dst) in g.edges if etype == "contains" and dst.startswith("pat:")}
    run.case("S47 a pattern outside every folder pattern hangs under the nearest directory node", up.get("pat:%sout/<id>.dat" % HOME) == "dir:" + HOME
             and up.get("pat:%swork/" % HOME) == "dir:" + HOME and up.get("pat:%swork/<id>.dat" % HOME) == "pat:%swork/" % HOME and "pat:zz_scratch/<name>.dat" not in up)


def mech_cases(run: Run, g: sg_base.Graph):
    """What the extractors make of the synthetic files: symbols, imports, calls, sections, citations, mentions, the naming convention."""
    tool, helper, ui, spec = (ghost(stem, ext) for stem, ext in (("ghost_tool", "py"), ("ghost_helper", "py"), ("ghost_ui", "ts"), ("ghost_spec", "md")))
    edge = lambda src, etype, dst: g.edges.get((src, etype, dst), {"source": "", "attrs": {}, "where": ""})
    node = lambda nid: g.nodes.get(nid, {"line": 0, "attrs": {}})
    line = lambda text, piece: next(i for i, row in enumerate(text.splitlines(), 1) if piece in row)
    run.case("D1 python: a function is a symbol with its first and last line", node("sym:%s::launch" % tool)["line"] == line(TOOL, "def launch():")
             and node("sym:%s::launch" % tool)["attrs"].get("end_line") == line(TOOL, "importlib.import_module"), str(node("sym:%s::launch" % tool)))
    run.case("D2 python: an import of a module in the same folder by its bare name is a mechanical edge, with how it resolved",
             edge("file:" + tool, "imports", "file:" + helper)["attrs"].get("resolution") == "sibling", str(edge("file:" + tool, "imports", "file:" + helper)))
    call = edge("sym:%s::Kit.use" % helper, "calls", "sym:%s::help" % helper)
    run.case("D2 python: a call the program resolves is a mechanical edge, with how it resolved", call["source"] == "mech" and call["attrs"].get("resolution") == "exact", str(call))
    ping = node("sym:%s::ping" % ui)
    run.case("D1 typescript: an exported function is a symbol, marked as found by regular expression", ping["attrs"].get("extractor") == "regex" and ping["line"] == 2, str(ping))
    run.case("D2 typescript: a relative import is an edge to the file it names", edge("file:" + ui, "imports", "file:" + ghost("ghost_lib", "ts"))["attrs"].get("resolution") == "relative")
    run.case("D1 markdown: a numbered heading has its number as anchor and knows its parent, another heading its slug",
             node("sec:%s#2.1" % spec)["attrs"].get("parent") == "2" and "sec:%s#ghost-spec" % spec in g.nodes, str(node("sec:%s#2.1" % spec)))
    cited = edge("file:" + tool, "implements", "sec:%s#2.1" % spec)
    run.case("D4 a section cited after the name of its document is an implements edge", cited["source"] == "mech" and cited["attrs"].get("resolution") == "named"
             and cited["where"] == "%s:%d" % (tool, line(TOOL, "@SPEC@")), str(cited))
    lost = [(p, n, why) for p, _line, n, why, _context in g.notes["cites_unresolved"] if p == tool]
    run.case("D4 a citation of a section that is not there is listed and is no edge", [(p, n) for p, n, _why in lost] == [(tool, "§9")], str(lost))
    named = edge("sec:%s#1" % spec, "refers_to", "file:" + tool)
    run.case("D4 a path named in a text is a refers_to edge from the section around it", named["source"] == "mech" and named["attrs"].get("resolution") == "path", str(named))
    stale = [(p, at) for p, at, t in g.notes["stale_mentions"] if t == ghost("ghost_nowhere", "dat")]
    run.case("D4 a path that does not exist is listed as a stale mention at each place", stale == [(spec, line(SPEC, "which is no file")), (spec, line(SPEC, "as well"))], str(stale))
    pair = edge("file:" + PAIR[0], "translates", "file:" + PAIR[1])
    run.case("D4 <name>_spec.md and <name>_spec.zh.md are master and translation by the naming convention",
             pair["source"] == "mech" and pair["attrs"].get("rule", "").startswith("<name>_spec.md"), str(pair))


def accounting(g: sg_base.Graph, cands):
    """{list: key} of the candidates that open once the rows that account for them are taken out of a copy of the graph."""
    opened = {}
    for c in cands:
        clone = copy.copy(g)
        clone.edges = dict(g.edges)
        for _turn in range(20):
            by = sg_cand.accounted(clone, sg_cand.Index(clone), c)
            if not by:
                opened[c["list"]] = c["key"]
                break
            m = sg_curated.SIGN.match(by)
            gone = [(m.group(1), m.group(2), m.group(3))] if m else [k for k in clone.edges if by in (k[0], k[2]) and clone.edges[k]["source"] != "mech"]
            for k in gone:
                clone.edges.pop(k, None)
    return opened


def scope_cases(run: Run, g: sg_base.Graph, walk: Walk):
    """The scope rule of the world: its node, its bindings, and what lies in the part it puts out of maintenance."""
    spec, rule = ghost("ghost_spec", "md"), "conv:scope.selftest"
    n = g.nodes.get(rule, {})
    run.case("S40 a rule of scope.csv is a mechanical conv node with state, since and the owner's words",
             n.get("source") == "mech" and n.get("attrs") == {"state": "not_maintained", "since": "2026-01-01"} and n.get("label", "").startswith("The self-test"), str(n)[:200])
    bound = sorted(dst for (src, etype, dst), e in g.edges.items() if src == rule and etype == "governs" and e["source"] == "mech"
                   and e["where"].startswith(sg_base.SCOPE_TABLE) and e["attrs"].get("text"))
    run.case("S40 a binding is a mechanical governs edge with its place and its text", len(bound) == 5, str(bound))
    named = dict(g.nodes, **{"conv:selftest-old": dict(g.nodes["conv:selftest-old"], attrs={"state": sg_scope.NOT_MAINTAINED})})
    off = sg_scope.unkept(named)
    run.case("S40 only a rule of the table puts a part out of maintenance, not a block's rule that names the state",
             rule in off and "conv:selftest-old" not in off, str(sorted(off)))
    parts = sg_out.Parts(g, walk)
    inside = {"the bound section": ["sec:%s#2" % spec], "a set in a bound folder": ["set:%smore/**" % HOME],
              "a line under a subsection of the bound section": parts.at(spec, SPEC.splitlines().index("It names %(home)sghost_missing.dat.") + 1)}
    for name, nodes_ in inside.items():
        run.case("S40 in the part out of maintenance: " + name, parts.bound(nodes_) == [rule], str(parts.bound(nodes_)))
    outside = {"a section beside the bound one": ["sec:%s#1" % spec], "a file of the same folder": ["file:" + ghost("ghost_tool", "py")]}
    for name, nodes_ in outside.items():
        run.case("S40 not in it: " + name, not parts.bound(nodes_), str(parts.bound(nodes_)))
    table = "\n".join(sg_out.scope(g, parts))
    run.case("S40 STATUS lists the rule with its bindings", "| %s | not_maintained | 2026-01-01 | 5 |" % rule in table, table[:300])
    act, _, apart = "\n".join(sg_out.defects(g, parts)).partition("### In parts the owner no longer maintains")
    act, apart = [row for row in act.splitlines() if row.startswith("- ")], apart.splitlines()
    line = lambda where: SPEC.splitlines().index(where) + 1
    kept, dropped = "%s:%d" % (spec, line("It names %(home)sghost_nowhere.dat, which is no file.")), "%s:%d" % (spec, line("It names %(home)sghost_nowhere.dat as well."))
    run.case("S40 STATUS: a defect in a maintained part is to act on", any("`%s`" % kept in row for row in act) and not any("`%s`" % kept in row for row in apart))
    for name, item in (("a stale mention in the bound section", "`%s`" % dropped), ("an explained mention whose every site is bound", "ghost_missing.dat"),
                       ("a bound key without a reader", "`env:SELFTEST_UNREAD`"), ("a bound route no server declares", "`api:POST /api/selftest/gone`")):
        run.case("S40 STATUS lists apart, with the rule: " + name, any(item in row and rule in row for row in apart) and not any(item in row for row in act), item)


def defect_cases(run: Run, g: sg_base.Graph, walk: Walk):
    """The lists of "Defects the graph shows" that charter amendment 3 changed (S56, S65, S71)."""
    helper, cite, spec = ghost("ghost_helper", "py"), ghost("ghost_cite", "py"), ghost("ghost_spec", "md")
    idle, child = ({row[0]: row[2] for row, _sites in rows} for rows in sg_out.env_keys(g))
    run.case("S56 a key the code sets and nothing reads is listed apart from a key nothing reads or sets",
             child.get("env:SELFTEST_CHILD", "").startswith("set by file:") and "env:SELFTEST_CHILD" not in idle and "env:SELFTEST_IDLE" in idle
             and "env:SELFTEST_IDLE" not in child, "idle %s, set %s" % (sorted(idle), sorted(child)))
    run.case("S56 a key with a reader is in neither list", not {"env:SELFTEST_KEY", "env:SELFTEST_SET"} & (set(idle) | set(child)))
    meant = {k[2]: v for k, v in sg_out.cites_explained(g).items() if k[0] == cite}
    lost = sorted(n for p, _line, n, _why, _context in g.notes["cites_unresolved"] if p == cite)
    run.case("S65 a citation the program cannot resolve is explained by a specifies edge from the section meant, with the citing line as evidence",
             lost[:2] == ["§1", "§2.1"] and meant == {"§1": edge_name("sec:%s#1" % spec, "specifies", "file:" + cite)}, "%s %s" % (lost, meant))
    text = "\n".join(sg_out.defects(g, sg_out.Parts(g, walk)))
    part = lambda title: text.split("### " + title, 1)[1].split("\n### ", 1)[0] if "### " + title in text else ""
    run.case("S65 STATUS lists the explained citation apart from the one that does not resolve",
             "`%s` · 2 · §1 · explained by" % cite in part("Section citations the program cannot resolve, explained")
             and "`%s` · 3 · §2.1" % cite in part("Section citations that do not resolve") and "· §1 ·" not in part("Section citations that do not resolve"))
    open_ = part("Section citations that do not resolve")
    run.case("S117 a citation naming no spec, explained in dismissed.jsonl by the key file:line:§n, is listed apart as explained, once for the two on its line",
             "`cite:%s:4:§55` · sysgraph/blocks/T/dismissed.jsonl" % cite in part("Section citations that name no spec, explained") and "· 4 ·" not in open_,
             part("Section citations that name no spec, explained")[:300])
    run.case("S117 an open citation naming no spec shows its key, also for the next item of its list; one that may mean a spec asks for a specifies edge",
             "`%s` · 5 · §7" % cite in open_ and "key `cite:%s:5:§8`" % cite in open_ and "§2.1 · the file names no spec · " in open_
             and "explain with a `specifies` edge" in open_.split("· 3 · §2.1", 1)[1].split("\n", 1)[0], open_[:600])
    dead = part("Functions and methods that nothing calls")
    run.case("S71 STATUS lists among the defects what was dismissed with a reason that begins dead:, and nothing else",
             "`sym:%s::unused`" % helper in dead and "hook" not in dead and "Kit.use" not in dead, dead[:300])


def map_cases(run: Run, g: sg_base.Graph, s, folder):
    """MAP.md (sysgraph/sysgraph_spec.md §3.4): written beside STATUS.md, at most LIMIT lines, the longest list shortened first; the
    invocations of its question table stand in both languages of the spec."""
    lines = (folder / "MAP.md").read_text(encoding="utf-8").splitlines() if (folder / "MAP.md").is_file() else []
    run.case("G10 MAP.md is written beside STATUS.md, within its limit, with one row per question type",
             0 < len(lines) <= sg_map.LIMIT and sum(row.startswith("| ") and "` |" in row for row in lines) >= len(sg_map.QUESTIONS), "%d lines" % len(lines))
    many = copy.copy(g)
    many.nodes = dict(g.nodes, **{"api:GET /selftest/many/%d" % k: dict(g.nodes["api:GET /selftest/declared"], id="api:GET /selftest/many/%d" % k)
                                  for k in range(3 * sg_map.LIMIT)})
    text = sg_map.atlas(many, s)
    run.case("G10 MAP.md stays within its limit: the longest list is shortened and says how many more",
             len(text.splitlines()) <= sg_map.LIMIT and re.search(r"- \.\.\. \d+ more: `query.py neighbors <api id>`", text) is not None, "%d lines" % len(text.splitlines()))
    shared = copy.copy(g)
    shared.nodes = dict(g.nodes, **{"ext:selftest-shared": dict(g.nodes["api:GET /selftest/declared"], id="ext:selftest-shared", kind="ext",
                                                                block="L+W", source="curated")})
    count = lambda graph: {r.split(" | ")[0][2:]: int(r.split(" | ")[4]) for r in sg_map.blocks(graph)[0][2]}
    before, after = count(g), count(shared)
    run.case("AS-R1-04 MAP.md: a node several blocks declare counts as a curated node of each",
             all(after[b] == before[b] + (b in ("L", "W")) for b in before), "%s -> %s" % (before, after))
    for name in ("sysgraph_spec.md", "sysgraph_spec.zh.md"):
        path = HERE.parent / name
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        lost = [piece for _q, inv, _w in sg_map.QUESTIONS for piece in inv.split(", then ")
                if "`%s`" % piece not in text and "`%s`" % piece.replace("|", "\\|") not in text]
        run.case("S13 every invocation of the question table of MAP.md stands in %s" % name, bool(text) and not lost, str(lost))


def query_cases(run: Run, w: World, g: sg_base.Graph, folder):
    """The snapshot of the world, read by query.py: brief, the flow walks, the carry walk, impact."""
    texts = sg_out.tables(g)
    s = sg_out.summary(g, texts)
    sg_out.write(texts, sg_out.status(g, s), folder, sg_map.atlas(g, s))
    map_cases(run, g, s, folder)
    spec, tool, helper = ghost("ghost_spec", "md"), "file:" + ghost("ghost_tool", "py"), ghost("ghost_helper", "py")
    with w.pointed():
        snap = query.Snapshot(folder)
        ask = lambda command, *args, **flags: asked(snap, command, *args, **dict({"all": True}, **flags))
        first = lambda nid: "\n".join(ask("brief", nid).splitlines()[:3])
        for name, nid, part in (("a bound node", "sec:%s#2" % spec, "bound on this node"), ("a subsection of a bound section", "sec:%s#2.1" % spec, "which holds it"),
                                ("a set in a bound folder", "set:%smore/**" % HOME, "dir:%smore/, which holds it" % HOME)):
            run.case("S40 brief says first that it is not maintained: " + name, "NOT MAINTAINED since 2026-01-01, rule conv:scope.selftest: The self-test" in first(nid)
                     and part in first(nid), first(nid)[:300])
        text = ask("brief", tool)
        run.case("S40 brief of a maintained file says nothing of the kind", "NOT MAINTAINED" not in text.splitlines()[0] and "NOT MAINTAINED since" not in text)
        run.case("S40 a house rule that is bound is shown as no longer in force", "NO LONGER IN FORCE (conv:scope.selftest): conv:selftest-old --governs--> dir:" + HOME in text, text[:400])
        run.case("S41 flow walk along flows_to and runs", "flow walk of 2 steps" in ask("path", "flow:selftest.a", "agent:selftest", flow=True))
        run.case("S41 the prompt flows into the agent", "flow walk of 1 steps" in ask("path", "file:" + spec, "agent:selftest", flow=True))
        run.case("S41 and the agent not into its prompt", "no flow walk" in ask("path", "agent:selftest", "file:" + spec, flow=True))
        amended_queries(run, ask, spec, tool, helper)
        cut_queries(run, snap, g, folder)
        producer_queries(run, snap, ask, tool, helper)
        closing_queries(run, snap, ask, tool, helper)
        named_cases(run, snap, ask)
        run.case("S42 a change of the prompt is carried to the agent", "is carried to agent:selftest in 1 steps" in ask("path", "file:" + spec, "agent:selftest", carry=True))
        run.case("S42 stations: a path through three nodes is printed leg by leg", ask("path", "flow:selftest.a", "flow:selftest.b", "agent:selftest", flow=True).count("flow walk of 1 steps") == 2)
        text = ask("impact", "file:" + helper)
        run.case("impact: a change of a module is carried to its importer and has its test run", "layer 1:" in text and tool in text.split("layer 1:")[1]
                 and re.search(r"tests\s+file:" + re.escape(ghost("ghost_check", "py")), text), text[:400])
        text = ask("impact", "sym:%s::help" % helper)
        run.case("S44 a test bound to a file is listed for a symbol inside it, the line naming the file", "which contains sym:%s::help" % helper in text, text[:400])
        run.case("S47 brief shows a pattern inside its directory", "inside: dir:%s <" % HOME in ask("brief", "pat:%sout/<id>.dat" % HOME))
        runs, failed = smoke(snap)
        run.case("smoke: %d runs of the eight commands of query.py on a seeded sample of nodes of every kind, none raises" % runs, not failed, "; ".join(failed)[:400])


def cut_queries(run: Run, snap: query.Snapshot, g: sg_base.Graph, folder):
    """query.py cut: a stale signature is owed again, with the edge's present sig; a snapshot older than the blocks'
    sources says so on stderr, and only there, so that the --jsonl rows stay clean. query.py candidates: the same note
    (query.stale_note), pointing to build.py --check --candidates."""
    name = edge_name("file:" + ghost("ghost_tool", "py"), "writes", "file:%sfar.dat" % FAR)
    now = next((c["sig"] for c in g.cut if c["edge"] == name), "")

    def told(command="cut", **flags):
        err = io.StringIO()
        out = asked(snap, command, block="W", err=err, **flags)
        return out, err.getvalue()
    out, err = told()
    line = next((x for x in out.splitlines() if "sig=%s " % now in x), "")
    run.case("cut lists a signature given before the edge changed as owed by its signer, with the present sig and 'sign anew'",
             bool(now) and "sign anew" in line and not err, out[:400] + err[:200])
    rows = [json.loads(x) for x in told(jsonl=True)[0].splitlines()]
    run.case("cut --jsonl gives the row to sign anew for a stale signature, with the present sig",
             {"edge": name, "sig": now, "verdict": "", "reason": ""} in rows, str(rows)[:400])
    made = folder / "cut.csv"
    then = made.stat()
    os.utime(made, (0, 0))                                   # the snapshot now predates every source of the blocks
    try:
        out, err = told()
        rows = told(jsonl=True)
    finally:
        os.utime(made, ns=(then.st_atime_ns, then.st_mtime_ns))
    run.case("cut on a snapshot older than a source of the blocks names it on stderr and points to build.py --check --cut",
             err.startswith("note: ") and "build.py --check --block W --cut" in err and "sysgraph/blocks/" not in out, err[:300])
    run.case("cut --jsonl on such a snapshot keeps stdout to the rows", all(x.startswith("{") for x in rows[0].splitlines()) and rows[1].startswith("note: "),
             rows[0][:200] + rows[1][:200])
    made = folder / "candidates.csv"
    then = made.stat()
    os.utime(made, (0, 0))                                   # the snapshot's candidate list predates every source
    try:
        out, err = told("candidates", open=True)
    finally:
        os.utime(made, ns=(then.st_atime_ns, then.st_mtime_ns))
    run.case("candidates on a snapshot older than a source names it on stderr and points to build.py --check --candidates; stdout is the list",
             err.startswith("note: ") and "candidates opened or settled" in err and "build.py --check --block W --candidates" in err
             and re.match(r"\d+ candidates: ", out) is not None, err[:300] + out[:200])


def amended_queries(run: Run, ask, spec, tool, helper):
    """What query.py prints since charter amendment 3 (S53, S55, S58, S60, S65) and ruling S83."""
    kit, data, mcptool = "sym:%s::Kit" % helper, "file:" + ghost("ghost_data", "json"), "mcptool:%s::ghost_tool" % tool[5:]
    text = ask("brief", mcptool)
    run.case("S53 brief of a tool lists the code that calls it by its name", "used by (the agents given the server, the code that calls the tool by its name) (1):" in text
             and "%s.use --uses--> %s" % (kit, mcptool) in text, text[:400])
    text = ask("path", kit + ".use", "sym:%s::ghost_tool" % tool[5:], flow=True)
    run.case("S53 a flow walk passes from the caller to the tool and on to the code behind it", "flow walk of 2 steps" in text and "->  %s " % mcptool in text
             and "--exposes--> " + mcptool in text, text[:400])
    text = ask("impact", data)
    run.case("S55 impact names a class that holds the data with the number of its methods", "%s [T] and its 2 methods" % kit in text and "(the class holds the data for them)" in text
             and "\n      %s.use\n" % kit in text, text[:600])
    text = ask("brief", kit + ".use")
    run.case("S55 brief of a method shows what its class holds for it", "%s --reads--> %s" % (kit, data) in text and query.HOLDS % kit in text, text[:600])
    run.case("S55 brief of the data says that the edge at the class stands for its methods", "the edge stands for its 2 methods" in ask("brief", data))
    text = ask("path", data, kit + ".use", carry=True)
    run.case("S55 a carry walk passes from the class into its method, the step printed as such", "in 1 steps" in text and "%s, the class that holds the data for it --reads--> %s" % (kit, data) in text, text[:400])
    text = ask("path", data, kit + ".use", flow=True)
    run.case("S55 and so does a flow walk", "flow walk of 1 steps" in text and "the edge reaches %s, the class that holds the data for %s.use" % (kit, kit) in text, text[:400])
    text = ask("neighbors", tool, type="mirrors")
    run.case("S58 a mirrors line prints the attribute what", "--mirrors--> file:%s  @" % helper in text and "what: the names of the commands" in text and '{"what"' not in text, text[:400])
    run.case("S58 or else the note, and says so when neither is there", "what: the keys of the data file" in ask("neighbors", "file:" + helper, type="mirrors")
             and "what: not said" in text, text[:400])
    cut = query.mirrored({"type": "mirrors", "attrs": "", "status": "verified", "note": "n" * (query.NOTE_SHOWN + 50)})
    run.case("S58 a long note is cut, and the line says how much of it is shown",
             "n" * query.NOTE_SHOWN + " ... (the first %d of %d characters" % (query.NOTE_SHOWN, query.NOTE_SHOWN + 50) in cut, cut[-120:])
    none = (ask("path", "agent:selftest", "file:" + spec, flow=True), ask("path", "agent:selftest", "file:" + spec, carry=True),
            ask("path", "conv:selftest-alone", tool), ask("impact", "conv:selftest-alone"))
    run.case("S60 a negative answer is the graph's", none[0].startswith("the graph has no flow walk from agent:selftest to file:" + spec)
             and none[1].startswith("the graph has no carry walk from agent:selftest to file:" + spec) and none[2].startswith("the graph has no path from conv:selftest-alone")
             and "the graph has no edge that carries a change of conv:selftest-alone" in none[3] and "is not carried" not in "".join(none), " | ".join(x[:80] for x in none))
    text = ask("brief", tool)
    run.case("S65 brief marks an edge whose other end is not maintained", "OTHER END NOT MAINTAINED (scope.selftest): %s --implements--> sec:%s#2.1" % (tool, spec) in text
             and "OTHER END NOT MAINTAINED (scope.selftest): %s --imports-->" % tool not in text, text[:400])
    states, req = "  state of this part: done; of the requirement itself: partial", "req:%s#selftest" % spec
    run.case("S83 a realised_by line names the state of the part and the state of the requirement, in the brief of either end",
             all("%s --realised_by--> %s  @" % (req, tool) in t and states in t and '{"state"' not in listed(t, "re") for t in (text, ask("brief", req))), listed(text, "requirements")[:300])


def listed(text, title):
    """The lines of the list of a brief whose heading begins with the title, or ''."""
    return text.split("\n" + title, 1)[1].split("\n\n", 1)[0] if "\n" + title in text else ""


def producer_queries(run: Run, snap: query.Snapshot, ask, tool, helper):
    """S78 in what query.py prints: the folder work/ has a generator (the tool file) and a writer (launch); inside it
    <id>.dat has a generator of its own, <id>.log a writer of its own, <name>.tmp neither."""
    work, launch = "pat:%swork/" % HOME, "sym:%s::launch" % tool[5:]
    dat, log, tmp = work + "<id>.dat", work + "<id>.log", work + "<name>.tmp"
    gen, wri = "%s --generates--> %s " % (tool, work), "%s --writes--> %s " % (launch, work)
    text = ask("brief", dat)
    run.case("S78 brief of a node with a producer of its own lists the producers of the folder around it apart, never among its own",
             "(1):" in listed(text, "generated by") and "file:%s --generates--> %s" % (helper, dat) in listed(text, "generated by") and not listed(text, "written by")
             and gen in listed(text, query.AROUND) and wri in listed(text, query.AROUND) and query.BY_O2 not in text, text[:600])
    text = ask("brief", tmp)
    run.case("S78 a node without a producer of its own has those of the nearest folder, the line naming the folder",
             gen in listed(text, "generated by") and wri in listed(text, "written by") and "[through %s]" % work in listed(text, "written by")
             and query.AROUND not in text, text[:600])
    text = ask("brief", log)
    run.case("S78 O2: a node with a writer of its own and no generator has the generator of the nearest folder that has one, and the line says so",
             not listed(text, "generated by") and "%s --writes--> %s" % (launch, log) in listed(text, "written by") and work + " " not in listed(text, "written by")
             and gen in listed(text, query.AROUND) and query.BY_O2 in listed(text, query.AROUND), text[:600])
    run.case("S78 the folder keeps its own producers", gen in listed(ask("brief", work), "generated by") and wri in listed(ask("brief", work), "written by"))
    text, seen = ask("impact", launch), snap.walk.layers(launch)
    line = next((x for x in text.splitlines() if x.startswith("  " + work + " ")), "")
    run.case("S78 impact names the folder with the number of nodes inside that its edge does not stand for",
             "the code acts on it as a whole or writes files in it for which the folder stands; the edge stands for 1 of the 3 nodes inside; "
             "the other 2 have producers of their own" in line, line[:400])
    run.case("S78 the walk enters the node the edge stands for through the folder, and no node with a producer of its own",
             seen.get(tmp, ())[:1] == (1,) and seen[tmp][4] == work and seen.get(log, ())[4:] == ("",) and seen.get(dat, (0, 0, 0, 0, ""))[4] != work, str(seen.get(dat))[:300])
    text = ask("path", tool, dat, carry=True)
    run.case("S78 the generator of a folder reaches a node with a generator of its own only through that generator", "in 2 steps" in text and "file:" + helper in text, text[:400])


def under(text, start):
    """The line of a brief below the first line that begins with `start`, or ''."""
    rows = text.splitlines()
    at = next((i for i, row in enumerate(rows) if row.startswith(start)), len(rows))
    return rows[at + 1].strip() if at + 1 < len(rows) else ""


def closing_queries(run: Run, snap: query.Snapshot, ask, tool, helper):
    """What query.py prints since the rulings that closed step 2b: the heading of the folder producers (S84), the
    commands of a generating file (S94), the place of an edge from a symbol (S97)."""
    twice, plain, table = ghost("ghost_twice", "py"), "file:" + ghost("ghost_plain", "dat"), "table:" + ghost("ghost_t1", "csv")
    made = ask("brief", "pat:%swork/<id>.dat" % HOME)
    run.case("S84 the heading of the folder producers says that each acts on its folder as a whole or writes other files in it",
             "\nproducers of the folders around it, nearest folder first (each acts on its folder as a whole or writes other files in it; "
             "none is among the node's own generators and writers) (" in made, made[:600])
    gen = lambda text, src: under(text, "  %s --generates--> " % src)
    several = "commands of the generating file (the edge does not say which of them write it; %%s): cmd:%s check, cmd:%s run" % (twice, twice)
    text = ask("brief", table)
    run.case("S94 the one command of a generating file is named as the command that runs it", gen(text, tool) == "command that runs it: cmd:" + tool[5:], gen(text, tool))
    run.case("S94 of a generating file with two commands brief says that the edge does not say which of them write the node, and that the writers are below",
             gen(text, "file:" + twice) == several % "the writers are below" and "sym:%s::late --writes--> %s " % (twice, table) in listed(text, "written by"), gen(text, "file:" + twice))
    text = ask("brief", plain)
    run.case("S94 where the graph names no writer of the node, the line says that", gen(text, "file:" + twice) == several % "the graph names no writer of it"
             and not listed(text, "written by"), gen(text, "file:" + twice))
    run.case("S94 a generating file without a command says that none is recorded", gen(made, "file:" + helper) == "command that runs it: none recorded (the file exposes no command)",
             gen(made, "file:" + helper))
    stands = lambda path, text, piece: ["%s:%d" % (path, i) for i, row in enumerate(text.splitlines(), 1) if piece in row]
    hits, far = stands(twice, TWICE, SAME), stands(ghost("ghost_spec", "md"), SPEC % {"home": HOME}, ELSEWHERE)
    edge = lambda src, etype: next((e for e in snap.out[src] if e["type"] == etype), {"where": "", "ev": ""})
    place = lambda src, etype="depends_on": (edge(src, etype)["where"], query.place_of(edge(src, etype)) if edge(src, etype)["ev"] else "")
    late = "sym:%s::late" % twice
    run.case("S97 the place of an edge from a symbol is the hit of its first quote inside the symbol's own lines, not the first hit in the file",
             len(hits) == 3 and place(late) == (hits[1], hits[1]), "%s, the quote stands at %s" % (place(late), hits))
    run.case("S97 a first hit that lies inside the symbol stays the place", place("sym:%s::early" % twice) == (hits[0], hits[0]), str(place("sym:%s::early" % twice)))
    run.case("S97 an edge from a symbol whose lines do not hold the quote, and an edge from the file, keep the first hit in the file",
             place("sym:%s::apart" % twice) == (hits[0], hits[0]) and place("file:" + twice) == (hits[0], hits[0]), "%s %s" % (place("sym:%s::apart" % twice), place("file:" + twice)))
    own = range(int(snap.nodes[late]["line"]), query.attrs_of(snap.nodes[late])["end_line"] + 1)
    run.case("S97 a quote in another file is not measured against the lines of the symbol: the first hit there stays the place",
             [int(x.rsplit(":", 1)[1]) in own for x in far] == [False, True] and place(late, "invokes") == (far[0], far[0]), "%s, the quote stands at %s" % (place(late, "invokes"), far))
    found = lambda lines, **attrs: sg_curated.own_line({"kind": "sym", "path": "p", "line": 4, "attrs": attrs}, "p", lines)
    run.case("S97 a symbol the program knows no end of has its first line only", (found([2, 4, 6]), found([2, 6]), found([2, 6], end_line=6)) == (4, 0, 6))


def named_cases(run: Run, snap: query.Snapshot, ask):
    """The four cases ruling S78 names, on the rows of blocks W, L, R and A. When a block has changed the rows a case
    rests on, the case is passed over and says so (producer_queries tries the same on rows the test controls). The
    fourth named the walk from `State.evaluate`, whose edge onto the products folder ruling S84 took away: it is
    tried from every producer the folder has."""
    def has(src, etype, dst):
        return any(e["type"] == etype and e["dst"] == dst for e in snap.out.get(src, ()))
    walk, gone = snap.walk, "the sources no longer hold the rows it names"
    case, chat, delete = "pat:cases/<case>/", "pat:cases/<case>/chat.json", "sym:apps/api/server.py::delete_case"
    name = "S78 (W's rows) brief of chat.json shows delete_case under the folders around it and not among its writers"
    if has(delete, "writes", case) and chat in walk.made and case in walk.up(chat):
        text = ask("brief", chat)
        run.case(name, "%s --writes--> %s " % (delete, case) in listed(text, query.AROUND) and delete not in listed(text, "written by"), text[:600])
    else:
        run.skip(name, gone)
    name = "S78 (W's rows) impact of delete_case names the case folder with the count and enters no node that has producers of its own"
    between = lambda m: [m] + walk.up(m)[:walk.up(m).index(case)]              # the node and the folders between it and the case folder
    left = [m for m in walk.members(case) if any(c in walk.made for c in between(m))] if case in snap.nodes else []
    if has(delete, "writes", case) and left:
        line = next((x for x in ask("impact", delete).splitlines() if x.startswith("  " + case + " ")), "")
        entered = [x for x, row in walk.layers(delete).items() if row[4] == case and row[1]["type"] in query.PRODUCING]
        run.case(name, "the other %d have producers of their own" % len(left) in line and not [x for x in entered if x in walk.made], line[:400])
    else:
        run.skip(name, gone)
    folder, update = "dir:database/tools/", "sym:database/tools/pull.py::update"
    plain = [m for m in walk.members(folder, walk.made)] if folder in snap.nodes else []
    name = "S78 (L's rows) a file of database/tools/ is still reached from pull.py::update"
    if has(update, "writes", folder) and plain:
        seen = walk.layers(update)
        run.case(name, all(seen.get(m, (0,))[0] == 1 and seen[m][4] == folder for m in plain), "%d members; not reached: %s" % (len(plain), [m for m in plain if m not in seen][:3]))
    else:
        run.skip(name, gone)
    products = "pat:cases/<case>/intake/products/<run>/"
    records, onto = products + "index/records.sqlite", [e for e in snap.inc[products] if e["type"] in query.PRODUCING]
    name = "S78 (R's and A's rows) no walk from a producer of the products folder to the products index rests on its edge onto the folder"
    if onto and records in walk.made and products in walk.up(records):
        on_folder = lambda e, inside: e["dst"] == products and e["type"] in query.PRODUCING and inside == products
        carry = lambda src: [(h[1], h[4]) for h in (walk.trail(src, [records]) or ("", "", []))[2]]
        flow = lambda src: [(h[2], h[4]) for h in walk.flow_path(src, records) or []]
        resting = sorted({e["src"] for e in onto for hop in carry(e["src"]) + flow(e["src"]) if on_folder(*hop)})
        run.case("%s (%d producers)" % (name, len({e["src"] for e in onto})), not resting and all(records not in walk.within(products, e) for e in onto), str(resting)[:300])
    else:
        run.skip(name, gone)


def asked(snap: query.Snapshot, command, *args, err=None, **flags):
    """What one command of query.py prints for the snapshot; what it says on stderr goes into err, or nowhere."""
    a = argparse.Namespace(**dict(dict.fromkeys(("snapshot", "dims", "depth", "kinds", "type", "block", "source", "list")), up=False, flow=False, carry=False,
                                  incoming=False, outgoing=False, n=20, seed=0, what="edges", spread=False, open=False, jsonl=False, all=False), args=list(args))
    vars(a).update(flags)
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO() if err is None else err):
        getattr(query, command)(snap, a)
    return out.getvalue()


def smoke(snap: query.Snapshot, per_kind=2):
    """Every command in every form, on nodes drawn with a seed from each kind: (runs, the runs that raised)."""
    rnd, by_kind, calls = random.Random(7), collections.defaultdict(list), []
    for nid in sorted(snap.nodes):
        by_kind[snap.nodes[nid]["kind"]].append(nid)
    sample = [nid for kind in sorted(by_kind) for nid in rnd.sample(by_kind[kind], min(per_kind, len(by_kind[kind])))]
    for nid in sample:
        other = rnd.choice(sample)
        calls += [("brief", [nid], {}), ("brief", [nid], {"all": True}), ("neighbors", [nid], {}), ("impact", [nid], {}), ("impact", [nid], {"up": True}),
                  ("impact", [nid], {"all": True}), ("impact", [nid], {"dims": "D2,D3"}), ("impact", [nid], {"kinds": "env,ext"}),
                  ("impact", [nid], {"depth": 1, "up": True, "all": True}), ("path", [nid, other], {}), ("path", [nid, other], {"flow": True}),
                  ("path", [nid, other], {"carry": True}), ("path", [nid, other, nid], {"dims": "D2,D6"})]
    for b in sg_base.BLOCK_IDS:
        calls += [("cut", [], {"block": b}), ("cut", [], {"block": b, "jsonl": True}), ("candidates", [], {"block": b, "open": True})]
        calls += [("sample", [], {"block": b, "what": what, "n": 10, "seed": 3, "spread": True}) for what in ("edges", "roles", "dismissals")]
    failed = []
    for command, args, flags in calls + [("stats", [], {})]:
        try:
            asked(snap, command, *args, **flags)
        except Exception as ex:                              # any failure of a command is the finding
            failed.append("%s %s %s: %s: %s" % (command, " ".join(args), flags, type(ex).__name__, ex))
    return len(calls) + 1, failed


# ---------------------------------------------------------------- cases without a build
def tiny(schema: sg_base.Schema, edge, **kinds):
    """A walk over one edge between nodes of the given kinds (name=kind)."""
    src, etype, dst = edge
    return Walk(schema, {"%s:%s" % (kind, name): kind for name, kind in kinds.items()}, [{"src": src, "type": etype, "dst": dst}])


def schema_with(scratch, name, change):
    """The schema read from a copy of the real tables in which edge_types.csv is changed by `change(text)`."""
    folder = scratch / name
    shutil.copytree(REAL_SCHEMA, folder)
    path = folder / "edge_types.csv"
    path.write_text(change(path.read_text(encoding="utf-8-sig")), encoding="utf-8", newline="\n")
    sg_base.SCHEMA = folder
    try:
        return sg_base.Schema()
    finally:
        sg_base.SCHEMA = REAL_SCHEMA


def retype(etype, column, value):
    """A change of one cell of edge_types.csv."""
    def change(text):
        rows = list(csv.reader(io.StringIO(text)))
        at = rows[0].index(column)
        buf = io.StringIO()
        csv.writer(buf, lineterminator="\n").writerows([r[:at] + [value] + r[at + 1:] if r and r[0] == etype else r for r in rows])
        return buf.getvalue()
    return change


def walk_cases(run: Run, scratch):
    """What carries, notifies and flows is the word of the schema: the same edge under the real table and a changed one."""
    real = sg_base.Schema()
    flows = ("flow:a", "flows_to", "flow:b")
    run.case("S41 flows_to is a step from src to dst", tiny(real, flows, a="flow", b="flow").flow_path("flow:a", "flow:b") is not None
             and tiny(real, flows, a="flow", b="flow").flow_path("flow:b", "flow:a") is None)
    none = schema_with(scratch, "flow-none", retype("flows_to", "flow", "none"))
    run.case("S41 with flow none the same edge is no step", tiny(none, flows, a="flow", b="flow").flow_path("flow:a", "flow:b") is None)
    back = schema_with(scratch, "flow-back", retype("flows_to", "flow", "dst>src"))
    run.case("S41 with flow dst>src the step goes the other way", tiny(back, flows, a="flow", b="flow").flow_path("flow:b", "flow:a") is not None)
    turned = schema_with(scratch, "flow-dim", retype("flows_to", "dim", "D3"))
    run.case("S41 the dimension decides nothing about flow", tiny(turned, flows, a="flow", b="flow").flow_path("flow:a", "flow:b") is not None)
    calls = ("sym:a", "calls", "sym:b")
    run.case("impact: a changed callee is carried to its caller", "sym:a" in tiny(real, calls, a="sym", b="sym").layers("sym:b"))
    mute = schema_with(scratch, "calls-none", retype("calls", "impact", "none"))
    run.case("impact: with impact none nothing is carried", "sym:a" not in tiny(mute, calls, a="sym", b="sym").layers("sym:b"))
    tests = ("file:t", "tests", "file:x")
    run.case("notify: a test is told of a change of its target", "file:t" in tiny(real, tests, t="file", x="file").notified(["file:x"]))
    deaf = schema_with(scratch, "tests-none", retype("tests", "notify", "none"))
    run.case("notify: with notify none nobody is told", not tiny(deaf, tests, t="file", x="file").notified(["file:x"]))
    kinds = {"file:f": "file", "sym:s": "sym", "file:t": "file", "file:r": "file", "dir:d": "dir", "file:m": "file", "file:y": "file"}
    rows = [dict(zip(("src", "type", "dst"), e)) for e in (("file:f", "contains", "sym:s"), ("file:t", "tests", "file:f"), ("file:r", "reads", "file:f"),
                                                             ("dir:d", "contains", "file:m"), ("file:y", "reads", "dir:d"))]
    walk = Walk(real, kinds, rows)
    run.case("S44 a notifying edge bound to a file reaches a symbol inside it", [via for _e, _n, via in walk.notified(["sym:s"]).get("file:t", [])] == ["file:f"])
    run.case("S44 a carrying edge bound to a file is not passed down to the symbol", "file:r" not in walk.layers("sym:s"))
    run.case("an edge that ends on a directory applies to the files inside it", "file:y" in walk.layers("file:m"))
    container_cases(run, real)
    mirror_cases(run, real)


def walk_of(schema: sg_base.Schema, kinds, *edges):
    """A walk over the given edges between nodes whose kind is the prefix of their id, or the kind stated."""
    names = {n for e in edges for n in (e[0], e[2])}
    return Walk(schema, dict({n: n.split(":", 1)[0] for n in names}, **kinds), [dict(zip(("src", "type", "dst"), e)) for e in edges])


def container_cases(run: Run, real: sg_base.Schema):
    """Charter amendment 3 on four small graphs: a tool called by its name (S53), the nearest producer (S78), a class
    that holds data (S55), a code file reached as code (S59)."""
    def reach(walk: Walk, n, up=False):
        return set(walk.layers(n, up)) - {n}
    walk = walk_of(real, {}, ("sym:a::caller", "uses", "mcptool:s::t"), ("sym:s::impl", "exposes", "mcptool:s::t"))
    hops = walk.flow_path("sym:a::caller", "sym:s::impl") or []
    run.case("S53 uses is a flow step from the caller to the tool, exposes one from the tool to the code behind it", [h[1] for h in hops] == ["mcptool:s::t", "sym:s::impl"]
             and walk.flow_path("sym:s::impl", "sym:a::caller") is None, str(hops)[:300])
    run.case("S53 a change of the code behind a tool is carried to the code that calls the tool", reach(walk, "sym:s::impl") == {"mcptool:s::t", "sym:a::caller"})
    walk = walk_of(real, {}, ("dir:d/", "contains", "file:d/a"), ("sym:s::first", "writes", "file:d/a"), ("sym:s::second", "writes", "dir:d/"),
                   ("file:cfg", "configures", "sym:s::first"), ("file:cfg", "configures", "sym:s::second"))
    hops, chain = walk.flow_path("file:cfg", "dir:d/") or [], walk.trail("file:cfg", ["dir:d/", "file:d/a"]) or ("", "", [])
    run.case("among walks of one length the one that ends on the node asked for is taken, not one that ends inside it (flow and carry)",
             [h[1] for h in hops] == ["sym:s::second", "dir:d/"] and [h[0] for h in chain[2]] == ["sym:s::second", "dir:d/"], str(hops)[:300])
    walk = walk_of(real, {}, ("dir:d/", "contains", "file:d/a"), ("dir:d/", "contains", "file:d/b"), ("dir:d/", "contains", "file:d/e"), ("dir:d/", "contains", "dir:d/in/"),
                   ("dir:d/in/", "contains", "file:d/in/c"), ("file:g1", "generates", "dir:d/"), ("file:g2", "generates", "file:d/a"), ("file:g3", "writes", "dir:d/in/"),
                   ("file:w", "writes", "dir:d/"), ("file:x", "writes", "file:d/e"), ("file:r", "reads", "dir:d/"))
    found = {n: reach(walk, n) for n in ("file:g1", "file:w", "file:g2", "file:g3", "file:x")}
    run.case("S78 a generates edge on a folder stands only for a node inside that has no producing edge of its own, of either type, and lies in no folder between that has one",
             found["file:g1"] == {"dir:d/", "file:d/b", "file:r"}, str(sorted(found["file:g1"])))
    run.case("S78 and so does a writes edge on the folder", found["file:w"] == {"dir:d/", "file:d/b", "file:r"}, str(sorted(found["file:w"])))
    run.case("S78 the nearest producer is the node's: of a file with a generator, of a file with a writer, of the files in a folder that has one",
             found["file:g2"] == {"file:d/a", "file:r"} and found["file:x"] == {"file:d/e", "file:r"} and found["file:g3"] == {"dir:d/in/", "file:d/in/c", "file:r"}, str(found))
    run.case("S78 upstream the same: a node depends on its own producers, a node without one on those of the nearest folder",
             reach(walk, "file:d/a", True) == {"file:g2"} and reach(walk, "file:d/e", True) == {"file:x"} and reach(walk, "file:d/b", True) == {"file:g1", "file:w"}
             and reach(walk, "file:d/in/c", True) == {"file:g3"})
    run.case("S78 a reads edge on the folder passes down as before, to every node inside", all("file:r" in reach(walk, n) for n in ("file:d/a", "file:d/e", "file:d/in/c")))
    run.case("S78 the folder's edge counts the nodes inside it does not stand for", walk.unreached("dir:d/") == 4 and walk.unreached("dir:d/in/") == 0, str(walk.unreached("dir:d/")))
    walk = walk_of(real, {}, ("file:p", "contains", "sym:p::C"), ("sym:p::C", "contains", "sym:p::C.m"), ("file:p", "contains", "sym:p::f"), ("sym:p::C", "reads", "file:data"),
                   ("sym:p::C", "writes", "file:out"), ("sym:q::caller", "calls", "sym:p::C.m"), ("sym:q::user", "calls", "sym:p::C"))
    seen = walk.layers("file:data")
    run.case("S55 a reads edge at a class reaches its methods, and through them their callers", seen.get("sym:p::C.m", ())[:1] == (1,) and seen["sym:p::C.m"][4] == "sym:p::C"
             and seen.get("sym:q::caller", ())[:1] == (2,) and "sym:p::f" not in seen, str({k: v[0] for k, v in seen.items()}))
    run.case("S55 a writes edge at a class is an edge of its methods; an edge of another type at the class is not",
             "file:out" in reach(walk, "sym:p::C.m") and "sym:q::user" not in reach(walk, "sym:p::C.m") and "file:data" in reach(walk, "sym:p::C.m", True))
    walk = walk_of(real, {}, ("file:tool", "contains", "sym:tool::main"), ("sym:tool::main", "reads", "file:data"), ("file:tool", "calls", "sym:tool::main"),
                   ("sym:up::hash", "reads", "file:tool"), ("sym:up::hash", "writes", "ext:remote"), ("file:tool", "generates", "file:out"), ("file:gen", "writes", "file:tool"),
                   ("file:imp", "imports", "file:tool"))
    run.case("S59 a code file reached as code does not pass the change to the readers of its bytes; what it generates and what imports it are reached",
             reach(walk, "file:data") == {"sym:tool::main", "file:tool", "file:out", "file:imp"}, str(sorted(reach(walk, "file:data"))))
    run.case("S59 the readers of its bytes are reached when the file is the start, or was reached as data",
             {"sym:up::hash", "ext:remote"} <= reach(walk, "file:tool") and {"file:tool", "sym:up::hash", "ext:remote", "file:out", "file:imp"} <= reach(walk, "file:gen"))
    run.case("S59 upstream the same: what reads the bytes of a file depends on what writes them, not on what its code reads",
             reach(walk, "ext:remote", True) == {"sym:up::hash", "file:tool", "file:gen"} and {"file:tool", "sym:tool::main", "file:data", "file:gen"} <= reach(walk, "file:out", True),
             str(sorted(reach(walk, "ext:remote", True))))
    chain = walk.trail("file:gen", ["ext:remote"])
    run.case("S59 the chain of a carry walk is the one the walk took", chain is not None and chain[:2] == ("file:gen", "ext:remote") and [h[0] for h in chain[2]] == ["file:tool", "sym:up::hash", "ext:remote"]
             and walk.trail("file:data", ["ext:remote"]) is None, str(chain)[:300])
    arcs, _touched, parts = walk_of(real, {}, ("sym:a::f", "reads", "file:t"), ("file:t", "calls", "sym:a::f"), ("sym:a::g", "writes", "file:t")).components()
    run.case("S59 the core follows the same rule: a file that calls its reader is no cycle, a file its reader writes is", parts == [], str(parts))
    _arcs, _touched, parts = walk_of(real, {}, ("sym:a::f", "reads", "file:t"), ("sym:a::f", "writes", "file:t")).components()
    run.case("S59 a symbol that reads and writes a file is a component with it", parts == [["file:t", "sym:a::f"]], str(parts))


def mirror_cases(run: Run, real: sg_base.Schema):
    """The walk up is the mirror of the walk down. On seeded random graphs with folders, a class, generators and
    readers of bytes: b is in the layers of a exactly when a is in the upstream layers of b, for the nodes that
    contain nothing (the start of a walk stands for what is inside it). 120 graphs of 8 to 20 edges. Of five faults
    that forget the nearest producer on one side only, this case fails on three and container_cases on all five."""
    rnd, wrong, pairs = random.Random(11), [], 0
    frame = (("dir:d/", "contains", "dir:d/in/"), ("dir:d/", "contains", "file:d/a"), ("dir:d/", "contains", "file:d/b"), ("dir:d/in/", "contains", "file:d/in/c"),
             ("file:p", "contains", "sym:p::C"), ("sym:p::C", "contains", "sym:p::C.m"), ("sym:p::C", "contains", "sym:p::C.n"), ("file:q", "contains", "sym:q::f"))
    ids = sorted({n for e in frame for n in (e[0], e[2])} | {"file:x", "file:y", "ext:z"})
    for _round in range(120):
        more = [(src, rnd.choice(("reads", "writes", "generates", "calls", "imports", "serves", "invokes")), dst)
                for src, dst in (rnd.sample(ids, 2) for _k in range(rnd.randint(8, 20)))]
        walk = walk_of(real, {}, *frame, *more)
        leaves = [n for n in ids if not walk.children[n]]
        down, up = {n: set(walk.layers(n)) for n in leaves}, {n: set(walk.layers(n, True)) for n in leaves}
        wrong += [(a, b, more) for a in leaves for b in leaves if a != b and (b in down[a]) != (a in up[b])]
        pairs += len(leaves) * (len(leaves) - 1)
    run.case("the walk up is the mirror of the walk down: %d pairs of nodes on 120 seeded graphs with folders, a class, generators and readers of bytes" % pairs,
             not wrong, str(wrong[:1])[:400])


def ends(fn, seconds=5):
    """What fn returns, or None when it is still running after the given time: a walk that never ends fails its case
    and does not hold the test."""
    box = []
    thread = threading.Thread(target=lambda: box.append(fn()), daemon=True)
    thread.start()
    thread.join(seconds)
    return box[0] if box else None


def ring_cases(run: Run):
    """A cycle of contains is an extractor's fault, which the build reports (G4 tree); the walks over containers,
    which STATUS.md and every query use, must still end on it."""
    rows = [dict(zip(("src", "type", "dst"), e)) for e in (("sym:a", "contains", "sym:b"), ("sym:b", "contains", "sym:a"), ("sym:c", "contains", "sym:c"),
                                                             ("dir:x", "contains", "dir:y"), ("dir:y", "contains", "dir:x"))]
    ring = Walk(sg_base.Schema(), {"sym:a": "sym", "sym:b": "sym", "sym:c": "sym", "dir:x": "dir", "dir:y": "dir"}, rows)
    found = ends(lambda: (ring.up("sym:a"), ring.up("sym:c"), ring.inner("sym:a"), ring.inner("sym:c"), ring.members("dir:x")))
    run.case("tree: a cycle of contains ends the walks up, down and over the members", found == (["sym:b"], [], ["sym:b"], [], ["dir:y"]), str(found))


def nest_cases(run: Run, scratch):
    """A section contains its subsections when the schema lets a section be a container, and hangs under its file
    when it does not: the same document under the table with and without `sec` among the source kinds of contains."""
    kinds = sg_base.Schema().types["contains"]["src_kinds"].split()

    def above(name, src_kinds):
        g, path = sg_base.Graph(schema_with(scratch, name, retype("contains", "src_kinds", " ".join(src_kinds)))), ghost("ghost_nest", "md")
        g.node("file:" + path, "file", "T", path=path)
        g.files.cache[path] = ("# 1 One\n\n## 1.1 Inside\n\n### 1.1.1 Deep\n\n# 2 Two\n", "")
        sg_text.markdown(g)
        return {dst.split("#")[1]: src.split("#")[1] if "#" in src else "file" for (src, etype, dst) in g.edges if etype == "contains"}
    flat = above("sec-flat", [k for k in kinds if k != "sec"])
    deep = above("sec-nest", [k for k in kinds if k != "sec"] + ["sec"])
    run.case("D1 markdown: without sec among the source kinds of contains every section hangs under its file", set(flat.values()) == {"file"} and len(flat) == 4, str(flat))
    run.case("D1 markdown: with sec among them a subsection hangs under the section above it and a top section under the file",
             deep == {"1": "file", "1.1": "1", "1.1.1": "1.1", "2": "file"}, str(deep))


def unit_cases(run: Run, w: World, g: sg_base.Graph, scratch):
    """The checks no source row can trip: they guard the program itself. Each is made to fail on a tampered graph."""
    said = lambda where: {v["code"] for v in g.viol if v["where"] == where}

    def tripped(code, where, name):
        ok = code in said(where)
        run.met |= {code} if ok else set()
        run.case("%s: %s" % (code, name), ok, "at %s: %s" % (where, sorted(said(where))))
    tool = ghost("ghost_tool", "py")
    sg_base.guard(g, "T", "selftest:guard", lambda: {}["no such key"])
    tripped("source.row", "selftest:guard", "a row the program cannot process is reported, not fatal")
    g.set_of[tool] = "set:selftest"
    del g.nodes["file:" + ghost("ghost_plugin", "py")]
    sg_universe.check_coverage(g)
    tripped("coverage", tool, "a file that is a node and a member of a set")
    tripped("coverage", ghost("ghost_plugin", "py"), "a file of the universe that nothing covers")
    del g.set_of[tool]
    g.edge("repo:.", "contains", "file:" + tool)
    g.node("dir:zz_loose/", "dir", "W")
    g.node("file:zz_loose/a", "file", "W")
    g.edge("dir:zz_loose/", "contains", "file:zz_loose/a")
    sg_curated.check_tree(g)
    tripped("tree", "file:" + tool, "a node with two parents")
    tripped("tree", "file:zz_loose/a", "a node the repository root does not reach")
    g.edge("file:" + tool, "implements", "file:" + ghost("ghost_helper", "py"), where="selftest:mech")
    sg_curated.check_mechanical(g)
    tripped("mech.schema", "selftest:mech", "an edge of an extractor outside the schema")
    broken = HOME + "broken.py"
    g.files.cache[broken] = ("def (:\n", "")
    sg_python.parse_all(g, [broken])
    tripped("python.parse", broken, "a Python file that does not parse")
    junk = scratch / ("junk.%s" % "sqlite")
    junk.write_bytes(b"this is no database " * 64)
    sg_text.sqlite_tables(g, str(junk))
    tripped("sqlite.open", str(junk), "a sqlite file whose schema cannot be read")
    lone = sg_base.Graph(g.schema)
    here = "sysgraph/tools/" + Path(__file__).name      # a file of block T on this machine
    sg_universe.one_local(lone, "T", "selftest:local-1", {"path": here}, set())
    sg_universe.one_local(lone, "T", "selftest:local-2", {"path": here, "reason": "synthetic"}, set())
    g.viol += lone.viol
    tripped("local.reason", "selftest:local-1", "a local-only file without a reason")
    tripped("local.duplicate", "selftest:local-2", "a local-only file declared twice")
    shut, inside, beside = sg_base.Files(), ghost("selftest/auth", "json", sg_base.CLOSED[0]), ghost("zz_selftest/none", "json", ".codex/")
    run.case("S72 no file under a closed folder is opened: the reader refuses by the path alone", shut.text(inside) is None and "is opened" in shut.why(inside)
             and all(shut.sealed(c + "x") for c in sg_base.CLOSED) and not shut.sealed(ghost("README", "md", ".codex/")), shut.why(inside))
    run.case("S72 a pattern node may name a place in a closed folder", sg_curated.id_problem(g, "pat", "pat:" + ghost("<id>/config", "toml", sg_base.CLOSED[0])) == "")
    stale = lambda tok: sg_text.looks_stale(tok, tok, re.match(r".+", tok), {".codex"})
    run.case("S72 a path under a closed folder is no stale mention and is never looked up on disk", stale(beside) and not stale(inside))


def table_of(header, *rows):
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows([header.split()] + [list(r) for r in rows])
    return buf.getvalue()


LAW = {"JUR": table_of("code name currency", ("aa", "Aland", "AAA"), ("bb", "Bland", "BBB")),
       "DOC": table_of("id title type jur lang effective_from effective_to file", ("aa.law", "The law", "law", "aa", "en", "2020-01-01", "", "raw/aa/law"),
                       ("aa-bb.treaty", "The treaty", "treaty", "aa-bb", "en", "2021-01-01", "", "")),
       "PARAM": table_of("param_id name subject unit effective_from effective_to scope slot cite_id",
                         ("aa.rate.dividend", "Dividend rate", "company", "rate", "2020-01-01", "", "aa", "wht", "aa.law#3;aa.nolaw#1"),
                         ("aa.list_bb", "Listed: bb", "company", "bool", "2020-01-01", "", "aa", "wht", "aa.law#6"),
                         ("aa.list_cc", "Listed: cc", "company", "bool", "2020-01-01", "", "aa", "wht", "aa.law#6"),
                         ("aa.tax_bracket_1_rate", "Band 1", "company", "rate", "2020-01-01", "", "aa", "wht", "aa.law#7"),
                         ("aa.tax_bracket_1_upper", "Band 1", "company", "money", "2020-01-01", "", "aa", "wht", "aa.law#7"),
                         ("aa.tax_bracket_2_rate", "Band 2", "company", "rate", "2020-01-01", "", "aa", "wht", "aa.law#7")),
       "RULE": table_of("rule_id slot_key effective_from effective_to cite_ids decision_ids overrides condition effect procedure",
                        ("aa.wht.1", "aa|company|wht|bb", "2020-01-01", "", "aa.law#3(1)", "D-aa-1", "aa.wht.2",
                         "holding >= 25 and pred(beneficial_owner) and rate <= $aa.rate.dividend", "rate:aa.rate.dividend", ""),
                        ("aa.wht.2", "aa|company|wht|bb", "2020-01-01", "", "aa-bb.treaty#10", "", "", "holding > 0", "", ""),
                        ("aa.wht.3", "aa|company|wht|bb", "2020-01-01", "", "aa.law#5", "", "", "true", "rate:aa.rate.dividend", ""),
                        ("aa.wht.4", "aa|company|wht|bb", "2020-01-01", "", "aa.law#6", "", "", "listed(aa.list, payee) and not listed(aa.none, payee)", "", ""),
                        ("aa.wht.5", "aa|company|wht|bb", "2020-01-01", "", "aa.law#7", "", "", "true", "schedule:aa.tax_bracket_1_rate", "")),
       "DECISION": table_of("id statement cite_id", ("D-aa-1", "A reading of the law", "aa.law#3")),
       "VARIABLE": table_of("name kind type inputs", ("holding", "fact", "number", ""), ("major", "derived", "bool", "holding"),
                            ("other_taxable_income", "fact", "number", ""), ("amount_payee_ccy", "fact", "number", "")),
       "PREDICATE": table_of("key question favourable factors_cite factor_vars", ("beneficial_owner", "Is the payee the beneficial owner?", "yes", "aa.law#4", "holding")),
       "TEST": table_of("test_id", ("aa.wht.1.1",), ("aa.wht.1.2",), ("aa.wht.4.1",), ("zz.none.1",))}


def law_cases(run: Run, schema: sg_base.Schema):
    """D7 on eight small tables in memory: every kind of node and edge of the law content, and what the program counts as missing."""
    g = sg_base.Graph(schema)
    for name, text in LAW.items():
        path = getattr(sg_law, name)
        g.node("file:" + path, "file", schema.block_of(path), path=path)
        g.node("table:" + path, "table", schema.block_of(path), path=path)
        g.files.cache[path] = (text, "")
    sg_law.load(g)
    kinds = collections.Counter(n["kind"] for n in g.nodes.values() if n["kind"] not in ("file", "table"))
    run.case("D7 nodes: jurisdictions, slot, documents, parameter, decision, variable, predicate, rules",
             kinds == dict(jur=2, slot=1, lawdoc=2, param=6, lawdec=1, var=4, pred=1, rule=5), str(dict(kinds)))
    attrs = lambda src, etype, dst: g.edges.get((src, etype, dst), {"attrs": None})["attrs"]
    rule, param, doc = "rule:aa.wht.1", "param:aa.rate.dividend", "lawdoc:aa.law"
    wanted = (("a document of two jurisdictions belongs to both", attrs("lawdoc:aa-bb.treaty", "in_jur", "jur:aa") == {} and attrs("lawdoc:aa-bb.treaty", "in_jur", "jur:bb") == {}),
              ("a parameter cites the clause of its document; a citation of no document is counted", attrs(param, "cites", doc) == {"clauses": "3"}
               and any("aa.nolaw" in row for row in g.notes["law"])),
              ("a rule belongs to the jurisdiction and the slot of its cell key", attrs(rule, "in_jur", "jur:aa") == {} and attrs(rule, "in_slot", "slot:wht") == {}),
              ("a rule cites, rests on its decision and overrides", attrs(rule, "cites", doc) == {"clauses": "3(1)"} and attrs(rule, "interpreted_by", "lawdec:D-aa-1") == {}
               and attrs(rule, "overrides", "rule:aa.wht.2") == {}),
              ("a rule reads the parameter, the variable and the predicate its condition names", attrs(rule, "uses_param", param) == {} and attrs(rule, "uses_var", "var:holding") == {}
               and attrs(rule, "uses_pred", "pred:beneficial_owner") == {} and (rule, "uses_var", "var:rate") not in g.edges),
              ("a predicate cites the clauses of its factors and reads their variables", attrs("pred:beneficial_owner", "cites", doc) == {"clauses": "4"}
               and attrs("pred:beneficial_owner", "uses_var", "var:holding") == {}),
              ("the test table tests each rule it holds tests of; a test of no rule is counted; a rule without a test is listed",
               attrs("table:" + sg_law.TEST, "tests", rule) == {"tests": 2} and any("names no rule" in row for row in g.notes["law"]) and g.notes["rules_untested"] == ["aa.wht.2"]),
              ("S56 a rule without a test that reads no variable and no predicate is counted and is no defect, though it reads a parameter",
               attrs("rule:aa.wht.3", "uses_param", param) == {} and "aa.wht.3" not in g.notes["rules_untested"]
               and any(row.endswith("(no defect)`: 2") for row in g.notes["law"])),
              ("a rule with a progressive schedule reads every band and the two amounts put through it, marked via=schedule, and needs no test for that",
               all(attrs("rule:aa.wht.5", "uses_param", "param:aa.tax_bracket_" + b) == {"via": "schedule"} for b in ("1_rate", "1_upper", "2_rate"))
               and all(attrs("rule:aa.wht.5", "uses_var", "var:" + v) == {"via": "schedule"} for v in sg_law.SCHEDULE_VARS) and "aa.wht.5" not in g.notes["rules_untested"]),
              ("a derived variable reads the facts it is computed from", attrs("var:major", "uses_var", "var:holding") == {"via": "inputs"}),
              ("S124 listed(<prefix>, <var>) reads every parameter <prefix>_<x>, marked via=listed; a prefix with no such parameter is counted",
               attrs("rule:aa.wht.4", "uses_param", "param:aa.list_bb") == {"via": "listed"} and attrs("rule:aa.wht.4", "uses_param", "param:aa.list_cc") == {"via": "listed"}
               and ("rule:aa.wht.4", "uses_param", param) not in g.edges and any("listed(aa.none" in row for row in g.notes["law"])),
              ("an original that is no file and in no set is counted, not invented", any("stored_as" in row for row in g.notes["law"]) and not any(t == "stored_as" for _s, t, _d in g.edges)))
    for name, ok in wanted:
        run.case("D7 " + name, ok, "; ".join(g.notes["law"])[:300])


def history_cases(run: Run, schema: sg_base.Schema):
    """D8 on a log in memory: two small commits make a pair, a large commit only adds to its count."""
    g, names = sg_base.Graph(schema), ["h/%02d" % k for k in range(sg_history.MAX_FILES + 1)]
    for p in names:
        g.node("file:" + p, "file", "W", path=p)
    a, b, c = names[:3]
    log = "".join("\x01%s\n%s\n" % (commit, "\n".join(files)) for commit, files in (("c1", [a, b]), ("c2", [b, a]), ("c3", [a, c]), ("c4", names), ("c5", [a, "no/node"])))
    real, sg_history.git = sg_history.git, lambda *args: log
    try:
        sg_history.load(g)
    finally:
        sg_history.git = real
    pairs = {(src, dst): e["attrs"] for (src, etype, dst), e in g.edges.items() if etype == "cochanges"}
    run.case("D8 two files changed together in two small commits are one cochanges edge; the large commit adds to its count and makes no pair",
             pairs == {("file:" + a, "file:" + b): {"commits": 3, "small_commits": 2}}, str(pairs)[:300])


def call_cases(run: Run):
    """S71 (a): a call through a name is resolved from what the code states of its class, never from a guess."""
    path, user, chain = ghost("ghost_stated", "py"), ghost("ghost_taken", "py"), ghost("ghost_chain", "py")
    resolver = sg_python.Resolver({path: sg_python.PyMod(path, STATED), user: sg_python.PyMod(user, TAKEN), chain: sg_python.PyMod(chain, CHAIN)})
    resolver.run()
    for name, src, dst, there in CALLED:
        got = ("sym:%s::%s" % (path, src), "sym:%s::%s" % (path, dst)) in resolver.calls
        run.case("S71 calls: %s: %s" % (name, "resolved" if there else "no edge"), got == there, "%s -> %s: %s" % (src, dst, got))
    for name, src, dst, there in (("an imported name that nothing binds again", "sym:%s::untouched" % user, "build", True),
                                  ("an imported name that its scope assigns again", "sym:%s::assigned" % user, "made", False),
                                  ("an imported name that its scope then sets to None", "sym:%s::emptied" % user, "made", True),
                                  ("an imported name that a loop of its scope binds", "sym:%s::looped" % user, "made", False),
                                  ("a name the module imports and then assigns again", "file:" + user, "make", False),
                                  ("W-R1-04 a call in a lambda that is a parameter default belongs to the function", "sym:%s::searched" % user, "build", True),
                                  ("W-R1-04 ... and not to the file where the function is defined", "file:" + user, "build", False),
                                  ("A-R1-03 a function whose every return gives an imported module: f().name()", "sym:%s::through" % user, "build", True),
                                  ("A-R1-03 ... also through a variable that holds what f() gives", "sym:%s::kept" % user, "make", True),
                                  ("L-R1-03 module.module.Class(...).method()", "sym:%s::chained" % chain, "A.m", True)):
        got = (src, "sym:%s::%s" % (path, dst)) in resolver.calls
        run.case("S71 calls: %s: %s" % (name, "resolved" if there else "no edge"), got == there, "%s -> %s: %s" % (src, dst, got))


def table_cases(run: Run, g: sg_base.Graph, scratch):
    """The header of a CSV file and the schema of a sqlite file, read from two files made in the scratch folder."""
    sheet, base = scratch / ("unit.%s" % "csv"), scratch / ("unit.%s" % "sqlite")
    sheet.write_text("a,b,c\n1,2,3\n", encoding="utf-8")
    con = sqlite3.connect(str(base))
    con.execute("create table t (a, b)")
    con.commit()
    con.close()
    run.case("D1 a CSV table has the columns of its header", sg_text.csv_header(g, str(sheet)) == (["a", "b", "c"], ""), str(sg_text.csv_header(g, str(sheet))))
    run.case("D1 a sqlite file has its tables with their columns, read from the schema alone", sg_text.sqlite_tables(g, str(base)) == [("t", "table", ["a", "b"])],
             str(sg_text.sqlite_tables(g, str(base))))


def contract_cases(run: Run, w: World, scratch):
    """The promises of the command line and of the schema reader."""
    green = dict(errors=0, open_candidates=0, uncountersigned=0, unverified=0)
    run.case("exit: green only when errors, open candidates, unsigned cut edges and unverified items are all zero",
             sg_out.green(green) and not any(sg_out.green(dict(green, **{k: 1})) for k in green))

    def refused(*argv):
        """build.py ends with its usage error before it builds: a build that began would end here, having written nothing."""
        old, built, sys.argv, build.build = sys.argv, build.build, ["build.py", *argv], lambda: sys.exit("not refused")
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                build.main()
        except SystemExit as ex:
            return ex.code == 2
        finally:
            sys.argv, build.build = old, built
        return False
    run.case("S48 --out refuses a folder inside the repository", refused("--out", str(sg_base.SG / "selftest-out")))
    run.case("S48 --out refuses the company of --check", refused("--out", str(scratch / "out"), "--check"))
    key = ("file:a", "reads", "file:b")
    sig = sg_curated.sig_of
    two = ev("p", "a quote of ten characters") + ev("q", "another quote of some length")
    run.case("S48 the sig of an edge covers its ends, its type and the path and quote of every evidence, not their order",
             len({sig(key, two), sig(("file:a", "writes", "file:b"), two), sig(("file:a", "reads", "file:c"), two), sig(key, two[:1]),
                  sig(key, ev("r", "a quote of ten characters") + two[1:]), sig(key, ev("p", "a quote of ten characterz") + two[1:])}) == 6
             and sig(key, two) == sig(key, two[::-1]))

    def fatal(name, change):
        folder = scratch / name
        shutil.copytree(REAL_SCHEMA, folder)
        change(folder / "edge_types.csv")
        sg_base.SCHEMA = folder
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                sg_base.Schema()
        except SystemExit as ex:
            return "edge_types.csv" in str(ex.code)
        finally:
            sg_base.SCHEMA = REAL_SCHEMA
        return False
    run.case("schema: a table without a column the tools read ends the run with its name",
             fatal("no-column", lambda p: p.write_text(p.read_text(encoding="utf-8-sig").replace(",flow,", ",flo,", 1), encoding="utf-8", newline="\n")))
    run.case("schema: a table that cannot be read ends the run with its name", fatal("no-table", lambda p: p.unlink()))


def try_cases(run: Run, base: World, scratch):
    """build.py --try TRY (spec §5.6, AS-R1-06): a file of the folder is read in place of the original at its path, a
    new one joins the universe, a block's source file in it replaces the block's own; the plain build refuses it."""
    tried = scratch / "try"
    rows = [(i, json.loads(t)) for i, t in enumerate((REAL_BLOCKS / "T" / "edges.jsonl").read_text(encoding="utf-8-sig").splitlines(), 1) if t.strip()]
    line, row = next((i, r) for i, r in rows if r["ev"][0]["path"].startswith("sysgraph/tools/")
                     and (sg_base.ROOT / r["ev"][0]["path"]).read_text(encoding="utf-8").count(r["ev"][0]["quote"]) == 1)
    path, quote = row["ev"][0]["path"], row["ev"][0]["quote"]
    original = (sg_base.ROOT / path).read_bytes()
    put = lambda rel, text: ((tried / rel).parent.mkdir(parents=True, exist_ok=True), (tried / rel).write_text(text, encoding="utf-8", newline="\n"))
    put(path, original.decode("utf-8").replace(quote, "# changed by the self-test"))
    put(ghost("ghost_tried", "py"), '"""A file tried before it exists."""\n')
    own = (base.dir / "blocks" / "T" / "nodes.jsonl").read_text(encoding="utf-8-sig")
    own += "" if not own or own.endswith("\n") else "\n"
    put("sysgraph/blocks/T/nodes.jsonl", own + "not json\n")
    w = World(scratch, "tried", base)
    sg_base.TRY = tried
    try:
        g = w.build()
    finally:
        sg_base.TRY = None
    at = lambda where, code: [v for v in g.viol if v["where"] == where and v["code"] == code]
    run.case("AS-R1-06 --try: a changed copy is read in place of the original (%s: its quote is no longer found)" % path,
             at("sysgraph/blocks/T/edges.jsonl:%d" % line, "evidence.bad") and (sg_base.ROOT / path).read_bytes() == original)
    run.case("AS-R1-06 --try: a new file of the folder joins the universe as a new file",
             g.nodes.get("file:" + ghost("ghost_tried", "py"), {}).get("tracked") == "new")
    run.case("AS-R1-06 --try: a block's source file in the folder replaces the block's own",
             at("sysgraph/blocks/T/nodes.jsonl:%d" % (own.count("\n") + 1), "source.json"))

    def refused(*argv):
        old, built, sys.argv, build.build = sys.argv, build.build, ["build.py", *argv], lambda: sys.exit("not refused")
        try:
            with contextlib.redirect_stderr(io.StringIO()):
                build.main()
        except SystemExit as ex:
            return ex.code == 2
        finally:
            sys.argv, build.build, sg_base.TRY = old, built, None
        return False
    run.case("AS-R1-06 the plain build refuses --try", refused("--try", str(tried)))
    run.case("AS-R1-06 --try refuses a folder inside the repository", refused("--check", "--try", str(sg_base.SG / "tools")))


def codes_of_tools():
    """Every violation code the tools can raise, read from their source: the code of each call of bad(...), the pairs
    edge_problem returns, and the members of the two families built from a prefix."""
    found = set()
    for path in sorted(HERE.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree) if path.name != Path(__file__).name else ():
            if isinstance(node, ast.Call) and getattr(node.func, "attr", getattr(node.func, "id", "")) == "bad":
                arg = node.args[2 if isinstance(node.func, ast.Attribute) else 1] if len(node.args) > 2 else None
                if isinstance(arg, ast.Constant):
                    found.add(arg.value)
                elif isinstance(arg, ast.BinOp) and isinstance(arg.left, ast.Constant):
                    found.add(arg.left.value + "*")
            elif isinstance(node, ast.Tuple) and len(node.elts) == 2 and isinstance(node.elts[0], ast.Constant) and re.match(r"edge\.[a-z]+\Z", str(node.elts[0].value)):
                found.add(node.elts[0].value)
    local = [n.value.elts[0].value for n in ast.walk(ast.parse((HERE / "sg_universe.py").read_text(encoding="utf-8")))
             if isinstance(n, ast.Return) and isinstance(n.value, ast.Tuple) and isinstance(n.value.elts[0], ast.Constant)]
    families = {"local.*": {"local." + x for x in local}, "target.*": {"target." + r for r in sg_curated.TARGETS}}
    unknown = {c for c in found if c.endswith("*")} - set(families)
    return (found - set(families)) | set().union(*families.values()) | unknown


def run_all(run: Run, scratch):
    sg_out.OUT = sg_out.SG = scratch / "refused"         # a write without a folder would land in the scratch folder
    base = World(scratch, "base")
    first, again = base.build(), base.build()
    digest = lambda g: sg_out.summary(g, sg_out.tables(g))["hash"]
    run.case("G1 the copy of the sources builds twice to the same hash (%s)" % digest(first), digest(first) == digest(again))
    w = make_world(scratch, base)
    g = w.build()
    for expect, where, name in w.expect:
        run.said(g, expect, where, name)
    state_cases(run, g, first)
    mech_cases(run, g)
    call_cases(run)
    table_cases(run, g, scratch)
    law_cases(run, g.schema)
    history_cases(run, g.schema)
    walk = Walk(g.schema, {nid: n["kind"] for nid, n in g.nodes.items()}, [g.edges[k] for k in sorted(g.edges)])
    scope_cases(run, g, walk)
    defect_cases(run, g, walk)
    query_cases(run, w, g, scratch / "snapshot")
    walk_cases(run, scratch)
    nest_cases(run, scratch)
    contract_cases(run, w, scratch)
    try_cases(run, base, scratch)
    unit_cases(run, w, g, scratch)
    ring_cases(run)                                      # last: a walk that does not end is left behind for a moment only
    missing = sorted(codes_of_tools() - run.met)
    run.case("every violation code the tools can raise was met by a case (%d codes)" % len(codes_of_tools()), not missing, "without a case: %s" % " ".join(missing))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--scratch", metavar="DIR", help="the folder to make the scratch copy in (default: the system's temporary folder); outside the repository")
    ap.add_argument("--quiet", action="store_true", help="print only the cases that failed and the last line")
    a = ap.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    home = Path(a.scratch or tempfile.gettempdir()).resolve()
    if home == sg_base.ROOT or sg_base.ROOT in home.parents:
        ap.error("the scratch folder must lie outside the repository")
    if not home.is_dir():
        ap.error("the scratch folder %s does not exist" % home)
    scratch = Path(tempfile.mkdtemp(prefix="sysgraph-selftest-", dir=home))
    before, t0, run = sorted(p.name for p in HERE.iterdir()), time.time(), Run(a.quiet)
    try:
        run_all(run, scratch)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    run.case("nothing is left behind: the scratch folder is removed and the tools folder holds what it held", not scratch.exists() and before == sorted(p.name for p in HERE.iterdir()))
    print("selftest: %d cases, %d failed, %.1f s%s" % (run.count, len(run.failed), time.time() - t0,
                                                     "; %d cases on the blocks' own rows passed over" % run.skipped if run.skipped else ""))
    return 1 if run.failed else 0


if __name__ == "__main__":
    sg_base.run_main(main)

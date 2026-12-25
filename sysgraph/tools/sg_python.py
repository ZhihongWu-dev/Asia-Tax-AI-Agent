"""Python by ast, dimension D2 (sysgraph/process/CHARTER.md §7): the symbols of every Python file, the imports between
repository files with the way each was resolved, and the calls between symbols where they resolve.

This code base has no packages: a tool puts a folder on sys.path and imports by bare module name, sometimes relying
on a path that a module imported earlier put there. The resolver therefore replays sys.path: it starts each file with
its own folder, applies every sys.path statement whose folder it can compute from __file__, in source order, and takes
over the statements of the modules a file imports. What it cannot compute it reports; it never guesses a target.

Python 3.11, standard library only. Imported by build.py, and by sg_cand.py for the class PyMod.
"""
import ast
import collections
import io
import sys
import tokenize

from sg_base import Graph, parent_dir

STD = "<std>"                                # the place of the standard library and site-packages in the search order
STDLIB = sys.stdlib_module_names
MODULE = "mod:"                              # what an expression gives when it gives a module of the repository, before its path
PATH_SAME = {"resolve", "absolute", "as_posix", "expanduser"}
OS_PATH_SAME = {"abspath", "realpath", "normpath"}


class Unit:
    """A scope walked in source order: the module, a class body, a top-level function or a method."""

    def __init__(self, kind, qual, node, cls=""):
        self.kind, self.qual, self.node, self.cls = kind, qual, node, cls
        self.events = []                     # (line, col, what, node, flags): 1 guarded by `not in sys.path`, 2 under the main guard
        self.locals = set()                  # names bound inside a function: parameters, assignments, nested defs
        self.globals = set()
        self.assigns = {}                    # name -> value node of its first assignment (for path expressions)
        self.nested = []                     # (first line, last line, parameter names, definition) of nested functions
        self.scopes = {}                     # name -> the scopes that bind it: 0 the unit's own body, else the first line of a nested function
        self.free = set()                    # (scope, name) that a nested function declares nonlocal
        self.self_name = ""


def params(fn):
    a = fn.args
    return {x.arg for x in a.posonlyargs + a.args + a.kwonlyargs} | {x.arg for x in (a.vararg, a.kwarg) if x}


def is_main_test(test):
    if not (isinstance(test, ast.Compare) and len(test.comparators) == 1):
        return False
    sides = [test.left, test.comparators[0]]
    names = [s.id for s in sides if isinstance(s, ast.Name)]
    texts = [s.value for s in sides if isinstance(s, ast.Constant)]
    return names == ["__name__"] and texts == ["__main__"]


class PyMod:
    """One parsed file: symbols, scopes with their events, module constants, docstrings and comments."""

    def __init__(self, path, text):
        self.path, self.dir, self.text = path, parent_dir(path), text
        self.tree = ast.parse(text)
        self.defs = {}                       # top-level name -> "function" | "class"
        self.classes = {}                    # class name -> {"methods": set, "bases": [expr]}
        self.syms = []                       # (qualname, kind, first line, last line, async)
        self.consts = {}                     # module-level name -> value node
        self.alias = {}                      # local name -> standard module it stands for (os, sys, subprocess, ...)
        self.from_std = {}                   # local name -> "module.name" for from-imports of standard modules
        self.doc_nodes = set()               # id() of string statements: docstrings are not literals the code uses
        self.docs = []                       # (line, text) of docstrings
        self.main_line = 0
        self.module = Unit("module", "", self.tree)
        self.units = [self.module]
        self.mark_doc(self.tree)
        for n in ast.walk(self.tree):                        # the aliases first: a function may use one bound below it
            if isinstance(n, (ast.Import, ast.ImportFrom)):
                self.note_std(n)
        for stmt in self.tree.body:
            self.visit(stmt, self.module, "module", 0)
        for u in self.units:
            u.events.sort(key=lambda e: (e[0], e[1]))

    # ---------------------------------------------------------------- index
    def mark_doc(self, node):
        body = getattr(node, "body", None)
        if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
            self.docs.append((body[0].lineno, body[0].value.value))

    def add_unit(self, kind, qual, node, cls=""):
        u = Unit(kind, qual, node, cls)
        self.units.append(u)
        self.syms.append((qual, kind, node.lineno, node.end_lineno, isinstance(node, ast.AsyncFunctionDef)))
        return u

    def visit(self, node, unit: Unit, level, flags):
        """level: module (definitions are top-level symbols), class (methods) or inner (not symbols)."""
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            return self.visit_def(node, unit, level, flags)
        if isinstance(node, ast.ClassDef):
            return self.visit_class(node, unit, level, flags)
        if isinstance(node, ast.Lambda):                     # its parameters hide the names around it, on its lines
            unit.nested.append((node.lineno, node.end_lineno, params(node), node))
        self.record(node, unit, flags)
        if isinstance(node, ast.If):
            main = level == "module" and is_main_test(node.test)
            if main and not self.main_line:
                self.main_line = node.lineno
            inside = flags | (1 if self.guards_path(node.test) else 0) | (2 if main else 0)
            self.visit(node.test, unit, level, flags)
            for s in node.body:
                self.visit(s, unit, level, inside)
            for s in node.orelse:
                self.visit(s, unit, level, flags)
            return None
        for child in ast.iter_child_nodes(node):
            self.visit(child, unit, level, flags)
        return None

    def visit_def(self, node, unit: Unit, level, flags):
        self.mark_doc(node)
        own = (level == "module" and unit.kind == "module") or level == "class"          # the function is a unit of its own
        late = [d for d in node.args.defaults + node.args.kw_defaults if own and self.runs_inside(node, d)]
        for outer in node.decorator_list + node.args.defaults + [d for d in node.args.kw_defaults if d]:
            if outer not in late:
                self.visit(outer, unit, level, flags)        # these run where the function is defined
        if level == "module" and unit.kind == "module":
            self.defs.setdefault(node.name, "function")
            u = self.add_unit("function", node.name, node)
        elif level == "class":
            self.classes[unit.cls]["methods"].add(node.name)
            u = self.add_unit("method", "%s.%s" % (unit.cls, node.name), node, unit.cls)
            static = any(isinstance(d, ast.Name) and d.id == "staticmethod" for d in node.decorator_list)
            u.self_name = node.args.args[0].arg if node.args.args and not static else ""
        else:
            self.binds(unit, node.name, node.lineno)
            unit.nested.append((node.lineno, node.end_lineno, params(node), node))
            u = unit
        if u is not unit:
            u.locals |= params(node)
            u.scopes.update({p: {0} for p in params(node)})
        for d in late:
            self.visit(d, u, "inner", 0)
        for s in node.body:
            self.visit(s, u, "inner", 0)
        return None

    @staticmethod
    def runs_inside(fn, default):
        """A lambda that is the default of a parameter is made where the function is defined and called inside it: its
        calls belong to the function (W-R1-04). Not when a name it uses is a parameter of the function, which the
        function's own scope would hide."""
        if not isinstance(default, ast.Lambda):
            return False
        used = {n.id for n in ast.walk(default.body) if isinstance(n, ast.Name)}
        return not used & (params(fn) - params(default))

    def visit_class(self, node, unit: Unit, level, flags):
        self.mark_doc(node)
        for outer in node.decorator_list + node.bases + [k.value for k in node.keywords]:
            self.visit(outer, unit, level, flags)
        if level == "module" and unit.kind == "module":
            self.defs.setdefault(node.name, "class")
            self.classes.setdefault(node.name, {"methods": set(), "bases": node.bases})
            u = self.add_unit("class", node.name, node, node.name)
            for s in node.body:
                self.visit(s, u, "class", 0)
        else:
            self.binds(unit, node.name, node.lineno)
            for s in node.body:
                self.visit(s, unit, "inner", 0)
        return None

    def scope_at(self, unit: Unit, line):
        """The innermost function nested in the unit around the line, by its first line; 0 = the unit's own body."""
        return max((a for a, b, _ps, fn in unit.nested if a < line <= b and not isinstance(fn, ast.Lambda)), default=0)

    def binds(self, unit: Unit, name, line):
        """The name is bound at this line, in the scope around it; one declared nonlocal there is the unit's own."""
        scope = self.scope_at(unit, line)
        unit.locals.add(name)
        unit.scopes.setdefault(name, set()).add(0 if (scope, name) in unit.free else scope)

    def record(self, node, unit: Unit, flags):
        if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, str):
            self.doc_nodes.add(id(node.value))
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            unit.events.append((node.lineno, node.col_offset, "import", node, flags))
            for a in node.names if unit.kind in ("function", "method") else ():
                self.binds(unit, a.asname or a.name.split(".")[0], node.lineno)
        elif isinstance(node, ast.Call):
            what = "syspath" if self.syspath_call(node) else "call"
            unit.events.append((node.lineno, node.col_offset, what, node, flags))
        elif isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign)):
            self.record_assign(node, unit, flags)
        elif isinstance(node, ast.Global):
            unit.globals |= set(node.names)
        elif isinstance(node, ast.Nonlocal):
            unit.free |= {(self.scope_at(unit, node.lineno), name) for name in node.names}
        elif isinstance(node, ast.Return) and node.value is not None:
            unit.events.append((node.lineno, node.col_offset, "return", node, flags))
        elif isinstance(node, (ast.For, ast.AsyncFor, ast.comprehension, ast.NamedExpr)):
            self.rebind(node.target, unit)
        elif isinstance(node, ast.withitem) and node.optional_vars is not None:
            self.rebind(node.optional_vars, unit)
        elif isinstance(node, ast.ExceptHandler) and node.name:
            self.binds(unit, node.name, node.lineno)
            unit.events.append((node.lineno, node.col_offset, "rebind", {node.name}, 0))

    def rebind(self, target, unit: Unit):
        """A loop, a with, a comprehension or a walrus binds names anew: what was known of them ends there."""
        names = {n.id for n in ast.walk(target) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
        self.bind_target(target, unit)
        if names:
            unit.events.append((target.lineno, target.col_offset, "rebind", names, 0))

    def bind_target(self, target, unit: Unit):
        """Only a name in binding position is bound: `op.Query = f` and `d[k] = v` bind nothing."""
        if isinstance(target, ast.Name):
            self.binds(unit, target.id, target.lineno)
        elif isinstance(target, (ast.Tuple, ast.List)):
            for e in target.elts:
                self.bind_target(e, unit)
        elif isinstance(target, ast.Starred):
            self.bind_target(target.value, unit)

    def record_assign(self, node, unit: Unit, flags):
        targets = node.targets if isinstance(node, ast.Assign) else [node.target]
        value = node.value
        for t in targets:
            if unit.kind in ("function", "method"):
                self.bind_target(t, unit)
            pairs = [(t, value)]
            if isinstance(t, ast.Tuple) and isinstance(value, ast.Tuple) and len(t.elts) == len(value.elts):
                pairs = list(zip(t.elts, value.elts))
            for name, val in pairs:
                if isinstance(name, ast.Name) and val is not None and not isinstance(node, ast.AugAssign):
                    unit.assigns.setdefault(name.id, val)
                    if unit.kind == "module":
                        self.consts.setdefault(name.id, val)
            if isinstance(t, ast.Subscript) and isinstance(t.slice, ast.Slice) and self.is_syspath(t.value):
                unit.events.append((node.lineno, node.col_offset, "syspath", node, flags))
        unit.events.append((node.lineno, node.col_offset, "assign", node, 0))

    def note_std(self, node):
        """Remember under which local names the standard modules the extractors look for are known."""
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] in STDLIB:
                    self.alias[a.asname or a.name.split(".")[0]] = a.name if a.asname else a.name.split(".")[0]
        elif node.module and node.module.split(".")[0] in STDLIB and not node.level:
            for a in node.names:
                self.from_std[a.asname or a.name] = "%s.%s" % (node.module, a.name)

    # ---------------------------------------------------------------- sys.path statements
    def is_syspath(self, n):
        return (isinstance(n, ast.Attribute) and n.attr == "path" and isinstance(n.value, ast.Name)
                and self.alias.get(n.value.id) == "sys") or (isinstance(n, ast.Name) and self.from_std.get(n.id) == "sys.path")

    def syspath_call(self, node):
        f = node.func
        return isinstance(f, ast.Attribute) and f.attr in ("insert", "append", "extend") and self.is_syspath(f.value)

    def guards_path(self, test):
        """`if X not in sys.path:` : the statement below adds X only when it is not there yet."""
        return (isinstance(test, ast.Compare) and len(test.ops) == 1 and isinstance(test.ops[0], ast.NotIn)
                and self.is_syspath(test.comparators[0]))

    # ---------------------------------------------------------------- path expressions
    def folder(self, node, unit: Unit, depth=0):
        """The repository folder or file an expression names, as a tuple of segments, when it follows from __file__;
        None when it does not (a run-time value, the working directory, a place outside the repository)."""
        v = self.value(node, unit, depth)
        return v[1] if v and v[0] == "p" else None

    def value(self, n, unit: Unit, depth=0):
        if depth > 16 or n is None:
            return None
        if isinstance(n, ast.Constant) and isinstance(n.value, str):
            return ("s", n.value)
        if isinstance(n, ast.Name):
            if n.id == "__file__":
                return ("p", tuple(self.path.split("/")))
            src = unit.assigns.get(n.id) if unit.kind != "module" and n.id in unit.assigns else self.consts.get(n.id)
            return self.value(src, unit if src is not self.consts.get(n.id) else self.module, depth + 1)
        if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div):
            return join(self.value(n.left, unit, depth + 1), [self.value(n.right, unit, depth + 1)])
        if isinstance(n, ast.Attribute):
            base = self.value(n.value, unit, depth + 1)
            return up(base, 1) if n.attr == "parent" else None
        if isinstance(n, ast.Subscript):
            v = n.value
            if isinstance(v, ast.Attribute) and v.attr == "parents" and isinstance(n.slice, ast.Constant) and isinstance(n.slice.value, int):
                return up(self.value(v.value, unit, depth + 1), n.slice.value + 1)
            return None
        if isinstance(n, ast.Call):
            return self.call_value(n, unit, depth)
        return None

    def call_value(self, n, unit: Unit, depth):
        f, args = n.func, n.args
        first = self.value(args[0], unit, depth + 1) if args else None
        name = f.id if isinstance(f, ast.Name) else f.attr if isinstance(f, ast.Attribute) else ""
        if isinstance(f, ast.Name) or (isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id in ("pathlib", "os")):
            if name in ("Path", "PurePath", "PurePosixPath", "str", "fspath"):
                return first if first and first[0] == "p" and len(args) == 1 else None
        if isinstance(f, ast.Attribute):
            if name in PATH_SAME and not args:
                return self.value(f.value, unit, depth + 1)
            if name == "joinpath":
                return join(self.value(f.value, unit, depth + 1), [self.value(a, unit, depth + 1) for a in args])
            if isinstance(f.value, ast.Attribute) and f.value.attr == "path":          # os.path.<name>(...)
                if name in OS_PATH_SAME:
                    return first
                if name == "dirname":
                    return up(first, 1)
                if name == "join":
                    return join(first, [self.value(a, unit, depth + 1) for a in args[1:]])
        return None

    # ---------------------------------------------------------------- places
    def sym_at(self, line):
        """Qualified name of the innermost symbol that contains the line, '' at module level."""
        best, size = "", None
        for qual, _kind, a, b, _async in self.syms:
            if a <= line <= b and (size is None or b - a < size):
                best, size = qual, b - a
        return best

    def comments(self):
        """(line, text) of every comment; consecutive comment-only lines are joined into one unit."""
        out = []
        try:
            toks = [t for t in tokenize.generate_tokens(io.StringIO(self.text).readline) if t.type == tokenize.COMMENT]
        except (tokenize.TokenError, IndentationError, SyntaxError):
            return out
        for t in toks:
            alone = not t.line[:t.start[1]].strip()
            if out and alone and out[-1][2] and out[-1][3] == t.start[0] - 1:
                out[-1] = (out[-1][0], out[-1][1] + "\n" + t.string, True, t.start[0])
            else:
                out.append((t.start[0], t.string, alone, t.start[0]))
        return [(line, text) for line, text, _alone, _last in out]


UNSTATED = ast.Constant(value=...)           # in the place of a value that the code does not state piece by piece


def pieces(target, value):
    """The (target, value) pairs of an assignment: piece by piece where a tuple of targets takes a tuple of as many
    values; every piece of any other unpacking takes a value the code does not state."""
    if isinstance(target, ast.Starred):
        return pieces(target.value, UNSTATED)
    if not isinstance(target, (ast.Tuple, ast.List)):
        return [(target, value)]
    vals = value.elts if isinstance(value, (ast.Tuple, ast.List)) and len(value.elts) == len(target.elts) else []
    if not vals or any(isinstance(e, ast.Starred) for e in target.elts + vals):
        vals = [UNSTATED] * len(target.elts)
    return [p for t, v in zip(target.elts, vals) for p in pieces(t, v)]


def up(v, n):
    if not v or v[0] != "p" or len(v[1]) < n:
        return None
    return ("p", v[1][:len(v[1]) - n])


def join(base, parts):
    if not base or base[0] != "p":
        return None
    segs = list(base[1])
    for p in parts:
        if not p or p[0] != "s":
            return None
        for s in p[1].replace("\\", "/").split("/"):
            if s in ("", "."):
                continue
            if s == "..":
                if not segs:
                    return None
                segs.pop()
            else:
                segs.append(s)
    return ("p", tuple(segs))


class Paths:
    """A replayed sys.path: folders in search order, each with how it got there, where, and in which order."""

    def __init__(self, own):
        self.own = own
        self.entries = [(own, "sibling", "", 0), (STD, "", "", 0)]
        self.loaded = set()

    def copy(self):
        c = Paths(self.own)
        c.entries, c.loaded = list(self.entries), set(self.loaded)
        return c

    def apply(self, op, how):
        kind, index, folder, via, guarded, _main = op
        if guarded and any(e[0] == folder for e in self.entries):
            return
        entry = (folder, how, via, len(self.entries))
        if kind == "append":
            self.entries.append(entry)
        else:
            self.entries.insert(min(index, len(self.entries)), entry)

    def reason(self, folder):
        """Why a folder is searched: the file's own folder, a statement of the file, or one of a module it imported.
        The earliest statement is named."""
        same = sorted((e for e in self.entries if e[0] == folder and e[1] != "sibling"), key=lambda e: (e[1] != "syspath", e[3]))
        if folder == self.own:
            return "sibling", next((e[2] for e in same if e[1] == "syspath"), "")
        return same[0][1], same[0][2]


class Bind:
    """What local names stand for at one point of a scope."""

    def __init__(self, parent: "Bind | None" = None):
        self.mods, self.names, self.vars, self.parent = {}, {}, {}, parent

    def forget(self, name):
        """The scope binds the name anew: what an import or an assignment made of it here ends."""
        if name in self.mods or name in self.names or name in self.vars:
            self.mods.pop(name, None)
            self.names.pop(name, None)
            self.vars[name] = None

    def get(self, name):
        if name in self.mods:
            return ("mod", self.mods[name])
        if name in self.names:
            return ("sym", self.names[name]) if self.names[name] else None
        if name in self.vars:
            return ("var", self.vars[name]) if self.vars[name] else None
        return ()


class Resolver:
    """Imports and calls over all parsed files."""

    def __init__(self, mods):
        self.mods = mods
        self.at = collections.defaultdict(dict)              # folder -> {module name: path}
        self.stems = collections.defaultdict(list)
        for p in sorted(mods):
            name = p.rsplit("/", 1)[-1][:-3]
            self.at[parent_dir(p)][name] = p
            self.stems[name].append(p)
        self.done, self.busy = {}, set()
        self.target = {}                                     # id(import node) -> {imported name: target path}
        self.imports = {}                                    # (src, dst) -> attrs
        self.unresolved = {}                                 # (path, name) -> (line, candidates)
        self.bad_paths = []                                  # (path, line, source) of sys.path entries not computed
        self.cattrs = collections.defaultdict(dict)          # (path, class) -> {attribute: class symbol or None}
        self.returns = {}                                    # function symbol -> the class every return of it gives, or None
        self.held, self.gave = {}, {}                        # the two as the round before left them: what is read
        self.fixed = set()                                   # function symbols whose return annotation states the class
        self.mbind = {}                                      # path -> what the names of its top level stand for
        self.calls = {}                                      # (src id, dst id) -> attrs

    def run(self):
        for p in sorted(self.mods):
            _ops, state, _ = self.module(p)
            for u in self.mods[p].units[1:]:
                self.walk_paths(self.mods[p], u, state.copy(), None)
        for _round in range(3):                              # a name one module takes over from another settles a round later
            self.mbind = {p: self.walk_names(self.mods[p], self.mods[p].module, Bind(), None) for p in sorted(self.mods)}
        for calls in (False, False, True):                   # twice: what a class holds may rest on a class collected later
            self.held, self.gave = self.cattrs, self.returns
            if calls is False:
                self.cattrs, self.returns = collections.defaultdict(dict), {}
            for p in sorted(self.mods):
                for u in self.mods[p].units:
                    bind = Bind() if u.kind == "module" else Bind(self.mbind[p])
                    self.walk_names(self.mods[p], u, bind, calls)

    # ---------------------------------------------------------------- pass 1: sys.path and imports
    def module(self, path):
        """(sys.path statements run when the module is imported, its search path after its own top level)."""
        if path in self.done:
            return self.done[path]
        if path in self.busy:
            return [], None, None
        self.busy.add(path)
        mod = self.mods[path]
        state, ops = Paths(mod.dir), []
        self.walk_paths(mod, mod.module, state, ops)
        self.busy.discard(path)
        self.done[path] = (ops, state, None)
        return self.done[path]

    def walk_paths(self, mod: PyMod, unit: Unit, state: Paths, ops):
        """ops collects what importing the module does to sys.path: nothing under its main guard counts."""
        for line, _col, what, node, flags in unit.events:
            keep = ops if not flags & 2 else None
            if what == "syspath":
                for op in self.path_ops(mod, unit, node, line, flags):
                    state.apply(op, "syspath")
                    if keep is not None:
                        keep.append(op)
            elif what == "import" and not getattr(node, "level", 0):
                names = [a.name.split(".")[0] for a in node.names] if isinstance(node, ast.Import) else [(node.module or "").split(".")[0]]
                found = {}
                for name in names:
                    found[name] = self.find(mod, unit, line, name, state, keep)
                self.target[id(node)] = found

    def path_ops(self, mod: PyMod, unit: Unit, node, line, flags):
        via = "%s:%d" % (mod.path, line)
        if isinstance(node, ast.Call):
            kind, args = node.func.attr, node.args
            exprs = args[-1].elts if kind == "extend" and isinstance(args[-1], (ast.List, ast.Tuple)) else args[-1:]
            index = args[0].value if kind == "insert" and isinstance(args[0], ast.Constant) and isinstance(args[0].value, int) else 0
            kind = "insert" if kind == "insert" else "append"
        else:
            exprs = node.value.elts if isinstance(node.value, (ast.List, ast.Tuple)) else [node.value]
            kind, index = "insert", 0
        out = []
        for i, e in enumerate(exprs):
            segs = mod.folder(e, unit)
            if segs is None:
                self.bad_paths.append((mod.path, line, ast.unparse(e)))
            else:
                out.append((kind, index + i if kind == "insert" else 0, "/".join(segs) + "/" if segs else "", via,
                            bool(flags & 1), bool(flags & 2)))
        return out

    def find(self, mod: PyMod, unit: Unit, line, name, state: Paths, ops):
        for folder, _how, _via, _n in state.entries:
            if folder == STD:
                if name in STDLIB:
                    return None
                continue
            target = self.at.get(folder, {}).get(name)
            if not target:
                continue
            how, via = state.reason(folder)
            self.note_import(mod.path, target, how, via, line, unit.kind in ("function", "method"))
            if target != mod.path and target not in state.loaded:
                state.loaded.add(target)
                for op in self.module(target)[0]:
                    state.apply(op, "inherited")
                    if ops is not None:
                        ops.append(op)
            return target
        if name in self.stems:
            self.unresolved.setdefault((mod.path, name), (line, self.stems[name]))
        return None

    def note_import(self, src, dst, how, via, line, lazy):
        if src == dst:
            return
        a = self.imports.get((src, dst))
        if a is None:
            self.imports[(src, dst)] = {"resolution": how, "line": line, "lazy": "yes" if lazy else "no", "sites": 1}
            if via:
                self.imports[(src, dst)]["via"] = via
        else:
            a["sites"] += 1
            if not lazy:
                a["lazy"] = "no"

    # ---------------------------------------------------------------- pass 2: names and calls
    def walk_names(self, mod: PyMod, unit: Unit, bind: Bind, calls):
        """calls None: only bind (module level). False: collect what the instances of a class hold and what functions
        return. True: resolve calls."""
        if calls is not None and unit.kind in ("function", "method"):
            self.bind_params(mod, unit, bind, calls)
        for _line, _col, what, node, _flag in unit.events:
            if what == "import":
                self.bind_import(mod, node, bind)
            elif what == "assign":
                self.bind_assign(mod, unit, bind, node, calls)
            elif what == "rebind":
                for name in node:
                    bind.forget(name)
            elif what == "call" and calls:
                self.note_call(mod, unit, bind, node)
            elif what == "return" and calls is False and unit.kind in ("function", "method"):
                self.note_return(mod, unit, bind, node)
        return bind

    def member(self, path, name):
        """What <module>.<name> stands for: a definition of the module, or a name its top level binds by an import
        (`import eval as ev` in optimize.py makes optimize.ev that module)."""
        if name in self.mods[path].defs:
            return ("sym", "sym:%s::%s" % (path, name))
        got = self.mbind[path].get(name) if path in self.mbind else ()
        return got if got and got[0] in ("mod", "sym") else None

    def note_return(self, mod: PyMod, unit: Unit, bind: Bind, node):
        """A function whose every return statement gives an instance of one class returns that class."""
        if any(a <= node.lineno <= b for a, b, _ps, _fn in unit.nested):
            return
        sym = "sym:%s::%s" % (mod.path, unit.qual)
        if sym not in self.fixed:
            cls = self.klass(mod, unit, bind, node.value)
            self.returns[sym] = cls if self.returns.get(sym, cls) == cls else None

    # ---------------------------------------------------------------- what the code states of a class
    def bind_params(self, mod: PyMod, unit: Unit, bind: Bind, calls):
        """A parameter is of the class its annotation states; a function returns the class its annotation states."""
        a = unit.node.args
        for arg in a.posonlyargs + a.args + a.kwonlyargs:
            cls = self.stated(mod, unit, bind, arg.annotation)
            if cls:
                bind.vars[arg.arg] = cls
        cls = self.stated(mod, unit, bind, unit.node.returns) if calls is False else None
        if cls:
            self.returns["sym:%s::%s" % (mod.path, unit.qual)] = cls
            self.fixed.add("sym:%s::%s" % (mod.path, unit.qual))

    def stated(self, mod: PyMod, unit: Unit, bind: Bind, ann, depth=0):
        """The class of the repository an annotation names: Class, module.Class, either as a string, Optional[Class]
        or Class | None. Anything else (a list of them, a union of two classes) states no one class: None."""
        if ann is None or depth > 3:
            return None
        if isinstance(ann, ast.Constant) and isinstance(ann.value, str):
            try:
                return self.stated(mod, unit, bind, ast.parse(ann.value.strip(), mode="eval").body, depth + 1)
            except SyntaxError:
                return None
        if isinstance(ann, ast.Subscript) and getattr(ann.value, "id", getattr(ann.value, "attr", "")) == "Optional":
            return self.stated(mod, unit, bind, ann.slice, depth + 1)
        if isinstance(ann, ast.BinOp) and isinstance(ann.op, ast.BitOr):
            sides = [x for x in (ann.left, ann.right) if not (isinstance(x, ast.Constant) and x.value is None)]
            return self.stated(mod, unit, bind, sides[0], depth + 1) if len(sides) == 1 else None
        return self.class_of(mod, unit, bind, ann)

    def klass(self, mod: PyMod, unit: Unit, bind: Bind, v, depth=0):
        """The class of the instance an expression gives, from what the code states: a constructor call, a function
        whose returns give one class, self, a variable or parameter whose class is known, an attribute that the
        instances of a known class hold, a conditional expression whose arms give that class or None. A module of the
        repository that the expression gives is 'mod:<path>' (a function that returns an imported module: A-R1-03).
        None when the code does not state it: nothing is guessed."""
        if v is None or depth > 6:
            return None
        if isinstance(v, ast.Call):
            cls = self.class_of(mod, unit, bind, v.func)
            return cls if cls or not self.mbind else self.gave.get(self.callee(mod, unit, bind, v)[0])
        if isinstance(v, ast.Name):
            if self.is_self(unit, v.id, v.lineno):
                return "sym:%s::%s" % (mod.path, unit.cls)
            got = self.lookup(mod, unit, bind, v.id, v.lineno)
            return got[1] if got and got[0] == "var" else MODULE + got[1] if got and got[0] == "mod" else None
        if isinstance(v, ast.Attribute):
            owner = self.klass(mod, unit, bind, v.value, depth + 1)
            if owner and owner.startswith(MODULE):
                got = self.member(owner[len(MODULE):], v.attr)
                return MODULE + got[1] if got and got[0] == "mod" else None
            return self.attr_class(owner, v.attr) if owner else None
        if isinstance(v, ast.IfExp):                         # L-R1-03: x if c else None
            arms = {self.klass(mod, unit, bind, a, depth + 1) for a in (v.body, v.orelse) if not (isinstance(a, ast.Constant) and a.value is None)}
            return arms.pop() if len(arms) == 1 else None
        return None

    def attr_class(self, cls, attr, depth=0):
        """The class the attribute holds in the instances of cls: what its methods (or those of a base) assign to
        self.<attr> when every assignment gives the same class, or what the class body annotates."""
        if not cls.startswith("sym:"):
            return None
        path, _, cname = cls[4:].partition("::")
        known = self.held.get((path, cname), {})
        if attr in known:
            return known[attr]
        info = self.mods[path].classes.get(cname) if path in self.mods else None
        for base in info["bases"] if info and depth < 6 and path in self.mbind else ():
            b = self.class_of(self.mods[path], self.mods[path].module, self.mbind[path], base)
            got = self.attr_class(b, attr, depth + 1) if b and b != cls else None
            if got:
                return got
        return None

    def hold(self, path, cname, attr, cls):
        known = self.cattrs[(path, cname)]
        known[attr] = cls if known.get(attr, cls) == cls else None

    def bind_import(self, mod: PyMod, node, bind: Bind):
        found = self.target.get(id(node), {})
        if isinstance(node, ast.Import):
            for a in node.names:
                top = a.name.split(".")[0]
                local = a.asname or top
                if found.get(top) and (a.asname is None or "." not in a.name):
                    bind.mods[local] = found[top]
                else:
                    bind.mods.pop(local, None)
                    bind.names[local] = None
            return
        target = found.get((node.module or "").split(".")[0])
        for a in node.names:
            local = a.asname or a.name
            got = self.member(target, a.name) if target else None
            bind.mods.pop(local, None)
            if got and got[0] == "mod":
                bind.names.pop(local, None)
                bind.mods[local] = got[1]
            else:
                bind.names[local] = got[1] if got else None

    def bind_assign(self, mod: PyMod, unit: Unit, bind: Bind, node, calls):
        """Every piece of the targets takes the class its value gives; the values are read before any is bound."""
        stated = self.stated(mod, unit, bind, node.annotation) if isinstance(node, ast.AnnAssign) else None
        for target in node.targets if isinstance(node, ast.Assign) else [node.target]:
            parts = pieces(target, node.value)
            given = [stated or (None if isinstance(node, ast.AugAssign) else self.klass(mod, unit, bind, v)) for _t, v in parts]
            for (t, v), cls in zip(parts, given):
                self.bind_piece(mod, unit, bind, t, cls, calls, stated, isinstance(v, ast.Constant) and v.value is None)

    def bind_piece(self, mod: PyMod, unit: Unit, bind: Bind, t, cls, calls, stated, empty):
        maybe = empty and cls is None                        # None says only that the name may hold nothing yet
        if isinstance(t, ast.Name):
            if not maybe:
                bind.forget(t.id)
            bind.vars[t.id] = cls
            if calls is False and unit.kind == "class" and stated:
                self.hold(mod.path, unit.cls, t.id, cls)                 # a field the class body annotates
        elif (calls is False and unit.kind == "method" and isinstance(t, ast.Attribute) and isinstance(t.value, ast.Name)
              and self.is_self(unit, t.value.id, t.lineno) and not maybe):
            self.hold(mod.path, unit.cls, t.attr, cls)

    def lookup(self, mod: PyMod, unit: Unit, bind: Bind, name, line):
        """What a bare name stands for at this point: ('mod', path), ('sym', id), ('var', class id), or None."""
        inner = [(b - a, fn) for a, b, ps, fn in unit.nested if a <= line <= b and name in ps]
        if inner:                                            # a parameter of the nested function around the line
            fn = min(inner, key=lambda x: x[0])[1]
            arg = next(x for x in fn.args.posonlyargs + fn.args.args + fn.args.kwonlyargs + [fn.args.vararg, fn.args.kwarg] if x and x.arg == name)
            cls = self.stated(mod, unit, bind, arg.annotation)
            return ("var", cls) if cls else None
        scopes = unit.scopes.get(name, ())
        if len(scopes) > 1:                                  # one name, two variables in the scopes of this symbol: not followed
            return None
        mine = not scopes or 0 in scopes or any(a < line <= b for a, b, _ps, _fn in unit.nested if a in scopes)
        got = bind.get(name) if mine else ()                 # what a nested function binds as its own is not seen outside it
        if got or got is None:
            return got
        if mine and unit.kind in ("function", "method"):
            if name in unit.locals and name not in unit.globals:
                return None
        if bind.parent is not None:
            got = bind.parent.get(name)
            if got or got is None:
                return got
        return ("sym", "sym:%s::%s" % (mod.path, name)) if name in mod.defs else None

    def is_self(self, unit: Unit, name, line):
        """The first parameter of the method itself, not that of a function nested in it (a method of a class defined
        there)."""
        return unit.kind == "method" and name == unit.self_name != "" and not any(a <= line <= b and name in ps for a, b, ps, _fn in unit.nested)

    def is_class(self, sym):
        path, _, qual = sym[4:].partition("::")
        return self.mods[path].defs.get(qual) == "class"

    def class_of(self, mod: PyMod, unit: Unit, bind: Bind, f):
        """The class symbol an expression in call position names (Class, module.Class, module.module.Class), or None."""
        if isinstance(f, ast.Name):
            got = self.lookup(mod, unit, bind, f.id, f.lineno)
            return got[1] if got and got[0] == "sym" and self.is_class(got[1]) else None
        if isinstance(f, ast.Attribute):
            owner = self.module_at(mod, unit, bind, f.value)
            hit = self.member(owner, f.attr) if owner else None
            return hit[1] if hit and hit[0] == "sym" and self.is_class(hit[1]) else None
        return None

    def module_at(self, mod: PyMod, unit: Unit, bind: Bind, e, depth=0):
        """The path of the repository module a name or a chain of names gives (module, module.module), or None."""
        if isinstance(e, ast.Name):
            got = self.lookup(mod, unit, bind, e.id, e.lineno)
            return got[1] if got and got[0] == "mod" else None
        if isinstance(e, ast.Attribute) and depth < 6:
            owner = self.module_at(mod, unit, bind, e.value, depth + 1)
            got = self.member(owner, e.attr) if owner else None
            return got[1] if got and got[0] == "mod" else None
        return None

    def method(self, cls, name, depth=0):
        """The symbol of method `name` of class symbol cls, looked up through the bases the repository defines; for
        'mod:<path>', the function of that module."""
        if cls.startswith(MODULE):
            hit = self.member(cls[len(MODULE):], name)
            return hit[1] if hit and hit[0] == "sym" else None
        path, _, cname = cls[4:].partition("::")
        mod = self.mods[path]
        info = mod.classes.get(cname)
        if not info or depth > 6:
            return None
        if name in info["methods"]:
            return "sym:%s::%s.%s" % (path, cname, name)
        for base in info["bases"]:
            b = self.class_of(mod, mod.module, self.mbind[path], base)
            got = self.method(b, name, depth + 1) if b and b != cls else None
            if got:
                return got
        return None

    def callee(self, mod: PyMod, unit: Unit, bind: Bind, call):
        f = call.func
        if isinstance(f, ast.Name):
            got = self.lookup(mod, unit, bind, f.id, call.lineno)
            return (got[1], "exact") if got and got[0] == "sym" else (None, "")
        if not isinstance(f, ast.Attribute):
            return None, ""
        v, in_method = f.value, unit.kind == "method"
        if isinstance(v, ast.Name):
            if self.is_self(unit, v.id, call.lineno):
                return self.method("sym:%s::%s" % (mod.path, unit.cls), f.attr), "exact"
            got = self.lookup(mod, unit, bind, v.id, call.lineno)
            if got and got[0] == "mod":
                hit = self.member(got[1], f.attr)
                return (hit[1], "exact") if hit and hit[0] == "sym" else (None, "")
            if got and got[0] == "sym" and self.is_class(got[1]):
                return self.method(got[1], f.attr), "exact"
            if got and got[0] == "var":
                return self.method(got[1], f.attr), "name"
            return None, ""
        if isinstance(v, ast.Attribute) and isinstance(v.value, ast.Name) and not self.is_self(unit, v.value.id, call.lineno):
            got = self.lookup(mod, unit, bind, v.value.id, call.lineno)
            inner = self.member(got[1], v.attr) if got and got[0] == "mod" else None
            if inner and inner[0] == "mod":                  # module.module.function
                hit = self.member(inner[1], f.attr)
                return (hit[1], "exact") if hit and hit[0] == "sym" else (None, "")
            cls = self.class_of(mod, unit, bind, v)
            if cls:                                          # module.Class.method
                return self.method(cls, f.attr), "exact"
        if in_method and isinstance(v, ast.Call) and isinstance(v.func, ast.Name) and v.func.id == "super" and not mod.scope_at(unit, call.lineno):
            bases = mod.classes[unit.cls]["bases"]
            b = self.class_of(mod, mod.module, self.mbind[mod.path], bases[0]) if len(bases) == 1 else None
            return (self.method(b, f.attr), "exact") if b else (None, "")
        if isinstance(v, ast.Call) and self.class_of(mod, unit, bind, v.func):
            return self.method(self.class_of(mod, unit, bind, v.func), f.attr), "exact"          # Class(...).method()
        cls = self.klass(mod, unit, bind, v)                 # self.attr, a variable's attribute, what a function returns
        return (self.method(cls, f.attr), "name") if cls else (None, "")

    def note_call(self, mod: PyMod, unit: Unit, bind: Bind, call):
        dst, how = self.callee(mod, unit, bind, call)
        src = "sym:%s::%s" % (mod.path, unit.qual) if unit.qual else "file:" + mod.path
        if not dst:
            return
        self.add_call(src, dst, how, call.lineno)
        init = self.method(dst, "__init__") if self.is_class(dst) else None
        if init:                                             # an instantiation runs the constructor
            self.add_call(src, init, how, call.lineno).update(via="instantiation")

    def add_call(self, src, dst, how, line):
        if dst == src:
            return {}
        a = self.calls.get((src, dst))
        if a is None:
            a = self.calls[(src, dst)] = {"resolution": how, "line": line, "count": 1}
        else:
            a["count"] += 1
            if how == "exact":
                a["resolution"] = "exact"
        return a


def parse_all(g: Graph, paths):
    """PyMod of every Python file that parses; a file that does not is reported, not fatal."""
    mods = {}
    for p in paths:
        text = g.files.text(p)
        if text is None:
            continue
        try:
            mods[p] = PyMod(p, text)
        except (SyntaxError, ValueError, RecursionError) as ex:
            g.bad("warning", "G1", "python.parse", g.schema.block_of(p), p, "not parsed by ast: %s" % ex)
    return mods


def extract(g: Graph, mods):
    """Symbols, imports and calls into the graph; returns the resolver (the candidate lists use its findings)."""
    nest = "sym" in g.schema.types["contains"]["src"]        # the schema decides whether a class contains its methods
    for p, mod in sorted(mods.items()):
        block = g.schema.block_of(p)
        for qual, kind, a, b, is_async in mod.syms:
            sid = "sym:%s::%s" % (p, qual)
            if sid in g.nodes:                               # defined twice (if / else): the first definition stands
                continue
            attrs = {"sym_kind": kind, "end_line": b, "language": "python"}
            if is_async:
                attrs["async"] = "yes"
            if kind == "method":
                attrs["class"] = qual.rsplit(".", 1)[0]
            g.node(sid, "sym", block, path=p, line=a, label=qual, attrs=attrs)
            g.edge("sym:%s::%s" % (p, attrs["class"]) if nest and kind == "method" else "file:" + p, "contains", sid)
    r = Resolver(mods)
    r.run()
    for (src, dst), a in sorted(r.imports.items()):
        g.edge("file:" + src, "imports", "file:" + dst, where="%s:%d" % (src, a["line"]),
               attrs={k: v for k, v in a.items() if k != "line"})
    for (src, dst), a in sorted(r.calls.items()):
        if dst in g.nodes and src in g.nodes:
            g.edge(src, "calls", dst, where="%s:%d" % (src.split(":", 1)[1].split("::")[0], a["line"]),
                   attrs={k: v for k, v in a.items() if k != "line"})
    g.notes["syspath_unresolved"] = sorted(r.bad_paths)
    g.notes["imports_unresolved"] = sorted((p, line, name, cands) for (p, name), (line, cands) in r.unresolved.items())
    return r

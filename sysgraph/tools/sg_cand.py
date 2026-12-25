"""The candidate lists (sysgraph/process/CHARTER.md §7): what the program sees in the code that a curated node or
edge of the owning block should account for. Every candidate has a stable key. It is open until the sources account
for it by the rule of its list (ACCOUNT below) or the dismissed.jsonl of its block names the key with a reason.

Python 3.11, standard library only. Imported by build.py.
"""
import ast
import collections
import hashlib
import json
import re

import sg_text
from sg_base import BLOCK_IDS, REASON_MIN, Graph, ext_of, guard, kind_of, parent_dir, path_of_id, read_jsonl, text_field
from sg_python import PyMod

LISTS = ("cli", "env", "data", "proc", "dynload", "mcptool", "mcpserver", "route", "call", "nocaller")
ACCOUNT = {
    "cli": "a cmd node of that script (the node of that very subcommand when the key names one) with an exposes edge into it",
    "env": "a reads edge from a node of that file to env:<NAME>; a key that ends in :set (an assignment, setdefault, update or removal): a writes edge",
    "data": "a curated edge (or a mechanical imports edge) between a node of that file and a node whose path, or whose pattern, ends in that name",
    "proc": "an invokes edge whose source is the symbol around the launch; or the file or a cmd of the file, with an evidence quote inside that symbol (anywhere in the file for a launch at module level)",
    "dynload": "a curated imports edge (dynamic=yes) from the file with an evidence quote inside the symbol around the call (anywhere in the file at module level)",
    "mcptool": "the mcptool node of that id with an exposes edge and at least one offers edge into it",
    "mcpserver": "the node mcp:<name> with a served_by edge",
    "route": "the node api:<METHOD> <route> with a handled_by edge (a mount: an api node of that path with handled_by or serves)",
    "call": "a calls_api edge from a node of that file to an api node of that method and route (a parameter {...} of the route matches a computed part ${...} of the call, nothing else does), also when the node is a route no server declares (attrs declared=no)",
    "nocaller": "a curated calls edge (dynamic=yes) into that function or method: a call the program cannot see (TypeScript: an exported function or class used by name)",
}
NOCALLER = ("no call the program resolves enters %s: write calls (attrs dynamic=yes) from each caller, the call site as evidence; "
            "or dismiss it with a reason that names the framework that calls it; or, when nothing calls it, with a reason that "
            "begins `dead:` and says how you looked")
DEAD = "dead:"                                 # a dismissal that begins so says nothing calls the code: STATUS lists it
LAUNCH = {"subprocess": {"run", "call", "check_call", "check_output", "Popen", "getoutput", "getstatusoutput"},
          "os": {"system", "popen", "startfile", "posix_spawn", "posix_spawnp"},
          "asyncio": {"create_subprocess_exec", "create_subprocess_shell"}}
LOADERS = {"importlib.import_module", "importlib.util.spec_from_file_location", "runpy.run_path", "runpy.run_module"}
ENV_SET = {"setdefault", "pop", "update", "__setitem__", "__delitem__"}
HTTP = {"get", "post", "put", "delete", "patch", "head", "options", "websocket"}
SHELL_EXT = {"ps1", "sh", "bat", "cmd"}
DATA_EXT = {"json", "jsonl", "csv", "sqlite", "db", "md", "txt", "pdf", "tex", "log", "npy", "html", "htm", "xlsx",
            "xls", "docx", "png", "jpg", "jpeg", "yaml", "yml", "toml", "xml", "mmd", "lock", "zip", "ini", "cfg"}
PATHLIKE = re.compile(r"[\w.\-/\\]+\Z")
ENV_LINE = re.compile(r"^\s*#?\s*([A-Za-z_][A-Za-z0-9_]*)\s*=")
TS_ENV = re.compile(r"(?:import\.meta\.env|process\.env|loadEnv\([^)]*\))\.([A-Za-z_][A-Za-z0-9_]*)")
TS_FETCH = re.compile(r"\bfetch\(\s*")
TS_WRAPPER = re.compile(r"function\s+([A-Za-z_$][\w$]*)\s*(?:<[^()]*?>)?\(\s*([A-Za-z_$][\w$]*)[^)]*?\)[^{]*\{(?:(?!\n\}).)*?\bfetch\(\s*`([^`$]*)\$\{\2\}`", re.S)
TS_IMPORTED = re.compile(r"""(?m)^[ \t]*import\s+(?:type\s+)?([^;'"`]*?)\s*from\s*["']([^"']+)["'][ \t]*;?""")
TS_NOISE = re.compile(r"""//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'|^[ \t]*export\s*(?:\{[^}]*\}|default\s+[\w$]+)[^\n]*""", re.S | re.M)
TS_STRING = re.compile(r"""(["'`])((?:\\.|(?!\1).)*)\1""", re.S)


def collect(g: Graph, mods):
    """Every candidate of the repository, by key."""
    found = {}
    env_keys = env_example(g)
    names = {n["path"].rsplit("/", 1)[-1] for n in g.nodes.values() if n["kind"] == "file"}
    files = [PyFile(g, found, p, mod, env_keys, names) for p, mod in sorted(mods.items())]
    makers = env_makers(files)
    for f in files:
        f.run(makers)
    for n in sorted(g.nodes.values(), key=lambda n: n["id"]):
        if n["kind"] != "file":
            continue
        p, ext = n["path"], ext_of(n["path"])
        if ext in SHELL_EXT:
            add(g, found, "cli:" + p, "cli", p, 1, "", "cmd:%s, exposed by file:%s" % (p, p))
        elif p.rsplit("/", 1)[-1] == "package.json":
            npm_scripts(g, found, p)
        elif ext == "json":
            mcp_servers(g, found, p)
        elif ext in ("ts", "tsx", "js", "jsx", "mjs"):
            ts_env(g, found, p)
    ts_calls(g, found)
    for p, line, name, cands in g.notes.get("imports_unresolved", []):
        add(g, found, "dynload:%s:import %s" % (p, name), "dynload", p, line, "import " + name,
            "the program finds %d files of that name and no path statement that decides" % len(cands))
    g.notes["env_example_keys"] = sorted(env_keys)
    return found


def add(g: Graph, found, key, lst, path, line, text, hint, span=None):
    c = found.get(key)
    if c is None:
        found[key] = {"key": key, "list": lst, "block": g.schema.block_of(path), "path": path, "line": line,
                      "state": "open", "by": "", "text": " ".join(text.split())[:200], "hint": hint, "sites": 1,
                      "span": span}
    else:
        c["sites"] += 1
        if line < c["line"]:                                 # the first site in the file is shown: its line with its own text
            c["line"], c["text"] = line, " ".join(text.split())[:200]


def env_example(g: Graph):
    """Key names of every .env.example of the universe (commented keys too); a .env itself is never opened."""
    keys = set()
    for n in g.nodes.values():
        if n["kind"] == "file" and n["path"].rsplit("/", 1)[-1] == ".env.example":
            for line in g.files.lines(n["path"]) or []:
                m = ENV_LINE.match(line)
                if m:
                    keys.add(m.group(1))
    return keys


# ---------------------------------------------------------------- Python
def loop_names(node, strings):
    """{loop variable: its literal values} of `for x in ("a", "b")` and `for k, v in (("a", "1"), ("b", "2"))`."""
    if isinstance(node.target, ast.Name) and strings(node.iter):
        return {node.target.id: strings(node.iter)}
    rows = node.iter.elts if isinstance(node.iter, (ast.Tuple, ast.List)) else []
    names = node.target.elts if isinstance(node.target, ast.Tuple) else []
    cols = [strings(r) for r in rows]
    if rows and names and all(isinstance(n, ast.Name) for n in names) and all(c and len(c) == len(names) for c in cols):
        return {n.id: [c[i] for c in cols] for i, n in enumerate(names)}
    return {}


def walk(tree, strings):
    """(node, literal for-loops around it, is the tail of a concatenation) for every node, f-string parts aside."""
    stack = [(tree, {}, False)]
    while stack:
        node, loops, tail = stack.pop()
        yield node, loops, tail
        inner = loops
        if isinstance(node, ast.For) and loop_names(node, strings):
            inner = dict(loops, **loop_names(node, strings))
        for child in ast.iter_child_nodes(node):
            if isinstance(node, ast.JoinedStr) and isinstance(child, ast.Constant):
                continue                                     # read with its f-string, not alone
            glued = isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add) and child is node.right
            stack.append((child, inner, glued))


def own_nodes(fn):
    """The nodes of a function's own body: what a nested function or class holds is not its own."""
    stack = list(ast.iter_child_nodes(fn))
    while stack:
        node = stack.pop()
        yield node
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda, ast.ClassDef)):
            stack.extend(ast.iter_child_nodes(node))


def env_makers(files):
    """Names of the functions that return an environment: one they made from os.environ, or took from the call of
    such a function (hence the repetition until none is added). A call is matched by the function's name alone."""
    makers, grew = set(), True
    while grew:
        grew = False
        for f in files:
            for fn in ast.walk(f.mod.tree):
                if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)) and fn.name not in makers and f.returns_env(fn, makers):
                    makers.add(fn.name)
                    grew = True
    return makers


class PyFile:
    """The candidates of one Python file."""

    def __init__(self, g: Graph, found, path, mod: PyMod, env_keys, names):
        self.g, self.found, self.p, self.mod, self.env_keys, self.names = g, found, path, mod, env_keys, names
        self.lines = mod.text.splitlines()
        self.is_mcp = bool(re.search(r"\bFastMCP\b|^\s*(?:from|import)\s+mcp\b", mod.text, re.M))
        self.is_web = bool(re.search(r"\b(?:FastAPI|Starlette|APIRouter)\b", mod.text))
        self.positionals = []
        self.copies = set()                  # (symbol, variable) of the variables that hold an environment
        self.set_keys = set()                # id() of the literals that name a key the code sets: not read as literals again

    def add(self, key, lst, line, hint, span=None):
        text = self.lines[line - 1] if 0 < line <= len(self.lines) else ""
        add(self.g, self.found, key, lst, self.p, line, text, hint, span)

    def strings(self, node, depth=0):
        """The values of a literal tuple, list or set of strings (also through one module constant), else None."""
        if isinstance(node, ast.Name) and depth < 2 and node.id in self.mod.consts:
            return self.strings(self.mod.consts[node.id], depth + 1)
        if isinstance(node, (ast.Tuple, ast.List, ast.Set)) and node.elts and all(
                isinstance(e, ast.Constant) and isinstance(e.value, str) for e in node.elts):
            return [e.value for e in node.elts]
        return None

    def text_of(self, node):
        """A string constant, directly or through a module constant, else None."""
        if isinstance(node, ast.Name) and node.id in self.mod.consts:
            node = self.mod.consts[node.id]
        return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None

    def dotted(self, f):
        """'subprocess.run' for sp.run or a from-imported run; '' when f is not a name of a standard module."""
        parts = []
        while isinstance(f, ast.Attribute):
            parts.append(f.attr)
            f = f.value
        if not isinstance(f, ast.Name):
            return ""
        head = self.mod.alias.get(f.id) or self.mod.from_std.get(f.id)
        return ".".join([head] + parts[::-1]) if head else ""

    def is_environ(self, node):
        return self.dotted(node) == "os.environ"

    def env_made(self, v, makers):
        """Is the value an environment: os.environ, dict(os.environ), os.environ.copy(), {**os.environ},
        os.environ | {...}, a dict comprehension over it, or what a function of the repository that returns one gives."""
        if isinstance(v, ast.Call):
            f = v.func
            if isinstance(f, ast.Name):
                return f.id in makers or (f.id == "dict" and bool(v.args) and self.is_environ(v.args[0]))
            return isinstance(f, ast.Attribute) and (f.attr in makers or (f.attr == "copy" and self.is_environ(f.value)))
        if isinstance(v, ast.DictComp):
            it = v.generators[0].iter
            items = isinstance(it, ast.Call) and isinstance(it.func, ast.Attribute) and it.func.attr == "items"
            return self.is_environ(it.func.value if items else it)
        if isinstance(v, ast.Dict):
            return any(k is None and self.is_environ(x) for k, x in zip(v.keys, v.values))
        if isinstance(v, ast.BinOp) and isinstance(v.op, ast.BitOr):
            return self.is_environ(v.left)
        return self.is_environ(v)

    def returns_env(self, fn, makers):
        """Does the function return an environment (env_made), directly or through a variable of its own body."""
        own = list(own_nodes(fn))
        made = {t.id for n in own if isinstance(n, ast.Assign) and self.env_made(n.value, makers)
                for t in n.targets if isinstance(t, ast.Name)}
        return any(isinstance(n, ast.Return) and n.value is not None
                   and (self.env_made(n.value, makers) or (isinstance(n.value, ast.Name) and n.value.id in made)) for n in own)

    def env_copies(self, makers):
        """(symbol, variable) of every variable that holds an environment: the one a child process is given."""
        return {(self.mod.sym_at(n.lineno), t.id) for n in ast.walk(self.mod.tree)
                if isinstance(n, ast.Assign) and self.env_made(n.value, makers) for t in n.targets if isinstance(t, ast.Name)}

    def is_env(self, node):
        """os.environ itself, or a variable of the same symbol that holds an environment."""
        if self.is_environ(node):
            return True
        return isinstance(node, ast.Name) and (self.mod.sym_at(node.lineno), node.id) in self.copies

    def run(self, makers=frozenset()):
        self.copies = self.env_copies(makers)
        for node, loops, tail in walk(self.mod.tree, self.strings):
            if isinstance(node, ast.Call):
                self.call(node, loops)
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                self.decorators(node)
            elif isinstance(node, ast.Subscript) and not isinstance(node.ctx, ast.Load) and self.is_env(node.value):
                self.env(node.slice, node.lineno, loops, True)
            elif isinstance(node, ast.Subscript) and isinstance(node.ctx, ast.Load) and self.dotted(node.value) == "os.environ":
                self.env(node.slice, node.lineno)
            elif isinstance(node, ast.Compare) and len(node.ops) == 1 and isinstance(node.ops[0], (ast.In, ast.NotIn)) \
                    and self.dotted(node.comparators[0]) == "os.environ":
                self.env(node.left, node.lineno)
            elif isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in self.mod.doc_nodes and id(node) not in self.set_keys:
                self.literal(node.value, node.lineno, tail)
            elif isinstance(node, ast.JoinedStr):
                self.literal("".join(v.value if isinstance(v, ast.Constant) else "\0" for v in node.values), node.lineno, tail)
        self.entry()

    # ------------------------------------------------ entry points
    def entry(self):
        if not self.mod.main_line:
            return
        first = min(self.positionals, default=None)
        subs = first[2] if first else None
        hint = "cmd:%s%%s, exposed by file:%s or the symbol that parses the arguments" % (self.p, self.p)
        if subs:
            for s in subs:
                self.add("cli:%s %s" % (self.p, s), "cli", first[0], hint % (" " + s))
        else:
            self.add("cli:" + self.p, "cli", self.mod.main_line, hint % "")

    def argument(self, node):
        """add_argument("name", choices=(...)): the first positional of the file with literal choices names subcommands."""
        name = self.text_of(node.args[0]) if node.args else None
        if name and not name.startswith("-"):
            choices = next((k.value for k in node.keywords if k.arg == "choices"), None)
            self.positionals.append((node.lineno, node.col_offset, self.strings(choices) if choices is not None else None))

    # ------------------------------------------------ calls
    def call(self, node, loops):
        f, name = node.func, self.dotted(node.func)
        module, _, attr = name.rpartition(".")
        where = self.mod.sym_at(node.lineno)
        if attr in LAUNCH.get(module, ()) or (module == "os" and (attr.startswith("exec") or attr.startswith("spawn"))):
            self.site("proc", node, where, name, "invokes from sym:%s::%s to what is started (cmd, file or ext)" % (self.p, where)
                      if where else "invokes from file:%s to what is started (cmd, file or ext)" % self.p)
        elif name in LOADERS or (isinstance(f, ast.Name) and f.id == "__import__"):
            self.site("dynload", node, where, name or "__import__", "imports with attrs dynamic=yes from file:%s to each file it loads" % self.p)
        elif name in ("os.getenv", "os.environ.get") and node.args:
            self.env(node.args[0], node.lineno)
        elif name == "os.putenv" and node.args:
            self.env(node.args[0], node.lineno, loops, True)
        elif isinstance(f, ast.Attribute) and f.attr in ENV_SET and self.is_env(f.value):
            self.env_set(node, loops)
        elif isinstance(f, ast.Attribute) and f.attr == "add_argument":
            self.argument(node)
        elif isinstance(f, ast.Attribute) and f.attr == "add_tool" and self.is_mcp:
            self.add_tool(node, loops)
        elif isinstance(f, ast.Attribute) and f.attr == "mount" and self.is_web and node.args:
            route = self.text_of(node.args[0])
            if route and route.startswith("/"):
                self.add("route:MOUNT " + route, "route", node.lineno, "an api node of the path %s with serves (what is served) or handled_by" % route)

    def site(self, lst, node, where, name, hint):
        code = " ".join(ast.unparse(node).split())
        key = "%s:%s::%s:%s:%s" % (lst, self.p, where or "<module>", name, hashlib.sha1(code.encode("utf-8")).hexdigest()[:8])
        span = next(((a, b) for q, _k, a, b, _x in self.mod.syms if q == where), None) if where else None
        self.add(key, lst, node.lineno, hint, span)

    def add_tool(self, node, loops):
        arg = next((k.value for k in node.keywords if k.arg == "name"), None)
        names = [self.text_of(arg)] if arg is not None and self.text_of(arg) else loops.get(arg.id) if isinstance(arg, ast.Name) else None
        if arg is None and node.args and isinstance(node.args[0], ast.Name):
            names = [node.args[0].id]                        # the function's own name is the tool's name
        if not names:
            names = ["*" + " ".join(ast.unparse(node).split())[:60]]
        for name in names:
            self.tool(name, node.lineno)

    def tool(self, name, line):
        self.add("mcptool:%s::%s" % (self.p, name), "mcptool", line,
                 "the node mcptool:%s::%s, exposes from its function, offers from every server that gives it" % (self.p, name))

    def decorators(self, fn):
        for d in fn.decorator_list:
            call = d if isinstance(d, ast.Call) else None
            f = call.func if call else d
            if not isinstance(f, ast.Attribute):
                continue
            if f.attr == "tool" and self.is_mcp:
                arg = next((k.value for k in call.keywords if k.arg == "name"), None) if call else None
                self.tool(self.text_of(arg) if arg is not None and self.text_of(arg) else fn.name, d.lineno)
            elif f.attr in HTTP and self.is_web and call and call.args:
                route = self.text_of(call.args[0])
                if route and route.startswith("/"):
                    where = self.mod.sym_at(fn.lineno)
                    self.add("route:%s %s" % (f.attr.upper(), route), "route", d.lineno,
                             "api:%s %s, handled_by sym:%s::%s" % (f.attr.upper(), route, self.p, where or fn.name))

    # ------------------------------------------------ environment and data names
    def env(self, key, line, loops=None, sets=False):
        """One candidate per key name; a key the program cannot read as a literal is kept as *<expression>."""
        names = [self.text_of(key)] if self.text_of(key) is not None else (loops or {}).get(key.id) if isinstance(key, ast.Name) else None
        self.set_keys |= {id(key)} if sets else set()
        for name in names or ["*" + " ".join(ast.unparse(key).split())[:60]]:
            verb, tail = ("writes", ":set") if sets else ("reads", "")
            hint = "%s from a node of %s to env:%s%s" % (verb, self.p, name, " (the code sets or removes the key)" if sets else "")
            if name.startswith("*"):
                hint = "a computed key: dismiss it with a reason that says which keys it can be (%s edges to those keys are welcome)" % verb
            self.add("env:%s:%s%s" % (self.p, name, tail), "env", line, hint)

    def env_set(self, node, loops):
        """setdefault(key, ...), pop(key), update(KEY=..., ...) or update({...}) on the environment or a copy of it."""
        if node.func.attr != "update":
            if node.args:
                self.env(node.args[0], node.lineno, loops, True)
            return
        keys = [ast.Constant(k.arg) for k in node.keywords if k.arg]
        for arg in node.args:
            keys += [k for k in arg.keys if k is not None] if isinstance(arg, ast.Dict) else [arg]
        for key in keys:
            self.env(key, node.lineno, loops, True)

    def literal(self, s, line, tail):
        s = s.strip()
        key = s[:-1] if s.endswith("=") else s
        if key in self.env_keys:
            self.add("env:%s:%s" % (self.p, key), "env", line, "reads from a node of %s to env:%s (a key of .env.example)" % (self.p, key))
            return
        name = data_name(s, self.names, tail)
        if name and name != self.p.rsplit("/", 1)[-1]:
            self.add("data:%s:%s" % (self.p, name), "data", line,
                     "reads, writes, generates, invokes ... between a node of %s and the file, table or pattern named %s" % (self.p, name))


def data_name(s, names, tail=False):
    """The file name a string literal ends in, or ''. \\0 stands for a formatted value of an f-string."""
    if not s or len(s) > 200 or "://" in s or s.endswith(("/", "\\")):
        return ""
    name = s.replace("\\", "/").rsplit("/", 1)[-1]
    if "\0" in name or not PATHLIKE.match(name) or (tail and name == s and name not in names):
        return ""                                            # a family of names, or the end of a longer name
    if not PATHLIKE.match(s.replace("\0", "x")):
        return ""
    stem, dot, ext = name.rpartition(".")
    if name in names or (dot and stem.strip(".") and ext.lower() in DATA_EXT and not stem.replace(".", "").isdigit()):
        return name
    return ""


# ---------------------------------------------------------------- other files
def npm_scripts(g: Graph, found, path):
    try:
        scripts = json.loads(g.files.text(path) or "{}").get("scripts", {})
    except (ValueError, AttributeError):
        return
    folder = parent_dir(path).rstrip("/") or "."
    for name in scripts if isinstance(scripts, dict) else ():
        add(g, found, "cli:npm:%s@%s" % (name, folder), "cli", path, 1, "%s: %s" % (name, scripts[name]),
            "cmd:npm:%s@%s, exposed by file:%s" % (name, folder, path))


def mcp_servers(g: Graph, found, path):
    text = g.files.text(path)
    if not text or "mcpServers" not in text:
        return
    try:
        servers = json.loads(text).get("mcpServers", {})
    except (ValueError, AttributeError):
        return
    for name in servers if isinstance(servers, dict) else ():
        add(g, found, "mcpserver:%s:%s" % (path, name), "mcpserver", path, 1, "mcpServers.%s" % name,
            "the node mcp:%s with served_by to its module" % name)


def ts_env(g: Graph, found, path):
    text = g.files.text(path) or ""
    for m in TS_ENV.finditer(text):
        line = text.count("\n", 0, m.start()) + 1
        add(g, found, "env:%s:%s" % (path, m.group(1)), "env", path, line, text.splitlines()[line - 1],
            "reads from a node of %s to env:%s" % (path, m.group(1)))


def ts_calls(g: Graph, found):
    """fetch() of a literal route, and calls of a wrapper function that prefixes its first argument (regex, best effort)."""
    texts = {n["path"]: g.files.text(n["path"]) or "" for n in g.nodes.values()
             if n["kind"] == "file" and ext_of(n["path"]) in ("ts", "tsx")}
    wrappers = {}
    for p, text in texts.items():
        for m in TS_WRAPPER.finditer(text):
            default = re.search(r"\bmethod\s*=\s*[\"'](\w+)[\"']", m.group(0))
            wrappers[m.group(1)] = (m.group(3), default.group(1) if default else "*", p)
    g.notes["ts_wrappers"] = sorted("%s in %s prefixes %s" % (k, v[2], v[0]) for k, v in wrappers.items())
    for p, text in sorted(texts.items()):
        own = {prefix + "{}" for prefix, _d, home in wrappers.values() if home == p}
        for m in TS_FETCH.finditer(text):
            ts_fetch(g, found, p, text, m.end(), own)
        for name, (prefix, default, _home) in wrappers.items():
            for m in re.finditer(r"(?<![\w$.])%s\s*(?:<[^()]*?>)?\(\s*" % re.escape(name), text):
                if not text[:m.start()].rstrip().endswith("function"):
                    ts_wrapped(g, found, p, text, m.end(), prefix, default)


def ts_args(text, at):
    """The text of a call's arguments from `at` (just after the opening parenthesis) to its closing parenthesis."""
    depth, i, quote = 1, at, ""
    while i < len(text) and depth:
        c = text[i]
        if quote:
            i += 1 if c == "\\" else 0
            quote = "" if c == quote else quote
        elif c in "\"'`":
            quote = c
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        i += 1
    return text[at:i - 1]


def ts_route(lit):
    """A template literal as a route: ${...} becomes {}, the query string is cut."""
    return re.sub(r"\$\{[^}]*\}", "{}", lit).split("?", 1)[0]


def ts_method(rest, default):
    m = re.search(r"\bmethod\s*:\s*[\"'](\w+)[\"']", rest)
    if m:
        return m.group(1).upper()
    return "*" if re.search(r"\bmethod\b", rest) else default


def ts_fetch(g: Graph, found, p, text, at, own):
    args = ts_args(text, at)
    line = text.count("\n", 0, at) + 1
    src = text.splitlines()[line - 1]
    m = TS_STRING.match(args)
    if m and ts_route(m.group(2)) in own:
        return                                               # a wrapper's own fetch: its callers are the candidates
    if not m:
        expr = " ".join(args.split(",", 1)[0].split())[:60]
        add(g, found, "call:%s:* *%s" % (p, expr), "call", p, line, src, "a fetch of a computed address: say in a dismissal what it fetches, or write calls_api")
        return
    route = ts_route(m.group(2))
    method = ts_method(args[m.end():], "GET")
    add(g, found, "call:%s:%s %s" % (p, method, route), "call", p, line, src, "calls_api from a node of %s to api:%s %s" % (p, method, route))


def ts_wrapped(g: Graph, found, p, text, at, prefix, default):
    args = ts_args(text, at)
    line = text.count("\n", 0, at) + 1
    m = TS_STRING.match(args)
    if not m:
        return
    rest = args[m.end():].lstrip()
    second = TS_STRING.match(rest[1:].lstrip()) if rest.startswith(",") else None
    method = second.group(2).upper() if second else default if not rest.startswith(",") else "*"
    route = prefix + ts_route(m.group(2))
    add(g, found, "call:%s:%s %s" % (p, method, route), "call", p, line, text.splitlines()[line - 1],
        "calls_api from a node of %s to api:%s %s" % (p, method, route))


# ---------------------------------------------------------------- accounting
class Index:
    """The curated edges by the file of their source, by their ends, and the mechanical imports."""

    def __init__(self, g: Graph):
        self.g = g
        self.out, self.into, self.outof, self.touch = (collections.defaultdict(list) for _ in range(4))
        for e in g.edges.values():
            curated = e["source"] != "mech"
            if curated:
                self.out[path_of_id(e["src"])].append(e)
                self.into[e["dst"]].append(e)
                self.outof[e["src"]].append(e)
            if curated or e["type"] == "imports":
                for a, b in ((e["src"], e["dst"]), (e["dst"], e["src"])):
                    self.touch[path_of_id(a)].append((e, b))

    def has(self, edges, etype):
        return next((e for e in edges if e["type"] == etype), None)


def edge_text(e):
    return "%s --%s--> %s" % (e["src"], e["type"], e["dst"])


def last_name(nid):
    if kind_of(nid) == "pat":
        return nid[4:].rstrip("/").rsplit("/", 1)[-1]
    return path_of_id(nid).rsplit("/", 1)[-1]


def route_form(route):
    return re.sub(r"\{[^}]*\}", "{}", route).rstrip("/") or "/"



def in_span(e, c):
    """Does an evidence of the edge lie in the candidate's file, inside the symbol around the site?"""
    for path, lines in e.get("ev_at", ()):
        if path == c["path"] and (c["span"] is None or any(c["span"][0] <= n <= c["span"][1] for n in lines)):
            return True
    return False


def around(g: Graph, nid, c):
    """Is nid a symbol of the candidate's file (a class, say) whose lines contain the site?"""
    n = g.nodes.get(nid)
    return bool(n and n["kind"] == "sym" and n["path"] == c["path"] and n["line"] <= c["line"] <= n["attrs"].get("end_line", 0))


def accounted(g: Graph, ix: Index, c):
    """The node or edge that accounts for the candidate by the rule of its list, or ''."""
    key, lst, p = c["key"], c["list"], c["path"]
    rest = key.split(":", 1)[1]
    if lst == "cli":
        ids = ["cmd:" + rest] if "cmd:" + rest in g.nodes else []
        if not ids and not rest.startswith("npm:") and rest == p:
            ids = sorted(i for i in g.nodes if i.startswith("cmd:" + p + " "))
        return next((i for i in ids if ix.has(ix.into[i], "exposes")), "")
    if lst == "env":
        name, sets = rest[len(p) + 1:], rest.endswith(":set")
        dst = "env:" + (name[:-4] if sets else name)
        e = next((e for e in ix.out[p] if e["type"] == ("writes" if sets else "reads") and e["dst"] == dst), None)
        return edge_text(e) if e else ""
    if lst == "data":
        name = rest[len(p) + 1:]
        e = next((e for e, other in ix.touch[p] if last_name(other) == name), None)
        return edge_text(e) if e else ""
    if lst in ("proc", "dynload"):
        etype, sym = ("invokes", "sym:%s::%s" % (p, rest[len(p) + 2:].split(":", 1)[0])) if lst == "proc" else ("imports", "")
        for e in ix.out[p]:
            if e["type"] == etype and (lst == "proc" or e["attrs"].get("dynamic") == "yes"):
                if e["src"] == sym or around(g, e["src"], c) or (kind_of(e["src"]) in ("file", "cmd") and in_span(e, c)):
                    return edge_text(e)
        return ""
    if lst == "mcptool":
        ok = key in g.nodes and ix.has(ix.into[key], "exposes") and ix.has(ix.into[key], "offers")
        return key if ok else ""
    if lst == "mcpserver":
        nid = "mcp:" + rest[len(p) + 1:]
        return nid if nid in g.nodes and ix.has(ix.outof[nid], "served_by") else ""
    if lst == "route":
        method, _, route = rest.partition(" ")
        if method == "MOUNT":
            ids = [i for i, n in g.nodes.items() if n["kind"] == "api" and i.split(" ", 1)[-1] == route]
            return next((i for i in ids if ix.has(ix.outof[i], "handled_by") or ix.has(ix.outof[i], "serves")), "")
        nid = "api:" + rest
        return nid if nid in g.nodes and ix.has(ix.outof[nid], "handled_by") else ""
    if lst == "nocaller":
        e = ix.has(ix.into["sym:" + rest], "calls")
        return edge_text(e) if e else ""
    if lst == "call":
        method, _, route = rest[len(p) + 1:].partition(" ")
        for e in ix.out[p]:
            if e["type"] == "calls_api":
                m2, _, r2 = e["dst"][4:].partition(" ")
                if (method == "*" or m2 == method) and not route.startswith("*") and route_form(r2) == route_form(route):
                    return edge_text(e)
    return ""


def stale_key(path, mentioned):
    return "stale:%s:%s" % (path, mentioned)


def cite_key(path, line, cited):
    """S117: the key of a dismissed.jsonl row that explains a section citation naming no spec: file, line, §n."""
    return "cite:%s:%d:%s" % (path, line, cited)


def nocallers(g: Graph, found):
    """O14: the Python functions and methods no call the program resolves enters, apart from the code behind an entry
    (the source of an exposes edge), the handler of a route (the end of a handled_by edge) and the methods the
    language calls (__name__). Listed when the curated sources are merged: the two exemptions are curated edges. The
    exported TypeScript functions and classes follow (ts_nocallers, S134)."""
    called = {dst for (_src, etype, dst), e in g.edges.items() if etype == "calls" and e["source"] != "curated"}
    entry = {src for (src, etype, _dst) in g.edges if etype == "exposes"} | {dst for (_src, etype, dst) in g.edges if etype == "handled_by"}
    for nid, n in sorted(g.nodes.items()):
        if n["kind"] != "sym" or n["attrs"].get("language") != "python" or n["attrs"].get("sym_kind") not in ("function", "method"):
            continue
        name = nid.rsplit("::", 1)[1].rsplit(".", 1)[-1]
        if nid in called or nid in entry or (name.startswith("__") and name.endswith("__")):
            continue
        lines = g.files.lines(n["path"]) or []
        add(g, found, "nocaller:" + nid[4:], "nocaller", n["path"], n["line"], lines[n["line"] - 1] if 0 < n["line"] <= len(lines) else "", NOCALLER % nid)
    ts_nocallers(g, found, called | entry)


def ts_nocallers(g: Graph, found, called):
    """S134: an exported TypeScript function or class that is used by name (called, written as a JSX element or
    handed over as a value) in its own file or in a file that imports it, and that no calls edge enters. The program
    resolves no TypeScript call, so each is an open candidate until a block writes the call or dismisses it. A use is
    the name as an identifier outside comments, strings, import statements, export lists and its own declaration."""
    importers, files = collections.defaultdict(list), {n["path"] for n in g.nodes.values() if n["kind"] == "file"}
    for (src, etype, dst) in g.edges:
        if etype == "imports" and src.startswith("file:") and ext_of(src) in ("ts", "tsx") and dst.startswith("file:"):
            importers[dst[5:]].append(src[5:])
    for nid, n in sorted(g.nodes.items()):
        a = n["attrs"]
        if n["kind"] != "sym" or a.get("language") != "typescript" or a.get("sym_kind") not in ("function", "class") or nid in called:
            continue
        name = nid.rsplit("::", 1)[1]
        used = ts_used(g, n["path"], n["path"], name, n["line"]) or next(
            (u for p in sorted(importers.get(n["path"], ())) for u in [ts_used(g, p, n["path"], ts_local(g, files, p, n["path"], name, a.get("default")))] if u), "")
        if used:
            lines = g.files.lines(n["path"]) or []
            add(g, found, "nocaller:" + nid[4:], "nocaller", n["path"], n["line"], lines[n["line"] - 1] if 0 < n["line"] <= len(lines) else "",
                "used at %s; " % used + NOCALLER % nid)


def ts_local(g: Graph, files, path, home, name, default):
    """The name under which the file `path` imports the symbol `name` of `home` (a default export may be renamed)."""
    for m in TS_IMPORTED.finditer(g.files.text(path) or ""):
        if sg_text.ts_target(files, path, m.group(2)) != home:
            continue
        clause = m.group(1)
        named = re.search(r"\{([^}]*)\}", clause)
        for part in (named.group(1).split(",") if named else ()):
            bits = part.replace("type ", "").split(" as ")
            if bits[0].strip() == name:
                return bits[-1].strip()
        first = clause.split("{")[0].split(",")[0].strip()
        if default and first and not first.startswith("*"):
            return first
    return ""


def ts_used(g: Graph, path, home, name, own_line=0):
    """'path:line' of the first use of `name` in the file, or ''. In its own file the declaration does not count."""
    text = g.files.text(path) or ""
    if not name or name not in text:
        return ""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))
    text = TS_NOISE.sub(blank, TS_IMPORTED.sub(blank, text))
    for m in re.finditer(r"(?<![\w$.])%s(?![\w$])" % re.escape(name), text):
        line = text.count("\n", 0, m.start()) + 1
        before = text[text.rfind("\n", 0, m.start()) + 1:m.start()]
        if path == home and line == own_line and re.search(r"\b(?:function\*?|class|const|let|var)\s*$", before):
            continue
        return "%s:%d" % (path, line)
    return ""


def settle(g: Graph, found):
    """State of every candidate: accounted, dismissed or open; and the dismissals checked (gate G5). A dismissal
    whose key starts with stale: explains a stale path mention, one whose key starts with cite: a section citation
    that names no spec (S117); neither closes a gate."""
    nocallers(g, found)
    ix = Index(g)
    for c in found.values():
        c["by"] = accounted(g, ix, c)
        c["state"] = "accounted" if c["by"] else "open"
    stale = {stale_key(p, t): g.schema.block_of(p) for p, _line, t in g.notes.get("stale_mentions", ())}
    nospec = g.notes.get("cites_nospec", set())
    cites = {cite_key(*r[:3]): (g.schema.block_of(r[0]), r[:3] in nospec) for r in g.notes.get("cites_unresolved", ())}
    g.notes["stale_explained"], g.notes["cites_dismissed"] = {}, {}
    for b in BLOCK_IDS:
        seen = set()
        for i, row in read_jsonl(g, b, "dismissed.jsonl"):
            where = "sysgraph/blocks/%s/dismissed.jsonl:%d" % (b, i)
            key = text_field(row, "candidate")
            fn, pool = (explain, stale) if key.startswith("stale:") else (explain_cite, cites) if key.startswith("cite:") else (dismiss, found)
            guard(g, b, where, fn, g, pool, b, where, row, seen)
    g.candidates = sorted(found.values(), key=lambda c: (c["list"], c["key"]))


def explain(g: Graph, stale, b, where, row, seen):
    key, reason = text_field(row, "candidate"), text_field(row, "reason")
    if key not in stale:
        g.bad("warning", "G5", "dismiss.stale", b, where, "no stale mention has the key %r (any more)" % key)
    elif stale[key] != b:
        g.bad("error", "G5", "dismiss.block", b, where, "%s is a mention in a file of block %s: only its owner explains it" % (key, stale[key]))
    elif key in seen:
        g.bad("warning", "G5", "dismiss.duplicate", b, where, "%s is explained twice" % key)
    elif len(reason) < REASON_MIN:
        g.bad("error", "G5", "dismiss.reason", b, where, "%s is explained without a reason that says what the path is" % key)
    else:
        g.notes["stale_explained"][key] = "%s: %s" % (where, reason[:200])
    seen.add(key)


def explain_cite(g: Graph, cites, b, where, row, seen):
    """S117: a citation that names no spec of the repository, explained by the block of the citing file; it closes
    no gate. A citation that names a spec is explained by a specifies edge from the section meant instead."""
    key, reason = text_field(row, "candidate"), text_field(row, "reason")
    home, nospec = cites.get(key, ("", False))
    if not home:
        g.bad("warning", "G5", "dismiss.stale", b, where, "no unresolved section citation has the key %r (any more)" % key)
    elif not nospec:
        g.bad("error", "G5", "dismiss.cite", b, where, "%s names a spec of the repository: explain it with a specifies edge from the "
              "section meant, the citing line as evidence" % key)
    elif home != b:
        g.bad("error", "G5", "dismiss.block", b, where, "%s is a citation in a file of block %s: only its owner explains it" % (key, home))
    elif key in seen:
        g.bad("warning", "G5", "dismiss.duplicate", b, where, "%s is explained twice" % key)
    elif len(reason) < REASON_MIN:
        g.bad("error", "G5", "dismiss.reason", b, where, "%s is explained without a reason that says what the citation names" % key)
    else:
        g.notes["cites_dismissed"][key] = "%s: %s" % (where, reason[:200])
    seen.add(key)


def dismiss(g: Graph, found, b, where, row, seen):
    key, reason = text_field(row, "candidate"), text_field(row, "reason")
    c = found.get(key)
    if c is None:
        g.bad("warning", "G5", "dismiss.stale", b, where, "no candidate has the key %r (any more)" % key)
    elif c["block"] != b:
        g.bad("error", "G5", "dismiss.block", b, where, "%s is a candidate of block %s: only its owner dismisses it" % (key, c["block"]))
    elif key in seen:
        g.bad("warning", "G5", "dismiss.duplicate", b, where, "%s is dismissed twice" % key)
    elif len(reason) < REASON_MIN:
        g.bad("error", "G5", "dismiss.reason", b, where, "%s is dismissed without a reason that says what the occurrence is" % key)
    elif c["state"] == "accounted":
        g.bad("warning", "G5", "dismiss.redundant", b, where, "%s is accounted for by %s: the dismissal is not needed" % (key, c["by"]))
    else:
        c["state"], c["by"] = "dismissed", "%s: %s" % (where, reason[:160])
        if c["list"] == "nocaller" and reason.startswith(DEAD):
            g.notes.setdefault("dead", []).append(("sym:" + key.split(":", 1)[1], "%s: %s" % (where, reason[:200])))
    seen.add(key)

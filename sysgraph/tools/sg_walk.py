"""How a change travels through the graph (sysgraph/sysgraph_spec.md §4.2, §4.3): the walk behind `query.py impact` and
`query.py path --flow`, and behind the build's report on the carrying relation.

What an edge type does is read from schema/edge_types.csv and from nowhere else: `impact` carries a change to the far
end, from where it travels on; `notify` has the far end run or re-read and stops there; `flow` is the direction in
which control passes or data moves when the system runs. The rules of containers are applied here and nowhere else:

- the start of a walk stands for itself and everything inside it; a node the walk reaches stands for itself only (a
  symbol, section or table never for its file);
- an edge that ends on a directory, a set, a folder pattern or the repository root applies to the directories, files,
  sets and patterns inside it; a notifying edge also passes from a file to what the file contains (CONTAINER_NOTIFIES);
- the nearest producer is the node's: a generates or writes edge on a folder stands for a node inside only when the
  node has no such edge of its own, of either type, and no folder between the two has one (PRODUCING): its code acts
  on the folder as a whole or writes files in it for which the folder stands, and no walk enters another node by it;
- a class holds the data for its methods: a reads or writes edge at a class applies to them (HELD);
- a file a change reached as code keeps its bytes: the edges that read them (BYTES_OUT) are followed from a file only
  when it is the start or was reached by an edge that changes them (BYTES_IN).

Python 3.11, standard library only. Imported by query.py and sg_out.py.
"""
import collections

from sg_base import MEMBER_KINDS, Schema, is_group

FLOW_END = {"src>dst": "src", "dst>src": "dst"}
CONTAINER_NOTIFIES = True                    # a test, spec or document bound to a file is listed for its symbols too
PRODUCING = ("generates", "writes")          # the types a folder passes down only to nodes without a producer of their own
HELD = ("reads", "writes")                   # the types by which a class holds data for its methods
BYTES_OUT = ("reads", "serves")              # the types that take the bytes of the file they end on
BYTES_IN = ("writes", "generates")           # the types that change them
STOPPED, HOLDER = "stopped", "holder"        # how a container's edges apply to a node inside it (see places)


class Walk:
    def __init__(self, schema: Schema, kinds, edges):
        """kinds: {node id: kind}; edges: dicts with src, type and dst, in a fixed order."""
        self.types, self.kind = schema.types, kinds
        self.out, self.inc = collections.defaultdict(list), collections.defaultdict(list)
        self.parent, self.children = {}, collections.defaultdict(list)
        self.made = set()                    # the nodes that have a producing edge of their own
        for e in edges:
            self.out[e["src"]].append(e)
            self.inc[e["dst"]].append(e)
            if e["type"] == "contains":
                self.parent[e["dst"]] = e["src"]
                self.children[e["src"]].append(e["dst"])
            elif e["type"] in PRODUCING:
                self.made.add(e["dst"])

    # ---------------------------------------------------------------- containment
    # contains is a tree when the extractors are right; a cycle (which the build reports as G4 tree) must end a walk
    def up(self, n):
        """The containers of a node, nearest first."""
        out, seen = [], {n}
        while self.parent.get(n, n) not in seen:
            n = self.parent[n]
            seen.add(n)
            out.append(n)
        return out

    def inner(self, n):
        """What the node contains, all the way down."""
        out, stack, seen = [], [n], {n}
        while stack:
            for c in self.children[stack.pop()]:
                if c not in seen:
                    seen.add(c)
                    out.append(c)
                    stack.append(c)
        return out

    def members(self, n, stop=()):
        """The directories, files, sets and patterns inside a group node; what a file contains is not among them.
        A member named in `stop` is left out with everything inside it."""
        out, stack, seen = [], [n], {n}
        while stack:
            for c in self.children[stack.pop()]:
                if self.kind.get(c) in MEMBER_KINDS and c not in seen and c not in stop:
                    seen.add(c)
                    out.append(c)
                    if is_group(c):
                        stack.append(c)
        return out

    def methods(self, n):
        """The methods of a class: the symbols a symbol contains."""
        return [c for c in self.children[n] if self.kind.get(c) == "sym"] if self.kind.get(n) == "sym" else []

    def makers(self, n):
        """The containers whose generates and writes edges stand for n: none when n has a producing edge of its own,
        else those up to the nearest one that has (the nearest producer)."""
        out = []
        for c in self.up(n) if n not in self.made else ():
            out.append(c)
            if c in self.made:
                break
        return out

    def places(self, n, column):
        """(node, container or '', how) for the nodes whose edges apply to n: itself, and the containers an edge
        passes down from. For a notifying edge every container. For a carrying edge the group nodes above a member
        (STOPPED where a nearer producer ends the producing types) and the class of a method (HOLDER: only the
        data its instances hold)."""
        ups, out = self.up(n), [(n, "", "")]
        if column != "impact" and CONTAINER_NOTIFIES:
            return out + [(c, c, "") for c in ups]
        if self.kind.get(n) in MEMBER_KINDS:
            reach = set(self.makers(n))
            return out + [(c, c, "" if c in reach else STOPPED) for c in ups]
        if ups and self.kind.get(n) == "sym" and self.kind.get(ups[0]) == "sym":
            out.append((ups[0], ups[0], HOLDER))
        return out

    @staticmethod
    def applies(e, place, how):
        """Does an edge at a container apply to the node inside, by the way the container passes edges down?"""
        if how == STOPPED:
            return not (e["type"] in PRODUCING and e["dst"] == place)
        return how != HOLDER or (e["type"] in HELD and e["src"] == place)

    def within(self, to, e):
        """The nodes inside `to` that an edge reaching it reaches as well: the members of a group (for a producing
        edge that ends on it, those it stands for), the methods of a class that holds the data."""
        if is_group(to):
            return self.members(to, self.made if e["type"] in PRODUCING and e["dst"] == to else ())
        return self.methods(to) if e["type"] in HELD and e["src"] == to else []

    def unreached(self, folder):
        """How many of the nodes inside a folder a producing edge on it does not stand for: those with a producing
        edge of their own, and those in a folder inside that has one."""
        return len(self.members(folder)) - len(self.members(folder, self.made))

    def bound(self, n, rules):
        """The governs edges by which one of the given rules binds n: on the node itself or on a container of it,
        nearest first (a rule on a folder or a file applies to everything inside)."""
        return [e for place, _via, _how in self.places(n, "notify") for e in self.inc[place]
                if e["type"] == "governs" and e["src"] in rules]

    # ---------------------------------------------------------------- change
    def steps(self, n, column, up=False, dims=None):
        """(far node, edge, the container the edge is bound to or '') for every edge that carries (column impact) or
        notifies (column notify) a change of n; with up, the mirror: the nodes whose change reaches n."""
        for place, via, how in self.places(n, column):
            for at_src, edges in ((True, self.out[place]), (False, self.inc[place])):
                for e in edges:
                    t = self.types.get(e["type"])
                    if t is None or (dims and t["dim"] not in dims) or not self.applies(e, place, how):
                        continue
                    if t[column] in ("src>dst" if at_src != up else "dst>src", "both"):
                        yield (e["dst"] if at_src else e["src"]), e, via

    def carried(self, n, up=False, dims=None):
        """(node, edge, container on n's side, container on the far side) for every node a change of n is carried to
        in one step: a group node brings the members inside it, a class that holds the data its methods."""
        for to, e, via in self.steps(n, "impact", up, dims):
            yield to, e, via, ""
            for m in self.within(to, e):
                yield m, e, via, to

    def keeps(self, to, e, up):
        """Is a file reached through e reached with all its edges? Downstream: yes when the edge changes its bytes;
        reached as code (a call, an import, what it reads) it keeps them, and their readers are not told. Upstream,
        the mirror: a file reached from a reader of its bytes depends on what writes them, and on nothing its code
        does. Every other kind of node has one state."""
        if self.kind.get(to) != "file":
            return True
        return not (e["type"] in BYTES_OUT and e["src"] != to) if up else e["type"] in BYTES_IN and e["src"] != to

    def passes(self, at, whole, e, up):
        """May the change leave `at` through e? Everything leaves a node reached with all its edges; from a file
        reached otherwise, downstream all but the readers of its bytes, upstream only the writers of them."""
        if whole:
            return True
        return e["type"] in BYTES_IN and e["src"] != at if up else not (e["type"] in BYTES_OUT and e["src"] != at)

    def arcs(self, key, up=False, dims=None):
        """((node, whole), edge, container on the near side, container on the far side) for every state the change
        passes to from one state of a node. A file has two states (keeps); the start of a walk is whole."""
        at, whole = key
        for to, e, via, inside in self.carried(at, up, dims):
            if self.passes(at, whole, e, up):
                yield (to, self.keeps(to, e, up)), e, via, inside

    def spread(self, start, up=False, dims=None):
        """{(node, whole): (distance, edge, the state it came from, container on the near side, container on the far
        side)}: the start and what is inside it at distance 0, then every state the change is carried to, by the
        shortest way, in the order found. A file reached as code and later with its bytes has both states."""
        seen = {(n, True): (0, None, None, "", "") for n in [start] + self.inner(start)}
        queue = collections.deque(seen)
        while queue:
            at = queue.popleft()
            for to, e, via, inside in self.arcs(at, up, dims):
                if to not in seen and (to[0], True) not in seen:
                    seen[to] = (seen[at][0] + 1, e, at, via, inside)
                    queue.append(to)
        return seen

    def layers(self, start, up=False, dims=None):
        """{node: (distance, edge, from, container on the near side, container on the far side)}: every node of
        spread() at the distance it is first reached."""
        out = {}
        for (n, _whole), (d, e, frm, via, inside) in self.spread(start, up, dims).items():
            out.setdefault(n, (d, e, frm[0] if frm else None, via, inside))
        return out

    def trail(self, start, goals, up=False, dims=None):
        """The shortest chain by which a change of the start is carried to one of the goal nodes: (the node it leaves
        from, the goal it reaches, [(node, edge, from, container on the near side, container on the far side)]), or
        None when the graph has none. Among goals at the same distance the first of `goals` is taken."""
        seen = self.spread(start, up, dims)
        hits = [k for k in seen if k[0] in goals]
        if not hits:
            return None
        key, hops = min(hits, key=lambda k: (seen[k][0], goals.index(k[0]), not k[1])), []
        goal = key[0]
        while seen[key][1] is not None:
            _d, e, frm, via, inside = seen[key]
            hops.append((key[0], e, frm[0], via, inside))
            key = frm
        return key[0], goal, hops[::-1]

    def notified(self, nodes, up=False, dims=None, skip=()):
        """{node: [(edge, from, container)]} for what a change of the given nodes has run or re-read."""
        out = {}
        for n in nodes:
            for to, e, via in self.steps(n, "notify", up, dims):
                if to not in skip:
                    out.setdefault(to, []).append((e, n, via))
        return out

    def components(self):
        """(arcs, nodes with an arc, parts): the size of the carrying relation, and its strongly connected components
        of more than one node, largest first. An arc a -> b: one edge carries a change of a to b. Inside a component
        every node is carried to every other by a walk as spread() takes it: the components are those of the states
        (a file reached as code is another state than the file with its bytes), a part lists the nodes of its
        states."""
        first = {n: sorted({to for to, _e, _v, _i in self.carried(n)} - {n}) for n in sorted(self.kind)}
        touched = {n for n, v in first.items() if v} | {to for v in first.values() for to in v}
        states = [(n, whole) for n in sorted(self.kind) for whole in ((True, False) if self.kind[n] == "file" else (True,))]
        succ = {key: sorted({to for to, _e, _v, _i in self.arcs(key)} - {key}) for key in states}
        parts = {tuple(sorted({n for n, _whole in part})) for part in strong(succ)}
        parts = sorted((list(p) for p in parts if len(p) > 1), key=lambda p: (-len(p), p[0]))
        return sum(len(v) for v in first.values()), len(touched), parts

    # ---------------------------------------------------------------- flow
    def flow_end(self, e):
        """The end a flow step leaves an edge from ('src' or 'dst'), or None for a type that is no flow step: the
        column `flow` says it, and nothing is derived (`none` means no step)."""
        t = self.types.get(e["type"])
        return FLOW_END.get(t["flow"]) if t else None

    def flow_steps(self, n, dims=None):
        """(next node, edge, container the edge is bound to, container of the next node the edge is bound to) for
        every flow edge that leaves n: an edge on a container of n applies to n, and an edge that reaches a group or
        a class that holds the data reaches what is inside it (places, within)."""
        for place, via, how in self.places(n, "impact"):
            for e in self.out[place] + self.inc[place]:
                end = self.flow_end(e)
                if end and e[end] == place and (not dims or self.types[e["type"]]["dim"] in dims) and self.applies(e, place, how):
                    to = e["dst" if end == "src" else "src"]
                    yield to, e, via, ""
                    for m in self.within(to, e):
                        yield m, e, via, to

    def flow_path(self, src, dst, dims=None):
        """The shortest flow walk from src (or a node inside it) to dst (or a node inside it) as a list of
        (from, to, edge, container on the near side, container on the far side), or None. Among walks of the same
        length one that ends on dst itself is taken before one that ends inside it (as trail does)."""
        goal = {dst} | set(self.inner(dst))
        prev = {n: None for n in [src] + self.inner(src)}
        level = list(prev)
        hits = [n for n in level if n in goal]
        while level and not hits:
            reached = []
            for at in level:
                for to, e, via, inside in self.flow_steps(at, dims):
                    if to not in prev:
                        prev[to] = (at, to, e, via, inside)
                        reached.append(to)
            level, hits = reached, [n for n in reached if n in goal]
        if not hits:
            return None
        hit, hops = dst if dst in hits else hits[0], []
        while prev[hit] is not None:
            hops.append(prev[hit])
            hit = prev[hit][0]
        return hops[::-1]


def strong(succ):
    """The strongly connected components of {node: [successors]}, each a list of nodes (Tarjan, without recursion)."""
    index, low, on, stack, parts = {}, {}, set(), [], []
    for root in succ:
        if root in index:
            continue
        work = [(root, iter(succ[root]))]
        index[root] = low[root] = len(index)
        stack.append(root)
        on.add(root)
        while work:
            node, it = work[-1]
            nxt = next(it, None)
            if nxt is None:
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[node])
                if low[node] == index[node]:
                    part = []
                    while not part or part[-1] != node:
                        part.append(stack.pop())
                        on.discard(part[-1])
                    parts.append(part)
            elif nxt not in index:
                index[nxt] = low[nxt] = len(index)
                stack.append(nxt)
                on.add(nxt)
                work.append((nxt, iter(succ.get(nxt, ()))))
            elif nxt in on:
                low[node] = min(low[node], index[nxt])
    return parts

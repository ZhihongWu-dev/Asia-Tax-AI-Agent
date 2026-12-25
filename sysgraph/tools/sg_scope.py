"""The scope rules (sysgraph/process/CHARTER.md §4.3): what the owner has put out of maintenance stays in the graph
and is marked. schema/scope.csv, the supervisor's table, states the rules and binds nodes to them. Here every rule
becomes a conv node and every binding a governs edge, both mechanical; `query.py brief` and STATUS.md read them.

Python 3.11, standard library only. Imported by sg_curated.py and sg_out.py.
"""
import re

from sg_base import SCOPE_TABLE, Graph, edge_name

RULE = re.compile(r"scope\.[a-z0-9][a-z0-9._\-]*\Z")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}\Z")
NOT_MAINTAINED = "not_maintained"
STATES = (NOT_MAINTAINED,)               # the states the tools act on: a rule in any other would mark nothing


def bad(g: Graph, code, line, message):
    g.bad("error", "G1", code, "", "%s:%d" % (SCOPE_TABLE, line), message)


def rules(g: Graph):
    """One conv node per row without a target: the rule, its state, since when, and the owner's words as label."""
    for line, r in g.schema.scope:
        nid = "conv:" + r["rule"]
        if r["target"]:
            continue
        if not (RULE.match(r["rule"]) and r["state"] in STATES and DATE.match(r["since"]) and r["text"]):
            bad(g, "scope.form", line, "a rule is scope.<name> with its state (%s), the day since when (YYYY-MM-DD) and the owner's words as text" % ", ".join(STATES))
        elif nid in g.nodes:
            bad(g, "scope.duplicate", line, "%s is stated twice (first at %s)" % (nid, g.nodes[nid]["decl"][0]))
        else:
            g.node(nid, "conv", g.schema.block_of(SCOPE_TABLE), path=SCOPE_TABLE, line=line, label=r["text"],
                   attrs={"state": r["state"], "since": r["since"]}, decl=["%s:%d" % (SCOPE_TABLE, line)])


def bind(g: Graph, near):
    """One governs edge per row with a target, from the rule's node to the node the row binds."""
    for line, r in g.schema.scope:
        src, dst = "conv:" + r["rule"], r["target"]
        if not dst:
            continue
        rule, old = g.nodes.get(src), g.edges.get((src, "governs", dst))
        if rule is None or rule["source"] != "mech":
            bad(g, "scope.rule", line, "%s is bound to %r, but no row without a target states that rule" % (dst, r["rule"]))
        elif r["state"] or r["since"] or not r["text"]:
            bad(g, "scope.form", line, "a binding says why in text; state and since stand in the rule's own row")
        elif dst not in g.nodes or dst == src:
            bad(g, "scope.target", line, "%s binds %s, which is %s" % (r["rule"], dst, "the rule itself" if dst == src else "no node (%s)" % near.of(dst)))
        elif old:
            bad(g, "scope.duplicate", line, "%s is bound twice (first at %s)" % (edge_name(src, "governs", dst), old["where"]))
        else:
            g.edge(src, "governs", dst, where="%s:%d" % (SCOPE_TABLE, line), attrs={"text": r["text"]})


def unkept(nodes):
    """The ids of the rules that put a part out of maintenance; nodes: {id: node with kind, source and attrs}."""
    return {nid for nid, n in nodes.items() if n["kind"] == "conv" and n["source"] == "mech" and n["attrs"].get("state") == NOT_MAINTAINED}

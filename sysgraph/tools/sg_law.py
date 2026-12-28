"""Law content, dimension D7 (sysgraph/sysgraph_spec.md §2.2): jurisdictions, documents and parameters of the
library, rules, decisions, variables and predicates of the rule layer, how they hang together, and the golden tests
of each rule (D5). Read from database/jurisdiction.csv, database/doc.csv, database/param.csv, rule/rule.csv,
rule/decision.csv, rule/variable.csv, rule/predicate.csv and rule/rule_test.csv only; database/clause.csv is never
opened. The document of a citation is the part before '#'; the rule of a test is its test_id before the last dot.

Python 3.11, standard library only. Imported by build.py.
"""
import collections
import csv
import io
import re

from sg_base import Graph

JUR, DOC, PARAM = "database/jurisdiction.csv", "database/doc.csv", "database/param.csv"
RULE, DECISION, VARIABLE = "rule/rule.csv", "rule/decision.csv", "rule/variable.csv"
PREDICATE, TEST = "rule/predicate.csv", "rule/rule_test.csv"
PRED_USE = re.compile(r"\bpred\(\s*([A-Za-z_][A-Za-z0-9_]*)\s*\)")
PARAM_REF = re.compile(r"\$([A-Za-z0-9_][\w.\-]*)")
DOTTED = re.compile(r"[\w\-]+(?:\.[\w\-]+)+")              # the form of a param_id: $id in a condition, rate:id in an effect
WORD = re.compile(r"(?<![\w.$])[A-Za-z_][A-Za-z0-9_]*")
QUOTED = re.compile(r"'[^']*'|\"[^\"]*\"")
SCHEDULE = re.compile(r"\bschedule:(\S+?)_bracket_1_rate\b")  # a progressive schedule: every <base>_bracket_<n>_rate / _upper
SCHEDULE_VARS = ("other_taxable_income", "amount_payee_ccy")   # what the evaluator puts through it (rule/tools/eval.py schedule_value)
LISTED = re.compile(r"\blisted\(\s*([\w\-]+(?:\.[\w\-]+)*)\s*,\s*[A-Za-z_]\w*\s*\)")   # listed(<prefix>, <var>): param <prefix>_<value>


def rows(g: Graph, path):
    text = g.files.text(path) if "file:" + path in g.nodes else None
    return list(csv.DictReader(io.StringIO(text, newline=""))) if text else []


class Law:
    def __init__(self, g: Graph):
        self.g, self.miss = g, collections.Counter()
        self.codes = [r["code"] for r in rows(g, JUR) if r.get("code")]
        self.texts = collections.defaultdict(list)           # document id -> the files of database/text and database/ocr named after it
        for p in g.universe:
            if p.startswith(("database/text/", "database/ocr/")):
                self.texts[p.rsplit("/", 1)[-1].rsplit(".", 1)[0]].append(p)

    def node(self, table, kind, key, label, **attrs):
        nid = "%s:%s" % (kind, key)
        if nid in self.g.nodes:
            self.miss["%s ids that occur twice in %s" % (kind, table)] += 1
            return None
        self.g.node(nid, kind, self.g.schema.block_of(table), path=table, label=label[:120], attrs={k: v for k, v in attrs.items() if v})
        if "table:" + table in self.g.nodes:
            self.g.edge("table:" + table, "contains", nid)
        return nid

    def link(self, src, etype, kind, key, what, **attrs):
        dst = "%s:%s" % (kind, key)
        if dst in self.g.nodes:
            e = self.g.edge(src, etype, dst, where=self.g.nodes[src]["path"])
            for k, v in attrs.items():
                e["attrs"][k] = ";".join(sorted(set(filter(None, e["attrs"].get(k, "").split(";") + [v]))))
        else:
            self.miss[what] += 1

    def jurs(self, src, scope):
        """cn -> jur:cn; a pair such as cn-kr -> both; anything else (intl) -> nothing."""
        parts = scope.split("-")
        if all(p in self.codes for p in parts):
            for p in parts:
                self.g.edge(src, "in_jur", "jur:" + p, where=self.g.nodes[src]["path"])
        else:
            self.miss["in_jur: scope %r is not made of jurisdiction codes" % scope] += 1

    def cites(self, src, cite_ids):
        for cite in filter(None, (c.strip() for c in cite_ids.split(";"))):
            doc, _, clause = cite.partition("#")
            self.link(src, "cites", "lawdoc", doc, "cites: no document %r in %s" % (doc, DOC), clauses=clause)

    def stored(self, nid, doc_id, file):
        for p in ["database/" + file] * bool(file) + sorted(self.texts.get(doc_id, [])):
            dst = self.g.set_of.get(p) or ("file:" + p if "file:" + p in self.g.nodes else "")
            if dst:
                self.g.edge(nid, "stored_as", dst, where=DOC)
            else:
                self.miss["stored_as: %s is no file node and in no set" % ("the original" if p.startswith("database/raw") else "a text")] += 1


def load(g: Graph):
    law = Law(g)
    for r in rows(g, JUR):
        g.node("jur:" + r["code"], "jur", g.schema.block_of(JUR), path=JUR, label=r.get("name", ""), attrs={"currency": r.get("currency", "")})
    slots = sorted({r["slot_key"].split("|")[2] for r in rows(g, RULE) if r["slot_key"].count("|") == 3} | {r["slot"] for r in rows(g, PARAM) if r.get("slot")})
    for s in slots:
        g.node("slot:" + s, "slot", g.schema.block_of(RULE), path=RULE, label=s)
    for r in rows(g, DOC):
        nid = law.node(DOC, "lawdoc", r["id"], r["title"], type=r["type"], jur=r["jur"], lang=r["lang"], effective_from=r["effective_from"], effective_to=r["effective_to"])
        if nid:
            law.jurs(nid, r["jur"])
            law.stored(nid, r["id"], r["file"])
    for r in rows(g, PARAM):
        nid = law.node(PARAM, "param", r["param_id"], r["name"], subject=r["subject"], unit=r["unit"], effective_from=r["effective_from"], effective_to=r["effective_to"])
        if nid:
            law.jurs(nid, r["scope"])
            law.link(nid, "in_slot", "slot", r["slot"], "in_slot: param without slot")
            law.cites(nid, r["cite_id"])
    for r in rows(g, DECISION):                              # one row per clause a decision rests on
        nid = "lawdec:" + r["id"]
        if nid not in g.nodes:
            law.node(DECISION, "lawdec", r["id"], r["statement"])
            law.jurs(nid, r["id"].split("-")[1] if r["id"].count("-") >= 2 else r["id"])
        law.cites(nid, r["cite_id"])
    names = [r["name"] for r in rows(g, VARIABLE)]
    for r in rows(g, VARIABLE):
        law.node(VARIABLE, "var", r["name"], r["name"], var_kind=r["kind"], type=r["type"])
    for r in rows(g, VARIABLE):                              # a derived variable reads the facts it is computed from
        for v in filter(None, (x.strip() for x in (r.get("inputs") or "").split(";"))):
            law.link("var:" + r["name"], "uses_var", "var", v, "uses_var: an input of a derived variable is no variable of %s" % VARIABLE, via="inputs")
    for r in rows(g, PREDICATE):                             # a judgment question with the clauses and variables of its factors
        nid = law.node(PREDICATE, "pred", r["key"], r["question"], favourable=r["favourable"])
        if nid:
            law.cites(nid, r["factors_cite"])
            for v in filter(None, (x.strip() for x in r["factor_vars"].split(";"))):
                law.link(nid, "uses_var", "var", v, "uses_var: a factor variable of a predicate is no variable of %s" % VARIABLE)
    rules = rows(g, RULE)
    for r in rules:
        law.node(RULE, "rule", r["rule_id"], r["rule_id"], slot_key=r["slot_key"], effective_from=r["effective_from"], effective_to=r["effective_to"])
    params = {r["param_id"] for r in rows(g, PARAM)}
    for r in rules:
        rule_edges(law, r, set(names), params)
    golden_tests(g, law)
    g.notes["law"] = ["`%s`: %d" % kv for kv in sorted(law.miss.items())] or ["every reference of the eight tables resolved"]


def golden_tests(g: Graph, law: Law):
    """tests from the test table to each rule it holds tests of: test_id = <rule_id>.<n> (rule/rule_layer_spec.md §2.6).
    A rule without a test is a defect only when it reads a variable or a predicate: the rule layer asks the tests T,
    F and U of such a rule alone (§7 there, error 7), a rule with the condition `true` cannot be false or unknown."""
    count = collections.Counter(r["test_id"].rsplit(".", 1)[0] for r in rows(g, TEST) if r.get("test_id"))
    for rule_id, n in sorted(count.items()):
        if "rule:" + rule_id in g.nodes and "table:" + TEST in g.nodes:
            g.edge("table:" + TEST, "tests", "rule:" + rule_id, where=TEST, attrs={"tests": n})
        else:
            law.miss["tests: the test_id names no rule of %s" % RULE] += n
    bare = sorted(nid[5:] for nid, n in g.nodes.items() if n["kind"] == "rule" and nid[5:] not in count)
    reading = {src for (src, etype, _dst), e in g.edges.items() if etype in ("uses_var", "uses_pred") and e["attrs"].get("via") != "schedule"}   # its condition reads
    g.notes["rules_untested"] = [r for r in bare if "rule:" + r in reading]
    if len(bare) > len(g.notes["rules_untested"]):           # the rule layer asks a test only of a rule that can be false or unknown
        law.miss["tests: rules without a test that read no variable and no predicate (no defect)"] += len(bare) - len(g.notes["rules_untested"])


def rule_edges(law: Law, r, names, params):
    """The first part of the cell key jur|subject|slot|counterparty is the rule's jurisdiction, the third its slot."""
    nid = "rule:" + r["rule_id"]
    key = r["slot_key"].split("|")
    law.jurs(nid, key[0])
    if len(key) == 4:
        law.link(nid, "in_slot", "slot", key[2], "in_slot: rule without slot")
    law.cites(nid, r["cite_ids"])
    for d in filter(None, (x.strip() for x in r["decision_ids"].split(";"))):
        law.link(nid, "interpreted_by", "lawdec", d, "interpreted_by: no decision of that id in %s" % DECISION)
    for o in filter(None, (x.strip() for x in r["overrides"].split(";"))):
        if ":" in o:
            law.miss["overrides: a class of rules (%s), not one rule: no edge" % o.split(":")[0]] += 1
        else:
            law.link(nid, "overrides", "rule", o, "overrides: no rule of that id")
    body = r["condition"] + " " + r["effect"] + " " + r["procedure"]
    for p in sorted(set(DOTTED.findall(body)) & params):
        law.link(nid, "uses_param", "param", p, "uses_param")
    for prefix in sorted(set(LISTED.findall(r["condition"]))):    # rule/rule_layer_spec.md §3: the parameter <prefix>_<value of var>
        family = sorted(p for p in params if p.startswith(prefix + "_"))
        for p in family:
            law.link(nid, "uses_param", "param", p, "uses_param", via="listed")
        if not family:
            law.miss["uses_param: listed(%s, ...) names no parameter %s_<x> of %s" % (prefix, prefix, PARAM)] += 1
    for base in SCHEDULE.findall(r["effect"]):                   # the effect names the first rate only; the condition names no variable
        for p in sorted(p for p in params if re.fullmatch(re.escape(base) + r"_bracket_\d+_(rate|upper)", p)):
            law.link(nid, "uses_param", "param", p, "uses_param", via="schedule")
        for v in SCHEDULE_VARS:
            law.link(nid, "uses_var", "var", v, "uses_var", via="schedule")
    for p in sorted({m.rstrip(".") for m in PARAM_REF.findall(body)} - params):
        law.miss["uses_param: $name is no param_id of %s" % PARAM] += 1
    for key in sorted(set(PRED_USE.findall(r["condition"]))):
        law.link(nid, "uses_pred", "pred", key, "uses_pred: pred(<key>) names no key of %s" % PREDICATE)
    plain = QUOTED.sub(" ", DOTTED.sub(" ", PARAM_REF.sub(" ", PRED_USE.sub(" ", r["condition"]))))
    for w in sorted(set(WORD.findall(plain)) & names):
        law.link(nid, "uses_var", "var", w, "uses_var")

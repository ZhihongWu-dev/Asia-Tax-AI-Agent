#!/usr/bin/env python
"""Export of the law library and the rule layer as plain CSV and JSON, for readers without access to the project's Supabase.

  python export/export.py [--out export/out] [--as-of YYYY-MM-DD]

Reads only the local tables (database/*.csv, rule/*.csv) and export/mapping.csv; it never connects to a remote library and
is not part of the system's run. Writes:
  tables/<table>.csv and .json   the library and rule tables as they stand (the law texts, clause.csv and text/, are left out)
  jurisdictions/<jur>.json       per jurisdiction, each concept of mapping.csv: its value, or a record that the law has none,
                                 or not collected
  summary.csv                    the same, one row per jurisdiction and concept
  treaties.csv / treaties.json   dividend articles of the treaties: reduced rate, holding thresholds, other rate
  mapping.csv                    the concept-to-field mapping used (a draft until the target format is fixed); a name @any
                                 derives yes from any parameter of the slot
  manifest.json                  date, as-of date, the commit of the tables, row counts and sha256 of every file written
                                 by this run; a file the previous manifest listed and this run did not write is deleted,
                                 when the name is a relative path inside --out (anything else in that list is ignored)
"""
import argparse
import csv
import hashlib
import json
import subprocess
import sys
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = Path(__file__).resolve().parent
TABLES = {"database": ["param", "decision", "doc", "treaty", "treaty_list", "jurisdiction", "superseded", "scope"],
          "rule": ["rule", "variable", "predicate", "decision"]}
TREATY_NAMES = ("dividend_rate_reduced", "holding_pct_min", "holding_months_min", "dividend_rate_other")
WRITTEN = []                                                    # the files of this run, for the manifest


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields=None):
    fields = fields or (list(rows[0]) if rows else [])
    path.parent.mkdir(parents=True, exist_ok=True)
    WRITTEN.append(path)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    WRITTEN.append(path)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1), encoding="utf-8")


def in_force(row, as_of):
    start, end = row.get("effective_from") or "", row.get("effective_to") or ""
    return (not start or start <= as_of) and (not end or end >= as_of) and not row.get("superseded_by")


def number(text):
    try:
        x = float(text)
        return int(x) if x.is_integer() else x
    except (TypeError, ValueError):
        return text


def param_view(p):
    return {"param_id": p["param_id"], "value": number(p["value"]), "unit": p["unit"], "cite_id": p["cite_id"], "quote": p["quote"],
            "effective_from": p["effective_from"] or None, "effective_to": p["effective_to"] or None, "note": p["note"] or None}


def concept(jur, m, params, absent):
    """One concept for one jurisdiction: the first name of the mapping found among the parameters in force, with its variants
    (the same parameter with a qualifier: listed, individual, a year); else the absence record; else not collected."""
    subjects = {m["subject"], "all"} if m["subject"] != "all" else {"company", "individual", "all"}
    for name in m["names"].split("|"):
        if name == "@any":                                     # derived: the library holds rules of this slot for the jurisdiction
            mine = [p for p in params if p["scope"] == jur and p["slot"] == m["slot"]]
            if mine:
                return {"status": "value", "name": name, "value": "yes", "unit": "bool", "param_id": "derived from %d parameters" % len(mine),
                        "cite_id": mine[0]["cite_id"], "quote": None, "effective_from": None, "effective_to": None, "note": None, "variants": []}
            continue
        base = "%s.%s.%s" % (jur, m["slot"], name)
        mine = [p for p in params if p["scope"] == jur and p["slot"] == m["slot"] and p["name"] == name and p["subject"] in subjects]
        head = next((p for p in mine if p["param_id"] == base), None) or next((p for p in mine if p["subject"] == m["subject"]), None) or (mine[0] if mine else None)
        if head:
            return {"status": "value", "name": name, **param_view(head),
                    "variants": [param_view(p) for p in mine if p is not head]}
    a = next((d for d in absent if d["jur"] == jur and d["slot"] == m["slot"] and d["subject"] in subjects), None)
    if a:
        return {"status": "none", "statement": a["statement"], "cite_id": a["cite_id"] or None, "quote": a["quote"] or None, "record": a["id"]}
    return {"status": "not_collected"}


def commit_of(*paths):
    try:
        head = subprocess.run(["git", "log", "-1", "--format=%H", "--"] + list(paths), cwd=ROOT, capture_output=True, text=True).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain", "--"] + list(paths), cwd=ROOT, capture_output=True, text=True).stdout.strip())
        return head or None, dirty
    except OSError:
        return None, None


def rel(path, out):
    return str(path.relative_to(out)).replace("\\", "/")


def previous_files(out):
    """The files the last run's manifest lists: the only files of --out this run may delete. A name counts only when it is a
    string naming a relative path (no drive, no root, no ..) that resolves inside --out; anything else is skipped."""
    try:
        names = json.loads((out / "manifest.json").read_text(encoding="utf-8")).get("files", {})
    except (OSError, ValueError, AttributeError):
        return set()
    if not isinstance(names, (dict, list)):
        return set()
    root, inside = out.resolve(), set()
    for n in names:
        if not isinstance(n, str) or not n:
            continue
        p = Path(n)
        if p.anchor or ".." in p.parts:                        # on Windows "/x" is not absolute, but it has an anchor
            continue
        target = (root / p).resolve()
        if target != root and target.is_relative_to(root):
            inside.add(target)
    return inside


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", default=str(HERE / "out"))
    ap.add_argument("--as-of", default=date.today().isoformat(), help="the date the values are read for (YYYY-MM-DD)")
    a = ap.parse_args()
    out, as_of = Path(a.out), a.as_of
    before = previous_files(out)
    counts = {}
    for folder, names in TABLES.items():
        for name in names:
            src = ROOT / folder / ("%s.csv" % name)
            if not src.exists():
                continue
            rows = read(src)
            key = "%s.%s" % (folder, name)
            write_csv(out / "tables" / ("%s.csv" % key), rows)
            write_json(out / "tables" / ("%s.json" % key), rows)
            counts[key] = len(rows)

    params = [p for p in read(ROOT / "database" / "param.csv") if in_force(p, as_of)]
    absent = [d for d in read(ROOT / "database" / "decision.csv") if d.get("slot")]
    mapping = read(HERE / "mapping.csv")
    jurs = [j["code"] for j in read(ROOT / "database" / "jurisdiction.csv")]
    flat = []
    for jur in jurs:
        view = {"jurisdiction": jur, "as_of": as_of, "concepts": {}}
        for m in mapping:
            c = concept(jur, m, params, absent)
            view["concepts"][m["concept"]] = {"target_field": m["target_field"], "meaning": m["meaning"], **c}
            flat.append({"jurisdiction": jur, "concept": m["concept"], "target_field": m["target_field"], "status": c["status"],
                         "value": c.get("value", ""), "unit": c.get("unit", ""), "param_id": c.get("param_id", c.get("record", "")),
                         "variants": "; ".join("%s=%s%s" % (v["param_id"], v["value"], v["unit"] if v["unit"] not in ("text", "bool") else "") for v in c.get("variants", [])),
                         "cite_id": c.get("cite_id") or "", "quote": c.get("quote") or c.get("statement") or "",
                         "effective_from": c.get("effective_from") or "", "effective_to": c.get("effective_to") or ""})
        write_json(out / "jurisdictions" / ("%s.json" % jur), view)
    write_csv(out / "summary.csv", flat)

    treaties = []
    status = {t["pair"]: t for t in read(ROOT / "database" / "treaty.csv")}
    for pair in sorted({p["scope"] for p in params if "-" in p["scope"]} | set(status)):
        row = {"pair": pair, "status": (status.get(pair) or {}).get("status", ""), "in_force_from": (status.get(pair) or {}).get("in_force_from", "")}
        for name in TREATY_NAMES:
            p = next((x for x in params if x["param_id"] == "%s.outbound_wht.%s" % (pair, name)), None)
            row[name] = number(p["value"]) if p else ""
            row[name + "_cite"] = p["cite_id"] if p else ""
        treaties.append(row)
    write_csv(out / "treaties.csv", treaties)
    write_json(out / "treaties.json", treaties)
    write_csv(out / "mapping.csv", mapping)

    commit, dirty = commit_of("database", "rule")
    files = {rel(f, out): hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(set(WRITTEN))}
    for target in sorted(before - {f.resolve() for f in WRITTEN}):    # left by an earlier run: only what its manifest listed
        if target.is_file():
            target.unlink()
    write_json(out / "manifest.json", {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "as_of": as_of, "source": "local tables (database/, rule/), no remote library",
        "tables_commit": commit, "tables_uncommitted_changes": dirty, "mapping_status": "draft until the target format is fixed",
        "rows": counts, "jurisdictions": jurs, "concepts": [m["concept"] for m in mapping], "files": files})
    tally = {}
    for r in flat:
        tally[r["status"]] = tally.get(r["status"], 0) + 1
    print("export: %d tables, %d jurisdictions x %d concepts (%s), %d treaty pairs -> %s"
          % (len(counts), len(jurs), len(mapping), ", ".join("%s %d" % kv for kv in sorted(tally.items())), len(treaties), out))
    return 0


if __name__ == "__main__":
    sys.exit(main())

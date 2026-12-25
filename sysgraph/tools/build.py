"""Build the system graph (sysgraph/process/CHARTER.md §6): extract the mechanical dimensions from the working tree,
merge the curated sources of the five blocks, validate, and write the tables, STATUS.md and MAP.md.

  python sysgraph/tools/build.py                       full build into sysgraph/out, sysgraph/STATUS.md and MAP.md: the published
                                                       snapshot, written by the supervisor only
  python sysgraph/tools/build.py --check [--block B]   the same without writing anything; --block shows one block
                                                       (and what belongs to none: the schema, the scope table)
        [--candidates] [--cut] [--stale] [--max N]     also list B's open candidates / the cut edges B still has to sign /
                                                       the stale path mentions with the key that explains one
  python sysgraph/tools/build.py --out DIR             a full build that writes every output into DIR, a folder outside
                                                       the repository: for tests (query.py --snapshot DIR reads it)
  python sysgraph/tools/build.py --check|--out DIR --try TRY
                                                       read the files under TRY, a folder outside the repository that
                                                       holds changed or new files at their repository paths, in place
                                                       of the originals: a change is tried without touching the tree

Exit 0 only when errors, open candidates, unsigned cut edges and unverified items that are not waived are all zero.
Per block it prints: errors, warnings, open candidates, to_sign (cut edges of other blocks it has not confirmed yet),
own_disputed (its own cut edges another block disputes: to settle) and unverified items.
Everything mechanical is derived anew on every run; nothing the program can see is stored by hand.
Python 3.11, standard library only.
"""
import argparse
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True               # the tools leave nothing beside themselves, whoever runs them

import sg_base
import sg_cand
import sg_curated
import sg_history
import sg_law
import sg_map
import sg_out
import sg_python
import sg_text
import sg_universe
from sg_base import BLOCK_IDS, ROOT, Graph, Schema, ext_of, owing, run_main


def build():
    g = Graph(Schema())
    sg_universe.load(g)
    paths = sorted(n["path"] for n in g.nodes.values() if n["kind"] == "file" and ext_of(n["path"]) == "py")
    mods = sg_python.parse_all(g, paths)
    sg_python.extract(g, mods)
    sg_text.typescript(g)
    places, anchors = sg_text.markdown(g)
    sg_text.tables(g)
    g.notes["tables_skipped"] = sorted((n["path"], n["attrs"]["note"]) for n in g.nodes.values() if n["kind"] == "table" and n["attrs"].get("note"))
    sg_text.citations(g, sg_text.Specs(anchors), sg_text.code_units(g, mods))
    sg_text.mentions(g, places)
    sg_text.translations(g)
    sg_law.load(g)
    sg_history.load(g)
    found = sg_cand.collect(g, mods)
    sg_curated.load(g)
    sg_cand.settle(g, found)
    return g


def show(g: Graph, a):
    block, limit = a.block, a.max if (a.check or a.block) else 0
    rows = [v for v in sorted(g.viol, key=lambda v: (v["severity"], v["gate"], v["code"], v["where"])) if not block or v["block"] in (block, "")]
    for v in rows[:limit]:
        print("%-7s %s %-18s %s %s: %s" % (v["severity"], v["gate"], v["code"], v["block"] or "-", v["where"], v["message"]))
    if len(rows) > limit:
        print("... %d more violations (--max N shows more; a build that writes puts them all into violations.csv)" % (len(rows) - limit))
    if a.candidates:
        for c in g.candidates:
            if c["state"] == "open" and (not block or c["block"] == block):
                print("open    %s  [%s:%s]  %s  -> %s" % (c["key"], c["path"], c["line"], c["text"][:90], c["hint"]))
    if a.cut:
        for c in g.cut:
            if c["state"] != "confirmed" and (not block or block in owing(c)):
                print("cut     sig=%s  %s  (%s; writer %s)" % (c["sig"], c["edge"], c["detail"], c["writer"]))
    if a.stale:
        explained = g.notes.get("stale_explained", {})
        for p, line, t in g.notes.get("stale_mentions", []):
            key = sg_cand.stale_key(p, t)
            if not block or g.schema.block_of(p) == block:
                print("stale   %s  [%s:%d]  %s" % (key, p, line, "explained: " + explained[key] if key in explained else "not explained"))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true", help="write nothing")
    ap.add_argument("--out", metavar="DIR", help="write every output into DIR, a folder outside the repository (for tests)")
    ap.add_argument("--block", choices=BLOCK_IDS, help="show the violations of one block")
    ap.add_argument("--candidates", action="store_true", help="list the open candidates")
    ap.add_argument("--cut", action="store_true", help="list the cut edges still to confirm, with their sig")
    ap.add_argument("--stale", action="store_true", help="list the stale path mentions with their keys")
    ap.add_argument("--max", type=int, default=40, help="violations to print (default 40)")
    ap.add_argument("--try", dest="tried", metavar="TRY", help="read changed files from TRY (repository paths) in place of the originals; with --check or --out")
    a = ap.parse_args()
    folder = Path(a.out).resolve() if a.out else None
    if folder and (a.check or folder == ROOT or ROOT in folder.parents):
        ap.error("--out DIR writes a test build into a folder outside the repository, and not together with --check")
    if a.tried:
        tried = Path(a.tried).resolve()
        if not (a.check or folder) or not tried.is_dir() or tried == ROOT or ROOT in tried.parents:
            ap.error("--try TRY is a folder outside the repository, read by --check or --out only (never by the plain build)")
        sg_base.TRY = tried
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    t0 = time.time()
    g = build()
    texts = sg_out.tables(g)
    s = sg_out.summary(g, texts)
    if not a.check:
        sg_out.write(texts, sg_out.status(g, s), folder, sg_map.atlas(g, s))
    show(g, a)
    print("block   errors warnings open_candidates to_sign own_disputed unverified")
    for b, row in sg_out.per_block(g).items():
        if b or any(row):
            print("%-7s %6d %8d %15d %7d %12d %10d" % ((b or "-",) + tuple(row)))
    print(sg_out.summary_line(s))
    done = "checked, nothing written" if a.check else "written: %s" % (folder or "sysgraph/out, sysgraph/STATUS.md, sysgraph/MAP.md")
    print("%s in %.1f s" % (done, time.time() - t0), file=sys.stderr)
    return 0 if sg_out.green(s) else 1


if __name__ == "__main__":
    run_main(main)

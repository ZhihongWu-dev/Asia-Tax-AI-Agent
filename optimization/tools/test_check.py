#!/usr/bin/env python
"""Tampered-copy tests of four checks of check.py (optimization_layer_spec.md §7 items 1, 4, 8, 9): each check passes on a
consistent products folder and fails on a copy with one thing changed. The folders are small and made here from
optimization/examples/case001.json (as-is holding 70%) in a folder taxopt-checktest-* of the system's temporary folder,
removed at the end, so no optimizer run is needed.

  python optimization/tools/test_check.py

Exit code 1 when a check misses its tampering or fails on the consistent folder."""
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check  # noqa: E402
import optimize as op  # noqa: E402

VERSION = {"inputs_sha256": "t", "inputs": {"facts": "a"}, "rule_version": {"rule_csv_sha256": "r"},
           "database_version": {"param_csv_sha256": "p", "doc_csv_sha256": "d"}, "engine_sha256": "e"}
EDGE = {"edge_id": "e000", "tail": "cn:company", "head": "hk:company", "moves": [], "w": {"floor": 0.1, "ceiling": 0.1}}
CELL = {"jurisdiction": "cn", "items_ref": "penalty/cn.json", "overdue_months": 3, "tax": {"floor": 1000.0, "ceiling": 2000.0},
        "interest": {"floor": 50.0, "ceiling": 100.0}, "fine": {"floor": 500.0, "ceiling": 10000.0}}
PENALTY = {"slot_key": "cn|all|penalty|*", "status": "ok",
           "floor": {"value": {"interest": [{"period": "day", "pct": 0.05}], "interest_cap": 100, "fine_min": 50, "fine_max": 500}},
           "ceiling": {"value": {"interest": [{"period": "day", "pct": 0.05}], "interest_cap": 100, "fine_min": 50, "fine_max": 500}}}


def products(root, name, facts="a"):
    """A consistent products folder: one as-is edge, one delta with one exposure cell and its penalty file."""
    p = root / name
    (p / "penalty").mkdir(parents=True)
    files = {"input.json": op.jload(op.ROOT / "optimization/examples/case001.json"),
             "graph.json": {"edges": [dict(EDGE)]}, "labels.json": {}, "paths.json": {"candidates": [{"cand_id": "c0", "path": ["cn:company", "hk:company"], "moves": []}]},
             "branches.json": {"branches": []}, "tax.json": {"taxes": []}, "ranking.json": {"ranking": []},
             "deltas.json": {"deltas": [{"branch_id": "c0.b0", "exposure_if_denied": {"cells": [dict(CELL)]}}]},
             "open_items.json": {"open_items": []}, "version.json": dict(VERSION, inputs={"facts": facts}),
             "penalty/cn.json": {"items": [PENALTY]}}
    for f, v in files.items():
        op.jdump(v, p / f)
    return p


def run(p, step):
    ck = check.Checker(p)
    getattr(ck, step)()
    return ck.fails


def edit(p, f, change):
    data = op.jload(p / f)
    change(data)
    op.jdump(data, p / f)


def main():
    root = Path(tempfile.mkdtemp(prefix="taxopt-checktest-"))
    bad = []

    def expect(case, fails, should_fail, mark):
        ok = any(x.startswith(mark) for x in fails) if should_fail else not fails
        if not ok:
            bad.append("%s: %s" % (case, fails or "no failure"))
        print("%-52s %s" % (case, "ok" if ok else "WRONG"))

    try:
        # item 1: holding_pct(<arg>) needs the holding before the move below <arg> (move.csv); the as-is holding is 70%
        p = products(root, "pre")
        expect("1: consistent graph", run(p, "structure"), False, "1:")
        edit(p, "graph.json", lambda g: g["edges"].append(dict(EDGE, edge_id="e001", moves=["holding_pct(100)"])))
        expect("1: holding_pct(100) on a 70% holding is allowed", run(p, "structure"), False, "1:")
        edit(p, "graph.json", lambda g: g["edges"].append(dict(EDGE, edge_id="e002", moves=["holding_pct(50)"])))
        expect("1: holding_pct(50) on a 70% holding is caught", run(p, "structure"), True, "1: edge e002")

        # item 4: of two equal labels the frontier keeps the path that sorts first, fewer moves first (§4.2); the payee is hk:company
        p = products(root, "tie")
        two = [dict(EDGE, edge_id=i, moves=m, needs=[], restructure=[], amount_dependent=False, prior_dependent=False) for i, m in (("e000", []), ("e001", ["remit(false)"]))]
        edit(p, "graph.json", lambda g: g.update(edges=two, source="cn:company", destinations=["hk:company"]))
        label = {"label_id": "L1", "node": "hk:company", "w": EDGE["w"], "needs": [], "hops": 1, "restructure": 0, "transfers": [], "new": 0}
        op.jdump({"labels": {"hk:company": [label]}, "frontier": ["L1"], "truncated": []}, p / "labels.json")
        cand = {"cand_id": "c1", "path": ["cn:company", "hk:company"], "edges": ["e000"], "moves": [], "as_is": False, "label": "L1"}
        edit(p, "paths.json", lambda d: (d["candidates"][0].update(as_is=True), d["candidates"].append(dict(cand))))
        tie_fails = lambda fails: [x for x in fails if x.startswith("4:")]
        expect("4: the equal label without moves is kept", tie_fails(run(p, "baseline")), False, "4:")
        edit(p, "paths.json", lambda d: d["candidates"][1].update(edges=["e001"], moves=["remit(false)"]))
        expect("4: keeping the equal label with a move is caught", run(p, "baseline"), True, "4: of equal labels")

        # item 8: interest above interest_cap, a fine outside [fine_min, fine_max]
        p = products(root, "pen")
        expect("8: consistent exposure cell", run(p, "penalty_bounds"), False, "8:")
        edit(p, "deltas.json", lambda d: d["deltas"][0]["exposure_if_denied"]["cells"][0]["interest"].update(ceiling=2000.01))
        expect("8: interest above the cap is caught", run(p, "penalty_bounds"), True, "8:")
        p = products(root, "fine")
        edit(p, "deltas.json", lambda d: d["deltas"][0]["exposure_if_denied"]["cells"][0]["fine"].update(floor=499.0))
        expect("8: fine below fine_min is caught", run(p, "penalty_bounds"), True, "8:")

        # item 9: diff.json against the folder it names
        a, b = products(root, "now", "a"), products(root, "before", "b")
        op.diff(a, b)
        expect("9: fresh diff.json", run(a, "diff_file"), False, "9:")
        edit(a, "diff.json", lambda d: d.update(inputs_changed=[]))
        expect("9: changed diff.json is caught", run(a, "diff_file"), True, "9: diff.json differs")
        op.diff(a, b)
        shutil.rmtree(b)
        expect("9: diff.json naming a missing folder is caught", run(a, "diff_file"), True, "9: diff.json names")
    finally:
        shutil.rmtree(root, ignore_errors=True)
    print("test_check: %s" % ("PASSED" if not bad else "%d failed" % len(bad)))
    for x in bad:
        print("  ! " + x)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

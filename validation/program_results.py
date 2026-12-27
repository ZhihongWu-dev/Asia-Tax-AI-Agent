#!/usr/bin/env python
"""Writes validation/program_results.json: the program's figures that hand_calculation.xlsx sets against the hand calculation.

  python validation/program_results.py --commit <hash> [--figures <frame/figures.json> --figures-source <text>] [--out <json>]

Cases 2 to 4 (cn_reloc, jp_ae, kr_sg) are a fresh run of each example input (optimization/examples/case_relocate_cn.json,
case_exit_jp_ae.json, case_exit_kr_sg.json) with the present code and library, into a temporary folder removed at the end
(a few minutes). Case 1 (jp_sg) takes its figures from the figures table of a delivered report (frame/figures.json of a
case run; case files are not in git) given by --figures, with --figures-source saying which run it is; without --figures
the jp_sg block and its sentence of the note are kept from the present file. --commit names the commit the runs are made
at (git rev-parse --short HEAD) for the note. Replaces the two session scripts of 2026-12-20 (program_results.py and assemble_program.py)."""
import argparse
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "optimization" / "tools"))
import optimize as op  # noqa: E402

JP_SG_KEYS = ["current_structure.tax", "plan_a.tax", "plan_a.saving", "plan_a.one_off", "plan_a.payback", "plan_a.years",
              "plan_a.without_wait", "current_structure.if.bo@jp", "annual"]
EXITS = (("jp_ae", "case_exit_jp_ae.json", "ae:individual"), ("kr_sg", "case_exit_kr_sg.json", "sg:individual"))


def exit_tax(out, node):
    """The exit-tax row of the one-off cost on the best-ranked branch ending at node."""
    taxes = op.jload(out / "tax.json")["taxes"]
    cands = {c["cand_id"]: c for c in op.jload(out / "paths.json")["candidates"]}
    rank = {r["branch_id"]: r.get("rank") for r in op.jload(out / "ranking.json")["ranking"]}
    mine = sorted((x for x in taxes if cands[x["cand_id"]]["path"][-1] == node),
                  key=lambda x: (rank.get(x["branch_id"]) is None, rank.get(x["branch_id"]) or 0))
    deltas = {d["branch_id"]: d for d in op.jload(out / "deltas.json")["deltas"]}
    rows = ((deltas.get(mine[0]["branch_id"]) or {}).get("one_off_cost") or {}).get("transfers", []) if mine else []
    return next((r for r in rows if r.get("kind") == "exit"), None)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--figures", help="frame/figures.json of the delivered report of case 1")
    ap.add_argument("--figures-source", help="which run and report the figures come from (required with --figures)")
    ap.add_argument("--commit", required=True, help="the commit the runs are made at, recorded in the note")
    ap.add_argument("--out", default=str(HERE / "program_results.json"))
    a = ap.parse_args()
    if a.figures and not a.figures_source:
        ap.error("--figures needs --figures-source")
    commit = a.commit
    os.chdir(ROOT)                                            # example inputs name their files from the repository root
    present = json.loads((HERE / "program_results.json").read_text(encoding="utf-8"))
    today = time.strftime("%Y-%m-%d")
    work = Path(tempfile.mkdtemp(prefix="taxval-"))
    try:
        runs = {}
        for name, ex, node in EXITS:
            op.Optimizer(op.jload(ROOT / "optimization" / "examples" / ex)).run(work / name)
            runs[name] = exit_tax(work / name, node)
            version = op.jload(work / name / "brief.json").get("version")
        op.Optimizer(op.jload(ROOT / "optimization" / "examples" / "case_relocate_cn.json")).run(work / "cn_reloc")
        rl = op.jload(work / "cn_reloc" / "relocation.json")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    fresh = "Run of the example input on %s with the code at commit %s and the local library (tax_db=folder), version %s" % (today, commit, version)
    if a.figures:
        figs = json.loads(Path(a.figures).read_text(encoding="utf-8"))
        jp_sg = {"source": a.figures_source, "figures": {k: figs[k]["value"] for k in JP_SG_KEYS}}
        case1 = "Case 1 takes the program's figures from the delivered report: %s." % a.figures_source
    else:
        jp_sg = present["jp_sg"]
        case1 = present["note"].split(". Cases 2 to 4")[0] + "."
    rows = {r["to"]: r for r in rl.get("rows") or []}
    out = {
        "note": case1 + " Cases 2 to 4 take them from a fresh run of each example input on %s at commit %s with the local library "
                        "(validation/program_results.py)." % (today, commit),
        "jp_sg": jp_sg,
        "cn_reloc": {"source": fresh + ": relocation.json",
                     "leaving_total": rl["leaving"]["total"]["floor"],
                     "rows": {k: r["per_100_profit"]["favourable"]["floor"] for k, r in rows.items()},
                     "ae_saving": rows["ae"]["saving_per_payment_vs_stay"]["floor"],
                     "ae_payback": rows["ae"]["payback_payments_vs_stay"]},
    }
    for name, _, node in EXITS:
        out[name] = {"source": fresh + ": deltas.json, exit tax of the best-ranked branch ending at %s" % node,
                     "exit_tax": runs[name]["in_payment_currency"]["floor"]}
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("wrote %s" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())

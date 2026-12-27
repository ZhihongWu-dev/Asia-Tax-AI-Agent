#!/usr/bin/env python
"""Construction checks of the orchestrator (agent/orchestration_cli_spec.md §6): no model is called.

  python agent/tools/test_orchestrate.py

A scripted stand-in replaces call_agent and writes through the real case server, so routing, status and limits run for
real against a temporary case. The render step is replaced by a stand-in that writes the PDF file. run_process is checked
with real child processes.
"""
import io
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import orchestrate as orch  # noqa: E402
import case_server  # noqa: E402
from case_server import Case  # noqa: E402

RUN = "20261101-abcdef12"
REAL_OPTIMIZER_RUN = orch.optimizer_run                    # checks() replaces it; same_run_checks() calls the real one
fails = []


def check(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + (("  " + str(detail)[:400]) if detail and not ok else ""))
    if not ok:
        fails.append(name)


class Script:
    """Plays the agents. `verdicts` holds the checklists each review node writes, in order; the last one repeats."""

    def __init__(self, root, case_id, intake=("RUNNABLE",), draft=("DELIVERABLE",), legal=("DELIVERABLE",), reason="", replacements=None):
        self.ids = {a: Case(root, a) for a in ("front", "analysis", "review")}
        self.case_id, self.tasks, self.nodes = case_id, [], []
        self.verdicts = {"review_intake": list(intake), "review_draft": list(draft), "review_legal": list(legal)}
        self.reason = reason                                # a sentence stating a legal reason, written into every draft
        self.replacements = replacements                    # a fix-to-order list the draft review adds to its checklist
        self.fail_at, self.silent_at = {}, set()

    def __call__(self, agent, task, case_id, label):
        self.tasks.append(task)
        self.nodes.append(label)
        time.sleep(0.02)                                    # file times must advance
        if self.fail_at.get(label):
            return {"turns": 1, "session_id": "s", "failure": self.fail_at[label].pop(0), "detail": "scripted"}
        if label in self.silent_at:
            self.silent_at.discard(label)
            return {"turns": 1, "session_id": "s", "failure": None, "detail": ""}
        c, cur = self.case_id, self.ids["front"].round_current(self.case_id)
        run_id = cur.get("run_id")
        if label == "analysis":
            self.ids["analysis"].write_report(c, run_id, "briefing", "draft %d\n\nThe old sentence.\n\n%s" % (len(self.nodes), self.reason))
            self.ids["analysis"].write_report(c, run_id, "sources", "[]")
        else:
            v = self.verdicts[label]
            verdict = v.pop(0) if len(v) > 1 else v[0]
            which = {"review_intake": "intake", "review_draft": "draft", "review_legal": "legal_draft"}[label]
            back, word = verdict.split(":") if ":" in verdict else ("", verdict)
            body = ("Problem: a scripted finding.\n" if word == "REVISE" else "Problem: none.\n") + ("RETURN: %s\n" % back if back else "")
            if label == "review_draft" and self.replacements:
                body += "```replacements\n%s\n```\n" % json.dumps(self.replacements)
                self.replacements = None                    # given once; a real author acts on a return, the stand-in cannot
            result = self.ids["review"].write_review(c, which, body + "Verdict: %s" % word)
            assert "error" not in result, result
        return {"turns": 3, "session_id": "s", "failure": None, "detail": ""}


def fresh(root, case_id, **kw):
    front = Case(root, "front")
    front.case_new(case_id)
    front.write_intake(case_id, "facts", "{}")
    front.write_intake(case_id, "handoff", "one page")
    script = Script(root, case_id, **kw)
    orch.call_agent = script
    return script


def fake_optimizer(case_id):
    run_id = "%s-%d" % (RUN, len(json.loads((orch.CASES / case_id / "rounds.json").read_text(encoding="utf-8"))["rounds"]))
    products = orch.CASES / case_id / "intake" / "products" / run_id
    products.mkdir(parents=True, exist_ok=True)
    (products / "version.json").write_text("{}", encoding="utf-8")
    return run_id, None, "" if "error" not in orch.case().round_set_run(case_id, run_id) else "set_run failed"


def fake_render(case_id, run_id):
    """The render step without xelatex: the client copy and a PDF file, newer than the draft and the checklists."""
    rd = orch.CASES / case_id / "report" / run_id
    time.sleep(0.02)
    orch.case().client_copy(rd, case_id, run_id)
    (rd / "briefing.pdf").write_bytes(b"pdf")
    return {"written": str(rd / "briefing.pdf")}


def next_round(root, case_id):
    """A new round whose intake is checked RUNNABLE, so round_set_run accepts a run."""
    Case(root, "front").round_new(case_id)
    time.sleep(0.02)
    Case(root, "front").write_intake(case_id, "facts", '{"round": %d}' % orch.info(case_id)["round"])
    time.sleep(0.02)
    Case(root, "review").write_review(case_id, "intake", "Problem: none.\nVerdict: RUNNABLE")


def same_run_checks(root):
    """AU2 F2 (2026-12-27): the optimizer gives a run id an earlier round already has (the same input and code on the same day).
    The real optimizer_run with the optimizer and the impact comparison stubbed: no_change only for the delivered edition's run."""
    saved = orch.optimizer_tool, orch.run_input, orch.index_products, orch.impact_mod.impact
    calls, run = [], {}

    def tool(name, args):
        calls.append((name, args))
        return {"run_id": run["id"]} if name == "run" else {}

    def impact(case_id, run_id, review_says_full=False):
        base = orch.impact_mod.baseline(case_id)
        return {"level": "full", "reasons": ["stub"], "baseline_run": base["run_id"] if base else None}

    orch.optimizer_tool, orch.run_input, orch.index_products, orch.impact_mod.impact = (
        tool, lambda case_id: "%s/intake/run_input.json" % case_id, lambda case_id, run_id: None, impact)
    try:
        fresh(root, "D1")
        first = orch.run_case("D1")
        next_round(root, "D1")
        run["id"] = first["run_id"]
        got = REAL_OPTIMIZER_RUN("D1")
        check("same run as the delivered edition: no_change", got[1] == "no_change" and first["run_id"] in got[2], got)
        led_before = (root / "D1" / "rounds.json").read_bytes()
        kept = Case(root, "front").set_aside_run("D1", first["run_id"])
        check("set_aside does not move the folder of the last delivered edition", kept.get("set_aside") is None and "error" not in kept
              and (root / "D1" / "report" / first["run_id"] / "briefing.pdf").exists() and (root / "D1" / "rounds.json").read_bytes() == led_before, kept)

        fresh(root, "D2", draft=("front:REVISE",))
        first = orch.run_case("D2")
        next_round(root, "D2")
        run["id"], calls[:] = first["run_id"], []
        got = REAL_OPTIMIZER_RUN("D2")
        led = json.loads((root / "D2" / "rounds.json").read_text(encoding="utf-8"))
        kept = root / "D2" / "report" / ("%s.round-1" % first["run_id"])
        check("same run as an undelivered earlier round: no no_change, the round goes on", got == (first["run_id"], None, ""), got)
        check("... and starts its own report: status ran, not the earlier round's RETURN front", orch.info("D2")["status"] == "ran", orch.info("D2"))
        check("... the earlier round keeps its report aside", led["rounds"][0].get("report") == kept.name and (kept / "briefing.md").exists()
              and (kept / "review.md").exists(), (led["rounds"][0], sorted(p.name for p in (root / "D2" / "report").iterdir())))
        check("... no diff of the run against itself", not any(name == "diff" for name, _ in calls), calls)

        fresh(root, "D3")
        first = orch.run_case("D3")
        next_round(root, "D3")
        second = orch.run_case("D3")
        next_round(root, "D3")
        run["id"], calls[:] = first["run_id"], []
        got = REAL_OPTIMIZER_RUN("D3")
        check("same run as an earlier delivered round that is not the last edition: no no_change", got == (first["run_id"], None, ""), (got, second))
        check("... the round starts its own report, not the old PDF", orch.info("D3")["status"] == "ran", orch.info("D3"))
        check("... the last delivered edition is still the baseline", orch.imp().baseline("D3") == {"round": 2, "run_id": second["run_id"]},
              orch.imp().baseline("D3"))
        check("... the diff is against the previous run", [a.get("against", "").rsplit("/", 1)[-1] for n, a in calls if n == "diff"] == [second["run_id"]], calls)
        cd = root / "D3"
        links = {k: case_server.link_report(cd, first["run_id"], k) for k in (1, 3, None, 2)}
        check("... a PDF link with round 1 names the folder set aside, with round 3 the new one",
              links[1] == (cd / "report" / ("%s.round-1" % first["run_id"]), None) and links[3] == (cd / "report" / first["run_id"], None), links)
        check("... a link without its round is ambiguous now; a round that did not register the run is not found",
              links[None] == (None, "ambiguous") and links[2] == (None, "not_found"), links)
        check("... a run never set aside keeps its plain link", case_server.link_report(cd, second["run_id"]) == (cd / "report" / second["run_id"], None))

        fresh(root, "D4", draft=("front:REVISE",))                # AU2 F1: Windows refuses the rename while a file inside is open
        first = orch.run_case("D4")
        next_round(root, "D4")
        run["id"] = first["run_id"]
        led_before = (root / "D4" / "rounds.json").read_bytes()
        rename, wait = case_server.Path.rename, case_server.RENAME_WAIT

        def refused(self, target):
            raise PermissionError(13, "The process cannot access the file because it is being used by another process", str(self))

        case_server.Path.rename, case_server.RENAME_WAIT = refused, 0
        try:
            direct = Case(root, "front").round_set_run("D4", first["run_id"])
            got = REAL_OPTIMIZER_RUN("D4")
            orch.optimizer_run = REAL_OPTIMIZER_RUN
            r = orch.run_case("D4")
        finally:
            case_server.Path.rename, case_server.RENAME_WAIT, orch.optimizer_run = rename, wait, fake_optimizer
        same = (root / "D4" / "rounds.json").read_bytes() == led_before and (root / "D4" / "report" / first["run_id"] / "briefing.md").exists() \
            and not (root / "D4" / "report" / ("%s.round-1" % first["run_id"])).exists()
        check("a refused rename: round_set_run answers conflict, it does not raise", direct.get("error") == "conflict" and "could not be moved" in direct.get("detail", "")
              and Path(direct.get("path", "")) == root / "D4" / "report" / first["run_id"], direct)
        check("... optimizer_run stops agent_failed with the detail", got[1] == "agent_failed" and "set_aside_run" in got[2] and "PermissionError" in got[2], got)
        stops = [json.loads(x) for x in (root / "D4" / "log" / "runs.jsonl").read_text(encoding="utf-8").splitlines()]
        check("... run_case ends with an agent_failed stop row", r["stop"] == "agent_failed" and "could not be moved" in r["detail"]
              and stops[-1].get("event") == "stop" and stops[-1].get("stop") == "agent_failed", (r, stops[-1:]))
        check("... the ledger and the folder are unchanged", same, sorted(p.name for p in (root / "D4" / "report").iterdir()))
    finally:
        orch.optimizer_tool, orch.run_input, orch.index_products, orch.impact_mod.impact = saved


def rewrite_checks(root):
    """Owner decision 2026-12-27 (OWNER.md row 8): a revised edition that falls back to REWRITE: full starts empty. Round 2 of E1
    carries round 1's blocks (panel.copy_baseline, impact level revise); the analysis asks for a full rewrite, then writes only
    the strategy block again: the carried blocks are gone, the missing ones stay missing, and no draft is left to review."""
    import panel
    orch.secs()
    s = fresh(root, "E1")
    first = orch.run_case("E1")
    old = panel.blocks_dir("E1", first["run_id"])
    old.mkdir(parents=True, exist_ok=True)
    (old / "strategy.md").write_text("old strategy\n", encoding="utf-8")
    (old / "plan.json").write_text('{"steps": [{"title": "old step"}]}', encoding="utf-8")
    (old / "points.json").write_text('[{"key": "old"}]', encoding="utf-8")
    next_round(root, "E1")

    def revised_optimizer(case_id):
        run_id, stop, detail = fake_optimizer(case_id)
        rd = root / case_id / "report" / run_id
        (rd / "impact.json").write_text(json.dumps({"level": "revise", "baseline_run": first["run_id"]}), encoding="utf-8")
        panel.copy_baseline(case_id, run_id, first["run_id"])
        return run_id, stop, detail

    calls = []

    def analysis(agent, task, case_id, label):
        calls.append((label, task))
        cur = orch.info(case_id)
        if label != "analysis":
            return s(agent, task, case_id, label)
        if len([c for c in calls if c[0] == "analysis"]) == 1:   # the revision cannot stand
            book = root / case_id / "notes" / "analysis" / ("round-%s" % cur["round"])
            book.mkdir(parents=True, exist_ok=True)
            (book / "working.md").write_text("### 1\nThe carried text does not fit the new facts.\nREWRITE: full\n", encoding="utf-8")
            return s(agent, task, case_id, label)
        time.sleep(0.02)
        panel.write_block(case_id, cur["run_id"], "strategy", "new strategy")       # the full rewrite writes one block only
        return {"turns": 3, "session_id": "s", "failure": None, "detail": ""}

    orch.optimizer_run, orch.call_agent = revised_optimizer, analysis
    try:
        r = orch.run_case("E1")
    finally:
        orch.optimizer_run = fake_optimizer
    run2 = orch.info("E1")["run_id"]
    bd, rd = panel.blocks_dir("E1", run2), root / "E1" / "report" / run2
    check("full-rewrite fallback: the analysis is sent back once with the blocks removed",
          [c[0] for c in calls].count("analysis") == 2 and "its blocks were removed" in calls[-1][1], [c[0] for c in calls])
    check("... the blocks carried from the last edition are gone", panel.read_block("E1", run2, "plan") is None
          and panel.read_block("E1", run2, "points") is None and not list(bd.glob("*.prev")), sorted(p.name for p in bd.iterdir()))
    check("... the block written again holds the new text", (panel.read_block("E1", run2, "strategy") or "").strip() == "new strategy")
    check("... the impact level is full, so nothing is carried again", orch.mode_of("E1", run2)["level"] == "full", orch.mode_of("E1", run2))
    check("... with blocks missing there is no stale draft: the run stops naming the draft not written",
          not (rd / "briefing.md").exists() and r["stop"] == "agent_failed" and "briefing.md" in r["detail"], r)


def remove_tree(folder):
    """Remove a temporary folder the checks made; a process ended a moment ago may still hold a file on Windows.
    True when it is gone; otherwise a warning names it and the caller fails the run."""
    for _ in range(10):
        shutil.rmtree(folder, ignore_errors=True)
        if not folder.exists():
            return True
        time.sleep(0.5)
    print("WARNING: could not remove the temporary folder %s" % folder, file=sys.stderr)
    return False


def main():
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    base = Path(tempfile.mkdtemp(prefix="taxorch-"))
    try:
        code = checks(base / "cases")
    finally:
        gone = remove_tree(base)                   # also after a failure part-way
    print("temporary folder %s: %s" % (base, "removed" if gone else "NOT removed"))
    return code or (0 if gone else 1)


def checks(root):
    orch.CASES = root
    orch.say = lambda text: None
    orch.intake_gate = lambda case_id: []
    orch.optimizer_run = fake_optimizer
    orch.self_check = lambda case_id, run_id, target: []
    orch.case().render_pdf = fake_render
    happy = ["review_intake", "run", "analysis", "review_draft", "render"]

    s = fresh(root, "C1")
    r = orch.run_case("C1")
    check("the whole flow runs in the agreed order", r["nodes"] == happy and r["stop"] == "delivered" and r["status"] == "delivered", r)
    check("the render step wrote the client copy and the PDF", (root / "C1" / "report" / r["run_id"] / "briefing.polished.md").exists() and (root / "C1" / "report" / r["run_id"] / "briefing.pdf").exists())
    r = orch.run_case("C1")
    check("a delivered case does nothing", r["nodes"] == [] and r["stop"] == "delivered", r)
    rows = [json.loads(x) for x in (root / "C1" / "log" / "runs.jsonl").read_text(encoding="utf-8").splitlines()]
    check("runs.jsonl has start and end rows and the stop", {x["event"] for x in rows} == {"start", "end", "stop"} and rows[1].get("status_after") == "intake_ok", rows[:2])
    check("run lock released", not (root / "C1" / "log" / "run.lock").exists())
    check("task text is the English sentence of the spec", s.tasks[0].startswith("Check the intake package of case C1."), s.tasks[0])
    check("the task names the prefetch pack and the case's files", "prefetch pack" in s.tasks[0] and "intake/index/pack/review_intake.md" in s.tasks[0].replace("\\", "/"), s.tasks[0][:300])

    s = fresh(root, "C2", draft=("analysis:REVISE", "DELIVERABLE"))
    r = orch.run_case("C2")
    check("stage 2 REVISE goes back to analysis and review again", r["nodes"] == happy[:4] + ["analysis", "review_draft", "render"] and r["stop"] == "delivered", r)
    check("the repeat carries revision, reason and the findings", "Revision 1. Reason: see " in s.tasks[3] and "review.md" in s.tasks[3] and "Problem: a scripted finding." in s.tasks[3], s.tasks[3])
    check("the revision number moved", orch.info("C2")["revision"] == 1, orch.info("C2"))

    s = fresh(root, "C3", replacements=[{"old": "The old sentence.", "new": "The new sentence."}])
    r = orch.run_case("C3")
    text = (root / "C3" / "report" / r["run_id"] / "briefing.md").read_text(encoding="utf-8")
    check("a reviewer's replacement is applied by the program, no return", r["nodes"] == happy and r["stop"] == "delivered" and "The new sentence." in text, (r, text))

    s = fresh(root, "C4", replacements=[{"old": "A sentence that is not there.", "new": "x"}])
    r = orch.run_case("C4")
    check("a replacement the program cannot place goes back to the author", r["nodes"] == happy + ["analysis", "review_draft", "render"] and "could not apply" in s.tasks[3], (r, s.tasks[3][:200]))

    s = fresh(root, "C5", intake=("REVISE",))
    r = orch.run_case("C5")
    check("stage 1 REVISE stops at the front", r["stop"] == "need_front" and r["nodes"] == ["review_intake"] and "review_intake.md" in r["detail"], r)
    r = orch.run_case("C5")
    check("no fix, no second review", r["nodes"] == [] and r["stop"] == "need_front", r)
    s.verdicts["review_intake"] = ["RUNNABLE"]
    Case(root, "front").write_intake("C5", "facts", '{"fixed": true}')
    r = orch.run_case("C5")
    check("after the fix the same case goes through", r["stop"] == "delivered" and r["nodes"][0] == "review_intake", r)

    s = fresh(root, "C6", draft=("front:REVISE",))
    r = orch.run_case("C6")
    check("stage 2 RETURN front stops", r["stop"] == "need_front" and r["status"] == "drafted", r)
    n = Case(root, "front").round_new("C6")
    check("RETURN front lets the front open a new round", n.get("round") == 2, n)
    s.verdicts["review_draft"] = ["DELIVERABLE"]
    Case(root, "front").write_intake("C6", "facts", '{"fixed": true}')
    r = orch.run_case("C6")
    check("the new round runs under a new run_id", r["stop"] == "delivered" and r["run_id"].endswith("-2") and r["nodes"] == happy, r)
    check("an earlier round sent back to the front is no baseline", orch.imp().baseline("C6") is None, orch.imp().baseline("C6"))
    Case(root, "front").round_new("C6")
    check("a revision starts from the last delivered edition (rendered after review, no polish stage)",
          orch.imp().baseline("C6") == {"round": 2, "run_id": r["run_id"]}, orch.imp().baseline("C6"))
    docs = root.parent / "docs"
    docs.mkdir()
    (docs / "a.pdf").write_bytes(b"one")
    before = orch.imp().doc_list(docs)
    (docs / "a.pdf").write_bytes(b"two")
    check("a document replaced under the same name counts as changed", before != orch.imp().doc_list(docs), before)

    same_run_checks(root)
    rewrite_checks(root)

    s = fresh(root, "C7")
    calls = []

    def draft_problem_once(case_id, run_id, target):
        calls.append(target)
        return ["part missing: strategy"] if calls.count("draft") == 1 and target == "draft" else []

    orch.self_check = draft_problem_once
    r = orch.run_case("C7")
    check("a failed self-check reruns the author, before review", r["nodes"] == happy[:3] + ["analysis"] + happy[3:] and "self-check problems: part missing" in s.tasks[2], (r, s.tasks[:3]))
    orch.self_check = lambda case_id, run_id, target: []

    s = fresh(root, "C8")
    orch.case().render_pdf = lambda case_id, run_id: {"error": "internal", "detail": "xelatex failed"}
    r = orch.run_case("C8")
    check("a failed render stops the run at reviewed", r["stop"] == "agent_failed" and "render" in r["detail"] and r["status"] == "reviewed", r)
    orch.case().render_pdf = fake_render
    r = orch.run_case("C8")
    check("the next run resumes at render", r["nodes"] == ["render"] and r["stop"] == "delivered", r)

    s = fresh(root, "C8b")
    renders = []

    def render_text_problem_once(case_id, run_id):
        renders.append(1)
        return {"error": "conflict", "detail": "fix the text first, nothing was rendered: sentence too long, split it: 58 words: x"} if len(renders) == 1 else fake_render(case_id, run_id)

    orch.case().render_pdf = render_text_problem_once
    r = orch.run_case("C8b")
    check("a text problem found at render goes back to the author, not to a stop", r["nodes"] == happy + ["analysis", "review_draft", "render"] and r["stop"] == "delivered" and "sentence too long" in s.tasks[3], (r, s.tasks[3][:200]))
    orch.case().render_pdf = fake_render

    s = fresh(root, "C9")
    s.fail_at["review_draft"] = ["rate_limited"]
    r = orch.run_case("C9")
    check("a rate limit stops the run", r["stop"] == "rate_limited" and r["status"] == "drafted", r)
    r = orch.run_case("C9")
    check("the next run resumes at the review", r["nodes"] == ["review_draft", "render"] and r["stop"] == "delivered", r)

    s = fresh(root, "C10")
    s.silent_at.add("analysis")
    r = orch.run_case("C10")
    check("an agent that reports success but writes nothing is a failure", r["stop"] == "agent_failed" and "without updating" in r["detail"], r)

    s = fresh(root, "C11")
    s.fail_at["analysis"] = ["network"]
    r = orch.run_case("C11")
    check("one network failure is retried", r["stop"] == "delivered" and s.nodes.count("analysis") == 2, r)

    s = fresh(root, "C11b")
    s.fail_at["analysis"] = ["network", "network"]
    r = orch.run_case("C11b")
    check("a second network failure stops the run", r["stop"] == "agent_failed" and s.nodes.count("analysis") == 2, r)

    s = fresh(root, "C12", draft=("analysis:REVISE",))
    r = orch.run_case("C12")
    check("the limit stops an endless return loop", r["stop"] == "revision_limit" and r["nodes"].count("analysis") == orch.NODE_LIMIT, r)
    st = orch.status_of("C12")
    check("status reports the next step and the last stop", st["next"] == "analysis" and st["last_stop"]["stop"] == "revision_limit", st)

    s = fresh(root, "C14", legal=("analysis:REVISE", "DELIVERABLE"), reason="The exemption applies because section 13 requires a headline rate of at least 15%.")
    r = orch.run_case("C14")
    check("the legal lane runs beside the draft review", "review_legal" in s.nodes and s.nodes.index("review_legal") > s.nodes.index("review_draft") - 2, s.nodes)
    check("a lane REVISE sends the draft back although the main review passed", r["nodes"] == happy[:4] + ["analysis", "review_draft", "render"] and r["stop"] == "delivered", r)
    check("the author is pointed at the lane's checklist", "review_legal.md" in s.tasks[s.nodes.index("analysis", 3)], s.tasks)

    s = fresh(root, "C15", draft=("analysis:REVISE", "DELIVERABLE"), legal=("analysis:REVISE", "DELIVERABLE"), reason="Section 13 requires at least 15%.")
    r = orch.run_case("C15")
    check("both reviews sending it back give the author both checklists", "review.md and " in s.tasks[s.nodes.index("analysis", 3)] and "review_legal.md" in s.tasks[s.nodes.index("analysis", 3)], s.tasks)

    s = fresh(root, "C13")
    (root / "C13" / "log").mkdir(exist_ok=True)
    (root / "C13" / "log" / "run.lock").write_text(str(os.getpid()), encoding="utf-8")
    r = orch.run_case("C13")
    check("a live run holds the case", r["stop"] == "busy" and not s.nodes, r)
    (root / "C13" / "log" / "run.lock").write_text("999999", encoding="utf-8")
    r = orch.run_case("C13")
    check("a dead run's lock is taken over", r["stop"] == "delivered", r)

    drawn = orch.build_graph().get_graph()
    edges = {(e.source, e.target) for e in drawn.edges}
    legal = {(a, b) for a, targets in orch.LEGAL.items() for b in targets} | {(a, "__end__") for a in orch.LEGAL} | {("__start__", "dispatch")}
    check("the graph has exactly the legal edges", edges == legal, edges ^ legal)
    check("the graph exports to Mermaid offline", "review_draft" in drawn.draw_mermaid())

    # the CLI layer
    check("classify: clean run", orch.classify(0, False, {"subtype": "success"}, "") is None)
    check("classify: rate limit", orch.classify(1, False, {"is_error": True, "result": "API Error: 429"}, "") == "rate_limited")
    check("classify: network", orch.classify(1, False, {}, "ECONNRESET") == "network")
    check("classify: turn limit", orch.classify(0, False, {"subtype": "error_max_turns", "is_error": True}, "") == "agent_failed")
    check("classify: timeout", orch.classify(1, True, {}, "") == "agent_failed")
    check("parse_output takes the result event of a list", orch.parse_output('[{"type":"system"},{"type":"result","num_turns":5}]').get("num_turns") == 5)

    env = orch.claude_env("analysis")
    check("env carries the analysis model and the gateway settings", env["ANTHROPIC_MODEL"] == orch.MODELS["analysis"] and env["ENABLE_TOOL_SEARCH"] == "false" and env["LANGSMITH_TRACING"] == "false" and env["CLAUDE_AGENT_NAME"] == "analysis")
    env = orch.claude_env("review", "review_legal", "CASE-X")
    check("env carries the node and the case to the hooks and servers (defects 26, 33)", env["TAX_NODE"] == "review_legal" and env["TAX_CASE"] == "CASE-X")
    check("env sets every key the Codex path copies (SESSION_KEYS, defect 29)", all(k in env for k in orch.SESSION_KEYS))

    import pack                                    # a revised edition carries the last edition's blocks, a full run does not (defect 55)
    pd = Path(tempfile.mkdtemp(prefix="taxpack-"))
    try:
        (pd / "report" / "R2").mkdir(parents=True)
        last = {"run_id": "R1"}
        check("pack: no impact.json, no baseline blocks", not pack.carries_baseline(pd, "R2", last))
        for level, want in (("revise", True), ("full", False), ("none", False)):
            (pd / "report" / "R2" / "impact.json").write_text(json.dumps({"level": level}), encoding="utf-8")
            check("pack: impact level %s %s the baseline blocks" % (level, "carries" if want else "does not carry"), pack.carries_baseline(pd, "R2", last) is want)
        check("pack: no baseline edition, nothing carried", not pack.carries_baseline(pd, "R2", None) and not pack.carries_baseline(pd, "R2", {"run_id": "R2"}))
    finally:
        check("pack: its temporary folder is removed", remove_tree(pd), pd)

    flags = orch.agent_flags("analysis")
    servers = json.loads(Path(flags[flags.index("--mcp-config") + 1]).read_text(encoding="utf-8"))["mcpServers"]
    check("each agent connects only its own servers", set(servers) == {"tax-case-analysis", "tax-read-analysis", "tax-rule", "tax-opt-calc"} and "--strict-mcp-config" in flags, sorted(servers))

    work = root.parent / "proc"
    work.mkdir()
    marker = work / "child.pid"
    child = ("import subprocess,sys,time;"
             "p=subprocess.Popen([sys.executable,'-c','import time;time.sleep(60)']);"
             "open(%r,'w').write(str(p.pid));time.sleep(60)" % str(marker))
    began = time.time()
    code, timed_out = orch.run_process([sys.executable, "-c", child], dict(os.environ), work / "o", work / "e", 4)
    check("a timeout returns promptly", timed_out and time.time() - began < 20, (code, timed_out))
    check("a timeout ends the child process too", marker.exists() and not orch.pid_alive(int(marker.read_text())), marker.exists())

    print("orchestrator checks: %s  (root %s)" % ("PASSED" if not fails else "%d failed" % len(fails), root))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

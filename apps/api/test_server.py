#!/usr/bin/env python
"""Checks of the web host (apps/api/server.py): no model is called, no case is created or changed.

  python apps/api/test_server.py

The README's API table against the routes the host declares, the two request guards (host name, own-page header), the
refusals of a malformed case or atlas id, the local session, the cover note's word count against the report's, the claim
that lets one front turn or run at a time work on a case, the numbering of the stream files of front turns, and the PDF
link that keeps its round (in a temporary folder taxapi-*, removed at the end).
"""
import re
import sys
import tempfile
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import server  # noqa: E402
from fastapi.routing import APIRoute  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

ROOT = HERE.parent.parent
fails = []


def check(name, ok, detail=""):
    print(("ok   " if ok else "FAIL ") + name + (("  " + str(detail)[:400]) if detail and not ok else ""))
    if not ok:
        fails.append(name)


def readme_routes():
    """(method, path) pairs of the table under '## API' in README.md; query strings dropped."""
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    table = text.split("\n## API\n", 1)[1].strip().split("\n\n")[0]
    pairs = set()
    for row in table.splitlines()[2:]:
        cells = [c.strip() for c in row.strip("|").split("|")]
        for method in cells[0].split(","):
            for path in re.findall(r"`([^`]+)`", cells[1]):
                pairs.add((method.strip(), path.split("?")[0]))
    return pairs


def claims(tmp):
    """One front turn or run at a time per case (defect 68): the claim, a settle that meets a claimed case, a run start."""
    case = "CASE-20260101-abcdef"
    got, start = [], threading.Barrier(8)

    def take():
        start.wait()
        got.append(server.claim(case))
    threads = [threading.Thread(target=take) for _ in range(8)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    check("of eight claims made together exactly one wins", got.count(True) == 1, got)

    doc, relayed = {}, []
    saved = server.load, server.save, server.relay, server.orch.last_stop, server.subprocess
    ended = threading.Event()                                   # lets the stand-in orchestrator below end
    server.load, server.save = (lambda case_id: doc), (lambda d, touch=True: None)
    server.relay = lambda case_id, stop: relayed.append(stop["time"])
    server.orch.last_stop = lambda case_id: {"stop": "delivered", "time": "t1"}
    server.subprocess = None                                    # start_run must not reach Popen while the case is claimed
    try:
        server.settle(case)                                     # the case is still claimed by the winner above
        check("settle leaves a claimed case for later", not relayed and "settled" not in doc, (relayed, doc))
        check("no run starts on a claimed case", server.start_run(case) is False and case not in server.starting)
        (tmp / case).mkdir(parents=True, exist_ok=True)
        (tmp / case / "chat.json").write_text("{}", encoding="utf-8")
        client = TestClient(server.app, base_url="http://127.0.0.1")
        r = client.post("/api/cases/%s/run" % case, headers={"X-Taxrora-Request": "1"})
        check("resuming a claimed case is refused, not reported as started", r.status_code == 409 and r.json().get("detail") == "run_active", r.text)
        server.turning.pop(case, None)
        server.starting.add(case)                               # a run already going (defect 69: it was answered "started")
        try:
            r = client.post("/api/cases/%s/run" % case, headers={"X-Taxrora-Request": "1"})
        finally:
            server.starting.discard(case)
        check("resuming a case whose run is going is refused, not reported as started", r.status_code == 409 and r.json().get("detail") == "run_active", r.text)
        server.turning.pop(case, None)
        server.settle(case)
        time.sleep(0.2)
        check("settle relays once the case is free, and claims it for the relay",
              relayed == ["t1"] and doc.get("settled") == "t1" and server.turning.get(case) is server.HELD, (relayed, doc))

        server.subprocess = type("Sub", (), {"CREATE_NEW_PROCESS_GROUP": 0, "CREATE_NO_WINDOW": 0, "DEVNULL": None,
                                             "Popen": staticmethod(lambda *a, **k: type("Proc", (), {"wait": lambda self: ended.wait(5),
                                                                                                    "poll": lambda self: None})())})
        started = server.start_run(case, held=True)             # the relay's claim handed to the run
        check("a claim is handed to the run in one step: the case goes from the turn to the run, with no gap",
              started is True and case not in server.turning and case in server.starting and not server.claim(case),
              (started, server.turning.get(case), case in server.starting))
        ended.set()
        for _ in range(50):
            if case not in server.starting and case not in server.launched:
                break
            time.sleep(0.1)

        def broken(d, touch=True):
            raise OSError("disk full")
        server.save = broken
        try:
            server.start_run(case)
        except OSError:
            pass
        check("a run whose start fails leaves the case free", case not in server.starting and case not in server.turning)
        server.orch.last_stop = lambda case_id: {"stop": "delivered", "time": "t2"}
        try:
            server.settle(case)
        except OSError:
            pass
        check("a settle whose save fails releases its claim", case not in server.turning and relayed == ["t1"], relayed)
    finally:
        ended.set()
        server.load, server.save, server.relay, server.orch.last_stop, server.subprocess = saved
        server.turning.pop(case, None)
        server.starting.discard(case)


def claude_session(tmp):
    """A front turn on the Claude path is bound to its case: TAX_CASE reaches the session's hooks and MCP servers, so the
    read allowlist (agent/tools/access.py, other_case) holds it to that case. The model, the key and the process are stand-ins."""
    case, seen = "CASE-20260101-abcdef", {}
    (tmp / case).mkdir(parents=True, exist_ok=True)
    (tmp / case / "chat.json").write_text("{}", encoding="utf-8")
    saved = server.orch.claude_env, server.orch.claude_bin, server.orch.qwen_key, server.subprocess
    server.orch.claude_env = lambda agent, node="", case_id="": seen.update(agent=agent, node=node, case=case_id) or {}
    server.orch.claude_bin, server.orch.qwen_key = (lambda: "claude"), (lambda: "")
    stdin = type("In", (), {"write": lambda self, b: None, "close": lambda self: None})
    server.subprocess = type("Sub", (), {"PIPE": None, "Popen": staticmethod(lambda *a, **k: type("Proc", (), {"stdin": stdin()})())})
    try:
        server.ClaudeTurn(case, "prompt", "front")
    finally:
        server.orch.claude_env, server.orch.claude_bin, server.orch.qwen_key, server.subprocess = saved
    check("a Claude front turn is started bound to its case", seen == {"agent": "front", "node": "front", "case": case}, seen)


def pdf_links(tmp, client):
    """A PDF link keeps the round it was written for (DEFECTS row 71): round 1 delivered run R, a later round 2 registered R
    again, and the case server set round 1's folder aside as report/R.round-1."""
    import json
    case, run = "CASE-20260101-abcdef", "20261227-0a1b2c3d"
    cd = tmp / case
    (cd / "report" / (run + ".round-1")).mkdir(parents=True)
    (cd / "report" / run).mkdir(parents=True)
    (cd / "chat.json").write_text(json.dumps({"messages": []}), encoding="utf-8")
    (cd / "report" / (run + ".round-1") / "briefing.pdf").write_bytes(b"%PDF round 1")
    (cd / "report" / run / "briefing.pdf").write_bytes(b"%PDF round 2")
    (cd / "rounds.json").write_text(json.dumps({"current": 2, "rounds": [{"round": 1, "run_id": run, "report": run + ".round-1"},
                                                                         {"round": 2, "run_id": run}]}), encoding="utf-8")
    url = server.report_url(case, run, 2)
    check("a PDF link carries its round", url == "/api/cases/%s/report/%s/briefing.pdf?round=2" % (case, run), url)
    base = "/api/cases/%s/report/%s/briefing.pdf" % (case, run)
    r1, r2 = client.get(base + "?round=1"), client.get(base + "?round=2")
    check("an old message's link (round 1) still serves round 1's PDF", r1.status_code == 200 and r1.content == b"%PDF round 1", r1.status_code)
    check("the new message's link (round 2) serves round 2's PDF", r2.status_code == 200 and r2.content == b"%PDF round 2", r2.status_code)
    r = client.get(base)
    check("a link without its round to a run set aside is refused, not served from another round",
          r.status_code == 410 and r.json().get("detail") == "report_link_outdated", (r.status_code, r.text[:200]))
    r = client.get(base + "?round=7")
    check("a round that did not register the run is not found", r.status_code == 404, r.status_code)
    (cd / "rounds.json").write_text(json.dumps({"current": 1, "rounds": [{"round": 1, "run_id": run}]}), encoding="utf-8")
    r = client.get(base)
    check("a link without its round still works while nothing was set aside", r.status_code == 200 and r.content == b"%PDF round 2", r.status_code)
    (cd / "rounds.json").write_text(json.dumps({"current": 1, "rounds": [{"round": 1, "run_id": "20261227-ffffffff"}]}), encoding="utf-8")
    r = client.get(base + "?round=1")
    check("a link whose run no round holds any more (the round ran again) serves report/<run_id>",
          r.status_code == 200 and r.content == b"%PDF round 2", r.status_code)
    r = client.get(base + "?round=one")
    check("a round that is not a number is refused", r.status_code == 422, r.status_code)


def main():
    declared = {(m, r.path) for r in server.app.routes if isinstance(r, APIRoute) for m in r.methods if m != "HEAD"}
    documented = readme_routes()
    check("README API table names every route the host declares", declared <= documented, sorted(declared - documented))
    check("README API table names no route the host lacks", documented <= declared, sorted(documented - declared))

    client = TestClient(server.app, base_url="http://127.0.0.1")
    check("a foreign host name is refused", TestClient(server.app, base_url="http://example.com").get("/api/auth/session").status_code == 400)
    r = client.post("/api/auth/logout")
    check("a write without the own-page header is refused", r.status_code == 403, r.status_code)
    r = client.get("/api/auth/session")
    check("the local session answers", r.status_code == 200 and r.json().get("configured") is True, r.text)
    r = client.get("/api/cases/CASE-1-x")
    check("a malformed case id is refused", r.status_code == 404 and r.json().get("detail") == "case_not_found", r.text)
    r = client.get("/api/atlas/country/xyz")
    check("a malformed jurisdiction code is refused", r.status_code == 404 and r.json().get("detail") == "atlas_not_found", r.text)

    import report_form                                  # agent/tools is on the path through server
    notes = ["The plan saves HKD 1,250,000 per payment; confirm by 30/06/2027.", "建议采用香港控股架构，每次分红节税约一百二十五万港元。",
             "Mixed 中英 text: 5% WHT, 10%/5% rates.", "㐀 is an extension-A character."]
    differ = [(n, server.note_words(n), report_form.counted_words(n)) for n in notes if server.note_words(n) != report_form.counted_words(n)]
    check("a cover note is counted as the report's parts are", not differ, differ)

    with tempfile.TemporaryDirectory(prefix="taxapi-") as tmp:
        saved = server.CASES
        server.CASES = Path(tmp)
        try:
            stems, start = [], threading.Barrier(8)

            def take():
                start.wait()
                stems.append(server.new_stem("CASE-20260101-abcdef", "front").name)
            threads = [threading.Thread(target=take) for _ in range(8)]
            for t in threads:
                t.start()
            for t in threads:
                t.join()
            check("front turns started together get distinct stream numbers", len(set(stems)) == 8, sorted(stems))

            claims(Path(tmp))
            claude_session(Path(tmp))
            pdf_links(Path(tmp), client)
        finally:
            server.CASES = saved

    print("\n%d failed" % len(fails) if fails else "\nall passed")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()

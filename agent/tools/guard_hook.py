#!/usr/bin/env python
"""PreToolUse hook: the read-side isolation of the three case agents (agent/case_mcp_spec.md §3, §6).

Only acts when the hook input carries agent_type front / analysis / review (i.e. the call happens inside one of
the three agents' `claude --agent` sessions). Denies, with a reason:
  - any Edit / Write under cases/ (writes go through the tax-case server);
  - Read / Grep / Glob of anything in a case folder that access.py does not list for the agent (an allowlist since 2026-11-12);
  - Read / Grep / Glob outside cases/ (code, configuration and specifications are not the agents' to read);
  - Grep / Glob without a path, or with a path at or above cases/ (it would sweep other agents' notes);
  - Grep / Glob of a folder that holds a file access.py refuses (the host searches every file under the folder; the Codex
    file server skips such files, the hook can only refuse the search: defect 54).
Anything else passes silently (exit 0, no output). Never raises.
"""
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import access  # noqa: E402

AGENTS = ("front", "analysis", "review")
WRITE_TOOLS = ("Edit", "Write", "MultiEdit", "NotebookEdit")
READ_TOOLS = ("Read", "Grep", "Glob")
OUTSIDE = "read the case's files (cases/<case_id>/...); the library and the products are read through tax-read"


def deny(reason):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                             "permissionDecisionReason": reason}}, ensure_ascii=False))
    return 0


def norm(p):
    return str(p).replace("\\", "/")


def refused_inside(agent, folder, cases_root):
    """The first file under `folder` that the allowlist refuses, with the reason, or None."""
    for base, _dirs, files in os.walk(folder):
        for name in sorted(files):
            rel = norm((Path(base) / name).relative_to(cases_root))
            why = access.denied(agent, rel, cases_root)
            if why:
                return "this folder holds %s (%s); search a narrower folder or read the files one by one" % (rel, why)
    return None


def main():
    try:
        d = json.loads(sys.stdin.read() or "{}")
        agent = str(d.get("agent_type") or os.environ.get("CLAUDE_AGENT_NAME") or "")
        if agent not in AGENTS:
            return 0
        tool = d.get("tool_name", "")
        inp = d.get("tool_input") or {}
        cwd = Path(d.get("cwd") or os.getcwd()).resolve()
        cases_root = (cwd / "cases").resolve()
        raw = inp.get("file_path") or inp.get("path") or inp.get("notebook_path") or ""
        target = Path(raw) if raw else None
        if target is not None and not target.is_absolute():
            target = cwd / target
        rel = None
        if target is not None:
            try:
                rel = norm(target.resolve().relative_to(cases_root))
            except ValueError:
                rel = None
        if tool in WRITE_TOOLS:
            if rel is not None:
                return deny("%s may not write under cases/ directly; use the tax-case-%s tools" % (agent, agent))
            return 0
        if tool not in READ_TOOLS:
            return 0
        if tool in ("Grep", "Glob"):
            if target is None:
                return deny("give a path inside the case (cases/<case_id>/...) so the search does not sweep other agents' notes")
            try:
                target.resolve().relative_to(cases_root)
                inside = True
            except ValueError:
                inside = False
            if inside and (rel in ("", ".") or "/" not in rel):
                return deny("search inside one sub-folder of the case, not the whole case or the cases root")
            if not inside:
                try:
                    cases_root.relative_to(target.resolve())
                    return deny("search inside one sub-folder of the case, not a folder that contains cases/")
                except ValueError:
                    return deny(OUTSIDE)
        if rel is None:                                        # 2026-11-12: code, configuration and specifications are not read
            return deny(OUTSIDE)
        reason = access.denied(agent, rel, cases_root)
        if not reason and tool in ("Grep", "Glob") and target.resolve().is_dir():
            reason = refused_inside(agent, target.resolve(), cases_root)
        return deny(reason) if reason else 0
    except Exception:  # noqa: BLE001
        return 0


if __name__ == "__main__":
    sys.exit(main())

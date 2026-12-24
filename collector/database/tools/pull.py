#!/usr/bin/env python
"""Pull the library and the collector kit from the shared remote (database_spec.en.md §4.5).

  python pull.py [--to <folder>] [--url <supabase_url>] [--key <supabase_key>]       an empty folder: everything
  python database/tools/pull.py --update [--keep a,b] [--take c,d] [--dry-run]        a folder pulled before

Standard library only, so it runs before anything is installed. Get it from the bucket first (the project lead gives the
url and the key):
  curl -H "apikey: <key>" -o pull.py "<url>/storage/v1/object/database/kit/database/tools/pull.py"

An empty folder: it reads kit/manifest.json and writes every kit file to its path under --to (default: the current
folder): AGENTS.md and CLAUDE.md (what the AI reads first), database/tools/, samples/, viewer/, the specifications,
scope.csv, leads.csv, coverage/, agent/tools/doc_parse.py, the filled tables, files.csv and database/.env with the
Supabase entries; then every raw/,
ocr/ and text/ file that files.csv lists, and superseded.csv, blocked.csv, STATUS.md and session_log.md. Each file is
checked against its sha256; one already there with the right hash is skipped, so an interrupted pull resumes.

--update, in a folder pulled before: brings in what others uploaded since, by jurisdiction (tools/owner.py), comparing
the folder with its snapshot database/.pulled/ (the remote as last pulled or uploaded):
  - a jurisdiction not changed here takes the remote's rows and files;
  - one changed here and not on the remote keeps this folder's rows (work not uploaded yet);
  - one changed on both sides is a conflict: nothing is written until each is named in --keep (this folder's rows stay)
    or --take (the remote's replace them).
The tools and other lead files go the same way, file by file, with "tools" as the name for --keep / --take; coverage/
takes the remote's. session_log.md becomes the remote's with the lines added here since the snapshot appended. Then run
python database/tools/build.py.
"""
import argparse
import csv
import hashlib
import io
import json
import os
import sys
import time
import types
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BUCKET = "database"
ROOT_NOTES = ("superseded.csv", "blocked.csv", "STATUS.md", "session_log.md")
FILLED = ("jurisdiction", "treaty", "treaty_list", "doc", "param", "decision")
NOTE_TABLES = ("scope", "leads", "superseded", "blocked")
DATA = FILLED + NOTE_TABLES
SNAP = ".pulled"
ROOT_FILES = ("AGENTS.md", "CLAUDE.md")         # the AI's entry files, at the root of a collector folder


def local(folder, path):
    """Where a kit file lives in this folder. The entry files sit at the root of a collector folder; the project lead's
    folder, whose root has the project's own AGENTS.md, keeps them in database/kit_root/."""
    if path in ROOT_FILES and (folder / "database" / "kit_root").is_dir():
        return folder / "database" / "kit_root" / path
    return folder / path


def setting(name, args_value, folder):
    if args_value:
        return args_value
    for k, v in os.environ.items():
        if k.lower() == name and v.strip():
            return v.strip()
    for env in (folder / "database" / ".env", folder / ".env", Path.cwd() / ".env"):
        if env.is_file():
            for ln in env.read_text(encoding="utf-8", errors="replace").splitlines():
                k, _, v = ln.partition("=")
                if k.strip().lower() == name and v.strip():
                    return v.strip().strip('"').strip("'")
    return ""


def get(url, key, path, tries=3, missing_ok=False):
    req = urllib.request.Request("%s/storage/v1/object/%s/%s" % (url, BUCKET, urllib.parse.quote(path)), headers={"apikey": key})
    if key.startswith("eyJ"):
        req.add_header("Authorization", "Bearer " + key)
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if missing_ok and e.code in (400, 404):
                return None
            if e.code < 500 or attempt == tries - 1:
                raise RuntimeError("%s: HTTP %s" % (path, e.code))
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            if attempt == tries - 1:
                raise RuntimeError("%s: %s" % (path, type(e).__name__))
        time.sleep(5 * (attempt + 1))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def write(dest, data, digest=None):
    if digest and sha(data) != digest:
        raise RuntimeError("%s: sha256 differs from the manifest" % dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + ".part")
    tmp.write_bytes(data)
    os.replace(tmp, dest)


def same(dest, digest):
    return dest.is_file() and sha(dest.read_bytes()) == digest


def parse_csv(data):
    if data is None:
        return [], []
    rd = csv.DictReader(io.StringIO(data.decode("utf-8-sig")))
    return list(rd.fieldnames or []), [{(k or "").replace("﻿", ""): v or "" for k, v in r.items() if k is not None} for r in rd]


def csv_bytes(header, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=header, extrasaction="ignore", lineterminator="\r\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue().encode("utf-8-sig")


def read_file(path):
    return path.read_bytes() if path.is_file() else None


def kit_data_path(name):
    """Where a table lives in the folder and, for the remote, the manifest path or the bucket root name."""
    return "database/%s.csv" % name


def remote_data(url, key, manifest):
    """{name: csv bytes} of the remote's data tables, files.csv and notes; and session_log.md as text."""
    entries = {f["path"]: f for f in manifest["files"]}
    out = {}
    for name in FILLED + ("files", "scope", "leads"):
        e = entries.get(kit_data_path(name))
        out[name] = get(url, key, e["key"]) if e else None
    for name in ("superseded", "blocked"):
        out[name] = get(url, key, name + ".csv", missing_ok=True)
    log = get(url, key, "session_log.md", missing_ok=True)
    return out, (log.decode("utf-8") if log else "")


def write_snapshot(db, data, log, manifest_raw):
    d = db / SNAP
    d.mkdir(exist_ok=True)
    for name in DATA:
        if data.get(name) is not None:
            (d / (name + ".csv")).write_bytes(data[name])
    (d / "session_log.md").write_text(log, encoding="utf-8")
    (d / "manifest.json").write_bytes(manifest_raw)


def fresh(folder, url, key):
    raw = get(url, key, "kit/manifest.json")
    manifest = json.loads(raw)
    print("kit: spec_version %s, uploaded %s, %d files" % (manifest.get("spec_version"), manifest.get("uploaded_at"), len(manifest["files"])))
    n = skipped = 0
    for f in manifest["files"]:
        dest = local(folder, f["path"])
        if same(dest, f["sha256"]):
            skipped += 1
            continue
        write(dest, get(url, key, f["key"]), f["sha256"])
        n += 1
    db = folder / "database"
    rows = parse_csv((db / "files.csv").read_bytes())[1]
    for k, r in enumerate(rows, 1):
        dest = db / r["path"]
        if same(dest, r["sha256"]):
            skipped += 1
        else:
            write(dest, get(url, key, r["path"]), r["sha256"])
            n += 1
        if k % 50 == 0 or k == len(rows):
            print("  files %d/%d" % (k, len(rows)), flush=True)
    for name in ROOT_NOTES:
        data = get(url, key, name, missing_ok=True)
        if data is not None:
            write(db / name, data)
            n += 1
    data = {name: read_file(db / (name + ".csv")) for name in DATA}
    log = read_file(db / "session_log.md")
    write_snapshot(db, data, log.decode("utf-8") if log else "", raw)
    print("pulled into %s: %d files written, %d already up to date" % (folder, n, skipped))
    print("next: conda activate tax (python 3.11); pip install -r database/requirements.txt; python database/tools/build.py; "
          "then open your AI (Claude Code or Codex) in this folder: it reads AGENTS.md first")
    return 0


def load_owner(url, key, manifest):
    """tools/owner.py of the remote kit, as a module: the rule of ownership the remote was written under."""
    e = next((f for f in manifest["files"] if f["path"] == "database/tools/owner.py"), None)
    if not e:
        raise RuntimeError("the kit has no tools/owner.py: the project lead uploads with the current tools first")
    mod = types.ModuleType("owner")
    exec(compile(get(url, key, e["key"]).decode("utf-8"), "owner.py", "exec"), mod.__dict__)
    return mod


def is_generated(path):
    return path.startswith("database/coverage/") or path == "database/.env"


def update(folder, url, key, keep, take, dry_run):
    db = folder / "database"
    snap_dir = db / SNAP
    if not (snap_dir / "manifest.json").exists():
        print("! %s has no snapshot (%s/): it was not pulled with these tools. Pull into a new empty folder, then bring your "
              "work in with python database/tools/merge.py <this folder>/database (spec §4.5)" % (db, SNAP))
        return 1
    raw = get(url, key, "kit/manifest.json")
    manifest = json.loads(raw)
    base_man = json.loads((snap_dir / "manifest.json").read_text(encoding="utf-8"))
    own = load_owner(url, key, manifest)
    rdata, rlog = remote_data(url, key, manifest)
    R = {n: parse_csv(rdata.get(n)) for n in DATA + ("files",)}
    L = {n: parse_csv(read_file(db / (n + ".csv"))) for n in DATA + ("files",)}
    B = {n: parse_csv(read_file(snap_dir / (n + ".csv"))) for n in DATA}
    owners = own.Owners(R["jurisdiction"][1] + B["jurisdiction"][1] + L["jurisdiction"][1],
                        R["doc"][1] + B["doc"][1] + L["doc"][1])
    fr, fl, fb = (own.by_group(owners, {n: X[n][1] for n in DATA}) for X in (R, L, B))
    kept, taken, conflicts, report = set(), set(), [], []
    for g in sorted(set(fr) | set(fl) | set(fb)):
        lr, ll, lb = fr.get(g), fl.get(g), fb.get(g)
        if ll == lb:
            taken.add(g)
            if lr != lb:
                report.append("%-6s updated from the remote" % g)
        elif lr == lb or ll == lr:
            kept.add(g)
            report.append("%-6s %s" % (g, "kept: changed here, not uploaded yet" if ll != lr else "same on both sides"))
        elif g in keep:
            kept.add(g)
            report.append("%-6s kept (--keep): changed on both sides" % g)
        elif g in take:
            taken.add(g)
            report.append("%-6s taken from the remote (--take): changed on both sides" % g)
        else:
            conflicts.append(g)
    # the lead files (tools, samples, viewer, specifications, doc_parse) file by file; coverage/ and .env follow the remote
    data_paths = {kit_data_path(n) for n in FILLED + ("files", "scope", "leads")}
    rm = {f["path"]: f for f in manifest["files"] if f["path"] not in data_paths}
    bm = {f["path"]: f["sha256"] for f in base_man.get("files", []) if f["path"] not in data_paths}
    writes, tool_kept, tool_conf = [], [], []
    for p in sorted(set(rm) | set(bm)):
        dest = local(folder, p)
        lv = sha(dest.read_bytes()) if dest.is_file() else None
        rv = rm[p]["sha256"] if p in rm else None
        if lv == rv:
            continue
        if is_generated(p) or lv == bm.get(p) or lv is None or "tools" in take:
            if rv is not None:
                writes.append(p)
        elif rv == bm.get(p) or "tools" in keep:
            tool_kept.append(p)
        else:
            tool_conf.append(p)
    if tool_conf:
        conflicts.append("tools (%s)" % ", ".join(tool_conf[:5]))
    print("remote: spec_version %s, uploaded %s" % (manifest.get("spec_version"), manifest.get("uploaded_at")))
    for line in report:
        print("  " + line)
    if writes:
        print("  tools  %d files from the kit: %s" % (len(writes), ", ".join(writes[:6]) + (" ..." if len(writes) > 6 else "")))
    if tool_kept:
        print("  tools  kept, changed here: %s (publish with upload.py --tools)" % ", ".join(tool_kept[:6]))
    if conflicts:
        print("! changed on both sides: %s. Look at the two versions, then run again with --keep <name> (this folder's "
              "stay) or --take <name> (the remote's replace them); nothing was written" % "; ".join(conflicts))
        return 1
    if dry_run:
        print("dry run: nothing written")
        return 0

    for p in writes:
        write(local(folder, p), get(url, key, rm[p]["key"]), rm[p]["sha256"])
    for n in DATA + ("files",):
        head = R[n][0] or L[n][0]
        if not head:
            continue
        rows = own.splice(owners, n, R[n][1], L[n][1], kept)
        (db / (n + ".csv")).write_bytes(csv_bytes(head, rows))
    merged = parse_csv((db / "files.csv").read_bytes())[1]
    paths = {r["path"] for r in merged}
    n = 0
    for r in merged:
        if owners.path.get(r["path"]) in kept or same(db / r["path"], r["sha256"]):
            continue
        write(db / r["path"], get(url, key, r["path"]), r["sha256"])
        n += 1
    removed = 0
    for r in L["files"][1]:
        if r["path"] not in paths and owners.path.get(r["path"]) in taken and (db / r["path"]).is_file():
            (db / r["path"]).unlink()
            removed += 1
    llog = (db / "session_log.md").read_text(encoding="utf-8") if (db / "session_log.md").exists() else ""
    blog = (snap_dir / "session_log.md").read_text(encoding="utf-8") if (snap_dir / "session_log.md").exists() else ""
    added = [b for b in own.added_lines(blog, llog) if b not in rlog]
    (db / "session_log.md").write_text(own.append_lines(rlog, added), encoding="utf-8")
    write_snapshot(db, rdata, rlog, raw)
    print("updated %s: %d tool files, %d originals and texts written, %d removed; %d jurisdictions kept as here (%s)" % (
        db, len(writes), n, removed, len(kept), ", ".join(sorted(kept)) or "none"))
    print("next: python database/tools/build.py, then the acceptance of the jurisdictions you work on")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--to", default=".", help="the project folder (database/ goes inside it)")
    ap.add_argument("--url", default="", help="supabase_url (else the environment or a .env)")
    ap.add_argument("--key", default="", help="supabase_key (else the environment or a .env)")
    ap.add_argument("--update", action="store_true", help="bring a folder pulled before up to date")
    ap.add_argument("--keep", default="", help="with --update: jurisdictions (or tools) changed on both sides to keep as here")
    ap.add_argument("--take", default="", help="with --update: jurisdictions (or tools) changed on both sides to take from the remote")
    ap.add_argument("--dry-run", action="store_true", help="with --update: show what would happen")
    args = ap.parse_args()
    here = Path(__file__).resolve()
    default = here.parents[2] if here.parent.name == "tools" and here.parents[1].name == "database" else Path(args.to)
    folder = (Path(args.to) if args.to != "." or not args.update else default).resolve()
    url, key = setting("supabase_url", args.url, folder).rstrip("/"), setting("supabase_key", args.key, folder)
    if not url or not key:
        print("! give --url and --key (or supabase_url and supabase_key in the environment or a .env)")
        return 1
    has_library = (folder / "database" / "doc.csv").exists()
    if args.update:
        if not has_library:
            print("! %s holds no library; leave out --update to pull into it" % folder)
            return 1
        return update(folder, url, key, set(args.keep.split(",")) - {""}, set(args.take.split(",")) - {""}, args.dry_run)
    if has_library:
        print("! %s already holds a library; bring it up to date with python database/tools/pull.py --update" % (folder / "database"))
        return 1
    return fresh(folder, url, key)


if __name__ == "__main__":
    sys.exit(main())

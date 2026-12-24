#!/usr/bin/env python
"""Upload to the shared remote (database_spec.en.md §4.5).

  python database/tools/upload.py --jur tw,mo [--partial] [--tools] [--dry-run]    a collector: only these jurisdictions
  python database/tools/upload.py --all [--partial] [--dry-run]                      the project lead: the whole remote

--jur  replaces on the remote only the rows and files the named jurisdictions own (tools/owner.py: a pair belongs to
       the side added later; the intl documents they cite and the remote lacks come along). Every other jurisdiction
       stays as it is, so collectors working on different jurisdictions never overwrite each other. Refused when a
       named jurisdiction does not pass the acceptance (§5; with --partial: when it has an error); when the remote
       follows another specification or has other columns; when someone else changed one of these jurisdictions on the
       remote since this folder's last pull or upload (run pull.py --update first); or when the folder's tools differ
       from the kit's (pull.py --update takes the kit's; --tools publishes tools changed here on purpose, into the kit).
--all  replaces the whole remote by the folder (the project lead, e.g. after a change of the specification). When the
       remote tables have these tools' columns, only the tables whose content differs (an md5 the server computes) are
       emptied and written again; otherwise the schema is dropped and created again. Files the bucket holds with the
       same sha256 are not sent again. Every jurisdiction of the folder must pass (with --partial: have no error), and
       the remote must not have changed since the folder's last pull or upload.
With neither, it prints the jurisdictions changed since the last pull or upload and stops.

The snapshot database/.pulled/ (written by pull.py and after every upload) is what "changed since" compares with: the
remote's six filled tables, scope.csv, leads.csv, superseded.csv, blocked.csv, session_log.md and kit manifest as the
folder last saw them. Order of writing: originals, OCR and plain texts first; then one transaction holding the upload
lock (a Postgres advisory lock, so uploads run one after another) checks again, replaces the rows, updates meta and
writes superseded.csv, blocked.csv, session_log.md (the lines added since the snapshot are appended) and the kit's data
files; files no longer used are deleted after the commit. A failure before the commit leaves the remote tables as they
were.
The collector kit: kit/ in the bucket holds what a collector needs to start in an empty folder (tools/pull.py): the lead
files (AGENTS.md and CLAUDE.md for the folder's root, kept here in database/kit_root/; database/tools/ with the slicers of
single jurisdictions in tools/slicers/; samples/, viewer/, requirements.txt, the six specification files,
agent/tools/doc_parse.py),
written by --all and --tools; coverage/ and database/.env with the three Supabase entries, written by --all; and the data
files (the six filled tables, files.csv, scope.csv, leads.csv), written at every upload from the remote as it stands
after it. kit/manifest.json lists each file with its sha256.
Credentials (never printed) come from the environment or the .env next to or above database/: database_url for
Postgres, supabase_url and supabase_key for the bucket (its standing rule lets the publishable key read and write it).
Exit code 0 when the upload went through, 1 otherwise.
"""
import argparse
import csv
import datetime
import getpass
import hashlib
import io
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

if __name__ == "__main__":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace", line_buffering=True)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import build                               # noqa: E402  tables, acceptance
import fetch                               # noqa: E402  secrets from the environment or .env
import owner                               # noqa: E402  who answers for a row (§4.5)

csv.field_size_limit(10 ** 9)
TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
KEY = {"jurisdiction": "code", "treaty": "pair", "treaty_list": "id", "doc": "id", "clause": "cite_id", "param": "param_id",
       "files": "path", "decision": "id"}
ORDER = ["jurisdiction", "doc", "clause", "param", "treaty", "treaty_list", "decision", "files"]
NOTE_TABLES = ("scope", "leads", "superseded", "blocked")   # csv files merged by owner like the tables
DATA = build.FILLED + list(NOTE_TABLES)                     # what the snapshot keeps and "changed since" compares
IN_KIT = {"scope": "kit/database/scope.csv", "leads": "kit/database/leads.csv"}      # the others are at the bucket root
SAFE_PATH = re.compile(r"^[A-Za-z0-9._/-]+$")
SAFE_NAME = re.compile(r"^[a-z0-9_-]{1,63}$")
DOCS = {"数据库规范.md": "docs/spec.zh.md", "database_spec.en.md": "docs/spec.en.md",
        "采集任务单.md": "docs/task_sheet.zh.md", "collection_task_sheet.en.md": "docs/task_sheet.en.md"}
LEAD_DIRS = ("tools", "samples", "viewer")
LEAD_FILES = ("requirements.txt", "database_spec.en.md", "数据库规范.md", "collection_task_sheet.en.md", "采集任务单.md",
              "database_mcp_spec.en.md", "数据库MCP规范.md")
LEAD_EXTRA = ("agent/tools/doc_parse.py",)                  # outside database/: OCR (tools/ocr.py)
ROOT_FILES = ("AGENTS.md", "CLAUDE.md")                     # the AI's entry files at the root of a collector folder; the
KIT_ROOT = "kit_root"                                       # lead's folder keeps them in database/kit_root/ (pull.py local)
KIT_ENV = ("database_url", "supabase_url", "supabase_key")  # the collectors' .env (owner's decision, 2026-11-20)
SNAP = ".pulled"
LOCK = 730_1120                                            # the advisory lock all uploads take


def clean(msg, secrets):
    for s in secrets:
        if s:
            msg = msg.replace(s, "***")
    return re.sub(r"postgres(?:ql)?(?:[+]psycopg)?://[^ ]+", "<database_url>", msg)


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def parse_csv(data):
    """(header, rows) of csv bytes; ([], []) for None."""
    if data is None:
        return [], []
    rd = csv.DictReader(io.StringIO(data.decode("utf-8-sig")))
    return list(rd.fieldnames or []), [{k: v or "" for k, v in r.items() if k is not None} for r in rd]


def csv_bytes(header, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=header, extrasaction="ignore", lineterminator="\r\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue().encode("utf-8-sig")


def header_of(path):
    if not path.exists():
        return []
    with path.open(encoding="utf-8-sig", newline="") as f:
        return next(csv.reader(f), [])


# ---------------------------------------------------------------- the folder and its snapshot
def local_tables():
    t = {n: build.read_csv(ROOT / (n + ".csv")) for n in DATA}
    heads = {n: build.TABLES[n] for n in build.FILLED}
    heads["superseded"] = build.SUPERSEDED
    for n in ("scope", "leads", "blocked"):
        heads[n] = header_of(ROOT / (n + ".csv"))
    return t, heads


def load_snapshot():
    """The snapshot as {"tables", "session_log", "manifest"}, or None when the folder has none."""
    d = ROOT / SNAP
    if not (d / "manifest.json").exists():
        return None
    return {"tables": {n: build.read_csv(d / (n + ".csv")) for n in DATA},
            "session_log": (d / "session_log.md").read_text(encoding="utf-8") if (d / "session_log.md").exists() else "",
            "manifest": json.loads((d / "manifest.json").read_text(encoding="utf-8"))}


def write_snapshot(tables, heads, session_log, manifest):
    d = ROOT / SNAP
    d.mkdir(exist_ok=True)
    for n in DATA:
        (d / (n + ".csv")).write_bytes(csv_bytes(heads.get(n) or sorted({k for r in tables[n] for k in r}), tables[n]))
    (d / "session_log.md").write_text(session_log, encoding="utf-8")
    (d / "manifest.json").write_bytes(manifest)


# ---------------------------------------------------------------- the kit
def kit_key(rel):
    key = "kit/" + rel
    if not SAFE_PATH.match(key):                          # the Chinese file names: a key the storage accepts
        key = "kit/_named/%s%s" % (sha(rel.encode("utf-8"))[:16], Path(rel).suffix)
    return key


def is_lead(rel):
    return (any(rel.startswith("database/%s/" % d) for d in LEAD_DIRS) or rel in ["database/" + f for f in LEAD_FILES]
            or rel in LEAD_EXTRA or rel in ROOT_FILES)


def lead_files():
    """{path in the project folder: bytes} of the lead files of this folder."""
    out = {}
    for d in LEAD_DIRS:
        for f in sorted((ROOT / d).rglob("*")) if (ROOT / d).is_dir() else []:
            if f.is_file() and "__pycache__" not in f.parts and not f.name.startswith(".") and f.suffix != ".pyc":
                out["database/" + f.relative_to(ROOT).as_posix()] = f.read_bytes()
    for name in LEAD_FILES:
        if (ROOT / name).is_file():
            out["database/" + name] = (ROOT / name).read_bytes()
    for rel in LEAD_EXTRA:
        if (ROOT.parent / rel).is_file():
            out[rel] = (ROOT.parent / rel).read_bytes()
    for rel in ROOT_FILES:
        f = ROOT / KIT_ROOT / rel if (ROOT / KIT_ROOT).is_dir() else ROOT.parent / rel
        if f.is_file():
            out[rel] = f.read_bytes()
    return out


def generated_files():
    """coverage/ and the collectors' .env (written by --all only)."""
    out = {}
    for f in sorted((ROOT / "coverage").rglob("*")) if (ROOT / "coverage").is_dir() else []:
        if f.is_file() and not f.name.startswith("."):
            out["database/" + f.relative_to(ROOT).as_posix()] = f.read_bytes()
    env = ["# Supabase entries for the collectors, written by upload.py with the kit (database_spec.en.md §4.5)"]
    env += ["%s=%s" % (k, fetch.secret(k)) for k in KIT_ENV if fetch.secret(k)]
    out["database/.env"] = ("\n".join(env) + "\n").encode("utf-8")
    return out


def tools_sha(files):
    return sha("".join("%s %s\n" % (p, sha(d)) for p, d in sorted(files.items()) if p.startswith("database/tools/")).encode())


def manifest_bytes(entries, meta):
    return json.dumps({"spec_version": meta.get("spec_version"), "uploaded_at": meta.get("uploaded_at"),
                       "tools_sha256": meta.get("tools_sha256"), "files": sorted(entries.values(), key=lambda e: e["path"])},
                      ensure_ascii=False, indent=1).encode("utf-8")


def tools_check(lead, remote_manifest, snap):
    """(files changed here, files the kit has newer, files changed on both sides) of the lead files."""
    r = {f["path"]: f["sha256"] for f in (remote_manifest or {}).get("files", []) if is_lead(f["path"])}
    b = {f["path"]: f["sha256"] for f in snap["manifest"].get("files", []) if is_lead(f["path"])} if snap else None
    mine, theirs, both = [], [], []
    for p in sorted(set(r) | set(lead)):
        lv = sha(lead[p]) if p in lead else None
        if lv == r.get(p):
            continue
        if b is None:
            mine.append(p)                                 # no snapshot: cannot tell, treat as changed here
        elif lv == b.get(p):
            theirs.append(p)
        elif r.get(p) == b.get(p):
            mine.append(p)
        else:
            both.append(p)
    return mine, theirs, both


# ---------------------------------------------------------------- remote
class Bucket:
    def __init__(self, url, key, name):
        import requests
        self.http, self.base, self.name = requests.Session(), url.rstrip("/") + "/storage/v1", name
        self.http.headers.update({"apikey": key})
        if key.startswith("eyJ"):                         # a legacy service_role JWT also goes in Authorization
            self.http.headers["Authorization"] = "Bearer " + key

    def ensure(self):
        if self.http.get("%s/bucket/%s" % (self.base, self.name), timeout=60).status_code == 200:
            return
        r = self.http.post("%s/bucket" % self.base, json={"id": self.name, "name": self.name, "public": False}, timeout=60)
        if r.status_code not in (200, 201):
            raise RuntimeError("cannot see or create bucket %s: HTTP %s %s" % (self.name, r.status_code, r.text[:120]))

    def get(self, path):
        """The object's bytes, or None when the bucket has none under this path."""
        r = self.http.get("%s/object/%s/%s" % (self.base, self.name, quote(path)), timeout=600)
        if r.status_code == 200:
            return r.content
        if r.status_code in (400, 404) and "not" in r.text.lower():
            return None
        raise RuntimeError("reading %s failed: HTTP %s %s" % (path, r.status_code, " ".join(r.text[:120].split())))

    def put(self, path, data, ctype="application/octet-stream"):
        """Write one object; a server error (5xx, e.g. Cloudflare 520) or a dropped connection is tried again twice."""
        import time
        import requests
        for attempt in range(3):
            try:
                r = self.http.post("%s/object/%s/%s" % (self.base, self.name, quote(path)), data=data, timeout=600,
                                   headers={"Content-Type": ctype, "x-upsert": "true"})
            except requests.RequestException as e:
                if attempt == 2:
                    raise RuntimeError("upload of %s failed: %s" % (path, type(e).__name__))
                time.sleep(5 * (attempt + 1))
                continue
            if r.status_code in (200, 201):
                return
            if r.status_code < 500 or attempt == 2:
                hint = (" (with a publishable key the bucket needs its standing rule for role anon, database_spec.en.md 4.5)"
                        if r.status_code in (400, 401, 403) else "")
                raise RuntimeError("upload of %s failed: HTTP %s %s%s" % (path, r.status_code, " ".join(r.text[:120].split()), hint))
            time.sleep(5 * (attempt + 1))

    def delete(self, paths):
        for i in range(0, len(paths), 100):
            r = self.http.delete("%s/object/%s" % (self.base, self.name), json={"prefixes": paths[i:i + 100]}, timeout=120)
            if r.status_code != 200:
                raise RuntimeError("deleting old files failed: HTTP %s %s" % (r.status_code, r.text[:120]))


def remote_meta(cur, schema):
    """The meta table of the remote as {key: value}; empty when the remote has none."""
    cur.execute("SELECT 1 FROM information_schema.tables WHERE table_schema = %s AND table_name = 'meta'", (schema,))
    if not cur.fetchone():
        return {}
    cur.execute('SELECT key, value FROM "%s"."meta"' % schema)
    return dict(cur.fetchall())


def remote_columns(cur, schema):
    cur.execute("SELECT table_name, column_name FROM information_schema.columns WHERE table_schema = %s", (schema,))
    out = {}
    for t, c in cur.fetchall():
        out.setdefault(t, set()).add(c)
    return out


def remote_tables(cur, schema, names, columns):
    out = {}
    for name in names:
        if name not in columns:
            out[name] = []
            continue
        cur.execute('SELECT * FROM "%s"."%s" ORDER BY ctid' % (schema, name))
        cols = [d.name for d in cur.description]
        out[name] = [{c: ("" if v is None else str(v)) for c, v in zip(cols, row)} for row in cur.fetchall()]
    return out


def remote_notes(bucket):
    """scope, leads, superseded, blocked ({name: (header, rows)}), session_log.md and the kit manifest of the bucket."""
    notes = {n: parse_csv(bucket.get(IN_KIT.get(n, n + ".csv"))) for n in NOTE_TABLES}
    log = bucket.get("session_log.md")
    man = bucket.get("kit/manifest.json")
    return notes, (log.decode("utf-8") if log else ""), (json.loads(man) if man else {"files": []})


def table_hash(cur, schema, name):
    """md5 of a remote table's rows, computed on the server so that nothing is downloaded; equals rows_hash."""
    row = "concat_ws(E'\\x1f', %s)" % ", ".join("coalesce(\"%s\", '')" % c for c in build.TABLES[name])
    cur.execute("SELECT md5(coalesce(string_agg(%s, E'\\n' ORDER BY %s COLLATE \"C\"), '')) FROM \"%s\".\"%s\""
                % (row, row, schema, name))
    return cur.fetchone()[0]


def rows_hash(name, rows):
    """md5 of rows as table_hash computes it on the server (COLLATE "C" sorts as Python sorts str)."""
    cols = build.TABLES[name]
    return hashlib.md5("\n".join(sorted("\x1f".join(str(r.get(c) or "") for c in cols) for r in rows)).encode("utf-8")).hexdigest()


def copy_rows(cur, schema, name, rows):
    cols = build.TABLES[name]
    with cur.copy('COPY "%s"."%s" (%s) FROM STDIN' % (schema, name, ", ".join('"%s"' % c for c in cols))) as cp:
        for r in rows:
            cp.write_row([str(r.get(c) or "") for c in cols])


def upsert_meta(cur, schema, meta):
    for k, v in meta.items():
        cur.execute('INSERT INTO "%s"."meta" ("key", "value") VALUES (%%s, %%s) ON CONFLICT ("key") DO UPDATE SET "value" = '
                    'EXCLUDED."value"' % schema, (k, v))


# ---------------------------------------------------------------- acceptance
def accepted(jur, partial):
    """Runs build.py --jur; returns (ok, the acceptance line)."""
    p = subprocess.run([sys.executable, str(TOOLS / "build.py"), "--root", str(ROOT), "--jur", jur],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    line = next((ln for ln in p.stdout.splitlines() if ln.startswith("acceptance")), p.stdout.strip()[-200:])
    if p.returncode == 0:
        return True, line
    m = re.search(r"errors=(\d+)", line)
    return bool(partial and m and m.group(1) == "0"), line


def doc_paths(docs, have):
    """The files of these documents that the folder's files.csv lists (have)."""
    out = set()
    for d in docs:
        for p in (d["file"], "text/%s.txt" % d["id"], "ocr/%s.txt" % d["id"]):
            if p in have:
                out.add(p)
    return out


def changed_groups(owners, a, b):
    fa, fb = owner.by_group(owners, a), owner.by_group(owners, b)
    return sorted(g for g in set(fa) | set(fb) if fa.get(g) != fb.get(g))


# ---------------------------------------------------------------- main
def main():
    global ROOT
    ap = argparse.ArgumentParser()
    ap.add_argument("--jur", action="append", default=[], help="jurisdictions to upload, comma-separated or repeated")
    ap.add_argument("--all", action="store_true", help="replace the whole remote by this folder (the project lead)")
    ap.add_argument("--partial", action="store_true", help="also upload a jurisdiction with gaps but no error")
    ap.add_argument("--tools", action="store_true", help="with --jur: publish the tools changed in this folder to the kit")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--schema", default="database")
    ap.add_argument("--bucket", default="database")
    ap.add_argument("--root", default="", help="library folder (default: database/)")
    args = ap.parse_args()
    if args.root:
        ROOT = Path(args.root).resolve()
    build.ROOT = fetch.ROOT = ROOT
    jurs = sorted({j.strip() for v in args.jur for j in v.split(",") if j.strip()})
    if not SAFE_NAME.match(args.schema) or not SAFE_NAME.match(args.bucket):
        print("! schema and bucket names: only a-z 0-9 _ -")
        return 1
    if args.all == bool(jurs):
        snap = load_snapshot()
        if args.all:
            print("! --all and --jur exclude each other")
        elif snap is None:
            print("! name the jurisdictions to upload with --jur (the project lead replaces the whole remote with --all)")
        else:
            local, _ = local_tables()
            st = snap["tables"]
            owners = owner.Owners(st["jurisdiction"] + local["jurisdiction"], st["doc"] + local["doc"])
            ch = changed_groups(owners, local, st)
            print("changed since the last pull or upload: %s" % (", ".join(ch) or "nothing"))
            if ch:
                print("upload them with: python database/tools/upload.py --jur %s" % ",".join(g for g in ch if g != "intl"))
        return 1
    me = getpass.getuser()

    # 1. a full build, then the acceptance
    subprocess.run([sys.executable, str(TOOLS / "build.py"), "--root", str(ROOT)], capture_output=True)
    local, heads = local_tables()
    codes = [j["code"] for j in local["jurisdiction"]]
    unknown = [j for j in jurs if j not in codes]
    if unknown:
        print("! not in jurisdiction.csv: %s" % ", ".join(unknown))
        return 1
    lines, refused = [], []
    for jur in jurs or codes:
        ok, line = accepted(jur, args.partial)
        print(("  pass    " if ok else "  refused ") + line)
        (lines if ok else refused).append(line)
    if refused:
        print("! nothing uploaded: every jurisdiction uploaded must pass the acceptance (with --partial: have no error)")
        return 1
    clause = build.read_csv(ROOT / "clause.csv")
    lfiles = {f["path"]: f for f in build.read_csv(ROOT / "files.csv")}
    lead = lead_files()
    snap = load_snapshot()
    session_log = (ROOT / "session_log.md").read_text(encoding="utf-8") if (ROOT / "session_log.md").exists() else ""

    # 2. the remote as it stands
    dsn = fetch.secret("database_url").replace("postgresql+psycopg://", "postgresql://")
    url, key = fetch.secret("supabase_url"), fetch.secret("supabase_key")
    secrets = [dsn, key]
    try:
        import psycopg
        con = psycopg.connect(dsn, connect_timeout=30)
        with con.cursor() as cur:
            old = remote_meta(cur, args.schema)
            columns = remote_columns(cur, args.schema)
            remote = remote_tables(cur, args.schema, build.FILLED + ["files"], columns)
        con.commit()
        bucket = Bucket(url, key, args.bucket)
        notes, rlog, rman = remote_notes(bucket)
    except Exception as e:                                     # noqa: BLE001
        print("! remote not reachable: %s: %s" % (type(e).__name__, clean(str(e), secrets)[:200]))
        return 1
    for n, (h, rows) in notes.items():
        remote[n] = rows
        heads[n] = heads.get(n) or h
    print("  remote  " + (", ".join("%s=%s" % (k, old[k]) for k in ("spec_version", "uploaded_by", "uploaded_at") if k in old)
                          or "no meta table"))
    if old.get("spec_version", "") > build.SPEC_VERSION:
        print("! the remote follows the specification of %s, these tools %s: run pull.py --update first"
              % (old["spec_version"], build.SPEC_VERSION))
        con.close()
        return 1
    owners = owner.Owners(remote["jurisdiction"] + (snap["tables"]["jurisdiction"] if snap else []) + local["jurisdiction"],
                          remote["doc"] + (snap["tables"]["doc"] if snap else []) + local["doc"])
    if args.all:
        return upload_all(args, con, bucket, secrets, old, local, heads, remote, rman, clause, lfiles, lead, snap,
                          session_log, lines, owners, me)
    return upload_jur(args, jurs, con, bucket, secrets, old, columns, local, heads, remote, rman, clause, lfiles, lead,
                      snap, session_log, lines, owners, me)


def upload_jur(args, jurs, con, bucket, secrets, old, columns, local, heads, remote, rman, clause, lfiles, lead, snap,
               session_log, lines, owners, me):
    groups = set(jurs)
    if old.get("spec_version", "") != build.SPEC_VERSION:
        print("! the remote follows the specification of %s, these tools %s: the project lead uploads with --all first"
              % (old.get("spec_version") or "(none)", build.SPEC_VERSION))
        return 1
    bad = [n for n in ORDER if columns.get(n, set()) != set(build.TABLES[n])]
    if bad:
        print("! the remote tables %s have other columns than these tools: run pull.py --update first" % ", ".join(bad))
        return 1
    # someone else's change to these jurisdictions since the snapshot
    rdata = {n: remote[n] for n in DATA}
    rg, lg = owner.by_group(owners, rdata), owner.by_group(owners, {n: local[n] for n in DATA})
    if snap:
        bg = owner.by_group(owners, snap["tables"])
        theirs = [g for g in jurs if rg.get(g) != bg.get(g) and rg.get(g) != lg.get(g)]
    else:
        theirs = [g for g in jurs if old.get("uploaded_" + g) and not old["uploaded_" + g].startswith(me + " ")]
        print("  note    no snapshot (%s/): whether someone else changed %s on the remote is judged by meta only" % (SNAP, ", ".join(jurs)))
    if theirs:
        print("! changed on the remote by someone else since this folder's last pull or upload: %s (%s); run pull.py "
              "--update, settle it, then upload" % (", ".join(theirs), "; ".join(old.get("uploaded_" + g, "?") for g in theirs)))
        return 1
    mine, newer, both = tools_check(lead, rman, snap)
    if newer or both:
        print("! the kit's tools are newer than this folder's: %s; run pull.py --update first" % ", ".join((newer + both)[:6]))
        return 1
    if mine and not args.tools:
        print("! this folder's tools differ from the kit's: %s; run pull.py --update to take the kit's, or add --tools to "
              "publish yours (say why in the session record)" % ", ".join(mine[:6]))
        return 1

    # the rows and files of these jurisdictions, and the intl documents they cite that the remote lacks
    rows = {n: owners.rows(n, local[n], groups) for n in build.FILLED}
    rdocs, ldocs = {d["id"]: d for d in remote["doc"]}, {d["id"]: d for d in local["doc"]}
    extra = []
    for d in sorted(owner.cited_docs({n: rows[n] for n in build.FILLED}) - {r["id"] for r in rows["doc"]}):
        if d in rdocs:
            if d in ldocs and owners.doc.get(d) == "intl" and owner.fingerprint([rdocs[d]]) != owner.fingerprint([ldocs[d]]):
                print("  note    %s differs from the remote's; the remote's stays (intl documents change with --all)" % d)
        elif d in ldocs and owners.doc.get(d) == "intl":
            extra.append(ldocs[d])
    rows["doc"] = rows["doc"] + extra
    doc_ids = {d["id"] for d in rows["doc"]}
    rows["clause"] = [c for c in clause if c["doc_id"] in doc_ids]
    paths = doc_paths(rows["doc"], lfiles)
    rows["files"] = [lfiles[p] for p in sorted(paths)]
    bad = [p for p in paths if not SAFE_PATH.match(p)]
    if bad:
        print("! file paths must be ASCII letters, digits, . _ - /: %s" % ", ".join(sorted(bad)[:5]))
        return 1
    rfiles = {f["path"]: f for f in remote["files"]}
    put = sorted(p for p in paths if rfiles.get(p, {}).get("sha256") != lfiles[p]["sha256"])
    gone = sorted(p for p in rfiles if owners.path.get(p) in groups and p not in paths)
    clash = []
    for n in build.FILLED:
        rk = {r[KEY[n]]: owners.of(n, r) for r in remote[n]}
        clash += ["%s %s (owned by %s)" % (n, r[KEY[n]], rk[r[KEY[n]]]) for r in rows[n]
                  if r[KEY[n]] in rk and rk[r[KEY[n]]] not in groups and not (n == "doc" and r in extra)]
    if clash:
        print("! rows whose key the remote has under another jurisdiction: %s" % "; ".join(clash[:8]))
        return 1
    replaced = sum(1 for n in build.FILLED for r in remote[n] if owners.of(n, r) in groups)
    print("  plan    %s: %s; %d of their rows on the remote now; files %d to write, %d unchanged, %d to delete%s%s" % (
        ", ".join(jurs), ", ".join("%s %d" % (n, len(rows[n])) for n in ORDER), replaced, len(put), len(paths) - len(put),
        len(gone), "; intl added: " + ", ".join(d["id"] for d in extra) if extra else "",
        "; tools published: %d files" % len(mine) if mine else ""))
    if args.dry_run:
        print("dry run: nothing written")
        con.close()
        return 0

    stamp = now()
    meta = {"uploaded_by": me, "uploaded_at": stamp}
    meta.update({"acceptance_" + m.group(1): m.group(2) for m in (re.match(r"acceptance (\S+): (.*)$", ln) for ln in lines) if m})
    meta.update({"uploaded_" + g: "%s %s" % (me, stamp) for g in jurs})
    if mine:
        meta["tools_sha256"] = tools_sha(lead)
    try:
        for k, p in enumerate(put, 1):
            bucket.put(p, (ROOT / p).read_bytes())
            if k % 25 == 0 or k == len(put):
                print("  files   %d/%d written" % (k, len(put)))
    except Exception as e:                                     # noqa: BLE001
        print("! file step stopped: %s: %s; the tables were not touched" % (type(e).__name__, clean(str(e), secrets)[:300]))
        return 1
    con.close()                                                # idle through the file step; the server may have dropped it
    dsn = fetch.secret("database_url").replace("postgresql+psycopg://", "postgresql://")
    import psycopg
    try:
        con = psycopg.connect(dsn, connect_timeout=30)
        with con.cursor() as cur:
            cur.execute("SET LOCAL statement_timeout = 0")
            cur.execute("SELECT pg_advisory_xact_lock(%s)", (LOCK,))
            now_remote = remote_tables(cur, args.schema, build.FILLED + ["files"], remote_columns(cur, args.schema))
            notes, rlog, rman = remote_notes(bucket)
            for n, (h, rs) in notes.items():
                now_remote[n] = rs
            fresh = owner.by_group(owners, {n: now_remote[n] for n in DATA})
            moved = [g for g in jurs if fresh.get(g) != rg.get(g)]
            if moved:
                raise RuntimeError("someone uploaded %s meanwhile; run pull.py --update, then upload again" % ", ".join(moved))
            mine_docs = {d["id"] for d in now_remote["doc"] if owners.doc.get(d["id"]) in groups} | doc_ids
            mine_paths = {f["path"] for f in now_remote["files"] if owners.path.get(f["path"]) in groups} | paths
            for n in build.FILLED:
                keys = [r[KEY[n]] for r in now_remote[n] if owners.of(n, r) in groups] + [r[KEY[n]] for r in rows[n]]
                cur.execute('DELETE FROM "%s"."%s" WHERE "%s" = ANY(%%s)' % (args.schema, n, KEY[n]), (keys,))
            cur.execute('DELETE FROM "%s"."clause" WHERE "doc_id" = ANY(%%s)' % args.schema, (sorted(mine_docs),))
            cur.execute('DELETE FROM "%s"."files" WHERE "path" = ANY(%%s)' % args.schema, (sorted(mine_paths),))
            for n in ORDER:
                copy_rows(cur, args.schema, n, rows[n])
            upsert_meta(cur, args.schema, meta)
            # the notes and the kit's data files, from the remote as it stands now
            written = {}
            for n in NOTE_TABLES:
                h, rs = notes[n]
                merged = owner.splice(owners, n, rs, local[n], groups)
                data = csv_bytes(heads.get(n) or h, merged)
                if n in IN_KIT:
                    written["database/%s.csv" % n] = (IN_KIT[n], data)
                else:
                    bucket.put(n + ".csv", data, "text/csv; charset=utf-8")
            added = [b for b in owner.added_lines(snap["session_log"] if snap else rlog, session_log) if b not in rlog]
            bucket.put("session_log.md", owner.append_lines(rlog, added).encode("utf-8"), "text/markdown; charset=utf-8")
            after = remote_tables(cur, args.schema, build.FILLED + ["files"], remote_columns(cur, args.schema))
            for n in build.FILLED + ["files"]:
                written["database/%s.csv" % n] = (kit_key("database/%s.csv" % n), csv_bytes(build.TABLES[n], after[n]))
            if mine:
                for p in mine:
                    if p in lead:
                        written[p] = (kit_key(p), lead[p])
                for local_name, remote_name in DOCS.items():
                    if (ROOT / local_name).exists():
                        bucket.put(remote_name, (ROOT / local_name).read_bytes(), "text/markdown; charset=utf-8")
            entries = {f["path"]: f for f in rman.get("files", [])}
            dropped = [entries.pop(p)["key"] for p in mine if p not in lead and p in entries]
            for p, (k, data) in written.items():
                bucket.put(k, data, "text/csv; charset=utf-8" if p.endswith(".csv") else "application/octet-stream")
                entries[p] = {"path": p, "key": k, "sha256": sha(data), "bytes": len(data)}
            man = manifest_bytes(entries, {"spec_version": build.SPEC_VERSION, "uploaded_at": stamp,
                                           "tools_sha256": meta.get("tools_sha256") or old.get("tools_sha256") or rman.get("tools_sha256")})
            bucket.put("kit/manifest.json", man, "application/json")
        con.commit()
    except Exception as e:                                     # noqa: BLE001
        try:
            con.rollback()
        except Exception:                                      # noqa: BLE001  a lost connection rolls back on the server
            pass
        print("! not uploaded: %s: %s; the remote tables are unchanged (run the same command again)" % (
            type(e).__name__, clean(str(e), secrets)[:300]))
        return 1
    finally:
        con.close()
    try:
        bucket.delete(gone + dropped)
    except Exception as e:                                     # noqa: BLE001
        print("  note    old files not deleted: %s" % clean(str(e), secrets)[:200])
    base = snap["tables"] if snap else local
    write_snapshot({n: owner.splice(owners, n, base[n], local[n], groups) for n in DATA}, heads, session_log, man)
    print("uploaded: %s; %d rows, %d files written, %d deleted; every other jurisdiction on the remote unchanged" % (
        ", ".join(jurs), sum(len(v) for v in rows.values()), len(put), len(gone)))
    return 0


def upload_all(args, con, bucket, secrets, old, local, heads, remote, rman, clause, lfiles, lead, snap, session_log, lines,
               owners, me):
    rdata = {n: remote[n] for n in DATA}
    if snap:
        moved = changed_groups(owners, rdata, snap["tables"])
    else:
        moved = [] if not old.get("uploaded_by") or old["uploaded_by"] == me else ["(no snapshot here)"]
        if not moved:
            print("  note    no snapshot (%s/): the remote is taken as unchanged, since its last upload was this user's" % SNAP)
    if moved:
        print("! the remote changed since this folder's last pull or upload: %s (last upload %s %s); run pull.py --update "
              "first" % (", ".join(moved), old.get("uploaded_by", "?"), old.get("uploaded_at", "?")))
        con.close()
        return 1
    rows = {n: local[n] for n in build.FILLED}
    rows["clause"] = clause
    rows["files"] = list(lfiles.values())
    paths = sorted(lfiles)
    bad = [p for p in paths if not SAFE_PATH.match(p)]
    if bad:
        print("! file paths must be ASCII letters, digits, . _ - /: %s" % ", ".join(bad[:5]))
        return 1
    stamp = now()
    meta = {"spec_version": build.SPEC_VERSION, "build_py_sha256": sha((TOOLS / "build.py").read_bytes()),
            "upload_py_sha256": sha((TOOLS / "upload.py").read_bytes()), "tools_sha256": tools_sha(lead),
            "uploaded_by": me, "uploaded_at": stamp}
    meta.update({"acceptance_" + m.group(1): m.group(2) for m in (re.match(r"acceptance (\S+): (.*)$", ln) for ln in lines) if m})
    meta.update({"uploaded_" + j["code"]: "%s %s" % (me, stamp) for j in local["jurisdiction"]})
    kit = dict(lead)
    kit.update(generated_files())
    for n in build.FILLED + ["files"]:
        kit["database/%s.csv" % n] = csv_bytes(build.TABLES[n], rows[n])
    for n in ("scope", "leads"):
        kit["database/%s.csv" % n] = csv_bytes(heads[n], local[n])
    # a file the bucket holds with the same sha256 (the remote files table, the kit manifest) is not sent again; when the
    # remote tables have these tools' columns, only the tables whose content differs are written again
    local_hash = {n: rows_hash(n, rows[n]) for n in ORDER}
    with con.cursor() as cur:
        cur.execute("SELECT name FROM storage.objects WHERE bucket_id = %s", (args.bucket,))
        have = {r[0] for r in cur.fetchall()}
        columns = remote_columns(cur, args.schema)
        in_place = "meta" in columns and all(columns.get(n) == set(build.TABLES[n]) for n in ORDER)
        redo = [n for n in ORDER if not in_place or table_hash(cur, args.schema, n) != local_hash[n]]
    con.commit()
    rfiles = {f["path"]: f["sha256"] for f in remote["files"]}
    put = [p for p in paths if p not in have or rfiles.get(p) != lfiles[p]["sha256"]]
    rkit = {f["path"]: (f["key"], f["sha256"]) for f in rman.get("files", [])}
    kit_put = [p for p, data in kit.items() if kit_key(p) not in have or rkit.get(p) != (kit_key(p), sha(data))]
    print("  plan    %d rows in %d tables + meta (%s), %d files (%d to write, %d unchanged), collector kit %d files (%d to "
          "write); they replace the remote schema %s and bucket %s" % (
              sum(len(v) for v in rows.values()), len(ORDER),
              ("tables to write: " + (", ".join(redo) or "none")) if in_place else "schema rebuilt", len(paths), len(put),
              len(paths) - len(put), len(kit), len(kit_put), args.schema, args.bucket))
    if args.dry_run:
        print("dry run: nothing written")
        con.close()
        return 0
    con.close()
    keep = set(paths)
    try:
        bucket.ensure()
        for k, p in enumerate(put, 1):
            bucket.put(p, (ROOT / p).read_bytes())
            if k % 25 == 0 or k == len(put):
                print("  files   %d/%d written" % (k, len(put)))
        for local_name, remote_name in DOCS.items():
            if (ROOT / local_name).exists():
                bucket.put(remote_name, (ROOT / local_name).read_bytes(), "text/markdown; charset=utf-8")
                keep.add(remote_name)
        if (ROOT / "STATUS.md").exists():
            bucket.put("STATUS.md", (ROOT / "STATUS.md").read_bytes(), "text/markdown; charset=utf-8")
        bucket.put("session_log.md", session_log.encode("utf-8"), "text/markdown; charset=utf-8")
        bucket.put("superseded.csv", csv_bytes(build.SUPERSEDED, local["superseded"]), "text/csv; charset=utf-8")
        bucket.put("blocked.csv", csv_bytes(heads["blocked"] or ["id", "jur"], local["blocked"]), "text/csv; charset=utf-8")
        keep |= {"STATUS.md", "session_log.md", "superseded.csv", "blocked.csv", "kit/manifest.json"}
        entries = {}
        for p, data in kit.items():
            k = kit_key(p)
            if p in kit_put:
                bucket.put(k, data, "text/csv; charset=utf-8" if p.endswith(".csv") else "application/octet-stream")
            entries[p] = {"path": p, "key": k, "sha256": sha(data), "bytes": len(data)}
            keep.add(k)
        man = manifest_bytes(entries, meta)
        bucket.put("kit/manifest.json", man, "application/json")
        print("  kit     %d of %d files and kit/manifest.json written" % (len(kit_put), len(kit)))
    except Exception as e:                                     # noqa: BLE001
        print("! file step stopped: %s: %s; the tables were not touched" % (type(e).__name__, clean(str(e), secrets)[:300]))
        return 1
    import psycopg
    dsn = fetch.secret("database_url").replace("postgresql+psycopg://", "postgresql://")
    try:
        con = psycopg.connect(dsn, connect_timeout=30)
        with con.cursor() as cur:
            # the COPY of clause (about 40 MB) runs past Supabase's default statement timeout on a slow uplink
            cur.execute("SET LOCAL statement_timeout = 0")
            cur.execute("SELECT pg_advisory_xact_lock(%s)", (LOCK,))
            now_remote = remote_tables(cur, args.schema, build.FILLED, remote_columns(cur, args.schema))
            if owner.by_group(owners, now_remote) != owner.by_group(owners, {n: remote[n] for n in build.FILLED}):
                raise RuntimeError("someone uploaded meanwhile; run pull.py --update, then upload again")
            redo = []
            if in_place:
                for name in ORDER:
                    if table_hash(cur, args.schema, name) != local_hash[name]:
                        cur.execute('TRUNCATE "%s"."%s"' % (args.schema, name))
                        copy_rows(cur, args.schema, name, rows[name])
                        redo.append(name)
                cur.execute('DELETE FROM "%s"."meta"' % args.schema)
            else:
                cur.execute('DROP SCHEMA IF EXISTS "%s" CASCADE' % args.schema)
                cur.execute('CREATE SCHEMA "%s"' % args.schema)
                for name in ORDER:
                    cols = build.TABLES[name]
                    cur.execute('CREATE TABLE "%s"."%s" (%s, PRIMARY KEY ("%s"))' % (
                        args.schema, name, ", ".join('"%s" TEXT' % c for c in cols), KEY[name]))
                    copy_rows(cur, args.schema, name, rows[name])
                    redo.append(name)
                cur.execute('CREATE TABLE "%s"."meta" ("key" TEXT PRIMARY KEY, "value" TEXT)' % args.schema)
            upsert_meta(cur, args.schema, meta)
            cur.execute("SELECT name FROM storage.objects WHERE bucket_id = %s", (args.bucket,))
            stale = sorted({r[0] for r in cur.fetchall()} - keep)
        con.commit()
    except Exception as e:                                     # noqa: BLE001
        try:
            con.rollback()
        except Exception:                                      # noqa: BLE001  a lost connection rolls back on the server
            pass
        print("! tables not replaced: %s: %s; the previous tables are unchanged" % (type(e).__name__, clean(str(e), secrets)[:300]))
        return 1
    finally:
        con.close()
    bucket.delete(stale)
    print("  files   %d old files deleted" % len(stale))
    write_snapshot({n: local[n] for n in DATA}, heads, session_log, man)
    print("uploaded: %d rows, %d files (%d written), tables written: %s; remote schema %s and bucket %s replaced" % (
        sum(len(v) for v in rows.values()), len(paths), len(put), ", ".join(redo) or "none", args.schema, args.bucket))
    return 0


if __name__ == "__main__":
    sys.exit(main())

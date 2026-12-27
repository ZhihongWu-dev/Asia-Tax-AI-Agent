#!/usr/bin/env python
"""Checks of export/export.py on the local tables: the manifest lists exactly the files of the run with their sha256, a file
the previous manifest listed and this run did not write is deleted, a file no manifest listed is left alone, a listed name
that points outside --out (rooted, with a drive, with ..) deletes nothing, and a manifest of another shape is ignored.

  python export/test_export.py
"""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(out):
    r = subprocess.run([sys.executable, str(HERE / "export.py"), "--out", str(out), "--as-of", "2026-07-01"],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit("export.py failed:\n" + r.stderr)


def main():
    failures = []

    def check(ok, what):
        print(("ok   " if ok else "FAIL ") + what)
        if not ok:
            failures.append(what)

    with tempfile.TemporaryDirectory(prefix="taxexport-") as tmp:
        out = Path(tmp) / "out"
        run(out)
        manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
        on_disk = {str(f.relative_to(out)).replace("\\", "/") for f in out.rglob("*") if f.is_file()} - {"manifest.json"}
        check(set(manifest["files"]) == on_disk, "the manifest lists every file of the run and nothing else")
        check(all(hashlib.sha256((out / n).read_bytes()).hexdigest() == h for n, h in manifest["files"].items()),
              "each sha256 in the manifest is the file's")
        check({"summary.csv", "treaties.csv", "mapping.csv"} <= on_disk, "summary, treaties and mapping are written")

        stale, foreign = out / "jurisdictions" / "zz.json", out / "notes.txt"
        stale.write_text("{}", encoding="utf-8")
        foreign.write_text("not the export's", encoding="utf-8")
        manifest["files"]["jurisdictions/zz.json"] = "0"
        (out / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        run(out)
        again = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
        check(not stale.exists(), "a file only the previous manifest listed is deleted")
        check(foreign.exists() and "notes.txt" not in again["files"], "a file no manifest listed is left and not listed")
        check(set(again["files"]) == on_disk, "the second run lists the same files as the first")

        victim = Path(tmp) / "victim.txt"                      # beside --out, not in it
        victim.write_text("keep", encoding="utf-8")
        rooted = "/" + victim.resolve().relative_to(victim.resolve().anchor).as_posix()   # "/Users/..." on Windows
        again["files"].update({rooted: "0", str(victim.resolve()): "0", "../victim.txt": "0", "tables/../../victim.txt": "0"})
        (out / "manifest.json").write_text(json.dumps(again), encoding="utf-8")
        run(out)
        check(victim.exists(), "a listed name outside --out (rooted, with a drive or with ..) deletes nothing")

        listed = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
        listed["files"] = [{"name": n} for n in listed["files"]] + [["x"], 3, None]
        (out / "manifest.json").write_text(json.dumps(listed), encoding="utf-8")
        run(out)
        check(set(json.loads((out / "manifest.json").read_text(encoding="utf-8"))["files"]) == on_disk,
              "a manifest whose files is a list of objects is ignored, and the run completes")

    print("export checks: %s" % ("PASSED" if not failures else "FAILED (%d)" % len(failures)))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

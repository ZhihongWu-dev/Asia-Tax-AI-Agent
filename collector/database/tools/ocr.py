"""OCR for originals without a text layer (数据库规范.md §4.1 step 9): Qwen3-VL through agent/tools/doc_parse.py, one pass per
page, greedy decoding, so the same page gives the same text. No Baidu components.

  python database/tools/ocr.py <doc_id> [<doc_id> ...]
  python database/tools/ocr.py --scans            # every PDF in doc.csv with at least half of its pages scanned
  python database/tools/ocr.py --images <doc_id>  # also read the images on pages with text (tables printed as images)

Only pages whose text layer is (nearly) empty are read (fewer than build.OCR_PAGE_MIN characters); the others are left
empty in the file. Writes ocr/<doc_id>.txt: a first line "#ocr sha256=<sha256 of the original> model=<model>
date=<YYYY-MM-DD>", then the pages separated by form feeds. When the sha256 matches the original, build.py gives each
scanned page its OCR text and keeps the text layer of the others (text_status "ocr"). With --images, a page with a
text layer that carries images of at least build.OCR_IMAGE_MIN (tables, such as the rate tables of the Korean acts) gets
the entry "#images" + the reading of each image, top to bottom; build.py puts each reading where its image stands and
leaves the text layer of the page as it is. Pages are kept one by one under ocr/.parts/<doc_id>/ while running, so an interrupted run resumes.
OCR text is a reading of the scan, not the original: quotes are copied from it as from any text, and the note of a
parameter citing it says "OCR text, to be checked against the original".
"""
import argparse
import datetime
import hashlib
import json
import re
from collections import Counter
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT.parent / "agent" / "tools"))
sys.path.insert(0, str(Path(__file__).resolve().parent))


def page_image(page, dpi=200):
    from PIL import Image
    pix = page.get_pixmap(dpi=dpi)
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def tidy(text):
    """A page whose transcription ran away repeats one line until the token limit: keep the line three times at most."""
    out, run = [], 0
    for ln in text.splitlines():
        run = run + 1 if out and ln.strip() and ln.strip() == out[-1].strip() else 0
        if run < 3:
            out.append(ln)
    return "\n".join(out)


def image_of(page, box, dpi=200):
    import fitz
    from PIL import Image
    pix = page.get_pixmap(dpi=dpi, clip=fitz.Rect(box))
    return Image.frombytes("RGB", (pix.width, pix.height), pix.samples)


def check_parts_provenance(parts, sha, model, images, dpi=200):
    """Refuse to mix resumed pages from different originals, models or modes."""
    manifest = parts / "provenance.json"
    expected = {"version": 2, "sha256": sha, "model": model, "images": bool(images), "dpi": dpi}
    if manifest.exists():
        try:
            actual = json.loads(manifest.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            raise RuntimeError("Invalid OCR parts provenance at %s; preserve and inspect it" % manifest) from exc
        if actual != expected:
            raise RuntimeError("OCR parts provenance mismatch at %s; preserve and inspect existing parts" % parts)
    else:
        if any(parts.iterdir()):
            raise RuntimeError("OCR parts lack provenance at %s; preserve and inspect existing parts" % parts)
        manifest.write_text(json.dumps(expected, sort_keys=True) + "\n", encoding="utf-8")


def suspicious_ocr_page(text):
    """Flag possible omissions for image review, including genuinely blank pages."""
    lines = [re.sub(r"\s+", " ", line).strip() for line in text.splitlines()]
    repeated = Counter(line for line in lines if len(line) >= 80)
    repeated_fragment = re.search(r"(.{4,80}?)\1{5,}", text)
    return (len(re.sub(r"\s+", "", text)) < 50 or bool(re.search(r"<points\b", text, re.I))
            or any(count >= 3 for count in repeated.values()) or bool(repeated_fragment))


def check_existing_ocr(dst, sha, images, dpi):
    """Never silently skip incompatible requests or overwrite existing OCR evidence."""
    if not dst.exists():
        return False
    head = dst.read_text(encoding="utf-8").partition("\n")[0]
    if not head.startswith("#ocr sha256=%s " % sha):
        raise RuntimeError("Existing OCR has a different or missing source hash at %s; preserve and inspect it" % dst)
    fields = dict(field.split("=", 1) for field in head.split()[1:] if "=" in field)
    if images and fields.get("mode") != "images":
        raise RuntimeError("Existing OCR does not establish images mode at %s; preserve and inspect it" % dst)
    if fields.get("dpi") and fields["dpi"] != str(dpi):
        raise RuntimeError("Existing OCR has a different DPI at %s; preserve and inspect it" % dst)
    if not fields.get("dpi") and dpi != 200:
        raise RuntimeError("Existing OCR has unknown DPI at %s; preserve and inspect it" % dst)
    return True


def ocr_doc(row, images=False, dpi=200):
    import fitz
    import doc_parse
    import build
    src = ROOT / row["file"]
    sha = hashlib.sha256(src.read_bytes()).hexdigest()
    dst = ROOT / "ocr" / (row["id"] + ".txt")
    if check_existing_ocr(dst, sha, images, dpi):
        print("%s: done already" % row["id"])
        return
    parts = ROOT / "ocr" / ".parts" / row["id"]
    parts.mkdir(parents=True, exist_ok=True)
    model = doc_parse.ocr_engine()[3]
    check_parts_provenance(parts, sha, model, images, dpi)
    with fitz.open(str(src)) as pdf:
        n = len(pdf)
        for i, page in enumerate(pdf):
            f = parts / ("%04d.txt" % (i + 1))
            if f.exists():
                continue
            if len(page.get_text("text").strip()) >= build.OCR_PAGE_MIN:
                boxes = build.page_images(page) if images else []
                texts = [tidy(doc_parse.plain_text(doc_parse.ocr_image(image_of(page, b, dpi)))) for b in boxes]
                f.write_text(build.IMAGES_MARK + build.IMAGE_SEP.join(texts) if texts else "", encoding="utf-8")
                if texts:                                  # else the text layer serves for this page
                    print("%s: page %d/%d, %d images" % (row["id"], i + 1, n, len(texts)), flush=True)
                continue
            f.write_text(tidy(doc_parse.plain_text(doc_parse.ocr_image(page_image(page, dpi)))), encoding="utf-8")
            print("%s: page %d/%d" % (row["id"], i + 1, n), flush=True)
    pages = [(parts / ("%04d.txt" % (i + 1))).read_text(encoding="utf-8") for i in range(n)]
    with fitz.open(str(src)) as pdf:
        for i, (page, output) in enumerate(zip(pdf, pages), 1):
            if len(page.get_text("text").strip()) < build.OCR_PAGE_MIN and suspicious_ocr_page(output):
                print("%s: page %d/%d requires image review (short, anomalous or repeated OCR; may be blank)" % (row["id"], i, n), flush=True)
    head = "#ocr sha256=%s model=%s date=%s dpi=%d mode=%s" % (sha, model, datetime.date.today().isoformat(), dpi, "images" if images else "scans")
    dst.write_text(head + "\n" + "\f".join(pages), encoding="utf-8")
    shutil.rmtree(str(parts), ignore_errors=True)
    print("%s: %d pages -> %s" % (row["id"], n, dst.relative_to(ROOT)))


def main():
    import build
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--scans", action="store_true", help="every PDF of doc.csv whose text layer is empty")
    ap.add_argument("--images", action="store_true", help="also read the images on pages with a text layer")
    ap.add_argument("--dpi", type=int, choices=range(72, 301), default=200, metavar="72..300", help="render resolution (default: 200)")
    args = ap.parse_args()
    docs = {r["id"]: r for r in build.read_csv(ROOT / "doc.csv")}
    ids = list(args.ids)
    if args.scans:
        for r in docs.values():
            p = ROOT / r["file"]
            if p.exists() and build.real_kind(p, p.suffix.lstrip(".")) == "pdf" and r["id"] not in ids:
                pages = build.pdf_pages(p)
                if 2 * sum(1 for x in pages if len(x.strip()) < build.OCR_PAGE_MIN) >= len(pages):
                    ids.append(r["id"])
    for i in ids:
        if i not in docs:
            print("! %s: not in doc.csv" % i)
            continue
        ocr_doc(docs[i], args.images, args.dpi)
    return 0


if __name__ == "__main__":
    sys.exit(main())

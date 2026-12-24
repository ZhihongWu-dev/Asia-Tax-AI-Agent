"""The form of a jurisdiction's own slicer (database_spec.en.md §4.3, §4.9). This file is an example and is not loaded.

Copy it to <code>.py (such as tw.py for Taiwan). build.py loads every tools/slicers/<two letters>.py and, before the shared
slicers, calls its slice_doc for each document of that jurisdiction and of the treaty pairs that include it. One file per
jurisdiction, so that collectors working on different jurisdictions never change the same file.

slice_doc(b, row, text, pages, raw) returns (clauses, mode), or None to leave the document to the shared slicers:
  b       build.py itself, for its helpers: b.slice_sections, b.slice_articles, b.clean_lines, b.RE_SUBSEC, b.section_suffix
  row     the document's row of doc.csv (id, jur, type, title, real_kind, file, ...)
  text    its plain text; pages: the page texts of a PDF (else empty); raw: the bytes of an html, htm or xml original
  clauses [{"cite_id": "<doc>#a12(1)", "doc_id": <doc>, "kind": ..., "label": ..., "parent": ..., "text": ...}, ...]
  mode    the name STATUS.md shows in the slicing column, such as "tw_article"

State in the docstring of your file which documents it was checked on and how many clauses each gave, and do the checks
of spec §4.9 (a sample under samples/, a row in the table of §4.3).
"""
import re

# Example only: headings "Article 12" or "Article 12A - Title" at the start of a line. b.slice_sections wants three groups:
# the number, a suffix (letters, or bis/ter ...), and the rest of the heading line.
RE_ARTICLE = re.compile(r"^Article\s+(\d{1,4})([A-Z]{0,2})\b\s*[.:–-]?\s*(.*)$")


def slice_doc(b, row, text, pages, raw):
    if row["type"] not in ("law", "regulation") or row["id"].startswith("treaty."):
        return None                                   # treaties and guidance: the shared slicers
    return b.slice_sections(row["id"], text, RE_ARTICLE, "a", "Article %s", "xx_article")

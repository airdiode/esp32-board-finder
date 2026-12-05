#!/usr/bin/env python3
"""Turn libraries/ into web-only content.

1. Deletes everything a browser does not need (PDFs, spreadsheets, source dumps,
   CAD files, downloaded document folders) but keeps every image a page shows.
2. Removes the document blocks that die with them — table rows, list items,
   the whole "产品文档" section, and the "· N 文档" badges in listing cards —
   so no page advertises files that are gone.

Usage:
    python3 tools/prune_libraries.py --report
    python3 tools/prune_libraries.py --apply
"""
import argparse
import os
import re
import shutil
import urllib.parse
from pathlib import Path

from lxml import etree, html as LH

ROOT = Path(__file__).resolve().parent.parent
LIBS = ROOT / "libraries"

DOC_EXT = {".pdf", ".md", ".markdown", ".xlsx", ".xls", ".csv", ".tsv", ".zip", ".7z",
           ".rar", ".step", ".stp", ".stl", ".dwg", ".dxf", ".pptx", ".doc", ".docx",
           ".txt", ".py", ".onnx", ".ipynb", ".log"}
KEEP_EXT = {".html", ".htm", ".css", ".js", ".mjs", ".json", ".webp", ".jpg", ".jpeg",
            ".png", ".svg", ".gif", ".ico", ".woff", ".woff2", ".ttf", ".otf",
            ".mp4", ".webm"}
REF = re.compile(r'(?:href|src|data-src)="([^"#?]+)"|url\(([^)"\']+)\)')
DOC_BADGE = re.compile(r'\s*·\s*(\d+)\s*(?:份)?\s*文档|\s*(\d+)\s*(?:份)?\s*文档')


def walk_files():
    for base, dirs, files in os.walk(LIBS):
        for f in files:
            yield Path(base) / f


def referenced_paths():
    """Every local file a page loads or links to (docs included)."""
    refs = set()
    for p in walk_files():
        if not p.name.endswith((".html", ".htm", ".css", ".js")):
            continue
        try:
            txt = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for m in REF.finditer(txt):
            raw = (m.group(1) or m.group(2) or "").strip()
            if not raw or raw.startswith(("http", "//", "data:", "#", "mailto:")) or "${" in raw:
                continue
            refs.add(os.path.normpath(str(p.parent / raw.lstrip("/"))))
    return refs


def plan():
    refs = referenced_paths()
    keep, drop_doc = set(), []
    for p in walk_files():
        ext = p.suffix.lower()
        if ext in KEEP_EXT:
            # images that pages show must survive even inside document folders
            keep.add(str(p))
        elif str(p) in refs and ext not in DOC_EXT:
            keep.add(str(p))
        else:
            drop_doc.append(p)
    return keep, drop_doc


def drop_files(drop):
    total = 0
    for p in drop:
        try:
            total += p.stat().st_size
            p.unlink()
        except OSError:
            pass
    return total


def missing_doc(target: Path) -> bool:
    return not target.exists()


DOC_LINK_EXT = ("pdf", "md", "mdx", "xlsx", "xls", "csv", "tsv", "zip", "7z", "rar",
                "step", "stp", "stl", "dwg", "dxf", "pptx", "doc", "docx", "txt", "py", "onnx")


def _exists(base: Path, href: str) -> bool:
    """Resolve a local href; treat unresolvable/absolute ones as unknown-but-alive."""
    if not href or href.startswith(("http", "//", "#", "mailto:", "data:", "/", "?")):
        return True
    target = href.split("#")[0].split("?")[0]
    for cand in (target, urllib.parse.unquote(target)):
        if (base / cand).exists():
            return True
    return False


def clean_html(p: Path) -> tuple[int, int]:
    """Remove document rows/sections and '· N 文档' text. Only touches doc files."""
    try:
        raw = p.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return 0, 0
    if not re.search(r"(?i)文档|\.(?:%s)\b" % "|".join(DOC_LINK_EXT), raw):
        return 0, 0
    try:
        doc = LH.document_fromstring(raw, parser=LH.HTMLParser(encoding="utf-8"))
    except Exception:
        return 0, 0

    blocks = 0

    def is_dead_doc(href: str) -> bool:
        low = href.lower().split("#")[0].split("?")[0]
        if not low.endswith(tuple("." + e for e in DOC_LINK_EXT)):
            return False
        return not _exists(p.parent, href)

    # rows of a document table
    for tr in doc.xpath("//tr[td]"):
        links = [h for h in tr.xpath(".//a/@href") if is_dead_doc(h)]
        if links and len(links) == len(tr.xpath(".//a/@href")):
            parent = tr.getparent()
            if parent is not None:
                parent.remove(tr)
                blocks += 1

    # list items / bare links to dead documents
    for a in doc.xpath("//a[@href]"):
        if not is_dead_doc(a.get("href")):
            continue
        item = a
        while item is not None and item.tag not in ("li", "tr"):
            item = item.getparent()
        if item is not None and item.getparent() is not None:
            item.getparent().remove(item)
        elif a.getparent() is not None:
            a.drop_tree()
        blocks += 1

    # document sections / tables that ended up empty
    for sec in doc.xpath("//section[@id='docs' or contains(@class,'doc')]"):
        if sec.xpath(".//tr[td]") or sec.xpath(".//a[@href]"):
            continue
        if sec.getparent() is not None:
            sec.getparent().remove(sec)
            blocks += 1
    for tbl in doc.xpath("//table[contains(@class,'docs')]"):
        if tbl.xpath(".//tr[td]"):
            continue
        holder = tbl.getparent()
        if holder is None:
            continue
        prev = tbl.getprevious()
        holder.remove(tbl)
        if prev is not None and prev.tag in ("h2", "h3", "h4"):
            prev.getparent().remove(prev)
        blocks += 1

    out = LH.tostring(doc, encoding="utf-8", method="html").decode("utf-8")
    out, n_badge = re.subn(r"\s*·\s*\d+\s*(?:份)?\s*文档", "", out)
    if blocks or n_badge:
        p.write_text(out, encoding="utf-8", newline="")
    return blocks, n_badge



# leftover text/stats that only made sense while documents were shipped
DOC_TEXT_RULES = [
    (r'<div[^>]*>\s*<b>\d+</b>\s*<span>文档</span>\s*</div>', ''),
    (r'<div[^>]*>\s*<b>\d+</b>\s*<span>本地文档</span>\s*</div>', ''),
    (r'<div[^>]*>\s*<b>[^<]*</b>\s*<span>文档体积</span>\s*</div>', ''),
    (r'<div[^>]*>\s*<b>[^<]*</b>\s*<span>文档体积</span>\s*</div>', ''),
    (r'<span[^>]*>\s*<b>\d+</b>\s*份文档\s*</span>', ''),
    (r'<option[^>]*value="docs"[^>]*>[^<]*</option>', ''),
    (r'[、，,]?\s*与文档', ''),
    (r'图片与文档', '图片'),
    (r'，已离线归档，可直接检索与下载', '，已离线归档'),
    (r'\s*·\s*\d+\s*份\s*文档', ''),
]


def clean_doc_text(p: Path) -> int:
    try:
        raw = p.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return 0
    if "文档" not in raw:
        return 0
    txt = raw
    for pat, rep in DOC_TEXT_RULES:
        txt = re.sub(pat, rep, txt)
    if txt != raw:
        p.write_text(txt, encoding="utf-8", newline="")
        return 1
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--html-only", action="store_true", help="skip the file deletion pass")
    args = ap.parse_args()

    if args.html_only:
        keep, drop = set(), []
    else:
        keep, drop = plan()
    size = sum(p.stat().st_size for p in drop if p.exists())
    print(f"keep (web assets): {len(keep):,}")
    print(f"delete: {len(drop):,} files ({size / 1024 / 1024:.0f} MB)")
    if not args.apply:
        print("(dry run)")
        return
    freed = drop_files(drop) if drop else 0
    print(f"deleted {freed / 1024 / 1024:.0f} MB")

    blocks = badges = 0
    for p in walk_files():
        if p.name.endswith((".html", ".htm")):
            b, g = clean_html(p)
            blocks += b
            badges += g
    print(f"removed {blocks:,} document blocks, {badges:,} doc badges")
    texts = sum(clean_doc_text(p) for p in walk_files() if p.name.endswith((".html", ".htm")))
    print(f"cleaned doc wording in {texts:,} pages")


if __name__ == "__main__":
    main()

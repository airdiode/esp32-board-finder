#!/usr/bin/env python3
"""Turn the library sites into pure indexes: cards point at the vendor, detail pages go.

For every library that ships per-product detail pages:
  1. rewrite card links  products/<slug>/index.html  ->  the product's official URL
     (from products/<slug>/metadata.json, or the library's own product JSON);
  2. delete products/*/index.html and products/*/documents/**
  3. keep products/*/images/** — the listing cards still show them.

Usage:
    python3 tools/flatten_libraries.py --report
    python3 tools/flatten_libraries.py --apply
"""
import argparse
import json
import os
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBS = ROOT / "libraries"

# library -> path of its index page (relative to the library dir)
ENTRIES = {
    "heltec_product_library": "index.html",
    "lilygo_catalog": "library/index.html",
    "m5stack_product_library": "index.html",
    "seeed_xiao_catalog": "index.html",
    "sparkfun_esp32_library": "index.html",
}


def meta_urls(lib: Path) -> dict:
    """slug -> official URL, from products/<slug>/metadata.json when present."""
    out = {}
    pdir = lib / "products"
    if not pdir.is_dir():
        return out
    for d in pdir.iterdir():
        m = d / "metadata.json"
        if m.is_file():
            try:
                url = json.loads(m.read_text(encoding="utf-8")).get("url")
            except Exception:
                continue
            if url:
                out[d.name] = url
    return out


def seeed_urls(lib: Path) -> dict:
    """seeed ships data/products.json with buy_url / wiki_url instead of metadata."""
    out = {}
    f = lib / "data" / "products.json"
    if not f.is_file():
        return out
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
    except Exception:
        return out
    items = data.get("products") if isinstance(data, dict) else data
    for it in items or []:
        slug = it.get("slug") or ""
        url = it.get("buy_url") or it.get("wiki_url")
        if slug and url:
            out[slug] = url
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()

    total_pages = total_docs = 0
    for lib_name, entry in ENTRIES.items():
        lib = LIBS / lib_name
        page = lib / entry
        if not page.is_file():
            print(f"skip {lib_name}: no {entry}")
            continue
        urls = meta_urls(lib)
        if not urls:
            urls = seeed_urls(lib)
        text = page.read_text(encoding="utf-8", errors="ignore")

        def repl(m):
            slug = m.group(1)
            url = urls.get(slug)
            if not url:
                return m.group(0)
            return f'href="{url}" target="_blank" rel="noopener"'

        base = page.parent            # detail links are relative to the entry page
        pdir = base / "products"
        new, n_links = re.subn(r'href="products/([^/"]+)/index\.html"', repl, text)
        n2 = 0
        if pdir.is_dir():
            def repl2(m):
                slug = m.group(1)
                url = urls.get(slug)
                if not url:
                    return m.group(0)
                return f'href="{url}" target="_blank" rel="noopener"'
            new, n2 = re.subn(r'href="products/([^/"]+)\.html"', repl2, new)
        n_links += n2
        details = list(pdir.glob("*/index.html")) if pdir.is_dir() else []
        details += list(pdir.glob("*.html")) if pdir.is_dir() else []
        docs = list(pdir.glob("*/documents")) if pdir.is_dir() else []
        doc_files = sum(1 for d in docs for _ in d.rglob("*") if _.is_file())
        print(f"{lib_name:<26} cards relinked={n_links:<4} detail pages={len(details):<4} documents dirs={len(docs):<3} files={doc_files}")
        total_pages += len(details)
        total_docs += doc_files

        if args.apply:
            if new != text:
                page.write_text(new, encoding="utf-8", newline="")
            for d in details:
                d.unlink(missing_ok=True)
            for d in docs:
                shutil.rmtree(d, ignore_errors=True)
            # drop now-empty product dirs that hold nothing but metadata
            for p in pdir.iterdir() if pdir.is_dir() else []:
                if p.is_dir() and not any(p.iterdir()):
                    p.rmdir()

    print(f"\ndetail pages: {total_pages} | document files: {total_docs}")
    if not args.apply:
        print("(dry run — pass --apply)")


if __name__ == "__main__":
    main()

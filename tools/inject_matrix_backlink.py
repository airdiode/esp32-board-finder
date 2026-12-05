#!/usr/bin/env python3
"""Put a floating "← 资料矩阵" link on every page of every library site.

The libraries keep their own markup and styling; this only appends one fixed
anchor before </body> (inline styles, no external assets), pointing at the
matrix page at the site root.

Usage:
    python3 tools/inject_matrix_backlink.py --report
    python3 tools/inject_matrix_backlink.py --apply
"""
import argparse
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBS = ROOT / "libraries"

SNIPPET = (
    '<a class="ebf-back-matrix" href="{href}" '
    'style="position:fixed;left:14px;bottom:14px;z-index:2147483000;display:inline-flex;'
    'align-items:center;gap:.35em;padding:6px 11px;border-radius:999px;'
    'border:1px solid rgba(0,0,0,.16);background:rgba(255,255,255,.94);color:#1b1b1b;'
    'font:500 12px/1.25 -apple-system,BlinkMacSystemFont,\'Segoe UI\',sans-serif;'
    'text-decoration:none;box-shadow:0 2px 10px rgba(0,0,0,.12)">← 资料矩阵</a>'
)
MARK = "ebf-back-matrix"


def rel_href(page: Path) -> str:
    depth = len(page.relative_to(LIBS).parents) - 1  # dirs below libraries/
    return "../" * depth + "../matrix/"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--report", action="store_true")
    args = ap.parse_args()

    done = skipped = total = 0
    for base, _, files in os.walk(LIBS):
        for f in files:
            if not f.endswith((".html", ".htm")):
                continue
            total += 1
            p = Path(base) / f
            try:
                txt = p.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            if MARK in txt:
                skipped += 1
                continue
            if "</body>" not in txt:
                skipped += 1
                continue
            if not args.apply:
                done += 1
                continue
            txt = txt.replace("</body>", SNIPPET.format(href=rel_href(p)) + "\n</body>", 1)
            p.write_text(txt, encoding="utf-8", newline="")
            done += 1
    print(f"pages: {total:,} | {'injected' if args.apply else 'would inject'}: {done:,} | skipped: {skipped:,}")
    if not args.apply:
        print("(dry run — pass --apply)")


if __name__ == "__main__":
    main()

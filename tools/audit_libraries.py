#!/usr/bin/env python3
"""Find files in libraries/ that no page references, and separate out junk dirs.

Report-only by default; --apply deletes the two safe classes:
  * download caches:  _raw/, raw/, .venv/, __pycache__/
  * unused images over --min-kb that no html/css/js/json mentions

Usage:
    python3 tools/audit_libraries.py            # report
    python3 tools/audit_libraries.py --apply
"""
import argparse
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBS = ROOT / "libraries"
TEXT_EXT = {".html", ".htm", ".css", ".js", ".json", ".mjs"}
IMG_EXT = {".webp", ".jpg", ".jpeg", ".png", ".svg", ".gif"}
CACHE_DIRS = {"_raw", "raw", ".venv", "__pycache__", "_pylib", "node_modules"}


def library_text(lib: Path) -> str:
    parts = []
    for base, dirs, files in os.walk(lib):
        dirs[:] = [d for d in dirs if d not in CACHE_DIRS]
        for f in files:
            if Path(f).suffix.lower() in TEXT_EXT:
                try:
                    parts.append((Path(base) / f).read_text(encoding="utf-8", errors="ignore"))
                except OSError:
                    pass
    return "\n".join(parts)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--min-kb", type=int, default=100)
    args = ap.parse_args()

    grand_unused = grand_cache = 0
    plan = []
    for lib in sorted(p for p in LIBS.iterdir() if p.is_dir()):
        text = library_text(lib)
        cache_sz = cache_n = 0
        unused = []
        for base, dirs, files in os.walk(lib):
            rel_dir = Path(base).relative_to(lib)
            if rel_dir.parts and rel_dir.parts[0] in CACHE_DIRS:
                for f in files:
                    try:
                        cache_sz += (Path(base) / f).stat().st_size
                        cache_n += 1
                    except OSError:
                        pass
                continue
            for f in files:
                p = Path(base) / f
                if p.suffix.lower() not in IMG_EXT:
                    continue
                try:
                    sz = p.stat().st_size
                except OSError:
                    continue
                rel = str(p.relative_to(lib))
                if rel in text or f in text or rel.replace(" ", "%20") in text:
                    continue
                if sz >= args.min_kb * 1024:
                    unused.append((sz, rel))
        grand_cache += cache_sz
        grand_unused += sum(s for s, _ in unused)
        print(f"{lib.name:<26} cache {cache_sz/1024/1024:>6.0f}M/{cache_n:<5} "
              f"unused>={args.min_kb}KB {len(unused):<4} {sum(s for s,_ in unused)/1024/1024:>6.1f}M")
        for sz, rel in sorted(unused, reverse=True)[:3]:
            print(f"      {sz/1024:>8.0f}KB  {rel}")
        plan.append((lib, cache_sz, unused))

    print(f"\nreclaimable: cache {grand_cache/1024/1024:.0f} MB + unused images {grand_unused/1024/1024:.0f} MB")
    if not args.apply:
        print("(report only — pass --apply to delete those two classes)")
        return

    import shutil
    freed = 0
    for lib, _, unused in plan:
        for d in CACHE_DIRS:
            target = lib / d
            if target.is_dir():
                freed += sum(f.stat().st_size for f in target.rglob("*") if f.is_file())
                shutil.rmtree(target, ignore_errors=True)
        for sz, rel in unused:
            try:
                (lib / rel).unlink()
                freed += sz
            except OSError:
                pass
    print(f"deleted {freed/1024/1024:.0f} MB")


if __name__ == "__main__":
    main()

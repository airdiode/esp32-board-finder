#!/usr/bin/env python3
"""Import board images from a JSON manifest into local 4:3 WebP assets.

Unlike import_board_images.py (which rebuilds every asset from one folder), this
tool is incremental: it converts only the entries in the manifest, then appends
(or replaces, by id) the matching records in data/board-images.json and the
matching rules in assets/board-thumbs.css. Existing entries are left untouched.

Manifest format — a JSON array:

    [
      {
        "id": "dfrobot-firebeetle-2-esp32-s3-n4",
        "file": "/path/to/source.jpg",
        "source_page": "https://www.dfrobot.com/product-2836.html",
        "image_url": "https://dfimg.dfrobot.com/enshop/DFR1145/DFR1145_Main_01.jpg",
        "kind": "photo",
        "notes": "Official product photo (white background)"
      }
    ]

Usage:
    python3 tools/import_images_manifest.py --manifest /tmp/batch-images.json
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img" / "boards"
CSS = ROOT / "assets" / "board-thumbs.css"
DATA = ROOT / "data" / "board-images.json"
BG = "#F4F1E8"
SIZE = (1000, 750)
PAD = 36
QUALITY = 84


def load(path, default):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--quality", type=int, default=QUALITY)
    args = ap.parse_args()

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    data = load(DATA, {"version": "1.0", "images": []})
    images = data["images"]
    by_id = {x["id"]: i for i, x in enumerate(images)}

    css = CSS.read_text(encoding="utf-8") if CSS.exists() else ""
    rules = [ln for ln in css.splitlines() if ln.strip()]

    OUT.mkdir(parents=True, exist_ok=True)
    written = []
    for m in manifest:
        src = Path(m["file"])
        if not src.exists():
            raise SystemExit(f"missing image: {src}")
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGBA")
        im.thumbnail((SIZE[0] - PAD * 2, SIZE[1] - PAD * 2), Image.Resampling.LANCZOS)
        canvas = Image.new("RGB", SIZE, BG)
        canvas.paste(im, ((SIZE[0] - im.width) // 2, (SIZE[1] - im.height) // 2), im)
        dest = OUT / f"{m['id']}.webp"
        canvas.save(dest, "WEBP", quality=args.quality, method=6)

        record = {
            "id": m["id"],
            "file": f"assets/img/boards/{m['id']}.webp",
            "source_page": m.get("source_page"),
            "image_url": m.get("image_url"),
            "kind": m.get("kind", "photo"),
            "notes": m.get("notes"),
            "width": SIZE[0],
            "height": SIZE[1],
        }
        if m["id"] in by_id:
            images[by_id[m["id"]]] = record
        else:
            by_id[m["id"]] = len(images)
            images.append(record)

        rule = (f'.card[data-id="{m["id"]}"].in-view .card-media'
                f'{{background-image:url("img/boards/{m["id"]}.webp")}}')
        rules = [r for r in rules if f'data-id="{m["id"]}"' not in r]
        rules.append(rule)
        written.append((m["id"], dest.stat().st_size))

    CSS.write_text("\n".join(rules) + "\n", encoding="utf-8", newline="")
    DATA.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    total = sum(s for _, s in written)
    print(f"wrote {len(written)} WebP images ({total / 1024:.0f} KiB)")
    print(f"{CSS.relative_to(ROOT)}: {len(rules)} rules")
    print(f"{DATA.relative_to(ROOT)}: {len(images)} records")


if __name__ == "__main__":
    main()

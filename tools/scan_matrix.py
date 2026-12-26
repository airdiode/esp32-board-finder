#!/usr/bin/env python3
"""Scan the local product-library sites into data/matrix.json (index only).

Each library under ~/Downloads/板子 stays a fully independent site. This tool
only reads its entry page/title/count/size, optionally captures a cover
screenshot into assets/img/matrix/, and writes a separate index file —
data/boards.json and data/modules.json are never touched.

Usage:
    python3 tools/scan_matrix.py            # metadata only
    python3 tools/scan_matrix.py --covers   # also refresh cover screenshots
"""
import argparse
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIBS = ROOT / "libraries"          # the 12 independent libraries now live in-tree
OUT = ROOT / "data" / "matrix.json"
COVERS = ROOT / "assets" / "img" / "matrix"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

# which picker brand ids each library covers (empty = cross-vendor index)
BRANDS = {
    "zephyr_catalog": [],
    "m5stack_product_library": [
        "m5stack"
    ],
    "waveshare_catalog": [
        "waveshare"
    ],
    "elecrow_catalog": [
        "elecrow"
    ],
    "lilygo_catalog": [
        "lilygo"
    ],
    "heltec_library": [
        "heltec"
    ],
    "heltec_product_library": [
        "heltec"
    ],
    "dfrobot_catalog": [
        "dfrobot"
    ],
    "seeed_xiao_catalog": [
        "seeed"
    ],
    "sparkfun_esp32_library": [
        "sparkfun"
    ],
    "um_library": [
        "unexpected-maker"
    ],
    "adafruit_esp32_library": [
        "adafruit"
    ],
    "folotoy_catalog": ["folotoy"]
}

# vendor site to fall back on when libraries/ is not deployed
HOME = {
    "zephyr_catalog": "https://docs.zephyrproject.org/latest/boards/index.html",
    "m5stack_product_library": "https://docs.m5stack.com/en/products",
    "waveshare_catalog": "https://www.waveshare.com/product/esp32.htm",
    "elecrow_catalog": "https://www.elecrow.com/",
    "lilygo_catalog": "https://www.lilygo.cc/",
    "heltec_library": "https://heltec.org/products",
    "heltec_product_library": "https://heltec.org/products",
    "dfrobot_catalog": "https://www.dfrobot.com/",
    "seeed_xiao_catalog": "https://www.seeedstudio.com/catalogsearch/result/?q=XIAO",
    "sparkfun_esp32_library": "https://www.sparkfun.com/categories/305",
    "um_library": "https://www.unexpectedmaker.com/",
    "adafruit_esp32_library": "https://www.adafruit.com/category/845",
    "folotoy_catalog": "https://folotoy.com/zh/products/",
}

# dir -> (display name, entry page inside the dir, one-line scope, unit, catalog json, key path)
COUNT_JSON = {
    "waveshare_catalog": ("data/catalog.json", None),
    "elecrow_catalog": ("data/catalog.json", "products"),
    "lilygo_catalog": ("catalog.json", "products"),
    "heltec_library": ("catalog.json", None),
    "heltec_product_library": ("catalog.json", "products"),
    "seeed_xiao_catalog": ("data/products.json", "products"),
    "sparkfun_esp32_library": ("catalog/catalog.json", "items"),
    "um_library": ("products_data.json", None),
    "adafruit_esp32_library": ("data/list.json", None),
    "folotoy_catalog": ("data/products.json", "products"),
}

# which picker brand ids each library covers (empty = cross-vendor index)
BRANDS = {
    "zephyr_catalog": [],
    "m5stack_product_library": [
        "m5stack"
    ],
    "waveshare_catalog": [
        "waveshare"
    ],
    "elecrow_catalog": [
        "elecrow"
    ],
    "lilygo_catalog": [
        "lilygo"
    ],
    "heltec_library": [
        "heltec"
    ],
    "heltec_product_library": [
        "heltec"
    ],
    "dfrobot_catalog": [
        "dfrobot"
    ],
    "seeed_xiao_catalog": [
        "seeed"
    ],
    "sparkfun_esp32_library": [
        "sparkfun"
    ],
    "um_library": [
        "unexpected-maker"
    ],
    "adafruit_esp32_library": [
        "adafruit"
    ],
    "folotoy_catalog": ["folotoy"]
}

# dir -> (display name, entry page inside the dir, one-line scope, unit)
ENTRIES = [
    ("zephyr_catalog", "Zephyr 支持硬件", "index.html",
     "跨厂商板级索引：SoC / 架构 / Flash / RAM / 功能矩阵，含 1215 板与 234 shield。", "块板卡"),
    ("m5stack_product_library", "M5Stack 产品资料库", "index.html",
     "M5Stack 全系产品，含 ESP32 板卡与大量 Unit/Module 配件。", "款产品"),
    ("waveshare_catalog", "Waveshare 产品目录", "网页版/index.html",
     "微雪/微雪 Waveshare 全系，ESP32 与 RP2040/RP2350 等混合。", "款产品"),
    ("elecrow_catalog", "Elecrow 产品目录", "build/index.html",
     "Elecrow 全系，含 CrowPanel 显示与工业模块。", "款产品"),
    ("lilygo_catalog", "LILYGO 产品资料库", "library/index.html",
     "LilyGO 全系（ESP32 为主，另有 nRF/K210/SF32 型号）。", "款产品"),
    ("heltec_library", "Heltec 开源硬件资料库", "index.html",
     "Heltec 全系（ESP32 与 nRF52 双线）。", "款产品"),
    ("heltec_product_library", "Heltec 产品资料库", "index.html",
     "Heltec 产品册版本，含产品页与参数。", "款产品"),
    ("dfrobot_catalog", "DFRobot 开发板产品目录", "index.html",
     "DFRobot 开发板与 Gravity 模组，含 AVR/K210/x86。", "款产品"),
    ("seeed_xiao_catalog", "Seeed XIAO 系列", "index.html",
     "XIAO 系列：SAMD21 / RP2040 / RP2350 / nRF52840 / ESP32 多家族。", "款板卡"),
    ("sparkfun_esp32_library", "SparkFun ESP32 资料库", "index.html",
     "SparkFun ESP32 相关板卡与 Qwiic 模组。", "款产品"),
    ("um_library", "Unexpected Maker 产品目录", "catalog/catalog.html",
     "Unexpected Maker 全系（ESP32 为主）。", "款产品"),
    ("adafruit_esp32_library", "Adafruit ESP32 产品目录", "build/catalog.html",
     "Adafruit ESP32 相关板卡与 STEMMA QT 模组。", "款产品"),
    ("folotoy_catalog", "FoloToy 产品资料库", "index.html",
     "FoloToy 全系产品：AI Passport、毛绒玩具、MagicBox 与改造板。", "款产品"),
]


def title_of(page: Path) -> str:
    try:
        html = page.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""
    m = re.search(r"<title>([^<]*)</title>", html)
    return m.group(1).strip() if m else ""


def count_of(dir_path: Path, title: str) -> tuple[int | None, str | None]:
    m = re.search(r"(\d[\d,]*)\s*(款产品|款板卡|块板卡|款|件)", title)
    if m:
        return int(m.group(1).replace(",", "")), m.group(2)
    return None, None


def dir_size_mb(p: Path) -> int:
    total = 0
    for base, _, files in os.walk(p):
        for f in files:
            try:
                total += os.path.getsize(os.path.join(base, f))
            except OSError:
                pass
    return round(total / 1024 / 1024)


def capture(entry_url: str, dest: Path) -> bool:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(".png")
    prof = f"/tmp/esp32work/matrix-{dest.stem}"
    cmd = [CHROME, "--headless=old", "--disable-gpu", "--no-sandbox", "--disable-crash-reporter",
           f"--user-data-dir={prof}", "--hide-scrollbars", "--window-size=1400,880",
           "--virtual-time-budget=9000", "--run-all-compositor-stages-before-draw",
           f"--screenshot={tmp}", entry_url]
    try:
        subprocess.run(cmd, capture_output=True, timeout=90)
    except subprocess.TimeoutExpired:
        return False
    if not tmp.exists():
        return False
    from PIL import Image
    with Image.open(tmp) as im:
        im.convert("RGB").resize((720, 452), Image.Resampling.LANCZOS).save(dest, "WEBP", quality=82, method=6)
    tmp.unlink(missing_ok=True)
    return True


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--covers", action="store_true", help="re-capture cover screenshots")
    args = ap.parse_args()

    items = []
    for dirname, name, entry, scope, unit in ENTRIES:
        base = LIBS / dirname
        page = base / entry
        if not page.exists():
            print(f"  skip {dirname}: no {entry}")
            continue
        title = title_of(page)
        n, u = count_of(base, title)
        if n is None and dirname in COUNT_JSON:
            rel, key = COUNT_JSON[dirname]
            cj = base / rel
            if cj.exists():
                try:
                    raw = json.loads(cj.read_text(encoding="utf-8"))
                except Exception:
                    raw = None
                if isinstance(raw, list):
                    n = len(raw)
                elif isinstance(raw, dict):
                    node = raw.get(key) if key else next(
                        (raw[k] for k in ("products", "boards", "items") if isinstance(raw.get(k), list)
                         and k == "products"), None)
                    if isinstance(node, list):
                        n = len(node)
        cover_rel = f"assets/img/matrix/{dirname}.webp"
        if args.covers:
            ok = capture(page.resolve().as_uri(), ROOT / cover_rel)
            print(f"  cover {dirname}: {'ok' if ok else 'FAILED'}")
        unit_key = ("boards" if "板卡" in (u or unit) else
                    "products" if "产品" in (u or unit) else "items")
        items.append({
            "id": dirname,
            "name": name,
            "title": title,
            "entry": f"libraries/{dirname}/{entry}",
            "count": n,
            "unit": u or unit,
            "unit_key": unit_key,
            "scope": scope,
            "size_mb": dir_size_mb(base),
            "cover": cover_rel if (ROOT / cover_rel).exists() else None,
            "brands": BRANDS.get(dirname, []),
            "home": HOME.get(dirname, ""),
            "updated": subprocess.run(["date", "-r", str(page), "+%Y-%m-%d"],
                                      capture_output=True, text=True).stdout.strip(),
        })

    data = {"version": "1.0", "generated_from": str(LIBS), "libraries": items}
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(items)} libraries")


if __name__ == "__main__":
    main()

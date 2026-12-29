#!/usr/bin/env python3
"""Validate the ESP32 Board Finder dataset. Exit 1 on any error."""
import argparse
import datetime
import json
import hashlib
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

ROOT = lib.ROOT
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
BANNED = ["最强", "最好", "闭眼入", "神器", "吊打", "碾压", "性价比之王", "必买", "唯一选择", "官方推荐"]

BOARD_KEYS = ["id", "brand_id", "name", "name_zh", "type", "status", "released_year",
              "url_official", "url_docs", "price", "soc", "cores", "clock_mhz", "flash_mb",
              "psram_mb", "wifi", "ble", "thread", "zigbee", "lora", "lora_band", "ethernet",
              "usb_ports", "usb_types", "usb_native", "usb_bridge", "battery_connector",
              "battery_charger", "vin_range", "usb_pd", "solar", "gpio", "adc_channels", "dac",
              "touch_pads", "i2c", "spi", "uart", "can", "rs485", "sd_card", "camera", "i2s",
              "display", "mic", "speaker", "audio_codec", "imu", "rtc", "environment_sensor",
              "light_sensor", "gps", "nfc", "ir", "haptic", "poe", "cellular", "buttons", "dimensions_mm", "antenna",
              "operating_temp_c", "mounting_holes", "ecosystem", "tags", "editorial", "sources",
              "data_status", "new"]
MODULE_KEYS = ["id", "brand_id", "name", "provides", "connector", "compatible_brands",
               "compatible_boards", "url_official", "price", "note_zh", "note_hant", "note_en",
               "sources", "image"]
COVER_FIELDS = ["soc", "cores", "clock_mhz", "flash_mb", "psram_mb", "wifi", "ble", "thread",
                "zigbee", "lora", "lora_band", "ethernet", "usb_ports", "usb_types", "usb_native",
                "usb_bridge", "battery_connector", "battery_charger", "vin_range", "usb_pd", "solar",
                "gpio", "adc_channels", "dac", "touch_pads", "i2c", "spi", "uart", "can", "rs485",
                "sd_card", "camera", "i2s", "display", "mic", "speaker", "audio_codec", "imu", "rtc",
                "environment_sensor", "light_sensor", "gps", "nfc", "ir", "haptic", "poe", "cellular", "buttons",
                "dimensions_mm", "antenna", "operating_temp_c", "mounting_holes", "ecosystem", "tags",
                "price"]
INT_RANGES = {"gpio": (0, 60), "flash_mb": (0, 64), "psram_mb": (0, 32), "clock_mhz": (40, 400),
              "cores": (1, 4), "usb_ports": (0, 8), "adc_channels": (0, 40),
              "touch_pads": (0, 40), "i2c": (0, 4), "spi": (0, 6), "uart": (0, 6), "buttons": (0, 12),
              "released_year": (2000, 2030)}

class Report:
    def __init__(self):
        self.errors = []
        self.warnings = []

    def err(self, where, msg):
        self.errors.append(f"[{where}] {msg}")

    def warn(self, where, msg):
        self.warnings.append(f"[{where}] {msg}")


def present(v):
    if v is None or v is False:
        return False
    if isinstance(v, list) and not v:
        return False
    if v == "none":
        return False
    if isinstance(v, dict) and v.get("type") == "none" and not v.get("touch"):
        return False
    return True


def is_url(s):
    return isinstance(s, str) and s.startswith("https://") and re.match(r"https://[^/\s]+", s)


def check_date(s, where, r, today, allow_future=False):
    if not isinstance(s, str) or not DATE_RE.match(s):
        r.err(where, f"date must be YYYY-MM-DD, got {s!r}")
        return None
    try:
        d = datetime.date.fromisoformat(s)
    except ValueError:
        r.err(where, f"invalid date {s!r}")
        return None
    if d > today and not allow_future:
        r.err(where, f"date {s} is in the future")
    return d


def check_enum(v, allowed, where, r, allow_none=True):
    if v is None and allow_none:
        return
    if v not in allowed:
        r.err(where, f"invalid value {v!r}, expected one of {allowed}")


def check_bool_or_none(v, where, r):
    if v is not None and not isinstance(v, bool):
        r.err(where, f"expected bool or null, got {type(v).__name__}")


def check_int(v, where, r, lo=None, hi=None):
    if v is None:
        return
    if not isinstance(v, int) or isinstance(v, bool):
        r.err(where, f"expected int or null, got {type(v).__name__}")
        return
    if lo is not None and v < lo:
        r.err(where, f"{v} below minimum {lo}")
    if hi is not None and v > hi:
        r.err(where, f"{v} above maximum {hi}")


def check_editorial(e, where, r):
    for lang in ("zh-Hans", "zh-Hant", "en"):
        if lang not in e:
            r.err(where, f"editorial missing {lang}")
            continue
        block = e[lang]
        for k in ("good", "bad", "note"):
            if k not in block or not isinstance(block[k], str) or not block[k].strip():
                r.err(where, f"editorial.{lang}.{k} missing or empty")
                continue
            txt = block[k]
            if lang == "en":
                n = len(re.findall(r"[A-Za-z0-9]+", txt))
                if not 5 <= n <= 40:
                    r.err(where, f"editorial.{lang}.{k} has {n} words (want 5-40)")
            else:
                n = len(txt)
                if not 8 <= n <= 80:
                    r.err(where, f"editorial.{lang}.{k} has {n} chars (want 8-80)")
            for w in BANNED:
                if w in txt:
                    r.err(where, f"editorial.{lang}.{k} contains banned word {w!r}")


def check_price(p, where, r, today, released_year=None):
    if p is None:
        return
    for k in ("min", "max", "currency", "channel", "checked_at"):
        if k not in p:
            r.err(where, f"price missing {k}")
    check_int(p.get("min"), where + ".price.min", r, 0, 100000)
    check_int(p.get("max"), where + ".price.max", r, 0, 100000)
    if isinstance(p.get("min"), int) and isinstance(p.get("max"), int) and p["min"] > p["max"]:
        r.err(where, "price.min > price.max")
    if p.get("currency") not in ("CNY", "USD"):
        r.err(where, f"price.currency invalid: {p.get('currency')!r}")
    d = check_date(p.get("checked_at"), where + ".price.checked_at", r, today)
    if d and released_year and d.year < released_year:
        r.err(where, "price.checked_at earlier than released_year")
    if not isinstance(p.get("channel"), str) or not p["channel"].strip():
        r.err(where, "price.channel missing")


def check_sources(s, where, r, today, allowed=COVER_FIELDS):
    if not isinstance(s, list) or not s:
        r.err(where, "sources must be a non-empty array")
        return
    for i, src in enumerate(s):
        for k in ("url", "type", "checked_at", "covers"):
            if k not in src:
                r.err(f"{where}.sources[{i}]", f"missing {k}")
        if not is_url(src.get("url")):
            r.err(f"{where}.sources[{i}]", f"URL must be https://, got {src.get('url')!r}")
        check_enum(src.get("type"), lib.SOURCE_TYPES, f"{where}.sources[{i}].type", r, allow_none=False)
        check_date(src.get("checked_at"), f"{where}.sources[{i}].checked_at", r, today)
        covers = src.get("covers")
        if not isinstance(covers, list) or not covers:
            r.err(f"{where}.sources[{i}]", "covers must be a non-empty array")
            continue
        if len(set(covers)) != len(covers):
            r.err(f"{where}.sources[{i}]", "covers has duplicates")
        for c in covers:
            if c not in allowed:
                r.err(f"{where}.sources[{i}]", f"unknown cover field {c!r}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true", help="write docs/DATA-QUALITY.md")
    args = ap.parse_args()
    today = datetime.date.today()
    r = Report()

    site = lib.load("site.json")
    brands = lib.load("brands.json")["brands"]
    boards_data = lib.load("boards.json")
    modules_data = lib.load("modules.json")
    scenarios = lib.load("scenarios.json")
    boards = boards_data.get("boards", [])
    modules = modules_data.get("modules", [])
    brand_ids = [b["id"] for b in brands]

    if len(brand_ids) != len(lib.BRANDS) or set(brand_ids) != set(lib.BRANDS):
        r.err("brands", f"must contain exactly the {len(lib.BRANDS)} brand ids from Appendix B")
    for b in brands:
        for k in ("id", "name", "name_zh", "name_hant", "founded", "hq", "url", "color", "intro"):
            if k not in b:
                r.err("brands." + b.get("id", "?"), f"missing {k}")
        if not is_url(b.get("url")):
            r.err("brands." + b.get("id", "?"), "url must be https://")
        for lang in ("zh-Hans", "zh-Hant", "en"):
            if lang not in b.get("intro", {}):
                r.err("brands." + b.get("id", "?"), f"intro missing {lang}")
        if not re.match(r"^#[0-9A-Fa-f]{6}$", b.get("color", "")):
            r.err("brands." + b.get("id", "?"), "color must be #rrggbb")

    # boards
    ids = []
    for b in boards:
        bid = b.get("id", "?")
        where = f"board {bid}"
        missing = [k for k in BOARD_KEYS if k not in b]
        extra = [k for k in b if k not in BOARD_KEYS]
        if missing:
            r.err(where, f"missing keys: {missing}")
        if extra:
            r.err(where, f"unknown keys: {extra}")
        ids.append(bid)
        if not ID_RE.match(bid):
            r.err(where, "id must be kebab-case [a-z0-9-]")
        check_enum(b.get("brand_id"), lib.BRANDS, where + ".brand_id", r, allow_none=False)
        check_enum(b.get("type"), lib.TYPES, where + ".type", r, allow_none=False)
        check_enum(b.get("status"), lib.STATUSES, where + ".status", r, allow_none=False)
        check_enum(b.get("soc"), lib.SOCS, where + ".soc", r, allow_none=False)
        if not isinstance(b.get("name"), str) or not b["name"].strip():
            r.err(where, "name missing")
        if not os.path.exists(os.path.join(ROOT, "assets", "img", "boards", f"{b.get('id')}.webp")):
            r.err(where, "missing board illustration")
        if b.get("name_zh") is not None and not isinstance(b["name_zh"], str):
            r.err(where, "name_zh must be str or null")
        for k, (lo, hi) in INT_RANGES.items():
            check_int(b.get(k), where + "." + k, r, lo, hi)
        check_enum(b.get("battery_connector"), lib.BATTERY_CONNECTORS, where + ".battery_connector", r, allow_none=False)
        check_enum(b.get("antenna"), lib.ANTENNAS, where + ".antenna", r, allow_none=False)
        check_enum(b.get("data_status"), ["complete", "partial"], where + ".data_status", r, allow_none=False)
        for bk in ("new","thread","zigbee","lora","ethernet","usb_native","battery_charger","usb_pd",
                   "solar","dac","can","rs485","sd_card","camera","i2s","mic","speaker","rtc",
                   "environment_sensor","light_sensor","gps","nfc","ir","haptic","poe","cellular","mounting_holes"):
            check_bool_or_none(b.get(bk), where + "." + bk, r)
        if b.get("lora") is True and b.get("lora_band") is None:
            r.err(where, "lora true but lora_band null")
        if b.get("lora") is False and b.get("lora_band") is not None:
            r.err(where, "lora false but lora_band set")
        if not isinstance(b.get("url_official"), str) or not is_url(b["url_official"]):
            r.err(where, "url_official must be https://")
        if b.get("url_docs") is not None and not is_url(b["url_docs"]):
            r.err(where, "url_docs must be https:// or null")
        check_price(b.get("price"), where, r, today, b.get("released_year"))
        if b.get("released_year") is not None and b["released_year"] > today.year:
            r.err(where, "released_year in the future")
        if not isinstance(b.get("wifi"), list) or not all(isinstance(x, str) for x in b["wifi"]):
            r.err(where, "wifi must be an array of strings")
        if len(set(b.get("wifi") or [])) != len(b.get("wifi") or []):
            r.err(where, "wifi has duplicates")
        if not isinstance(b.get("usb_types"), list) or any(x not in lib.USB_TYPES for x in b["usb_types"]):
            r.err(where, "usb_types has invalid value")
        if len(set(b.get("usb_types") or [])) != len(b.get("usb_types") or []):
            r.err(where, "usb_types has duplicates")
        if not isinstance(b.get("ecosystem"), list) or any(x not in lib.ECOSYSTEM for x in b["ecosystem"]):
            r.err(where, "ecosystem has invalid value")
        if len(set(b.get("ecosystem") or [])) != len(b.get("ecosystem") or []):
            r.err(where, "ecosystem has duplicates")
        if not isinstance(b.get("tags"), list) or any(x not in lib.TAGS for x in b["tags"]):
            r.err(where, "tags has invalid value")
        if len(b.get("tags") or []) > 3:
            r.err(where, "more than 3 tags")
        # display object
        d = b.get("display")
        if not isinstance(d, dict):
            r.err(where, "display must be an object")
        else:
            for k in ("type", "size_in", "resolution", "touch", "interface", "shape"):
                if k not in d:
                    r.err(where, f"display missing {k}")
            check_enum(d.get("type"), lib.DISPLAY_TYPES, where + ".display.type", r, allow_none=False)
            check_enum(d.get("shape"), lib.DISPLAY_SHAPES, where + ".display.shape", r, allow_none=True)
            if d.get("type") in (None, "none") and d.get("shape") is not None:
                r.err(where, "display.shape set but no display")
            if d.get("type") not in (None, "none") and d.get("shape") is None:
                r.err(where, "display.shape missing for display")
            if d.get("type") == "none":
                if d.get("size_in") is not None or d.get("resolution") is not None:
                    r.err(where, "display.type none but size/resolution set")
                if d.get("touch"):
                    r.err(where, "display.type none but touch true")
            if d.get("touch") is True and d.get("type") in (None, "none"):
                r.err(where, "display.touch true but no display")
            if d.get("interface") is not None:
                check_enum(d.get("interface"), lib.DISPLAY_INTERFACES, where + ".display.interface", r)
            if d.get("size_in") is not None and not isinstance(d["size_in"], (int, float)):
                r.err(where, "display.size_in must be number or null")
        if b.get("type") == "module" and d and d.get("type") not in (None, "none"):
            r.err(where, "bare module must not have a display")
        # dimensions & temp
        dm = b.get("dimensions_mm")
        if not isinstance(dm, dict) or any(k not in dm for k in ("l", "w", "h")):
            r.err(where, "dimensions_mm needs l/w/h")
        else:
            for k in ("l", "w", "h"):
                v = dm[k]
                if v is not None and (not isinstance(v, (int, float)) or not 1 <= v <= 300):
                    r.err(where, f"dimensions_mm.{k} must be 1-300 or null")
        t = b.get("operating_temp_c")
        if t is not None:
            if not isinstance(t, dict) or "min" not in t or "max" not in t:
                r.err(where, "operating_temp_c needs min/max")
            elif t["min"] is not None and t["max"] is not None and t["min"] >= t["max"]:
                r.err(where, "operating_temp_c min >= max")
        check_editorial(b.get("editorial") or {}, where, r)
        check_sources(b.get("sources") or [], where, r, today)
        # coverage
        covered = set()
        for src in b.get("sources") or []:
            covered.update(src.get("covers") or [])
        for k in COVER_FIELDS:
            if present(b.get(k)) and k not in covered:
                r.err(where, f"field {k} not covered by any source")
        if b.get("data_status") == "partial":
            note = ((b.get("editorial") or {}).get("zh-Hans") or {}).get("note", "")
            if not any(w in note for w in ("未", "缺", "没")):
                r.err(where, "data_status partial but note does not mention what is missing")

    if len(set(ids)) != len(ids):
        r.err("boards", "duplicate ids: " + str([k for k, v in Counter(ids).items() if v > 1]))

    # same product recorded twice under different ids (brand + normalised name)
    def _name_key(b):
        nm = (b.get("name") or "").lower()
        nm = re.sub(r"^(lilygo|m5stack|waveshare|seeed|adafruit|dfrobot|sparkfun|heltec|elecrow|"
                    r"weact|unexpected maker|espressif)\s*", "", nm)
        return (b.get("brand_id"), re.sub(r"[^a-z0-9]+", "", nm))
    names = Counter(_name_key(b) for b in boards)
    for (bid, nm), n in names.items():
        if n > 1 and nm:
            r.err("boards", f"{bid}: {n} boards share the normalised name '{nm}'")

    # identical product photos reused by different boards
    hashes = {}
    for b in boards:
        img = os.path.join(ROOT, "assets", "img", "boards", f"{b.get('id')}.webp")
        if not os.path.exists(img):
            continue
        h = hashlib.md5(open(img, "rb").read()).hexdigest()
        hashes.setdefault(h, []).append(b.get("id"))
    for h, group in hashes.items():
        if len(group) > 1:
            r.err("boards", f"identical product image reused: {group}")

    dev = [b for b in boards if b.get("type") != "module"]
    bare = [b for b in boards if b.get("type") == "module"]
    if not 60 <= len(dev) <= 360:
        r.err("boards", f"expected 60-340 dev boards, got {len(dev)}")
    if not 8 <= len(bare) <= 12:
        r.err("boards", f"expected 8-12 bare modules, got {len(bare)}")
    per_brand = Counter(b["brand_id"] for b in dev)
    for bid in brand_ids:
        if per_brand[bid] < 3:
            r.err("boards", f"brand {bid} has only {per_brand[bid]} dev boards (need >=3)")
    two_src = sum(1 for b in boards if len(b.get("sources") or []) >= 2)
    if boards and two_src / len(boards) < 0.8:
        r.err("boards", f"only {two_src}/{len(boards)} boards have >=2 sources")

    # every cover value must have a label in all three i18n bundles
    i18n_fields = {}
    for lang in ("zh-Hans", "zh-Hant", "en"):
        path = os.path.join(ROOT, "assets", "i18n", f"{lang}.json")
        if os.path.exists(path):
            data = json.load(open(path, encoding="utf-8"))
            i18n_fields[lang] = set((data.get("board") or {}).get("field") or {})
    cover_values = set()
    for b in boards:
        for s in b.get("sources") or []:
            cover_values.update(s.get("covers") or [])
    for m in modules:
        for s in m.get("sources") or []:
            cover_values.update(s.get("covers") or [])
    for c in sorted(cover_values):
        if lib.COVER_LABEL_KEYS.get(c) == "__common_price__":
            continue
        key = lib.COVER_LABEL_KEYS.get(c, c)
        for lang, keys in i18n_fields.items():
            if key not in keys:
                r.err("i18n", f"cover '{c}' has no label in {lang} (board.field.{key})")

    # modules
    mids = []
    for m in modules:
        mid = m.get("id", "?")
        where = f"module {mid}"
        missing = [k for k in MODULE_KEYS if k not in m and k != "image"]
        extra = [k for k in m if k not in MODULE_KEYS]
        if missing:
            r.err(where, f"missing keys: {missing}")
        if extra:
            r.err(where, f"unknown keys: {extra}")
        mids.append(mid)
        if not ID_RE.match(mid):
            r.err(where, "id must be kebab-case")
        check_enum(m.get("brand_id"), lib.BRANDS, where + ".brand_id", r, allow_none=False)
        check_enum(m.get("connector"), lib.CONNECTORS, where + ".connector", r, allow_none=False)
        prov = m.get("provides")
        if not isinstance(prov, list) or not prov:
            r.err(where, "provides must be a non-empty array")
        else:
            for p in prov:
                if p not in lib.PROVIDES:
                    r.err(where, f"invalid provides {p!r}")
            if len(set(prov)) != len(prov):
                r.err(where, "provides has duplicates")
        cb = m.get("compatible_brands")
        if cb is not None:
            if not isinstance(cb, list) or any(x not in brand_ids for x in cb):
                r.err(where, "compatible_brands invalid")
        cbo = m.get("compatible_boards")
        if cbo is not None:
            if not isinstance(cbo, list):
                r.err(where, "compatible_boards must be array or null")
            else:
                for x in cbo:
                    if x not in ids:
                        r.err(where, f"compatible_boards references unknown {x!r}")
                    else:
                        board = next(b for b in boards if b["id"] == x)
                        if m.get("connector") not in (board.get("ecosystem") or []):
                            r.err(where, f"board {x} lacks connector {m.get('connector')}")
        if not is_url(m.get("url_official")):
            r.err(where, "url_official must be https://")
        check_price(m.get("price"), where, r, today)
        check_sources(m.get("sources") or [], where, r, today, allowed=lib.PROVIDES + ["price"])
        for k in ("note_zh", "note_hant", "note_en"):
            if not isinstance(m.get(k), str) or not m[k].strip():
                r.err(where, f"{k} missing")
        # must match at least one board
        matches = [b for b in boards if lib.module_compatible(b, m)]
        if not matches:
            r.warn(where, "matches no board")
    if len(set(mids)) != len(mids):
        r.err("modules", "duplicate ids")
    if not 25 <= len(modules) <= 170:
        r.err("modules", f"expected 25-170 modules, got {len(modules)}")

    # scenarios
    for s in scenarios.get("scenarios", []):
        for k in ("id", "title_i18n", "description_i18n", "hint_i18n", "why_i18n", "prefer"):
            if k not in s:
                r.err("scenario " + s.get("id", "?"), f"missing {k}")
        for p in s.get("prefer", []):
            if ":" not in p:
                r.err("scenario " + s.get("id", "?"), f"prefer token malformed: {p!r}")

    # dataset metadata
    if boards_data.get("count") != len(boards):
        r.err("boards.json", f"count {boards_data.get('count')} != {len(boards)}")
    if not DATE_RE.match(boards_data.get("dataset_updated", "")):
        r.err("boards.json", "dataset_updated invalid")
    if boards_data.get("schema_version") != "1.2.0":
        r.err("boards.json", "schema_version should be 1.2.0")

    # output
    print(f"boards: {len(boards)} ({len(dev)} dev + {len(bare)} bare modules)")
    print(f"brands: {len(brands)}  modules: {len(modules)}  scenarios: {len(scenarios.get('scenarios', []))}")
    for w in r.warnings:
        print("WARN " + w)
    for e in r.errors:
        print("ERROR " + e)
    print(f"\n{len(r.errors)} error(s), {len(r.warnings)} warning(s)")

    if args.report:
        write_report(boards, modules, brands, r, today)
    return 1 if r.errors else 0


def write_report(boards, modules, brands, r, today):
    dev = [b for b in boards if b.get("type") != "module"]
    fields = [k for k in COVER_FIELDS if k != "price"]
    lines = ["# 数据质量报告", "", f"> 生成时间：{today.isoformat()}｜由 `python3 tools/validate.py --report` 生成", "",
             f"校验结果：**{len(r.errors)} error / {len(r.warnings)} warning**", "",
             "## 规模", "", "| 项 | 值 |", "|---|---|",
             f"| 开发板 | {len(dev)} |", f"| 裸模组 | {len(boards) - len(dev)} |",
             f"| 扩展模组 | {len(modules)} |", f"| 品牌 | {len(brands)} |", "",
             "## 字段缺失率", "", "| 字段 | 缺失 | 缺失率 |", "|---|---|---|"]
    for k in fields:
        miss = sum(1 for b in boards if b.get(k) is None)
        lines.append(f"| `{k}` | {miss}/{len(boards)} | {miss / len(boards) * 100:.0f}% |")
    lines += ["", "## 来源覆盖", "", "| 项 | 值 |", "|---|---|",
              f"| 每板来源数 ≥1 | {sum(1 for b in boards if b.get('sources'))}/{len(boards)} |",
              f"| 每板来源数 ≥2 | {sum(1 for b in boards if len(b.get('sources') or []) >= 2)}/{len(boards)} |",
              f"| 规格字段来源覆盖 | 100%（校验通过时） |", ""]
    lines += ["## 功能字段统计（板载）", "", "| 功能 | 板载数 | 仅模组可通 | 未标注 |", "|---|---|---|---|"]
    for k in lib.FEATURE_KEYS:
        on = mod = unk = 0
        for b in boards:
            st = lib.feature_state(b, k, modules)
            if st == 1:
                on += 1
            elif st == 2:
                mod += 1
            elif st == -1:
                unk += 1
        lines.append(f"| `{k}` | {on} | {mod} | {unk} |")
    prices = [b for b in boards if b.get("price")]
    stale = [b for b in prices if (today - datetime.date.fromisoformat(b["price"]["checked_at"])).days > 120]
    lines += ["", "## 价格", "", f"- 有参考价：{len(prices)}/{len(boards)}",
              f"- 超过 120 天待更新：{len(stale)}", "",
              "## 扩展模组", "", "| 项 | 值 |", "|---|---|",
              f"| 模组数 | {len(modules)} |",
              f"| 至少匹配一块板 | {sum(1 for m in modules if any(lib.module_compatible(b, m) for b in boards))}/{len(modules)} |", ""]
    lines += ["## 已知问题", ""]
    if r.errors or r.warnings:
        for e in r.errors:
            lines.append(f"- ERROR {e}")
        for w in r.warnings:
            lines.append(f"- WARN {w}")
    else:
        lines.append("- 无。")
    path = os.path.join(ROOT, "docs", "DATA-QUALITY.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote", path)


if __name__ == "__main__":
    sys.exit(main())

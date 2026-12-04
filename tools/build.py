#!/usr/bin/env python3
"""Generate the static ESP32 Board Finder site from data/."""
import argparse
import base64
import csv
import html
import io
import json
import os
import re
import shutil
import sys
import tempfile
import urllib.parse
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

ROOT = Path(lib.ROOT)
OUT = ROOT
TEMPLATES = ROOT / "templates"
LANGS = ["zh-Hans", "zh-Hant", "en"]
LANG_DIR = {"zh-Hans": "", "zh-Hant": "zh-hant/", "en": "en/"}
LANG_HTML = {"zh-Hans": "zh-Hans", "zh-Hant": "zh-Hant", "en": "en"}
LANG_CODE = {"zh-Hans": "简", "zh-Hant": "繁", "en": "EN"}
OG_LOCALE = {"zh-Hans": "zh_CN", "zh-Hant": "zh_TW", "en": "en_US"}

I18N = {lang: json.loads((ROOT / "assets/i18n" / f"{lang}.json").read_text(encoding="utf-8")) for lang in LANGS}
SITE = lib.load("site.json")
BRANDS = lib.load("brands.json")["brands"]
BRAND_BY = {b["id"]: b for b in BRANDS}
BOARDS = lib.load("boards.json")["boards"]
MODULES = lib.load("modules.json")["modules"]
BOARD_IMAGES = {x["id"]: x for x in (lib.load("board-images.json")["images"] if (ROOT / "data" / "board-images.json").exists() else [])}
MODULE_CATEGORIES = [
    ("display", ["display", "touch"]),
    ("camera", ["camera", "depth"]),
    ("wireless", ["wifi", "ble", "lora", "cellular", "gps"]),
    ("nfc", ["nfc"]),
    ("sensing", ["imu", "rtc", "environment_sensor", "light_sensor", "laser", "radar", "fingerprint", "ultrasonic"]),
    ("audio", ["mic", "speaker"]),
    ("storage", ["sd_card", "psram"]),
    ("industrial", ["rs232", "mbus"]),
    ("actuator", ["relay", "motor"]),
]
SCEN = lib.load("scenarios.json")

FEATURE_KEYS = lib.FEATURE_KEYS
GROUPS = lib.FEATURE_GROUPS
CARD_ICONS = lib.CARD_ICONS


def t(lang, key, **kw):
    if key.startswith("enum."):
        v = (I18N[lang].get("enum") or {}).get(key[5:])
        if isinstance(v, str):
            return v.format(**kw) if kw else v
    node = I18N[lang]
    for part in key.split("."):
        if not isinstance(node, dict) or part not in node:
            node = I18N["zh-Hans"]
            for p2 in key.split("."):
                node = node.get(p2, key) if isinstance(node, dict) else key
            break
        node = node[part]
    if not isinstance(node, str):
        node = key
    if kw:
        try:
            return node.format(**kw)
        except Exception:
            return node
    return node


def esc(s):
    return html.escape(str(s), quote=True)


def enum_label(lang, value):
    return t(lang, f"enum.{value}") if value not in (None, "") else t(lang, "common.no_data")


def type_label(lang, value):
    return t(lang, f"type.{value}") if value else t(lang, "common.no_data")


def status_label(lang, value):
    return t(lang, f"status.{value}") if value else t(lang, "common.no_data")


def feature_name(lang, key):
    return t(lang, f"features.{key}.name")


def price_text(b, lang, missing=None):
    p = b.get("price")
    if not p:
        return missing or t(lang, "card.no_price")
    cur = "¥" if p.get("currency", "CNY") == "CNY" else "$"
    lo, hi = p.get("min"), p.get("max")
    if lo == hi:
        return f"{cur}{lo}"
    return f"{cur}{lo}–{hi}"


def money(lang, n):
    return f"¥{n}"


def fmt_num(v, unit=""):
    if v is None:
        return None
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return f"{v}{unit}"


def bool_text(lang, v):
    if v is None:
        return t(lang, "common.no_data")
    return t(lang, "common.yes") if v else t(lang, "common.no")


def list_text(lang, arr, enum_prefix=None):
    if arr is None:
        return t(lang, "common.no_data")
    if not arr:
        return t(lang, "common.no")
    if enum_prefix:
        return "、".join(enum_label(lang, x) for x in arr) if lang != "en" else ", ".join(enum_label(lang, x) for x in arr)
    return ", ".join(arr)


def dims_text(d):
    if not d or all(d.get(k) is None for k in ("l", "w", "h")):
        return t("zh-Hans", "common.no_data")
    def f(x):
        if x is None:
            return "—"
        return str(int(x)) if isinstance(x, float) and x.is_integer() else str(x)
    return f"{f(d.get('l'))} × {f(d.get('w'))} × {f(d.get('h'))} mm"


def temp_text(lang, tval):
    if not tval or tval.get("min") is None or tval.get("max") is None:
        return t(lang, "common.no_data")
    return f"{tval['min']}–{tval['max']} °C"


def display_text(b, lang):
    d = b.get("display") or {}
    typ = d.get("type")
    if typ == "none":
        return t(lang, "common.no")
    if typ is None:
        return t(lang, "common.no_data")
    parts = [enum_label(lang, typ)]
    if d.get("size_in"):
        parts.append(f"{d['size_in']} {t(lang, 'unit.inch')}")
    if d.get("resolution"):
        parts.append(d["resolution"])
    if d.get("touch"):
        parts.append(t(lang, "features.touch.name"))
    return " · ".join(parts)


def board_title(b, lang):
    return b["name"]


def board_description(b, lang):
    ed = (b.get("editorial") or {}).get(lang) or (b.get("editorial") or {}).get("zh-Hans") or {}
    return ed.get("good", b["name"])


def canonical(path):
    return SITE["url"] + path


def page_path(path, lang):
    """path is a site-root-relative path with trailing slash, e.g. 'about/' or ''."""
    return LANG_DIR[lang] + path


def root_prefix(path):
    depth = len([p for p in path.split("/") if p])
    return "./" if depth == 0 else "../" * depth


def hreflang_block(path):
    out = []
    for lang in LANGS:
        p = page_path(path, lang)
        out.append(f'<link rel="alternate" hreflang="{LANG_HTML[lang]}" href="{esc(canonical(p))}">')
    out.append(f'<link rel="alternate" hreflang="x-default" href="{esc(canonical(page_path(path, "zh-Hans")))}">')
    return "\n".join(out)


def lang_links(path, lang):
    cur_root = root_prefix(page_path(path, lang))
    out = []
    for l in LANGS:
        p = page_path(path, l)
        active = ' class="active"' if l == lang else ""
        out.append(f'<a href="{cur_root}{esc(p)}"{active} hreflang="{LANG_HTML[l]}" lang="{LANG_HTML[l]}">{esc(t(l, "common.language"))}<span class="mono">{LANG_CODE[l]}</span></a>')
    return "\n".join(out)


# ---------- icons ----------
ICONS = {
    "display": '<rect x="3" y="4.5" width="18" height="12" rx="1.5"/><path d="M9 20h6M12 16.5V20"/>',
    "touch": '<path d="M9 11.5V6a1.8 1.8 0 0 1 3.6 0v5"/><path d="M12.6 11V9.2a1.8 1.8 0 0 1 3.6 0v6.3a4.8 4.8 0 0 1-4.8 4.8h-.7a4.2 4.2 0 0 1-3.2-1.5l-3-3.7a1.7 1.7 0 0 1 2.6-2.1l2 1.9"/>',
    "camera": '<path d="M4 8h3l1.4-2.5h7.2L17 8h3v10H4z"/><circle cx="12" cy="13" r="3.3"/>',
    "buttons2": '<circle cx="8" cy="12" r="3.2"/><circle cx="16" cy="12" r="3.2"/>',
    "wifi": '<path d="M2.5 8.5a14 14 0 0 1 19 0"/><path d="M5.5 12a9.5 9.5 0 0 1 13 0"/><path d="M8.7 15.4a5 5 0 0 1 6.6 0"/><circle cx="12" cy="19" r=".9"/>',
    "ble": '<path d="M7 7l10 10-5 4V3l5 4L7 17"/>',
    "thread": '<path d="M12 3l7.5 4.3v9.4L12 21l-7.5-4.3V7.3z"/><circle cx="12" cy="12" r="2.2"/>',
    "lora": '<path d="M12 21V9"/><path d="M8.5 5.5a5 5 0 0 1 7 0"/><path d="M5.5 2.5a9 9 0 0 1 13 0"/><circle cx="12" cy="9" r="1.2"/>',
    "ethernet": '<rect x="5" y="3" width="14" height="8" rx="1.5"/><path d="M9 11v4h6v-4M12 15v6M9.5 6.5v1M12 6.5v1M14.5 6.5v1"/>',
    "imu": '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 3v9M4 7.5l8 4.5 8-4.5"/>',
    "rtc": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5.5l3.5 2"/>',
    "env": '<path d="M10 13.5V5a2 2 0 0 1 4 0v8.5a4 4 0 1 1-4 0z"/><path d="M12 9v6"/>',
    "light": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M19.1 4.9l-1.4 1.4M6.3 17.7l-1.4 1.4"/>',
    "mic": '<rect x="9" y="2.5" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3.5M8.5 21.5h7"/>',
    "speaker": '<path d="M4 9.5v5h3.5L12 18V6L7.5 9.5z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11"/>',
    "sd": '<path d="M6 3h8l4 4v14H6z"/><path d="M9 3v6h6V3"/><path d="M9.5 15h5"/>',
    "psram": '<rect x="6" y="6" width="12" height="12" rx="1.5"/><path d="M9 2.5v3.5M12 2.5v3.5M15 2.5v3.5M9 18v3.5M12 18v3.5M15 18v3.5M2.5 9H6M2.5 12H6M2.5 15H6M18 9h3.5M18 12h3.5M18 15h3.5"/>',
    "can": '<path d="M4 7h4M16 7h4M4 17h4M16 17h4"/><rect x="8" y="4.5" width="8" height="5" rx="1"/><rect x="8" y="14.5" width="8" height="5" rx="1"/><path d="M7 9.5v5M17 9.5v5"/>',
    "rs485": '<path d="M3 8h12l-3-3M21 16H9l3 3"/><circle cx="5" cy="8" r="1.4"/><circle cx="19" cy="16" r="1.4"/>',
    "usb_native": '<circle cx="12" cy="4" r="1.6"/><path d="M12 5.6V20M12 9l-4 3M12 12l4-3"/><rect x="9.5" y="17" width="5" height="4" rx="1"/>',
    "grove": '<rect x="3" y="7" width="18" height="10" rx="2"/><circle cx="7.5" cy="12" r="1"/><circle cx="11" cy="12" r="1"/><circle cx="14.5" cy="12" r="1"/><circle cx="18" cy="12" r="1"/>',
    "headers": '<path d="M4 8h16M4 16h16"/><path d="M7 5v6M12 5v6M17 5v6M7 13v6M12 13v6M17 13v6"/>',
    "battery": '<rect x="3" y="7" width="16" height="10" rx="2"/><path d="M21 10v4M6 10v4"/>',
    "charger": '<rect x="2.5" y="7" width="15" height="10" rx="2"/><path d="M20 10v4M13.5 8.5l-3 4h2.5l-1.5 3.5"/>',
    "usbc": '<rect x="3" y="7" width="18" height="10" rx="5"/><path d="M8 12h8"/>',
    "widevin": '<path d="M13 2L4 14h6l-1 8 9-12h-6z"/>',
    "search": '<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/>',
    "theme": '<circle cx="12" cy="12" r="7"/><path d="M12 5a7 7 0 0 0 0 14z" fill="currentColor" stroke="none"/>',
    "compare": '<path d="M4 7h6M4 17h6M14 7h6M14 17h6"/><path d="M8 4v6M16 14v6"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "external": '<path d="M14 4h6v6M20 4l-8 8"/><path d="M18 14v6H4V6h6"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "chevron": '<path d="M6 9l6 6 6-6"/>',
    "check": '<path d="M5 12l5 5L20 6"/>',
}


def sprite():
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" class="icon-sprite" aria-hidden="true" focusable="false">']
    for key, inner in ICONS.items():
        parts.append(f'<symbol id="i-{key}" viewBox="0 0 24 24">{inner}</symbol>')
    parts.append("</svg>")
    return "\n".join(parts)


def icon(key, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{key}"/></svg>'


def render(name, ctx):
    src = (TEMPLATES / name).read_text(encoding="utf-8")
    lang = ctx.get("lang", "zh-Hans")

    def rep(m):
        key = m.group(1)
        if key.startswith("t."):
            return esc(t(lang, key[2:]))
        val = ctx.get(key, "")
        return str(val)
    return re.sub(r"\{\{([a-zA-Z0-9_.\-]+)\}\}", rep, src)


# ---------- shared bits ----------
def tag_label(lang, tag):
    return t(lang, f"enum.{tag}")


def state_word(lang, state):
    return t(lang, {1: "a11y.onboard", 2: "a11y.module", 0: "a11y.none", -1: "a11y.unknown"}[state])


def feature_aria(lang, key, state):
    return t(lang, "a11y.feature_state", feature=feature_name(lang, key), state=state_word(lang, state))


def card_html(b, lang, modules=MODULES, root="./"):
    states = lib.feature_states(b, modules)
    ed = (b.get("editorial") or {}).get(lang) or {}
    href = root + lib.board_url(b, lang)
    title = b["name"]
    brand = BRAND_BY[b["brand_id"]]
    brand_name = brand["name_zh"] if lang != "en" and brand.get("name_zh") else brand["name"]
    if lang == "zh-Hant" and brand.get("name_hant"):
        brand_name = brand["name_hant"]
    price = price_text(b, lang)
    flash = b.get("flash_mb")
    psram = b.get("psram_mb")
    if psram is None:
        psram_s = t(lang, "card.psram_unknown")
    elif psram == 0:
        psram_s = t(lang, "card.psram_none")
    else:
        psram_s = f"{psram} MB"
    mem = f"{flash} MB" if flash is not None else "—"
    soc = enum_label(lang, b.get("soc"))
    data_f = "".join(str(states[k]) for k in FEATURE_KEYS)
    icons = []
    for k in CARD_ICONS:
        st = states.get(k, -1)
        cls = {1: "on", 2: "mod", 0: "off", -1: "unknown"}[st]
        aria = feature_name(lang, k) + " " + state_word(lang, st)
        icons.append(
            f'<button class="fbtn {cls}" data-f="{k}" aria-label="{esc(aria)}">'
            f'<svg class=icon aria-hidden=true><use href=#i-{k}></use></svg></button>'
        )
    return f'''<article class="card" data-id="{b['id']}" data-f="{data_f}">
  <div class="card-media"></div>
  <div class="card-top">
    <a class="card-brand" href="{root}{lib.brand_url(b['brand_id'], lang)}">{esc(brand_name)}</a>
    <span class="pill status-{b.get('status')}">{esc(status_label(lang, b.get('status')))}</span>
  </div>
  <h3 class="card-title"><a href="{href}">{esc(title)}</a></h3>
  <p class="card-desc">{esc(ed.get('good', ''))}</p>
  <div class="ficons" role="group" aria-label="{esc(t(lang, 'board.features'))}">{''.join(icons)}</div>
  <p class="card-spec mono"><span>{esc(soc)}</span><span class="dot">·</span><span>{esc(mem)} / {esc(psram_s)}</span><span class="dot">·</span><span>{esc(price)}</span></p>
  <div class="card-foot">
    <button class="btn btn-small" type="button" data-compare-id="{b['id']}">{esc(t(lang, 'home.compare_add'))}</button>
    <a class="card-link" href="{href}">{esc(t(lang, 'home.detail'))} <span aria-hidden="true">→</span></a>
  </div>
</article>'''


def feature_chip(lang, key, count):
    name = feature_name(lang, key)
    return f'''<button type="button" class="chip" data-feature="{key}" aria-label="{esc(t(lang, 'a11y.facet', feature=name, count=count))}">
  <span class="chip-box" aria-hidden="true"></span>
  <span class="chip-label">{esc(name)}</span>
  <span class="chip-count" data-facet="{key}">{count}</span>
</button>'''


def group_html(lang, gid, keys):
    idx = str([g[0] for g in GROUPS].index(gid) + 1).zfill(2)
    chips = []
    for k in keys:
        cnt = sum(1 for b in BOARDS if lib.board_feature_onboard(b, k) is True)
        chips.append(feature_chip(lang, k, cnt))
    return f'''<div class="feature-group" data-group="{gid}">
  <div class="group-head"><span class="group-index mono">{idx}</span><h3>{esc(t(lang, 'groups.' + gid))}</h3></div>
  <div class="chips">{''.join(chips)}</div>
</div>'''


def more_panel(lang):
    brand_checks = "".join(
        f'<label class="check"><input type="checkbox" data-brand value="{b["id"]}"><span>{esc(b["name_zh"] if lang != "en" and b.get("name_zh") else b["name"])}</span></label>'
        for b in BRANDS
    )
    soc_checks = "".join(
        f'<label class="check"><input type="checkbox" data-soc value="{s}"><span>{esc(enum_label(lang, s))}</span></label>'
        for s in lib.SOCS
    )
    shape_checks = "".join(
        f'<label class="check"><input type="checkbox" data-shape value="{s}"><span>{esc(t(lang, "enum.shape_" + s))}</span></label>'
        for s in lib.DISPLAY_SHAPES
    )
    dtype_checks = "".join(
        f'<label class="check"><input type="checkbox" data-dtype value="{s}"><span>{esc(t(lang, "enum." + s))}</span></label>'
        for s in lib.DISPLAY_TYPES if s != "none"
    )
    scenario_opts = f'<option value="">{esc(t(lang, "more.any_scenario"))}</option>' + "".join(
        f'<option value="{esc(s["id"])}">{esc(t(lang, s["title_i18n"]))}</option>'
        for s in SCEN.get("scenarios", [])
    )
    price_opts = "".join(f'<option value="{v}">{v and ("≤ ¥" + str(v)) or t(lang, "more.any_price")}</option>' for v in ["", "50", "150", "400", "800"])
    size_opts = "".join(f'<option value="{v}">{v and ("≤ " + str(v) + " mm") or t(lang, "more.any_size")}</option>' for v in ["", "30", "50", "80", "120"])
    return f'''<div class="more-grid">
  <fieldset><legend>{esc(t(lang, 'more.brand'))}</legend><div class="check-grid">{brand_checks}</div></fieldset>
  <fieldset><legend>{esc(t(lang, 'more.soc'))}</legend><div class="check-grid">{soc_checks}</div></fieldset>
  <fieldset><legend>{esc(t(lang, 'more.shape'))}</legend><div class="check-grid">{shape_checks}</div></fieldset>
  <fieldset><legend>{esc(t(lang, 'more.dtype'))}</legend><div class="check-grid">{dtype_checks}</div></fieldset>
  <fieldset><legend>{esc(t(lang, 'more.scenario'))}</legend><select data-scenario>{scenario_opts}</select><p class="field-hint">{esc(t(lang, 'more.scenario_hint'))}</p></fieldset>
  <fieldset><legend>{esc(t(lang, 'more.price'))}</legend><select data-price>{price_opts}</select></fieldset>
  <fieldset><legend>{esc(t(lang, 'more.size'))}</legend><select data-size>{size_opts}</select></fieldset>
  <fieldset><legend>{esc(t(lang, 'more.temp'))}</legend>
    <label class="check"><input type="checkbox" data-temp="industrial"><span>{esc(t(lang, 'more.temp_industrial'))}</span></label>
  </fieldset>
  <fieldset><legend>{esc(t(lang, 'more.status'))}</legend>
    <label class="check"><input type="checkbox" data-active-only><span>{esc(t(lang, 'more.only_active'))}</span></label>
    <label class="check"><input type="checkbox" data-include-modules><span>{esc(t(lang, 'more.include_modules'))}</span></label>
  </fieldset>
  <fieldset><legend>{esc(t(lang, 'home.strict'))}</legend>
    <label class="check"><input type="checkbox" data-strict><span>{esc(t(lang, 'home.strict_hint'))}</span></label>
  </fieldset>
</div>'''


def sort_options(lang):
    order = [("recommended", "sort.recommended"), ("price_asc", "sort.price_asc"), ("price_desc", "sort.price_desc"),
             ("features", "sort.features"), ("gpio", "sort.gpio"), ("flash", "sort.flash"),
             ("year", "sort.year"), ("brand", "sort.brand")]
    return "".join(f'<option value="{k}">{esc(t(lang, label))}</option>' for k, label in order)


# ---------- page builders ----------
def base_ctx(lang, path, page, title, description, content, jsonld=""):
    root = root_prefix(page_path(path, lang))
    brand_mark = '<svg viewBox="0 0 32 32" aria-hidden="true"><rect x="7" y="7" width="18" height="18" rx="2"/><path d="M16 3v4M16 25v4M3 16h4M25 16h4"/><path d="M12 12h8v8h-8z"/></svg>'
    return {
        "lang": lang, "root": root, "page": page, "title": title, "description": description,
        "canonical": canonical(page_path(path, lang)),
        "hreflang": hreflang_block(path),
        "og_title": title, "og_desc": description, "og_locale": OG_LOCALE[lang],
        "jsonld": jsonld, "content": content,
        "site_name": SITE["name"][lang], "site_sub": "BOARD FINDER",
        "brand_mark": brand_mark, "icon_theme": icon("theme"),
        "icon_search": icon("search"),
        "lang_code": LANG_CODE[lang], "lang_links": lang_links(path, lang),
        "home_active": ' class="active" aria-current="page"' if page == "home" else "",
        "about_active": ' class="active" aria-current="page"' if page == "about" else "",
        "compare_active": ' class="active" aria-current="page"' if page == "compare" else "",
        "modules_active": ' class="active" aria-current="page"' if page == "modules" else "",
        "repo": SITE["repo"], "issues": SITE["issues"], "email": SITE["email"],
        "dataset_updated": SITE["dataset_updated"],
        "sprite": sprite(),
        "thumb_css": (f'<link rel="stylesheet" href="{root}assets/board-thumbs.css">' if page in ("home", "brand") else ""),
    }


def module_categories(m):
    cats = [cid for cid, keys in MODULE_CATEGORIES if any(p in keys for p in m["provides"])]
    return cats or ["storage"]


def module_brand_name(lang, mid):
    b = BRAND_BY.get(mid) or {}
    if lang == "en":
        return b.get("name", mid)
    if lang == "zh-Hant":
        return b.get("name_hant") or b.get("name_zh") or b.get("name", mid)
    return b.get("name_zh") or b.get("name", mid)


def module_compat_text(lang, m):
    cbo = m.get("compatible_boards")
    if cbo:
        names = []
        for bid in cbo:
            b = next((x for x in BOARDS if x["id"] == bid), None)
            names.append(b["name"] if b else bid)
        return " / ".join(names)
    cb = m.get("compatible_brands")
    if cb:
        return " / ".join(module_brand_name(lang, x) for x in cb)
    return t(lang, "modules.any_board")


def module_card_html(lang, m, root):
    cid = " ".join(module_categories(m))
    brand = module_brand_name(lang, m["brand_id"])
    prov = " · ".join(feature_name(lang, lib.PROVIDE_TO_FEATURE.get(p, p)) for p in m["provides"])
    conn = enum_label(lang, m["connector"])
    note = m.get("note_" + {"zh-Hans": "zh", "zh-Hant": "hant", "en": "en"}[lang]) or m.get("note_zh") or ""
    price = price_text(m, lang, t(lang, "common.no_price"))
    q = normalize(" ".join([m["name"], brand, prov, conn]))
    return f'''<article class="module-tile" data-module-card data-cat="{cid}" data-provides="{esc(' '.join(m['provides']))}" data-connector="{esc(m['connector'])}" data-brand="{esc(m['brand_id'])}" data-q="{esc(q)}">
  <div class="module-top"><span class="module-brand">{esc(brand)}</span><span class="module-conn mono">{esc(conn)}</span></div>
  <h3>{esc(m['name'])}</h3>
  <p class="module-provides"><span class="mono">{esc(t(lang, 'modules.provides'))}</span> {esc(prov)}</p>
  <p class="module-note">{esc(note)}</p>
  <p class="module-compat"><span class="mono">{esc(t(lang, 'modules.compatible'))}</span> {esc(module_compat_text(lang, m))}</p>
  <div class="module-foot"><span class="mono">{esc(price)}</span><a href="{esc(m['url_official'])}" rel="noopener">{esc(t(lang, 'modules.official'))} ↗</a></div>
</article>'''


def module_cat_chips(lang):
    out = [f'''<button class="chip" type="button" data-module-cat="" aria-pressed="true"><span class="chip-box" aria-hidden="true"></span><span class="chip-label">{esc(t(lang, 'modules.cat_all'))}</span><span class="chip-count">{len(MODULES)}</span></button>''']
    for cid, keys in MODULE_CATEGORIES:
        n = sum(1 for m in MODULES if cid in module_categories(m))
        label = t(lang, "modules.cat_" + cid)
        out.append(f'''<button class="chip" type="button" data-module-cat="{cid}" aria-pressed="false"><span class="chip-box" aria-hidden="true"></span><span class="chip-label">{esc(label)}</span><span class="chip-count">{n}</span></button>''')
    return "".join(out)


def module_selects(lang):
    conns = sorted({m["connector"] for m in MODULES})
    brands = sorted({m["brand_id"] for m in MODULES}, key=lambda x: module_brand_name(lang, x))
    conn_opts = f'<option value="">{esc(t(lang, "modules.all_connectors"))}</option>' + "".join(
        f'<option value="{esc(c)}">{esc(enum_label(lang, c))}</option>' for c in conns)
    brand_opts = f'<option value="">{esc(t(lang, "modules.all_brands"))}</option>' + "".join(
        f'<option value="{esc(x)}">{esc(module_brand_name(lang, x))}</option>' for x in brands)
    return conn_opts, brand_opts


def page_modules(lang):
    path = "modules/"
    root = root_prefix(page_path(path, lang))
    cards = "".join(module_card_html(lang, m, root) for m in MODULES)
    conn_opts, brand_opts = module_selects(lang)
    content = render("modules.html", {
        "lang": lang, "root": root, "icon_search": icon("search"),
        "module_count": len(MODULES), "cards": cards,
        "cat_chips": module_cat_chips(lang),
        "connector_options": conn_opts, "brand_options": brand_opts,
    })
    title = f"{t(lang, 'modules.title')} — {SITE['name'][lang]}"
    ctx = base_ctx(lang, path, "modules", title, t(lang, "modules.lede"), content)
    return render("base.html", ctx)


def page_home(lang):
    path = ""
    boards = BOARDS
    groups = "".join(group_html(lang, gid, keys) for gid, keys in GROUPS)
    home_root = root_prefix(page_path("", lang))
    cards = "".join(card_html(b, lang, root=home_root) for b in boards)
    idx = build_index(lang)
    content = render("home.html", {
        "lang": lang, "root": home_root,
        "groups": groups, "more_panel": more_panel(lang), "sort_options": sort_options(lang),
        "cards": cards, "index_json": json.dumps(idx, ensure_ascii=False, separators=(",", ":")),
        "board_count": len(boards), "dev_count": sum(1 for b in boards if b["type"] != "module"),
        "brand_count": len(BRANDS), "module_count": len(MODULES),
        "updated_line": t(lang, "home.updated", date=SITE["dataset_updated"]),
        "count_line": t(lang, "home.count_line", shown=len(boards), total=len(boards)),
    })
    title = f"{SITE['name'][lang]} — {SITE['tagline'][lang]}"
    desc = SITE["description"][lang]
    ctx = base_ctx(lang, path, "home", title, desc, content)
    ctx["title"] = title
    return render("base.html", ctx)


def normalize(s):
    s = s.lower()
    return re.sub(r"[\s\-_/]+", "", s)


def pack_states(states):
    """Pack 0/1/2 states two bits each into base64; keeps the inline index small."""
    data = bytearray()
    acc = 0
    nbits = 0
    for v in states:
        acc = (acc << 2) | v
        nbits += 2
        if nbits == 8:
            data.append(acc)
            acc = 0
            nbits = 0
    if nbits:
        data.append(acc << (8 - nbits))
    return base64.b64encode(bytes(data)).decode("ascii")


def build_index(lang):
    out = []
    for b in BOARDS:
        brand = BRAND_BY[b["brand_id"]]
        search = " ".join([
            b["name"], b.get("name_zh") or "", brand["name"],
            brand.get("name_zh") if lang == "zh-Hans" else (brand.get("name_hant") if lang == "zh-Hant" else brand["name"]),
            b.get("soc") or "", type_label(lang, b["type"]),
            " ".join(feature_name(lang, k) for k in FEATURE_KEYS if lib.feature_state(b, k, MODULES) in (1, 2)),
            " ".join(tag_label(lang, x) for x in (b.get("tags") or [])),
            " ".join(enum_label(lang, x) for x in (b.get("ecosystem") or [])),
            enum_label(lang, "shape_" + (b.get("display") or {}).get("shape")) if (b.get("display") or {}).get("shape") else "",
        ])
        states = []
        for k in FEATURE_KEYS:
            v = lib.board_feature_onboard(b, k)
            states.append(1 if v is True else (0 if v is False else 2))
        on = pack_states(states)
        modkeys = sorted(lib.module_keys_for_board(b, MODULES) & set(FEATURE_KEYS))
        tval = b.get("operating_temp_c")
        out.append({
            "id": b["id"], "n": b["name"], "b": b["brand_id"],
            "s": b.get("soc"), "t": b["type"], "st": b["status"],
            "p": lib.price_of(b), "f": b.get("flash_mb"), "r": b.get("psram_mb"),
            "g": b.get("gpio"), "z": lib.longest_edge(b), "y": b.get("released_year"),
            "on": on, "m": modkeys, "sh": (b.get("display") or {}).get("shape"),
            "dt": (b.get("display") or {}).get("type") if (b.get("display") or {}).get("type") not in (None, "none") else None,
            "temp": [tval["min"], tval["max"]] if tval and tval.get("min") is not None else None,
            "d": 1 if b.get("url_docs") else 0,
            "q": normalize(search),
        })
    return {"lang": lang, "keys": FEATURE_KEYS, "boards": out, "total": len(out),
            "brands": {b["id"]: (b["name_zh"] if lang != "en" and b.get("name_zh") else b["name"]) for b in BRANDS},
            "scenarios": SCEN.get("scenarios", [])}


def spec_value(lang, b, field):
    if field == "brand":
        br = BRAND_BY[b["brand_id"]]
        return br["name_zh"] if lang != "en" and br.get("name_zh") else br["name"]
    if field == "type":
        return type_label(lang, b.get("type"))
    if field == "status":
        return status_label(lang, b.get("status"))
    if field == "data_status":
        return t(lang, "board.complete" if b.get("data_status") == "complete" else "board.partial")
    if field == "price":
        return price_text(b, lang, t(lang, "common.no_data"))
    if field == "soc":
        return enum_label(lang, b.get("soc"))
    if field == "released_year":
        return str(b["released_year"]) if b.get("released_year") else t(lang, "common.no_data")
    if field == "cores":
        return str(b["cores"]) if b.get("cores") is not None else t(lang, "common.no_data")
    if field == "clock_mhz":
        return f"{b['clock_mhz']} MHz" if b.get("clock_mhz") is not None else t(lang, "common.no_data")
    if field in ("flash_mb", "psram_mb"):
        v = b.get(field)
        return f"{v} MB" if v is not None else t(lang, "common.no_data")
    if field == "wifi":
        return list_text(lang, b.get("wifi"))
    if field == "ble":
        return b["ble"] if b.get("ble") else t(lang, "common.no")
    if field in ("thread", "zigbee", "lora", "ethernet", "usb_native", "battery_charger", "usb_pd", "solar",
                 "dac", "can", "rs485", "sd_card", "camera", "i2s", "mic", "speaker", "rtc",
                 "environment_sensor", "light_sensor", "gps", "nfc", "ir", "haptic", "poe", "mounting_holes"):
        if field == "thread":
            return bool_text(lang, bool(b.get("thread") or b.get("zigbee")))
        return bool_text(lang, b.get(field))
    if field == "lora_band":
        return b["lora_band"] if b.get("lora_band") else t(lang, "common.no")
    if field == "usb_ports":
        return str(b["usb_ports"]) if b.get("usb_ports") is not None else t(lang, "common.no_data")
    if field == "usb_types":
        return list_text(lang, b.get("usb_types"), enum_prefix=True)
    if field == "usb_bridge":
        return b["usb_bridge"] if b.get("usb_bridge") else t(lang, "common.no")
    if field == "battery_connector":
        return enum_label(lang, b.get("battery_connector"))
    if field == "vin_range":
        return b.get("vin_range") or t(lang, "common.no_data")
    if field == "gpio":
        return str(b["gpio"]) if b.get("gpio") is not None else t(lang, "common.no_data")
    if field in ("adc_channels", "touch_pads", "i2c", "spi", "uart", "buttons"):
        return str(b[field]) if b.get(field) is not None else t(lang, "common.no_data")
    if field == "display_shape":
        d = b.get("display") or {}
        if b.get("type") == "module":
            return t(lang, "common.not_applicable")
        return t(lang, "enum.shape_" + d["shape"]) if d.get("shape") else t(lang, "common.no_data")
    if field == "display_type":
        d = b.get("display") or {}
        if b.get("type") == "module":
            return t(lang, "common.not_applicable")
        return enum_label(lang, d.get("type")) if d.get("type") else t(lang, "common.no_data")
    if field == "display_size":
        d = b.get("display") or {}
        return f"{d['size_in']} {t(lang, 'unit.inch')}" if d.get("size_in") else (t(lang, "common.not_applicable") if b.get("type") == "module" else t(lang, "common.no_data"))
    if field == "display_res":
        d = b.get("display") or {}
        return d["resolution"] if d.get("resolution") else (t(lang, "common.not_applicable") if b.get("type") == "module" else t(lang, "common.no_data"))
    if field == "display_touch":
        d = b.get("display") or {}
        if b.get("type") == "module":
            return t(lang, "common.not_applicable")
        return bool_text(lang, d.get("touch"))
    if field == "display_if":
        d = b.get("display") or {}
        return enum_label(lang, d.get("interface")) if d.get("interface") else (t(lang, "common.not_applicable") if b.get("type") == "module" else t(lang, "common.no_data"))
    if field == "audio_codec":
        return b["audio_codec"] if b.get("audio_codec") else t(lang, "common.no")
    if field == "imu":
        v = b.get("imu")
        if v is None:
            return t(lang, "common.no_data")
        return t(lang, "common.no") if v == "none" else enum_label(lang, v)
    if field == "dimensions":
        return dims_text(b.get("dimensions_mm"))
    if field == "antenna":
        return enum_label(lang, b.get("antenna"))
    if field == "operating_temp":
        return temp_text(lang, b.get("operating_temp_c"))
    if field == "ecosystem":
        return list_text(lang, b.get("ecosystem"), enum_prefix=True)
    if field == "tags":
        tags = b.get("tags") or []
        if not tags:
            return t(lang, "common.no")
        return ("、".join(tag_label(lang, x) for x in tags)) if lang != "en" else ", ".join(tag_label(lang, x) for x in tags)
    return t(lang, "common.no_data")


SPEC_GROUPS = [
    ("identity", ["brand", "type", "status", "released_year", "price", "data_status"]),
    ("chip", ["soc", "cores", "clock_mhz", "flash_mb", "psram_mb"]),
    ("wireless", ["wifi", "ble", "thread", "zigbee", "lora", "lora_band", "ethernet"]),
    ("usb", ["usb_ports", "usb_types", "usb_native", "usb_bridge"]),
    ("power", ["battery_connector", "battery_charger", "vin_range", "usb_pd", "solar", "poe"]),
    ("io", ["gpio", "adc_channels", "dac", "touch_pads", "i2c", "spi", "uart", "can", "rs485", "sd_card", "camera", "i2s"]),
    ("display", ["display_type", "display_shape", "display_size", "display_res", "display_touch", "display_if"]),
    ("sensor", ["imu", "rtc", "environment_sensor", "light_sensor", "gps", "nfc", "ir", "haptic"]),
    ("audio", ["mic", "speaker", "audio_codec"]),
    ("physical", ["dimensions", "antenna", "operating_temp", "mounting_holes"]),
    ("ecosystem", ["ecosystem", "tags"]),
]


def key_facts(lang, b):
    rows = []
    def row(label, value):
        rows.append(f'<div><dt>{esc(label)}</dt><dd>{esc(value)}</dd></div>')
    row(enum_label(lang, b.get("soc")), f"{b.get('flash_mb') if b.get('flash_mb') is not None else '—'} MB Flash / {b.get('psram_mb') if b.get('psram_mb') else '0'} MB PSRAM")
    d = b.get("display") or {}
    if d.get("type") not in (None, "none"):
        row(t(lang, "board.field.display_type"), display_text(b, lang))
    row(t(lang, "board.field.battery_connector"), enum_label(lang, b.get("battery_connector")))
    row(t(lang, "board.field.usb_types"), list_text(lang, b.get("usb_types"), enum_prefix=True))
    row(t(lang, "board.field.dimensions"), dims_text(b.get("dimensions_mm")))
    row(t(lang, "common.price"), price_text(b, lang, t(lang, "common.no_data")))
    return "".join(rows)


def feature_detail(lang, b, key):
    d = b.get("display") or {}
    if key == "display":
        return display_text(b, lang)
    if key == "touch":
        return f"{d.get('size_in')} {t(lang, 'unit.inch')} {t(lang, 'features.touch.name')}" if d.get("size_in") else t(lang, "features.touch.desc")
    if key == "camera":
        return t(lang, "features.camera.desc")
    if key == "buttons2":
        return t(lang, "unit.user_buttons", n=b.get("buttons"))
    if key == "wifi":
        return " / ".join(b.get("wifi") or []) or t(lang, "common.no")
    if key == "ble":
        return f"{t(lang, 'features.ble.name')} {b.get('ble')}" if b.get("ble") else t(lang, "common.no")
    if key == "thread":
        parts = []
        if b.get("thread"):
            parts.append("Thread")
        if b.get("zigbee"):
            parts.append("Zigbee")
        return " · ".join(parts)
    if key == "lora":
        return f"LoRa {b.get('lora_band')}" if b.get("lora_band") else "LoRa"
    if key == "ethernet":
        return t(lang, "board.field.ethernet")
    if key == "imu":
        return enum_label(lang, b.get("imu")) if b.get("imu") not in (None, "none") else t(lang, "common.no")
    if key == "rtc":
        return t(lang, "features.rtc.desc")
    if key == "env":
        return t(lang, "features.env.desc")
    if key == "light":
        return t(lang, "features.light.desc")
    if key == "mic":
        return t(lang, "features.mic.desc")
    if key == "speaker":
        return t(lang, "features.speaker.desc")
    if key == "sd":
        return t(lang, "features.sd.desc")
    if key == "psram":
        return f"{b.get('psram_mb')} MB"
    if key == "can":
        return t(lang, "features.can.desc")
    if key == "rs485":
        return t(lang, "features.rs485.desc")
    if key == "usb_native":
        return t(lang, "unit.usb_direct") if b.get("usb_native") else t(lang, "common.no")
    if key == "grove":
        eco = [x for x in (b.get("ecosystem") or []) if x in ("grove", "qwiic", "stemma")]
        return " · ".join(enum_label(lang, x) for x in eco)
    if key == "headers":
        return t(lang, "features.headers.desc")
    if key == "battery":
        return enum_label(lang, b.get("battery_connector"))
    if key == "charger":
        return t(lang, "features.charger.desc")
    if key == "usbc":
        return "USB-C"
    if key == "widevin":
        return b.get("vin_range") or t(lang, "common.no_data")
    return ""


def module_priority(b, m):
    missing = [lib.PROVIDE_TO_FEATURE.get(k, k) for k in m["provides"] if lib.provide_onboard(b, k) is not True]
    order = ["display", "touch", "camera", "imu", "environment_sensor", "mic", "speaker", "sd_card",
             "lora", "gps", "nfc", "ir", "haptic", "rtc", "psram", "can", "rs485", "ethernet"]
    score = min([order.index(k) if k in order else 99 for k in missing] or [99])
    return (score, len(missing), m["name"])


def module_cards(lang, b):
    mods = lib.modules_for_board(b, MODULES)
    mods = [m for m in mods if any(lib.provide_onboard(b, k) is not True for k in m["provides"])]
    mods.sort(key=lambda m: module_priority(b, m))
    mods = mods[:3]
    if not mods:
        return f'<p class="module-empty">{esc(t(lang, "board.modules_none"))}</p>'
    out = []
    for m in mods:
        prov = " · ".join(feature_name(lang, lib.PROVIDE_TO_FEATURE.get(k, k)) for k in m["provides"])
        price = price_text(m, lang, t(lang, "common.no_price"))
        note = m.get("note_" + {"zh-Hans": "zh", "zh-Hant": "hant", "en": "en"}[lang]) or m.get("note_zh") or ""
        out.append(f'''<article class="module-card">
  <div class="module-top"><span class="module-badge">{esc(t(lang, 'board.module_need'))}</span><span class="mono">{esc(enum_label(lang, m['connector']))}</span></div>
  <h3>{esc(m['name'])}</h3>
  <p class="module-provides">{esc(prov)}</p>
  <p class="module-note">{esc(note)}</p>
  <div class="module-foot"><span class="mono">{esc(price)}</span><a href="{esc(m['url_official'])}" rel="noopener">{esc(t(lang, 'board.module_buy'))} ↗</a></div>
</article>''')
    return "".join(out)


def spec_groups_html(lang, b):
    out = []
    for gid, fields in SPEC_GROUPS:
        rows = []
        for f in fields:
            val = spec_value(lang, b, f)
            label = t(lang, f"board.field.{f}")
            rows.append(f'<tr><th scope="row">{esc(label)}</th><td>{esc(val)}</td></tr>')
        out.append(f'''<section class="spec-group"><h3>{esc(t(lang, 'board.spec_group.' + gid))}</h3><table class="spec-table"><tbody>{''.join(rows)}</tbody></table></section>''')
    return "".join(out)


def source_items(lang, b):
    out = []
    for s in b.get("sources") or []:
        sep = ", " if lang == "en" else "、"
        covers = sep.join(spec_label(lang, c) for c in s.get("covers") or [])
        out.append(f'''<li>
  <div class="source-main"><a href="{esc(s['url'])}" rel="noopener">{esc(s['url'])} ↗</a><span class="pill">{esc(t(lang, 'source.' + s['type']))}</span></div>
  <div class="source-meta"><span class="mono">{esc(t(lang, 'board.source_checked', date=s['checked_at']))}</span><span>{esc(t(lang, 'board.source_covers'))}: {esc(covers)}</span></div>
</li>''')
    return "".join(out)


def spec_label(lang, c):
    key = {
        "display": "board.field.display_type", "dimensions_mm": "board.field.dimensions",
        "operating_temp_c": "board.field.operating_temp", "price": "common.price",
        "mounting_holes": "board.field.mounting_holes", "environment_sensor": "board.field.environment_sensor",
        "light_sensor": "board.field.light_sensor", "battery_connector": "board.field.battery_connector",
        "battery_charger": "board.field.battery_charger", "usb_native": "board.field.usb_native",
        "usb_types": "board.field.usb_types", "usb_ports": "board.field.usb_ports",
        "usb_bridge": "board.field.usb_bridge", "vin_range": "board.field.vin_range",
        "operating_temp": "board.field.operating_temp", "dimensions": "board.field.dimensions",
        "audio_codec": "board.field.audio_codec", "environment_sensor": "board.field.environment_sensor",
        "sd_card": "board.field.sd_card", "lora_band": "board.field.lora_band",
        "usb_pd": "board.field.usb_pd", "adc_channels": "board.field.adc_channels",
        "touch_pads": "board.field.touch_pads", "mounting_holes": "board.field.mounting_holes",
    }.get(c, "board.field." + c)
    return t(lang, key)


def page_board(b, lang):
    raw = f"boards/{b['id']}/"
    path = page_path(raw, lang)
    root = root_prefix(path)
    brand = BRAND_BY[b["brand_id"]]
    brand_name = brand["name_zh"] if lang != "en" and brand.get("name_zh") else brand["name"]
    if lang == "zh-Hant" and brand.get("name_hant"):
        brand_name = brand["name_hant"]
    ed = (b.get("editorial") or {}).get(lang) or {}
    states = lib.feature_states(b, MODULES)
    onboard = [k for k in FEATURE_KEYS if states[k] == 1]
    fcards = []
    for k in onboard:
        fcards.append(f'''<div class="function-card">
  <span class="function-icon on">{icon(k)}</span>
  <div><h3>{esc(feature_name(lang, k))}</h3><p>{esc(feature_detail(lang, b, k))}</p></div>
</div>''')
    if not fcards:
        fcards.append(f'<p class="function-empty">{esc(t(lang, "board.features_none"))}</p>')
    others = [k for k in FEATURE_KEYS if states[k] == 0]
    unknown = [k for k in FEATURE_KEYS if states[k] == -1]
    if others:
        fcards.append(f'''<div class="function-card muted"><span class="function-icon off">{icon("close")}</span><div><h3>{esc(t(lang, "state.none"))}</h3><p>{esc("、".join(feature_name(lang, k) for k in others))}</p></div></div>''')
    if unknown:
        fcards.append(f'''<div class="function-card muted"><span class="function-icon unknown">?</span><div><h3>{esc(t(lang, "state.unknown"))}</h3><p>{esc("、".join(feature_name(lang, k) for k in unknown))}</p></div></div>''')
    breadcrumb = f'<a href="{root}">{esc(t(lang, "board.breadcrumb_home"))}</a><span class="sep">/</span><span>{esc(t(lang, "board.breadcrumb_boards"))}</span><span class="sep">/</span><a href="{root}{lib.brand_url(b["brand_id"], lang)}">{esc(brand_name)}</a><span class="sep">/</span><span aria-current="page">{esc(b["name"])}</span>'
    related = [x for x in BOARDS if x.get("soc") == b.get("soc") and x["id"] != b["id"]]
    related.sort(key=lambda x: (0 if x["status"] == "active" else 1, x["name"]))
    related = related[:3]
    if not related:
        related = [x for x in BOARDS if x["brand_id"] == b["brand_id"] and x["id"] != b["id"]][:3]
    correction_url = SITE["issues"] + "&title=" + urllib.parse.quote(f"Data correction: {b['name']} ({b['id']})")
    content = render("board.html", {
        "lang": lang, "root": root, "breadcrumb": breadcrumb,
        "brand_url": f"{root}{lib.brand_url(b['brand_id'], lang)}", "brand_name": brand_name,
        "type_label": type_label(lang, b.get("type")), "soc_label": enum_label(lang, b.get("soc")),
        "name": esc(b["name"]), "editorial_good": esc(ed.get("good", "")),
        "status": b.get("status"), "status_label": esc(status_label(lang, b.get("status"))),
        "price_text": esc(price_text(b, lang, t(lang, "common.no_price"))),
        "dataset_updated": esc(SITE["dataset_updated"]),
        "id": b["id"], "url_official": esc(b["url_official"]),
        "docs_link": f'<a class="btn btn-quiet" href="{esc(b["url_docs"])}" rel="noopener">{esc(t(lang, "board.docs"))} ↗</a>' if b.get("url_docs") else "",
        "key_facts": key_facts(lang, b),
        "feature_cards": "".join(fcards),
        "module_cards": module_cards(lang, b),
        "board_image": f'{root}assets/img/boards/{b["id"]}.webp',
        "image_alt": t(lang, "board.image_alt", name=b["name"]),
        "image_source": (BOARD_IMAGES.get(b["id"]) or {}).get("source_page") or b.get("url_official"),
        "image_source_label": urllib.parse.urlparse((BOARD_IMAGES.get(b["id"]) or {}).get("source_page") or b.get("url_official")).netloc,
        "partial_note": f'<p class="footnote">{esc(t(lang, "board.specs_partial"))}</p>' if b.get("data_status") == "partial" else "",
        "spec_groups": spec_groups_html(lang, b),
        "editorial_good": esc(ed.get("good", "")), "editorial_bad": esc(ed.get("bad", "")),
        "editorial_note": esc(ed.get("note", "")),
        "source_items": source_items(lang, b), "correction_url": esc(correction_url),
        "related_cards": "".join(card_html(x, lang, root=root) for x in related),
    })
    title = f"{b['name']} — {brand_name} | {SITE['name'][lang]}"
    desc = ed.get("good", "") + " " + ed.get("bad", "")
    desc = (desc[:150] + "…") if len(desc) > 150 else desc
    jsonld = ""
    if b.get("price"):
        p = b["price"]
        jsonld = json.dumps({
            "@context": "https://schema.org", "@type": "Product",
            "name": b["name"], "brand": {"@type": "Brand", "name": brand["name"]},
            "description": ed.get("good", ""), "url": canonical(path),
            "offers": {"@type": "AggregateOffer", "priceCurrency": p["currency"], "lowPrice": p["min"], "highPrice": p["max"]},
        }, ensure_ascii=False)
        jsonld = f'<script type="application/ld+json">{jsonld}</script>'
    ctx = base_ctx(lang, raw, "board", title, desc, content, jsonld)
    return render("base.html", ctx)


def page_brand(brand, lang):
    raw = f"brands/{brand['id']}/"
    path = page_path(raw, lang)
    root = root_prefix(path)
    own = [b for b in BOARDS if b["brand_id"] == brand["id"]]
    own.sort(key=lambda b: (0 if b["status"] == "active" else 1, b["name"]))
    name = brand["name_zh"] if lang != "en" and brand.get("name_zh") else brand["name"]
    if lang == "zh-Hant" and brand.get("name_hant"):
        name = brand["name_hant"]
    intro = brand["intro"][lang]
    breadcrumb = f'<a href="{root}">{esc(t(lang, "board.breadcrumb_home"))}</a><span class="sep">/</span><span aria-current="page">{esc(name)}</span>'
    content = render("brand.html", {
        "lang": lang, "root": root, "breadcrumb": breadcrumb,
        "brand_name": esc(name), "initial": esc(name[:1]), "color": brand["color"],
        "founded": esc(str(brand["founded"])), "hq": esc(brand["hq"][lang]),
        "intro": esc(intro), "url": esc(brand["url"]), "count": len(own),
        "cards": "".join(card_html(b, lang, root=root) for b in own),
    })
    title = f"{name} — {SITE['name'][lang]}"
    desc = intro[:150]
    ctx = base_ctx(lang, raw, "brand", title, desc, content)
    return render("base.html", ctx)


def page_compare(lang):
    path = "compare/"
    content = render("compare.html", {"lang": lang, "root": root_prefix(page_path(path, lang)), "empty": ""})
    ctx = base_ctx(lang, path, "compare", f"{t(lang, 'compare.title')} — {SITE['name'][lang]}", t(lang, "compare.lede"), content)
    return render("base.html", ctx)


def page_about(lang, csv_size="—"):
    path = "about/"
    counts = t(lang, "about.counts", boards=len(BOARDS), modules=sum(1 for b in BOARDS if b["type"] == "module"), exp=len(MODULES))
    content = render("about.html", {
        "lang": lang, "root": root_prefix(page_path(path, lang)),
        "boards_size": f"{os.path.getsize(ROOT / 'data/boards.json') / 1024:.0f} KB",
        "modules_size": f"{os.path.getsize(ROOT / 'data/modules.json') / 1024:.0f} KB",
        "csv_size": csv_size,
        "about_updated": t(lang, "about.updated", date=SITE["dataset_updated"]),
        "about_counts": counts,
        "about_correction": t(lang, "about.correction", email=SITE["email"]),
    })
    # simple token substitution for counts inside about.s1 sentence via about.counts
    content = content.replace(esc(t(lang, "about.counts")), esc(counts))
    ctx = base_ctx(lang, path, "about", f"{t(lang, 'about.title')} — {SITE['name'][lang]}", t(lang, "about.lede"), content)
    return render("base.html", ctx)


def page_404():
    lang = "zh-Hans"
    path = "404.html"
    content = render("404.html", {"lang": lang, "root": "./", "icon_search": icon("search")})
    ctx = base_ctx(lang, "", "404", f"404 — {SITE['name'][lang]}", t(lang, "four04.lede"), content)
    ctx["canonical"] = SITE["url"] + "404.html"
    return render("base.html", ctx)


# ---------- outputs ----------
def sitemap():
    urls = [""]
    for b in BOARDS:
        urls.append(f"boards/{b['id']}/")
    for br in BRANDS:
        urls.append(f"brands/{br['id']}/")
    urls += ["compare/", "modules/", "about/"]
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u in urls:
        for lang in LANGS:
            loc = canonical(page_path(u, lang))
            out.append("<url>")
            out.append(f"<loc>{esc(loc)}</loc>")
            out.append(f"<lastmod>{SITE['dataset_updated']}</lastmod>")
            for l2 in LANGS:
                out.append(f'<xhtml:link rel="alternate" hreflang="{LANG_HTML[l2]}" href="{esc(canonical(page_path(u, l2)))}"/>')
            out.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{esc(canonical(page_path(u, "zh-Hans")))}"/>')
            out.append("</url>")
    out.append("</urlset>")
    return "\n".join(out) + "\n"


def csv_text():
    base_cols = ["id", "brand_id", "name", "name_zh", "type", "status", "released_year", "soc", "cores",
                 "clock_mhz", "flash_mb", "psram_mb", "wifi", "ble", "thread", "zigbee", "lora", "lora_band",
                 "ethernet", "usb_ports", "usb_types", "usb_native", "usb_bridge", "battery_connector",
                 "battery_charger", "vin_range", "usb_pd", "solar", "gpio", "adc_channels", "dac", "touch_pads",
                 "i2c", "spi", "uart", "can", "rs485", "sd_card", "camera", "i2s", "display_type", "display_size_in",
                 "display_resolution", "display_touch", "display_interface", "mic", "speaker", "audio_codec",
                 "imu", "rtc", "environment_sensor", "light_sensor", "gps", "nfc", "ir", "haptic", "buttons",
                 "dim_l", "dim_w", "dim_h", "antenna", "operating_temp_min", "operating_temp_max",
                 "mounting_holes", "ecosystem", "tags", "price_min", "price_max", "price_currency",
                 "price_channel", "price_checked_at", "url_official", "url_docs", "data_status"]
    feat_cols = [f"f_{k}" for k in FEATURE_KEYS]
    cols = base_cols + feat_cols
    labels = ["ID", "品牌", "型号", "中文名", "类型", "状态", "发布年份", "芯片", "核心数", "主频 MHz", "Flash MB",
              "PSRAM MB", "Wi-Fi", "蓝牙", "Thread", "Zigbee", "LoRa", "LoRa 频段", "以太网", "USB 口", "USB 类型",
              "原生 USB", "USB 桥片", "电池接口", "板载充电", "输入电压", "USB PD", "太阳能", "GPIO", "ADC",
              "DAC", "触摸通道", "I2C", "SPI", "UART", "CAN", "RS485", "SD 卡", "摄像头", "I2S", "屏幕类型",
              "屏幕尺寸", "分辨率", "触摸", "屏幕接口", "麦克风", "喇叭", "音频编解码", "IMU", "RTC", "温湿度气压",
              "光照", "GPS", "NFC", "红外", "振动马达", "按键", "长 mm", "宽 mm", "高 mm", "天线", "工作温度下限",
              "工作温度上限", "安装孔", "生态连接器", "标签", "价格下限", "价格上限", "币种", "渠道", "价格核对日期",
              "官方页面", "官方文档", "数据状态"] + [f"功能 {feature_name('zh-Hans', k)}" for k in FEATURE_KEYS]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(cols)
    w.writerow(labels)
    for b in BOARDS:
        d = b.get("display") or {}
        p = b.get("price") or {}
        temp = b.get("operating_temp_c") or {}
        vals = [b.get("id"), b.get("brand_id"), b.get("name"), b.get("name_zh"), b.get("type"), b.get("status"),
                b.get("released_year"), b.get("soc"), b.get("cores"), b.get("clock_mhz"), b.get("flash_mb"),
                b.get("psram_mb"), ";".join(b.get("wifi") or []), b.get("ble"), b.get("thread"), b.get("zigbee"),
                b.get("lora"), b.get("lora_band"), b.get("ethernet"), b.get("usb_ports"), ";".join(b.get("usb_types") or []),
                b.get("usb_native"), b.get("usb_bridge"), b.get("battery_connector"), b.get("battery_charger"),
                b.get("vin_range"), b.get("usb_pd"), b.get("solar"), b.get("gpio"), b.get("adc_channels"),
                b.get("dac"), b.get("touch_pads"), b.get("i2c"), b.get("spi"), b.get("uart"), b.get("can"),
                b.get("rs485"), b.get("sd_card"), b.get("camera"), b.get("i2s"), d.get("type"), d.get("size_in"),
                d.get("resolution"), d.get("touch"), d.get("interface"), b.get("mic"), b.get("speaker"),
                b.get("audio_codec"), b.get("imu"), b.get("rtc"), b.get("environment_sensor"), b.get("light_sensor"),
                b.get("gps"), b.get("nfc"), b.get("ir"), b.get("haptic"), b.get("buttons"),
                (b.get("dimensions_mm") or {}).get("l"), (b.get("dimensions_mm") or {}).get("w"),
                (b.get("dimensions_mm") or {}).get("h"), b.get("antenna"), temp.get("min"), temp.get("max"),
                b.get("mounting_holes"), ";".join(b.get("ecosystem") or []), ";".join(b.get("tags") or []),
                p.get("min"), p.get("max"), p.get("currency"), p.get("channel"), p.get("checked_at"),
                b.get("url_official"), b.get("url_docs"), b.get("data_status")]
        vals += [lib.feature_state(b, k, MODULES) for k in FEATURE_KEYS]
        w.writerow(["" if v is None else v for v in vals])
    return "\ufeff" + buf.getvalue()


def build(outdir: Path):
    outdir.mkdir(parents=True, exist_ok=True)
    files = {}
    csv_data = csv_text()
    csv_size = f"{len(csv_data.encode('utf-8')) / 1024:.0f} KB"
    for lang in LANGS:
        files[page_path("", lang) + "index.html"] = page_home(lang)
    for b in BOARDS:
        for lang in LANGS:
            files[lib.board_url(b, lang) + "index.html"] = page_board(b, lang)
    for br in BRANDS:
        for lang in LANGS:
            files[lib.brand_url(br["id"], lang) + "index.html"] = page_brand(br, lang)
    for lang in LANGS:
        files[page_path("compare/", lang) + "index.html"] = page_compare(lang)
        files[page_path("modules/", lang) + "index.html"] = page_modules(lang)
        files[page_path("about/", lang) + "index.html"] = page_about(lang, csv_size)
    files["404.html"] = page_404()
    files["sitemap.xml"] = sitemap()
    files["robots.txt"] = f"User-agent: *\nAllow: /\nSitemap: {SITE['url']}sitemap.xml\n"
    files["data/boards.csv"] = csv_data
    for rel, content in files.items():
        p = outdir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8", newline="")
    for extra in [".nojekyll"]:
        (outdir / extra).write_text("", encoding="utf-8")
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="verify that a rebuild is byte-identical")
    args = ap.parse_args()
    if args.check:
        with tempfile.TemporaryDirectory() as tmp:
            files = build(Path(tmp))
            bad = []
            for rel in files:
                cur = ROOT / rel
                if not cur.exists():
                    bad.append(rel + " (missing)")
                    continue
                if cur.read_bytes() != (Path(tmp) / rel).read_bytes():
                    bad.append(rel)
            if bad:
                print("build is not reproducible; differs:", bad[:10], f"({len(bad)} files)")
                return 1
            print(f"build OK: {len(files)} files are byte-identical")
            return 0
    files = build(ROOT)
    print(f"built {len(files)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())

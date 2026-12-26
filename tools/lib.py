"""Shared data helpers for build.py and validate.py."""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")

BRANDS = ["espressif", "m5stack", "seeed", "lilygo", "dfrobot", "adafruit",
          "waveshare", "sparkfun", "weact", "heltec", "unexpected-maker", "elecrow",
          "folotoy"]
SOCS = ["esp32", "esp32-s2", "esp32-s3", "esp32-c3", "esp32-c5", "esp32-c6", "esp32-c61", "esp32-h2", "esp32-p4", "esp32-s31"]
TYPES = ["devkit", "module", "kit", "enclosed"]
STATUSES = ["active", "legacy", "discontinued"]
USB_TYPES = ["usb-c", "micro-usb", "usb-a"]
BATTERY_CONNECTORS = ["jst-ph2.0", "jst-sh1.0", "jst-gh1.25", "mx1.25", "solder-pads", "none"]
ANTENNAS = ["pcb", "ipex", "ceramic", "none"]
DISPLAY_TYPES = ["none", "oled", "tft", "eink", "lcd"]
DISPLAY_INTERFACES = ["spi", "i2c", "rgb", "mipi", "parallel", "qspi"]
DISPLAY_SHAPES = ["rect", "square", "circle"]
ECOSYSTEM = ["grove", "qwiic", "stemma", "xiao", "m5bus", "featherwing", "crowtail",
             "gravity", "headers-soldered", "breadboard"]
TAGS = ["beginner-friendly", "docs-complete", "interface-rich", "best-value", "compact",
        "industrial", "display-builtin", "battery-ready", "lora-builtin", "native-usb",
        "dual-usb", "ecosystem-rich", "audio-ready", "camera-ready"]
SOURCE_TYPES = ["official-product", "official-doc", "official-store", "distributor"]
IMU_VALUES = ["none", "6-axis", "9-axis"]
CONNECTORS = ["m5bus", "grove", "qwiic", "stemma", "xiao", "featherwing", "crowtail", "gravity", "headers-soldered"]
COVER_LABEL_KEYS = {
    "display": "display_type", "dimensions_mm": "dimensions", "operating_temp_c": "operating_temp",
    "operating_temp": "operating_temp", "dimensions": "dimensions", "price": "__common_price__",
}

PROVIDES = ["display", "touch", "camera", "mic", "speaker", "sd_card", "imu", "rtc",
            "environment_sensor", "light_sensor", "gps", "nfc", "ir", "haptic", "lora",
            "ethernet", "can", "rs485", "psram", "laser", "radar", "fingerprint", "cellular",
            "rs232", "ultrasonic", "relay", "motor", "depth"]

FEATURE_GROUPS = [
    ("display", ["display", "touch", "camera", "buttons2", "haptic"]),
    ("wireless", ["wifi", "ble", "thread", "lora", "ethernet", "cellular", "gps", "nfc", "ir"]),
    ("sensing", ["imu", "rtc", "env", "light", "laser", "radar", "fingerprint"]),
    ("audio", ["mic", "speaker"]),
    ("storage", ["sd", "psram", "can", "rs485", "usb_native", "grove", "headers"]),
    ("power", ["battery", "charger", "usbc", "widevin", "poe"]),
]
FEATURE_KEYS = [k for _, ks in FEATURE_GROUPS for k in ks]

CARD_ICONS = ["display", "touch", "wifi", "ble", "imu", "sd", "gps", "camera", "mic", "speaker",
              "lora", "can", "ethernet", "battery", "usbc"]

PROVIDE_TO_FEATURE = {
    "display": "display", "touch": "touch", "camera": "camera", "mic": "mic", "speaker": "speaker",
    "sd_card": "sd", "imu": "imu", "rtc": "rtc", "environment_sensor": "env", "light_sensor": "light",
    "gps": "gps", "nfc": "nfc", "ir": "ir", "haptic": "haptic", "lora": "lora", "ethernet": "ethernet",
    "can": "can", "rs485": "rs485", "psram": "psram", "laser": "laser", "radar": "radar",
    "fingerprint": "fingerprint", "cellular": "cellular", "rs232": "rs232",
    "ultrasonic": "ultrasonic", "relay": "relay", "motor": "motor", "depth": "depth",
}


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def board_feature_onboard(b, key):
    """True / False / None (unknown)."""
    d = b.get("display")
    if key == "display":
        if d is None:
            return None
        t = d.get("type")
        if t is None:
            return None
        return t != "none"
    if key == "touch":
        if d is None or d.get("touch") is None:
            return None
        return bool(d.get("touch"))
    if key == "camera":
        return b.get("camera")
    if key in ("gps", "nfc", "ir", "haptic"):
        return b.get(key)
    if key in ("laser", "radar", "fingerprint", "rs232", "ultrasonic", "relay", "motor", "depth"):
        return b.get(key, False)
    if key == "poe":
        return b.get("poe", False)
    if key == "cellular":
        return b.get("cellular", False)
    if key == "buttons2":
        n = b.get("buttons")
        return None if n is None else n >= 2
    if key == "wifi":
        w = b.get("wifi")
        return None if w is None else len(w) > 0
    if key == "ble":
        # Appendix A4: null means no BLE, so null is a definite "no".
        return b.get("ble") is not None
    if key == "thread":
        t, z = b.get("thread"), b.get("zigbee")
        if t is None and z is None:
            return None
        return bool(t) or bool(z)
    if key == "lora":
        return b.get("lora")
    if key == "ethernet":
        return b.get("ethernet")
    if key == "imu":
        v = b.get("imu")
        return None if v is None else v in ("6-axis", "9-axis")
    if key == "rtc":
        return b.get("rtc")
    if key == "env":
        return b.get("environment_sensor")
    if key == "light":
        return b.get("light_sensor")
    if key == "mic":
        return b.get("mic")
    if key == "speaker":
        return b.get("speaker")
    if key == "sd":
        return b.get("sd_card")
    if key == "psram":
        v = b.get("psram_mb")
        return None if v is None else v >= 2
    if key == "can":
        return b.get("can")
    if key == "rs485":
        return b.get("rs485")
    if key == "usb_native":
        return b.get("usb_native")
    if key == "grove":
        e = b.get("ecosystem")
        if e is None:
            return None
        return any(x in e for x in ("grove", "qwiic", "stemma"))
    if key == "headers":
        e = b.get("ecosystem")
        if e is None:
            return None
        return "headers-soldered" in e
    if key == "battery":
        v = b.get("battery_connector")
        if v is None:
            return None
        return v != "none"
    if key == "charger":
        return b.get("battery_charger")
    if key == "usbc":
        u = b.get("usb_types")
        if u is None:
            return None
        return "usb-c" in u
    if key == "widevin":
        v = b.get("vin_range")
        if v is None:
            return None
        if "–" in v or "-" in v:
            nums = [int(x) for x in __import__("re").findall(r"\d+", v)]
            return bool(nums) and max(nums) >= 9
        n = __import__("re").findall(r"\d+", v)
        return bool(n) and int(n[0]) >= 9
    raise KeyError(key)


def provide_onboard(b, provide):
    if provide in ("gps", "nfc", "ir", "haptic"):
        return b.get(provide)
    k = PROVIDE_TO_FEATURE.get(provide, provide)
    return board_feature_onboard(b, k)


def module_compatible(b, m, modules=None):
    if m["connector"] not in (b.get("ecosystem") or []):
        return False
    cb = m.get("compatible_brands")
    if cb is not None and b["brand_id"] not in cb:
        return False
    cbo = m.get("compatible_boards")
    if cbo is not None and b["id"] not in cbo:
        return False
    return True


def modules_for_board(b, modules):
    return [m for m in modules if module_compatible(b, m)]


def feature_state(b, key, modules):
    """1 on-board, 2 module only, 0 no, -1 unknown."""
    on = board_feature_onboard(b, key)
    if on is True:
        return 1
    mods = [m for m in modules if any(PROVIDE_TO_FEATURE.get(p) == key for p in m["provides"]) and module_compatible(b, m)]
    if mods:
        return 2
    if on is None:
        return -1
    return 0


def feature_states(b, modules):
    return {k: feature_state(b, k, modules) for k in FEATURE_KEYS}


def module_keys_for_board(b, modules):
    keys = set()
    for m in modules:
        if module_compatible(b, m):
            keys.update(PROVIDE_TO_FEATURE.get(p, p) for p in m["provides"])
    return keys


def onboard_count(b):
    n = 0
    for k in FEATURE_KEYS:
        if board_feature_onboard(b, k) is True:
            n += 1
    return n


def price_of(b):
    p = b.get("price")
    if not p:
        return None
    return p.get("min")


def longest_edge(b):
    d = b.get("dimensions_mm") or {}
    vals = [d.get("l"), d.get("w"), d.get("h")]
    vals = [v for v in vals if isinstance(v, (int, float))]
    return max(vals) if vals else None


def board_url(b, lang):
    prefix = "" if lang == "zh-Hans" else ("en/" if lang == "en" else "zh-hant/")
    return f"{prefix}boards/{b['id']}/"


def brand_url(brand_id, lang):
    prefix = "" if lang == "zh-Hans" else ("en/" if lang == "en" else "zh-hant/")
    return f"{prefix}brands/{brand_id}/"


def page_url(path, lang):
    """path like '' / 'about/' / 'compare/'."""
    if lang == "zh-Hans":
        return path
    return ("en/" if lang == "en" else "zh-hant/") + path


def brand_by_id(brands, bid):
    for b in brands:
        if b["id"] == bid:
            return b
    return None

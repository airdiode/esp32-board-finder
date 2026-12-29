# 新品巡检 · 2026-12-29

> 每周巡检（定时任务）：检查 13 家厂商在线目录，发现新品后入库。
> 基线：批次 86（2026-12-26，362 条板卡 / 351 款开发板 / 13 品牌）。

## 结果

**新增并入库 5 款**：4 款 Waveshare + 1 款 M5Stack。

| 型号 | 依据 | 主控 / 要点 |
|---|---|---|
| Waveshare ESP32-C5-Touch-AMOLED-1.8 | 新 slug，lastmod 2026-12-29 | ESP32-C5HR8 · 16MB Flash / 8MB PSRAM · 1.8" 368×448 AMOLED 触摸 · QMI8658 · RTC · ES8311 · TF · MX1.25 |
| Waveshare ESP32-P4-WIFI6-Touch-LCD-3.5 | 新 slug，lastmod 2026-12-28 | ESP32-P4 + ESP32-C6 协处理器（Wi-Fi 6）· 16MB / 32MB · 3.5" 320×480 触摸 · OV5647 摄像头 · ES8311 · AXP2101 |
| Waveshare ESP32-S3-LCD-2.8 | 新 slug，lastmod 2026-12-28 | ESP32-S3 · 16MB / 8MB · 2.8" 240×320（带/不带触控版本）· QMI8658 · RTC · SD · 喇叭 · MX1.25 |
| Waveshare ESP32-S3-Touch-AMOLED-2.16 | 新 slug，lastmod 2026-12-29 | ESP32-S3 · 16MB / 8MB · 2.16" 480×480 AMOLED 触摸 · QMI8658 · RTC · ES8311+ES7210 双麦 |
| M5Stack M5Stamp ESP32P4X Module | Shopify created_at 2026-12-25 | ESP32-P4NRW32X 400MHz 双核 · 16MB / 32MB · 44 GPIO · MIPI DSI/CSI · RMII，无板载 Wi-Fi（需 Stamp-AddOn C6）· USD 12.95 |

- 4 款 Waveshare 的价格没有抓到（官网商店页价格是 JS 加载的），`price: null` → `data_status: partial`。
- `M5Stamp ESP32P4X Module` 的 SoC 仍按现有约定记 `esp32-p4`（现有 `m5stack-corep4x` 同）；`name`/note 里写明 P4X / ESP32-P4NRW32X。`wifi: []`、`ble: null`（需另配 C6 子板）。
- 新增 5 张 1000×750 WebP + board-images.json / board-thumbs.css 规则。
- 计数：板卡 362 → **367**（开发板 351 → **356**），产物 1143 → **1158**，首页 494 → **500 KB**（gzip 41.6 → 42.1），≥2 来源 344/367，缺价 38 → 42。

## 各家结果（只读）

| 厂商 | 入口 | 结果 |
|---|---|---|
| Waveshare | `docs.waveshare.net/sitemap.xml`（4,313 URL） | lastmod ≥12-26 的 40 个 slug 中 16 个 ESP32；其中 4 个不在 catalog / boards（上表）；其余 12 个是既有型号的文档更新 |
| M5Stack | `shop.m5stack.com/products.json` ×3（703 条） | created_at ≥12-26 为 0；12-25 新增 2 条：**M5Stamp ESP32P4X Module**（入库）和 M5Stack Audio Module (ES8388) V1.1（模组改版，不单列） |
| DFRobot | `dfrobot.com/new-products.html` | 同 12-22 的 4 条 FireBeetle C5 N16R8，均已入库；无新 |
| Heltec | `heltec.org/products` ×7（84 个 slug，上次 83） | 无日期证据，未确认新品 |
| Adafruit | 搜索页 ×22（217 个 pid，上次 216） | +1 个 pid，无日期证据，未确认 |
| SparkFun | `catalogsearch/result/?q=ESP32` ×4（96 条） | 未见新 ESP32 板 |
| Unexpected Maker | `/shop/category/all`（54 个链接） | 同上次，无新 |
| WeAct | GitHub repos ×2（112 个） | 最新 created 仍是 2026-12-01 的 ESP32S31-A（已入库），无新 |
| Espressif | `espressif.com/en/products/devkits` | devkit 列表同上次，无新 |
| Elecrow | `elecrow.com/wiki/`（542 链接，上次 541） | +1 链接，未确认 |
| LilyGO | `wiki.lilygo.cc/products/` | 未见新 ESP32 型号（Shopify 依旧限流） |
| Seeed XIAO | `seeedstudio.com/.../xiao` | 仍是 JS 页面（157 KB 包壳），本轮未确认 |
| FoloToy | GitHub org repos + folotoy.com sitemap | 新仓库 `aipassport-maxbot` 是玩法/表情动画（非硬件）；无新板 |

## 上轮未解决 / 下次

- Seeed XIAO：用浏览器/API 才能拿到列表。
- Waveshare 两个 docs 403 页面（3.5B1、13.3E67）仍待核。
- Waveshare 新 4 款 + P4X 的官方价格需要后续补（本次价格 JS 渲染，没抓到）。

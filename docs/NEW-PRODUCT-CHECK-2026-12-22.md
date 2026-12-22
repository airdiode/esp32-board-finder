# 新品巡检 · 2026-12-22

> 巡检人：自动化一轮（只读，**未改数据**）。
> 基线：本仓库 335 条板卡（批次 83，2026-12-05）；`libraries/` 快照日期 2026-12-05。
> 方法：把 12 家厂商的**在线目录**重新抓一遍，和 12-05 的本地快照 / `data/boards.json` 做集合差；能用「创建时间 / 文档 lastmod」的优先用它判定新旧。

## 一句话结论

- **能确认 12-05 之后新增的**：Waveshare 6 款、M5Stack 9 条（2 个新型号 + 7 个改版/套装）。
- **之前就存在但本轮第一次发现、库里还没有的**：ESP32-S31 家族（7 块板：Waveshare 2、UM 1、WeAct 1、乐鑫 3）、Elecrow 2 款、DFRobot 4 款 FireBeetle C5 变体、UM Smart 6 Port USB Hub、乐鑫若干 DevKit（含 ESP32-P4X / H4 / H21 / C61 这些现行 `SOCS` 里都没有的家族）。
- **没有新品**：Heltec（新品 0）、LilyGO（只多了 T-Display-CM0，是 Linux 板，**不入库**）、SparkFun（0）、Adafruit 搜索页 7 条新增里只有 ESP-Mosaico 是 ESP32 产品，其余是屏幕/传感器/线材（不入库）。
- **未确认**：Seeed XIAO —— 站点 403 / JS 渲染，本轮没拿到完整清单。

---

## 1. Waveshare（有日期证据）

来源 `https://docs.waveshare.net/sitemap.xml`（4,267 URL / 739 个 slug，快照 574 个）。新 slug 168 个，其中含 ESP32 的 25 个（多数是教程/分类页），**产品页 6 个，lastmod 都晚于 12-05**：

| 型号（文档 slug） | lastmod |
|---|---|
| `ESP32-S31-Zero` | 2026-12-09 |
| `ESP32-S3-Touch-RLCD-4.2C` | 2026-12-17 |
| `ESP32-C5-Touch-LCD-1.54` | 2026-12-18 |
| `ESP32-C5-Touch-LCD-2.73` | 2026-12-21 |
| `ESP32-C6-Touch-LCD-2.73` | 2026-12-21 |
| `ESP32-P4-WIFI6-DB-POE-ETH` | 2026-12-21 |

文档地址：`https://docs.waveshare.net/<slug>/`。

另有 3 个相关：

- `ESP32-S31-Touch-LCD-4.3C`：lastmod 2026-11-30（**12-05 前就有**，快照漏了）。
- `ESP32-S3-Touch-LCD-3.5B1`、`ESP32-S3-ePaper-13.3E67`：sitemap 里存在、页面 403 无 lastmod，**新旧待确认**。
- 新家族索引页 `ESP32-S31`（`https://docs.waveshare.net/ESP32-S31/`）：双核 RISC-V 320 MHz、Wi-Fi 6、BT 5.4（LE+Classic）、802.15.4、512 KB SRAM、60 GPIO —— **`tools/lib.py` 的 `SOCS` 里没有 `esp32-s31`**，要收录得先扩枚举 + 三语标签。

## 2. M5Stack（有日期证据：Shopify `created_at`）

`shop.m5stack.com/products.json` 共 700 条；`created_at` 晚于 2026-12-05 的 **9 条**：

| created_at | 店名 | 判断 |
|---|---|---|
| 12-21 | M5Stack CoreS3 ESP32S3 IoT Development Kit V1B | 改版（V1B） |
| 12-18 | AtomS3R-CAM AI Chatbot Kit (8MB PSRAM) V1B | 改版 |
| 12-17 | M5StampC6 Module | **新型号** |
| 12-17 | M5StampC6 DIP Module with Pin Header | 同上带排针版 |
| 12-17 | ATOMS3R Dev Kit with 0.85-inch Screen (8MB PSRAM) V1 | 改版 |
| 12-14 | M5Stack CoreS3 Lite ESP32S3 IoT Dev Kit V1B | 改版 |
| 12-12 | AtomS3R AI Chatbot Kit (8MB PSRAM) V1B | 改版 |
| 12-11 | M5StampS3 Mini | **新型号** |
| 12-11 | StampS3 Mini DIP with Pin Header | 同上带排针版 |

链接：`https://shop.m5stack.com/products/<handle>`（handle 见本轮抓取的 /tmp 副本，或用上表标题搜店）。
注意：`docs.m5stack.com` 的 523 条快照里**没有** M5StampC6 / M5StampS3 Mini；`data/boards.json` 的 M5 开发板 30 条里也没有。快照里已有但没进 `boards.json` 的旧缺口仍包括 AtomS3R-AI Chatbot、AtomS3R-CAM AI Chatbot（`COVERAGE-GAPS` 已记）。

## 3. DFRobot

`https://www.dfrobot.com/new-products.html`（New Products 页，13 条，页面不给日期）里 4 条是 ESP32：

| SKU | 名称 | 链接 |
|---|---|---|
| DFR1289 | FireBeetle 2 ESP32-C5 (N16R8) IoT Development Board (16MB Flash, 8MB PSRAM) | /product-3184.html |
| DFR1291 | 同上 + IO Expansion Board 套装 | /product-3186.html |
| DFR1288 | FireBeetle 2 ESP32-C5-U (N16R8) | /product-3183.html |
| DFR1290 | 同上 + IO Expansion Board 套装 | /product-3185.html |

已收录的是 `DFRobot FireBeetle 2 ESP32-C5`、`FireBeetle 2 ESP32-C5-U (N4)` —— 这 4 条是 **N16R8 内存版本**（两条）+ 两个套装。
`category-184.html` 现在只 SSR 出 20 条 / 共 7 页（`searchProduct` 是 JS 调用的 POST API，没找到可直连的 base URL），所以**全量目录差集没做成**，只做了 New Products 页。

## 4. Unexpected Maker

站点从 `shop.html#!`（Ecwid 旧地址）迁到了 **`/shop`**（新站，54 个老 id → slug 的映射）。店页上挂 `NEW` 的 4 条：

- **`FeatherS31[D]`** — USD$27，SKU FS31D-01，`https://www.unexpectedmaker.com/shop/feathers31d`。ESP32-S31，16 MB Flash / 16 MB PSRAM，双天线，I²C 电量计、LiPo 充电、2× STEMMA QT、USB 2.0 HS OTG。**新型号**。
- **`Smart 6 Port USB Hub`** — USD$45，`/shop/smart-6-port-usb-hub`。快照 `products_data.json` 里没有（旧店地图里有 id 866426918）。
- `TinyC6[D]`、`TinyPICO[D]` 也挂 NEW，但 **`um-tinyc6-d` / `um-tinypico-d` 已在 `boards.json`**，只是快照里没它们。
- `TinyPICO Nano V4` 标 UPDATED（已收录 `um-tinypico-nano-v4`）。
- 新 id 映射里多出 15 个 id（含旧板 feathers2 / feathers3 / pros3 / tinys3 / tinypico … 和 shields、线材等配件）；`esp32-trinity`、`blizzards3` 两个 slug 的页面 404（不可购），先不记。

## 5. Elecrow

`https://www.elecrow.com/wiki/` 改成了 MkDocs 结构，可比的是 541 个 wiki 页面链接（快照 517）。新增的非教程条目：

- **CrowPanel Advance 7.0-HMI ESP32 AI Display**（DIS02170A，V1.0）— `ESP32_Display-7.0_inch(Advance_Series)wiki.html`
- **9inch Home Assistant Smart Control Panel，ESP32-P4，1024×600 IPS 触摸**（CrowPanel Advanced 9"，SKU DHA03009C）— `9inch_Smart_Home_Control_Panel_for_Home_Assistant.html`

页面没给发布日期；`COVERAGE-GAPS` 里本来就写着「CrowPanel Advance 2.4–7.0 待补」，说明 7.0 这款在 12-05 盘点时列过但没收。
其余新增是教程/服务页/nRF52840 的 ThinkNode-M1/M2（不是 ESP32）。

## 6. WeAct

`api.github.com/users/WeActStudio/repos`（112 个仓库，11 个 ESP 相关）：

- **`WeActStudio.ESP32S31-A`** — 仓库 **created 2026-12-01**（在 12-05 快照之前一点，快照没收）。ESP32-S31-WROOM-3 模组、双核 RISC-V 320 MHz、Wi-Fi 6 / BT 5.4 / 802.15.4、双 USB-C（Serial/JTAG + OTG HS）、4-bit SDIO microSD、RGB LED。`https://github.com/WeActStudio/WeActStudio.ESP32S31-A`
- `ESP32-C5-A`、`ESP32-C6-A`、`ESP32C3CoreBoard` 等只是 12 月有更新（push），**创建时间** 2022–2024，不算新品。

## 7. Espressif（官方 DevKit 页）

`https://www.espressif.com/en/products/devkits` 的 `data-pns` 共 45 个 DevKit，和 `boards.json` 的 Espressif 19 条（含裸模组）粗匹配后 **35 个没在库里**。其中值得注意的新家族 / 新型号：

- **ESP32-S31**：`ESP-Mosaico`、`ESP32-S31-Function-CoreBoard-1`、`ESP32-S31-Korvo-1`
- **ESP32-P4X**：`ESP32-P4X-Function-EV-Board`、`ESP32-P4X-EYE`、`ESP32-P4X-C5-Function-EV-Board`
- `ESP32-H4-DevKitC-1`、`ESP32-H21-DevKitM-1`、`ESP32-C61-DevKitC-1`、`ESP32-C5-DevKitC-1`、`ESP-SensairShuttle` …

这些**不是这一个月才上线**（ESP32-S31 2026-03-26 发布、7 月量产、ESP-Mosaico 8 月发布），属于**一直没收录的缺口**。`SOCS` 目前只有 esp32/s2/s3/c3/c5/c6/c61/h2/p4，没有 s31 / p4x / h4 / h21。
`ESP-Mosaico` 在 Adafruit 有卖：`https://www.adafruit.com/product/6576`，$89.95。

## 8. Adafruit / SparkFun / Heltec / LilyGO

- **Adafruit**：`/search?q=ESP32` 22 页共 216 个 pid，快照 209 → 新增 7 个：`6178`（1.28 圆 TFT）、`6354`（TPS61169 恒流升压）、`6407`（BMP581 温压）、`6556`/`6558`（4" 方形 MIPI DSI 屏 无/有触摸）、`6576`（**ESP-Mosaico**）、`6583`（w.FL 跳线）。**只有 6576 是 ESP32 板/套件，其余是配件，不录。**
- **SparkFun**：`catalogsearch/result/?q=ESP32` 4 页去重 91 个产品名，**全在 12-05 快照里，0 新**。
- **Heltec**：`heltec.org/products` 7 页共 83 个 `/project/<slug>`，**0 新**；比快照少 2 个（`ht-m2802`、`uart_programmer`，可能下架）。
- **LilyGO**：wiki 列表 76 个店把手的差集里只有 1 个新 —— **`t-display-cm0`**。翻它文档：LR20xx + Linux 的板（ESP32 字样 0 处），**非 ESP32，不入库**。LilyGO Shopify 的 `products.json` 被限流（429），未做店端差集。
- **Seeed**：`seeedstudio.com` 搜索/分类页返回 403（要浏览器头才能 200，但内容是 JS 渲染，拿不到商品列表）；sitemap 里 XIAO 相关只有 19 个 URL，反而比快照的 23 个 BUY URL 少，**不可比**。wiki 的 XIAO 专题页里没看到新的 ESP32 XIAO（有 XIAO STM32C5、EN04 ePaper 之类，不是 ESP32）。→ **本轮未确认，下次要用浏览器或他们的 API 补**。

---

## 下一批建议（如果要收录）

1. **先扩 `SOCS`**：`esp32-s31`（肯定要，Waveshare / UM / WeAct / 乐鑫 都有板）、`esp32-p4x`、`esp32-h4`、`esp32-h21` —— 还要补 i18n 标签，不然 `validate.py` 的枚举检查会报错。
2. 小批量可按「有日期证据」的先来：Waveshare 6 + M5Stack 9（其中 2 个新型号，7 个改版要判断合并到原记录还是新建）。
3. 再收 S31 这一波：Waveshare ESP32-S31-Zero / Touch-LCD-4.3C、UM FeatherS31[D]、WeAct ESP32-S31-A、乐鑫 ESP-Mosaico / CoreBoard-1 / Korvo-1。
4. DFRobot C5 N16R8 ×2（+2 套装）、Elecrow 2、UM Smart USB Hub。
5. 需要跟用户确认或下次再查的：Waveshare 那 2 个 403 页面、Seeed XIAO、LilyGO 店端（限流）、DFRobot 全量目录。

# 覆盖缺口与后续盘点

> 状态：**未完成“所有产品”**。当前是可运行的阶段性覆盖，不是厂商全量目录。  
> 数据日期：2026-12-05  
> 范围：ESP32 / ESP32-S3 板卡 + ESP32 可用的扩展模组/显示配件；不含 nRF52、RP2040、纯 Raspberry Pi HAT。
>
> 最近一轮在线巡检（2026-12-22，只看新品，未改数据）：见 [NEW-PRODUCT-CHECK-2026-12-22.md](NEW-PRODUCT-CHECK-2026-12-22.md)。

## 当前规模

- 367 条板卡 = 356 款开发板 + 11 款裸模组
- 141 件扩展模组
- 13 个品牌

| 品牌 | 开发板 | 模组 | 已知未收/待核对（示例，不是全部） |
|---|---:|---:|---|
| Espressif | 13 | 0 | 官方 DevKit 页仍有 32 个没在库里：ESP32-P4X ×3、ESP32-H4-DevKitC-1、ESP32-H21-DevKitM-1、ESP32-C61-DevKitC-1、ESP32-C5-DevKitC-1、ESP-SensairShuttle 等；**本地没有 espressif 目录**，来源是 espressif.com 官方 devkit 页 |
| M5Stack | 35 | 37 | 批次 84 补 M5StampC6、M5StampS3 Mini 与两款 AtomS3R AI Chatbot 套件；批次 87 补 M5Stamp ESP32P4X Module（ESP32-P4NRW32X，400MHz 双核）。余 AtomS3R Ext、Paper 系列其余、Core2 For AWS、部分 Unit/Module。5 个 V1B 改版属同型号硬件修订 |
| Seeed | 9 | 17 | XIAO 系列已收全 6 款 ESP32；Grove 显示/传感模组待补 |
| LilyGO | 92 | 0 | **ESP32 系列已全部收录**（115 款里非 ESP32 的 nRF/K210/SF32/STM32 型号不入库） |
| DFRobot | 20 | 7 | 批次 84 补 C5 / C5-U 的 N16R8 版（带 IO Expansion 的套装不单列）；余 Arduino Nano ESP32（品牌不在 12 个内）、DFR0654-F 带排针版；Romeo/Gravity 模组 |
| Adafruit | 28 | 25 | AIRLift 协处理器、PyPortal 等混合主控（不入库）；My Little Hacker（$0 停售） |
| Waveshare | 77 | 34 | 批次 84 补 7 款（S31 ×2、S3-Touch-RLCD-4.2C、C5 1.54 / 2.73、C6 2.73、P4-WIFI6-DB-POE-ETH）；批次 87 补 4 款（C5-Touch-AMOLED-1.8、P4-WIFI6-Touch-LCD-3.5、S3-LCD-2.8、S3-Touch-AMOLED-2.16）；仍有 ~25 款无参数表型号；2 个 docs 403 页面（3.5B1、13.3E67）待核；**50+ 款裸屏/OLED/e-Paper 模组**可进 modules.json |
| SparkFun | 14 | 18 | MicroMod ESP32、DataLogger IoT、ESP32 Thing 扩展板、RTK 系列（GNSS 整机，另行评估） |
| WeAct | 8 | 0 | 批次 84 补 ESP32-S31-A（GitHub 仓库 2026-12-01 创建）；其余已收；仓库里可能还有未进 Zephyr 的版本 |
| Heltec | 18 | 0 | RadioCore 载板/套件（RD01、RD-GA01/GB01、RDC1、RS-CP01）、Wireless Aggregator、HRI-4851L、ESP32-C3 开发板、HT-M01S 网关未收 |
| Unexpected Maker | 21 | 0 | 批次 84 补 FeatherS31[D] 与 Smart 6 Port USB Hub；余 RGB Touch Mini、Light Crystals Kit、Omni Controller、W.O.P.R.、RGB Laser & Galvo 等屏/套件 |
| Elecrow | 15 | 3 | 批次 84 补 CrowPanel Advance 7.0 与 9 吋 Home Assistant 屏；余 Advance 2.4–5.0、P4 系列 5/7/9/10.1、ThinkNode LoRa 五款、机械键盘 |
| FoloToy | 6 | 0 | 2026-12-26 新品牌首入：AI Passport（P-10）、AI Passport Motion（P-20，QMI8658A 六轴）、小葵 2.0、旅伴博博（Bobo F-801）、MagicBox M09 / M301；毛绒玩具（Momo / Kumma / Fofo / Cactus）、Alilo G6/F6 与 Mitu C1 改造板、八爪鱼标准/Mini/Ultra 套件未收（缺公开芯片规格或与 MagicBox 同源） |

## 来源目录对照（12 个目录 → 品牌）

| 目录 | 对应品牌 | 处理结果 |
|---|---|---|
| `adafruit_esp32_library` | Adafruit | 28 板 + 25 模组 |
| `dfrobot_catalog` | DFRobot | 18 板 + 7 模组 |
| `elecrow_catalog` | Elecrow | 13 板 + 3 模组 |
| `heltec_product_library` / `heltec_library` | Heltec | 14 板 |
| `lilygo_catalog` | LilyGO | 92 板（ESP32 系列全收） |
| `m5stack_product_library` | M5Stack | 30 板 + 37 模组 |
| `seeed_xiao_catalog` | Seeed | 9 板 + 17 模组 |
| `sparkfun_esp32_library` | SparkFun | 14 板 + 18 模组 |
| `um_library` | Unexpected Maker | 12 板 |
| `waveshare_catalog` | Waveshare | 66 板 + 34 模组 |
| `zephyr_catalog` | 交叉核对源（1215 条板级定义） | 反查缺口，补 5 款 Waveshare；其余 ESP32 板属 Olimex / Wemos / Kincony / Makerfabs 等**不在 13 个品牌内**，按范围规则不收 |
| `vendor` | —— | 是 pdfplumber / Pillow 等 Python 依赖，**不是品牌资料**，跳过 |
| `bookmark_cleanup` | —— | 浏览器书签（`bookmarks.tsv`），**不是品牌资料**，跳过 |

> 另有两个品牌的来源不在 `~/Downloads/板子` 里：**Espressif**（10 板，来自 espressif.com 官方 devkit/module 页）与 **WeAct**（7 板，来自 weactstudio.com 与官方 GitHub 仓库）。它们已入库并带 `sources`，此处如实说明出处，避免被误认为来自本地目录。

## 为什么还没结束

1. 厂商目录是持续更新的，且同一名下有大量尺寸/天线/外壳/套餐变体，不能把每个 SKU 都当成独立板卡。
2. 部分官网（Waveshare、Heltec 等）对自动访问有 Cloudflare 限制，必须逐页人工/浏览器核对。
3. 部分产品只有电商标题、没有公开规格页；这类记录不能凭标题入库。
4. 当前价格多为官方美元价折算的人民币参考区间，不是实时人民币售价。
5. 部分新产品图片来自厂商官方文档 CDN，已记录 `source_page` 与 `image_url`；仍需在上线前做商标/图片授权确认。

## 资料收集入口

可直接打开 [COLLECT-URLS.md](COLLECT-URLS.md) 按品牌取规格页和产品图。

## 下一轮优先级

1. Espressif：官方 DevKit 还有 32 个没收录；其中 **ESP32-P4X**（3 款）、**ESP32-H4-DevKitC-1**、**ESP32-H21-DevKitM-1** 是 `SOCS` 里还没有的新家族，要先扩枚举；其余是旧 DevKit（ESP32-S3-EYE / USB-OTG / LCD-EV-Board / Korvo-1/2、ESP32-C3-Lyra / LCDkit 等）。
2. Waveshare：1.85C / 2.1 还没见到文档；`ESP32-S3-Touch-LCD-3.5B1`、`ESP32-S3-ePaper-13.3E67` 两个 sitemap 里的 slug 页面 403，待核。
3. M5Stack：`AtomS3R-Ext`、Paper 系列、Core2 For AWS 等仍未收；V1B 改版不单列。
4. Heltec：RadioCore 载板/套件（RD01、RD-GA01/GB01、RDC1、RS-CP01）、Wireless Aggregator、HRI-4851L、ESP32-C3 开发板与 HT-M01S 网关。
5. Unexpected Maker：RGB Touch Mini、Light Crystals Kit、Omni Controller、W.O.P.R.、RGB Laser & Galvo。
6. DFRobot：Arduino Nano ESP32（品牌不在 12 个内）、DFR0654-F 带排针版。
7. **未确认的源**：Seeed XIAO（JS 渲染拿不到列表）、LilyGO 店端（Shopify 限流）、DFRobot 全量目录（POST API 没直连）——下一轮先用浏览器补。
8. LilyGO：已收 92 款；wiki 列表新增的 T-Display-CM0 是 Linux/非 ESP32，不入库。
9. Adafruit / SparkFun：本轮在线差集是 0 新（Adafruit 搜索新增 7 条里 1 条 ESP-Mosaico 已收）。

> 不会为了数量把非 ESP32 产品、只有电商标题的产品或未核实的克隆板塞进数据。

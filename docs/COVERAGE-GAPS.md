# 覆盖缺口与后续盘点

> 状态：**未完成“所有产品”**。当前是可运行的阶段性覆盖，不是厂商全量目录。  
> 数据日期：2026-12-05  
> 范围：ESP32 / ESP32-S3 板卡 + ESP32 可用的扩展模组/显示配件；不含 nRF52、RP2040、纯 Raspberry Pi HAT。
>
> 最近一轮在线巡检（2026-12-22，只看新品，未改数据）：见 [NEW-PRODUCT-CHECK-2026-12-22.md](NEW-PRODUCT-CHECK-2026-12-22.md)。

## 当前规模

- 335 条板卡 = 324 款开发板 + 11 款裸模组
- 141 件扩展模组
- 12 个品牌

| 品牌 | 开发板 | 模组 | 已知未收/待核对（示例，不是全部） |
|---|---:|---:|---|
| Espressif | 10 | 0 | 部分 DevKit / 模组变体、旧版 DevKitM/C 变体；**本地没有 espressif 目录**，来源是 espressif.com 官方 devkit 页 |
| M5Stack | 30 | 37 | AtomS3R Ext、AtomS3R AI Chatbot、Paper 系列其余、Core2 For AWS、部分 Unit/Module |
| Seeed | 9 | 17 | XIAO 系列已收全 6 款 ESP32；Grove 显示/传感模组待补 |
| LilyGO | 92 | 0 | **ESP32 系列已全部收录**（115 款里非 ESP32 的 nRF/K210/SF32/STM32 型号不入库） |
| DFRobot | 18 | 7 | Arduino Nano ESP32（品牌不在 12 个内）、DFR0654-F 带排针版、C5/C5-U 扩展套件；Romeo/Gravity 模组 |
| Adafruit | 28 | 25 | AIRLift 协处理器、PyPortal 等混合主控（不入库）；My Little Hacker（$0 停售） |
| Waveshare | 66 | 34 | Zephyr 交叉核对后又补 5 款；仍有 ~25 款无参数表的型号（P4-ETH、7C-BOX 等）；**50+ 款裸屏/OLED/e-Paper 模组**可进 modules.json；9 款价格拿不到 |
| SparkFun | 14 | 18 | MicroMod ESP32、DataLogger IoT、ESP32 Thing 扩展板、RTK 系列（GNSS 整机，另行评估） |
| WeAct | 7 | 0 | Zephyr 目录里 WeAct 的 ESP32 板已全部收录；仓库里可能还有未进 Zephyr 的版本 |
| Heltec | 18 | 0 | RadioCore 载板/套件（RD01、RD-GA01/GB01、RDC1、RS-CP01）、Wireless Aggregator、HRI-4851L、ESP32-C3 开发板、HT-M01S 网关未收 |
| Unexpected Maker | 19 | 0 | Series[D] 已全收；余 RGB Touch Mini、Light Crystals Kit、Omni Controller、W.O.P.R.、RGB Laser & Galvo、Smart USB Hub 等屏/套件 |
| Elecrow | 13 | 3 | CrowPanel Advance 2.4–7.0、P4 系列 5/7/9/10.1、ThinkNode LoRa 五款、机械键盘（下一组） |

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
| `zephyr_catalog` | 交叉核对源（1215 条板级定义） | 反查缺口，补 5 款 Waveshare；其余 ESP32 板属 Olimex / Wemos / Kincony / Makerfabs 等**不在 12 个品牌内**，按范围规则不收 |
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

1. Heltec：Wireless Stick Lite V3 已于批次 83 入库；剩下的 ESP32 机型是 RadioCore 载板/套件（RD01、RD-GA01/GB01、RDC1、RS-CP01）、Wireless Aggregator、HRI-4851L、ESP32-C3 开发板与 HT-M01S 网关。这些多需要先确认「是不是独立板卡」再收。
2. Unexpected Maker：Series[D] 与 TinyWATCH S3、BLING!、OMGS3、FeatherS3 Neo、TinyS2、TinyPICO Nano V4 已于批次 83 入库；余下多为显示屏/套件（RGB Touch Mini、Light Crystals Kit、Omni Controller、W.O.P.R.、Smart USB Hub）。
3. Waveshare：按尺寸系列补 1.54 / 1.85C / 2.1，不重复已有型号（1.46 / 1.85B / 3.49 已入库）。
4. LilyGO：T-Watch 2019、T-Display S3 Long、T-Beam 1W、T-Camera S3 已入库；按 `lilygo_catalog` 继续核对变体。
5. 其余品牌做一次“官网在售列表 vs 本地记录”的差集审计，补图片与来源后再入库。

> 不会为了数量把非 ESP32 产品、只有电商标题的产品或未核实的克隆板塞进数据。

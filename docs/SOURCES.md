# 来源清单与核对记录

> 数据版本：2026-12-04｜本文件记录「从哪来、什么时候核对、哪里拿不准」。

## 1. 来源优先级

1. 厂商数据手册（PDF）
2. 厂商官方产品页
3. 厂商官方 wiki / 文档站
4. 授权经销商页
5. 社区（CNX Software、Reddit r/esp32、Hackaday）

同一字段多源冲突时按上面的顺序取值；无法判断时填 `null`，并在本文档记录。价格只取品牌官方店或官方国际店，不用第三方比价站。

## 2. 批次记录

| 批次 | 日期 | 品牌 | 开发板 | 裸模组 | 校验 |
|---|---|---|---|---|---|
| 1 | 2026-12-04 | Espressif / M5Stack / Seeed | 20 | 0 | `validate.py` 0 error |
| 2 | 2026-12-04 | LilyGO / DFRobot / Adafruit | 17 | 0 | 0 error |
| 3 | 2026-12-04 | Waveshare / SparkFun / WeAct | 17 | 0 | 0 error |
| 4 | 2026-12-04 | Heltec / Unexpected Maker / Elecrow | 14 | 0 | 0 error |
| 5 | 2026-12-04 | Espressif（裸模组） | 0 | 8 | 0 error |
| 7 | 2026-12-05 | Seeed XIAO Display Gadgets | 3 | 0 | 0 error |
| 8 | 2026-12-05 | M5Stack Atom Lite / Matrix / S3R / StampS3 / AtomS3U / Basic | 6 | 0 | 0 error |
| 9 | 2026-12-05 | M5Stack Tough / CoreInk | 2 | 0 | 0 error |
| 10 | 2026-12-05 | M5Stack Core2 v1.1 | 1 | 0 | 0 error |
| 11 | 2026-12-05 | LilyGO T-Display S3 Pro / T-SIM7080X-S3 | 2 | 0 | 0 error |
| 12 | 2026-12-05 | LilyGO T-Beam / T-Watch 2021 | 2 | 0 | 0 error |
| 13 | 2026-12-05 | Adafruit ESP32-S3 Reverse TFT Feather | 1 | 0 | 0 error |
| 14 | 2026-12-05 | DFRobot Beetle ESP32-C6 | 1 | 0 | 0 error |
| 15 | 2026-12-05 | DFRobot FireBeetle 2 ESP32-C5 | 1 | 0 | 0 error |
| 16 | 2026-12-05 | Espressif ESP32-S3-DevKitM-1 | 1 | 0 | 0 error |
| 17 | 2026-12-05 | Waveshare ESP32-S3-Touch-LCD-1.47 | 1 | 0 | 0 error |
| 18 | 2026-12-05 | Waveshare ESP32-S3-Touch-AMOLED-1.43 | 1 | 0 | 0 error |
| 19 | 2026-12-05 | Waveshare ESP32-S3-Touch-LCD-1.69 | 1 | 0 | 0 error |
| 20 | 2026-12-05 | Waveshare ESP32-S3-Touch-LCD-2.8 | 1 | 0 | 0 error |
| 21 | 2026-12-05 | Elecrow CrowPanel 7.0 | 1 | 0 | 0 error |
| 22 | 2026-12-05 | WeAct ESP32-S3-B | 1 | 0 | 0 error |
| 23 | 2026-12-05 | Unexpected Maker SQUiXL | 1 | 0 | 0 error |
| 24 | 2026-12-05 | Waveshare ESP32-S3-LCD-1.9 | 1 | 0 | 0 error |
| 25 | 2026-12-05 | SparkFun IoT RedBoard ESP32 | 1 | 0 | 0 error |
| 26 | 2026-12-05 | Waveshare ESP32-S3-Touch-LCD-1.83 | 1 | 0 | 0 error |
| 27 | 2026-12-05 | Waveshare ESP32-S3-Zero | 1 | 0 | 0 error |
| 28 | 2026-12-05 | Waveshare ESP32-S3-Touch-LCD-1.85 | 1 | 0 | 0 error |
| 6 | 2026-12-04 | 扩展模组（6 个生态） | 0 | 57 件 | 0 error |

合计：100 款开发板 + 8 款裸模组 + 57 件扩展模组。

## 3. 链接核对

2026-12-04 对 157 个最终来源 URL 做了一次 HTTP 检查：

- 200：122
- 403：27（M5Stack 商店、Waveshare、LilyGO 商店的 Cloudflare 防护；浏览器可正常打开）
- 000：7（GitHub 在批量请求时限流/超时；单条重试可打开）
- 301：1（Espressif PDF 跳到 `.com.cn`，已改用直达地址）
- 404：0

本轮修正过的链接包括：

- Espressif DevKit 文档路径（`esp32c3/`、`esp32s2/`、`esp32c6/`、`esp32h2/`，S3 用 ESP-IDF 的 DevKitC-1 页面）。
- Seeed XIAO ESP32S3 / S3 Plus / C6 的产品页编号（5627 / 6361 / 5884）。
- M5Stack M5StickC Plus2 的文档路径（空格编码）与 Unit OLED / Unit CAM / LoRaWAN868。
- SparkFun Qwiic 环境传感器改为 BME280（原 P/N 16576 已失效）。
- LilyGO T-Beam S3 的文档改到 `LilyGo-LoRa-Series`，T-Watch S3 改到 `TTGO_TWatch_Library`。
- WeAct 与 Unexpected Maker 的文档改到 GitHub 组织页（单仓库页部分返回 404）。

## 4. 已知冲突与取舍

| 项 | 处理 |
|---|---|
| T-Beam S3 Supreme 的 Flash | 商店页早期文案有 16 MB 写法；LilyGO 的 LoRa 系列仓库写明 ESP32-S3FN8 + 8 MB Flash / 8 MB PSRAM，按 8 MB 收录 |
| XIAO ESP32S3 Plus 的 Flash | 官方生态页写 16 MB Flash + 8 MB PSRAM，按 16 MB 收录（与普通 XIAO S3 的 8 MB 区分） |
| M5Stack Core2 的麦克风 | 官方文档对麦克风描述不够明确，字段留 `null`，通过 Unit Mic 模组补齐，不冒充板载 |
| Heltec Wireless Tracker 的 IMU | 未找到明确的 IMU 型号，`imu` 留 `null` |
| M5Stack Unit Speaker | 官方文档页不可用，未收录该模组；M5Stack 生态仍有 8 件 Unit |
| Waveshare / LilyGO / M5Stack 商店 | 脚本 GET 返回 403，人工在浏览器确认页面存在；不把 403 记为死链 |
| 海外品牌价格 | Adafruit / SparkFun / Unexpected Maker 用官方美元价按约 7.2 折算人民币，渠道写「USD 折算」；不是官方人民币定价 |
| `gravity` 连接器 | 提示词 A7 枚举漏了 DFRobot Gravity，但附录 B 要求覆盖；在数据与校验器中补 `gravity`，见 `DATA.md` §6 |
| `can` / `rs485` | 只有 SoC 控制器、没有板载收发器时填 `false`；这类板仍可通过外接收发器使用，但不计「板载」 |

## 4.1 2026-12-04 复核修正

在 33 块关键字段复核中，按官方数据手册/产品页修正了以下记录：

| 板卡 | 原值 | 修正 |
|---|---|---|
| Adafruit Metro ESP32-S3 | 8 MB Flash / 4 MB PSRAM，无电池、无 SD | **16 MB / 8 MB**；JST-PH2.0 + 充电 + MAX17048；microSD；ADC 6 |
| SparkFun Thing Plus ESP32-S3 | 8 MB / 4 MB | **4 MB / 2 MB**（N4R2）；microSD；GPIO 21；ADC 6 |
| Unexpected Maker FeatherS3 | 4 MB / 2 MB | **16 MB / 8 MB**；GPIO 21 |
| Waveshare ESP32-S3-Touch-LCD-1.28 | 8 MB / 8 MB | **16 MB / 2 MB**（ESP32-S3R2） |
| LilyGO T-Display S3 | 无充电、JST-SH1.0 | **有充电**；1.25 mm 2-pin（JST-GH1.25） |
| Elecrow CrowPanel Advance 2.8/3.5/4.3/5.0 | 8 MB Flash | **16 MB Flash**（N16R8） |
| M5Stack AtomS3 | 8 MB / 8 MB | **8 MB / 0 MB**（FN8，无 PSRAM） |
| M5Stack Dial | 8 MB / 0 MB | **8 MB / 8 MB** |
| M5Stack Cardputer | 8 MB / 2 MB | **8 MB / 0 MB**（官方 FAQ：无 PSRAM） |
| M5Stack Fire | 16 MB / 4 MB | **16 MB / 8 MB**（2020.4 起 8 MB Quad） |
| Unexpected Maker NanoS3 / TinyS3 | 4 MB / 2 MB | **8 MB / 8 MB** |
| Unexpected Maker ProS3 | 8 MB / 8 MB | **16 MB / 8 MB** |
| LilyGO T-Dongle S3 | 16 MB / 8 MB | **16 MB / 0 MB**（官方 FAQ：无 PSRAM） |
| Heltec Wireless Tracker | 8 MB / 8 MB | **8 MB / 0 MB**（ESP32-S3FN8，无 PSRAM） |
| Waveshare 1.28 / AMOLED 1.8 电池接口 | JST-SH1.0 | **MX1.25** |
| Heltec Wireless Tracker | 1.14 英寸 135×240、JST-PH2.0、在售 | **0.96 英寸 160×80、1.25 mm 2-pin、停产**；新增 V2 替代 |

新增枚举 `jst-gh1.25`、`mx1.25`，原因见 `DATA.md` §6。

## 5. 抽检与未完成项

- 已做 **33 块关键字段复核**（SoC / Flash / PSRAM / 显示 / 电池 / 价格）：Espressif DevKitC V4、S3-DevKitC-1、C6-DevKitC-1；M5Stack Core2 / CoreS3 / M5Paper；Seeed XIAO C3 / S3 / S3 Sense；LilyGO T-Display S3 / T-Beam Supreme / T-Watch S3；DFRobot FireBeetle 2 S3；Adafruit Feather S3 / Metro S3；Waveshare Touch-LCD-1.28；SparkFun Thing Plus S3；WeAct C3 Mini；Heltec WiFi LoRa 32 V3；Unexpected Maker FeatherS3；Elecrow CrowPanel Advance 2.8；M5Stack AtomS3 / Dial / Cardputer / Fire；LilyGO T-Dongle S3；Heltec Wireless Tracker；Unexpected Maker NanoS3 / TinyS3 / ProS3；Heltec Wireless Tracker V2；LilyGO T-Deck Plus；Waveshare ESP32-S3-Touch-AMOLED-1.75 / 1.75-G。
- 这次复核发现并修正了 6 类、11 条记录（见 §4.1）；**仍未做 20 块全字段逐项复核**，剩余字段以官方页与文档为准，缺失处留空。
- 未做厂商页面的批量爬取；所有 URL 为人工整理后逐条检查可访问性。
- 扩展模组的兼容性按连接器 + 品牌 + 板卡三条判定；没有对每个模组做电气/协议实测。

## 6. 数据更新流程

1. 只改 `data/*.json`。
2. 更新该条 `sources[].checked_at` 与 `data/boards.json.dataset_updated`。
3. 跑 `python3 tools/validate.py --report`，确认 0 error 并刷新 `docs/DATA-QUALITY.md`。
4. 跑 `python3 tools/build.py --check`，确认可复现。

## 7. GPS/GNSS 覆盖（2026-12-04 补查）

已在站内可筛选的 GPS 选项：

- 板载：LilyGO T-Beam S3 Supreme、Heltec Wireless Tracker、Heltec Wireless Tracker V2、LilyGO T-Deck Plus、Waveshare ESP32-S3-Touch-AMOLED-1.75-G。
- 非 GPS：Waveshare ESP32-S3-Touch-AMOLED-1.75 标准版；带 GPS 的 **-G** 版本（LC76G）也已单列。
- 扩展模组：Seeed Grove GPS、Adafruit STEMMA QT PA1010D GPS、Adafruit Ultimate GPS FeatherWing、SparkFun Qwiic GPS、M5Stack Unit GPS v1.1、DFRobot Gravity GNSS GPS/BeiDou Module with RTC。

已确认存在、但本轮**尚未收录**的 GPS 产品（供下一轮决定是否补）：

| 产品 | 类型 | 说明 / 来源 |
|---|---|---|
| LilyGO T-SIM7080X-S3 | 开发板 | SIM7080G 提供 GNSS，但不能与蜂窝数据同时使用；https://wiki.lilygo.cc/products/t-sim-series/t-sim7080x-s3/ |
| Elecrow Crowtail SIM808 | 扩展模组 | GPRS + GPS，Crowtail 接口；官方商品页当前 404，需补可用来源后再收 |

这些产品没有直接写入 `data/`，因为还没有完成全字段核对；先记录在这里，避免把“未核对”当成“已支持”。

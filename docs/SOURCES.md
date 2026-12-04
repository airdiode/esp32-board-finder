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
| 2 | 2026-12-04 | LilyGO / DFRobot / Adafruit | 16 | 0 | 0 error |
| 3 | 2026-12-04 | Waveshare / SparkFun / WeAct | 15 | 0 | 0 error |
| 4 | 2026-12-04 | Heltec / Unexpected Maker / Elecrow | 13 | 0 | 0 error |
| 5 | 2026-12-04 | Espressif（裸模组） | 0 | 8 | 0 error |
| 6 | 2026-12-04 | 扩展模组（6 个生态） | 0 | 35 件 | 0 error |

合计：64 款开发板 + 8 款裸模组 + 35 件扩展模组。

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

## 5. 抽检与未完成项

- 已重点交叉核对的关键板：M5Stack Core2 / CoreS3、Seeed XIAO ESP32C3 / S3 / S3 Sense、Waveshare ESP32-S3-Touch-LCD-1.28、LilyGO T-Display S3、Heltec WiFi LoRa 32 V3、Espressif ESP32-S3-DevKitC-1。
- **未完成**提示词要求的 20 块逐字段抽检；当前是首版本地交付，重点核对范围约 9 块。剩余板卡的字段以官方产品页与文档页为准，缺失处留空。
- 未做厂商页面的批量爬取；所有 URL 为人工整理后逐条检查可访问性。
- 扩展模组的兼容性按连接器 + 品牌 + 板卡三条判定；没有对每个模组做电气/协议实测。

## 6. 数据更新流程

1. 只改 `data/*.json`。
2. 更新该条 `sources[].checked_at` 与 `data/boards.json.dataset_updated`。
3. 跑 `python3 tools/validate.py --report`，确认 0 error 并刷新 `docs/DATA-QUALITY.md`。
4. 跑 `python3 tools/build.py --check`，确认可复现。

# 官方产品覆盖清单

> 目标：以厂商官网/官方 Wiki 为准，盘点 **ESP32 / ESP32-S3 板卡** 与 **ESP32 兼容扩展模组/显示配件**。  
> 不含 nRF52、RP2040、Raspberry Pi HAT 等非 ESP32 产品；同系列的非 ESP32 型号只记录、不入库。  
> 数据日期：2026-12-05
>
> **未完成全量盘点。** 当前缺口与下一轮优先级见 [COVERAGE-GAPS.md](COVERAGE-GAPS.md)。

## 当前规模

- 362 条板卡 = 351 款开发板 + 11 款裸模组
- 141 件扩展模组
- 13 个品牌

| 品牌 | 开发板记录 | 官方盘点入口 |
|---|---:|---|
| Espressif | 13 | https://www.espressif.com/en/products/devkits |
| M5Stack | 34 | https://shop.m5stack.com/collections/all |
| Seeed Studio | 9 | https://www.seeedstudio.com/Seeed-Studio-XIAO-c-2428.html |
| LilyGO | 92 | https://lilygo.cc/collections/all |
| DFRobot | 20 | https://www.dfrobot.com/ |
| Adafruit | 28 | https://www.adafruit.com/ |
| Waveshare | 73 | https://www.waveshare.com/product/esp32.htm |
| SparkFun | 14 | https://www.sparkfun.com/ |
| WeAct | 8 | https://github.com/WeActStudio |
| Heltec | 18 | https://heltec.org/products/ |
| Unexpected Maker | 21 | https://www.unexpectedmaker.com/ |
| Elecrow | 15 | https://www.elecrow.com/ |
| FoloToy | 5 | https://folotoy.com/zh/products/ |

模组记录按品牌：M5Stack 30、Seeed 17、Adafruit 17、SparkFun 16、DFRobot 7、Elecrow 3。

## 补入：FoloToy（2026-12-26，第 13 个品牌）

官方入口：https://folotoy.com/zh/products/ 。首入 6 款（详见 [FOLOTOY-2026-12-26.md](FOLOTOY-2026-12-26.md)）：

| 型号 | 主控 | 形态 | 来源 |
|---|---|---|---|
| AI Passport | ESP32-C3 · 8MB Flash，无 PSRAM | 可穿戴（240×320 屏、500mAh、¥119） | ai-passport 仓库 specifications + hardware guide |
| AI Passport Motion (P-20) | ESP32-C3 · 8MB Flash，无 PSRAM | 可穿戴 + QMI8658A 六轴（¥249，早鸟 ¥139） | ai-passport 仓库 specs + motion 文档 + P-20 官方指南 |
| 小葵 2.0 / Sunflower Buddy 2.0 | ESP32-S3 · 16MB Flash / 8MB PSRAM | 桌面 AI 陪伴（ES8311、4G、RTC、电机） | sunflower-buddy 仓库 specifications + BSP |
| 旅伴博博 Bobo F-801 | ESP32-S3 · 16MB Flash / 8MB PSRAM | AI 毛绒玩具（NFC、4G、1500mAh） | bobo-buddy 仓库 BSP + 官方产品页 |
| MagicBox M09 | ESP32-S3 · 16MB Flash | DIY 对话模块（HW2.1.0） | FoloToy/MagicBox manifest + m09 README |
| MagicBox M301 | ESP32-C5 · 16MB Flash | DIY 对话模块（HW2.1.0 C5 版） | MagicBox manifest + m301 HARDWARE |

未收：毛绒玩具 Momo / Kumma / Fofo / Cactus、Alilo G6/F6 与 Mitu C1 改造板、八爪鱼标准 / Mini / Ultra 套件（缺公开芯片规格）。

## 补入：Seeed XIAO Display Gadgets

来源：[Seeed XIAO Display Gadgets](https://wiki.seeedstudio.com/cn/display_gadgets/) 与官方商品页。

| 型号 | 屏幕 | 触摸 | microSD | Grove | 价格（USD） |
|---|---|---|---|---|---|
| XIAO 1.47'' IPS Display (ESP32-S3) | 1.47" 172×320 | 有 | 有 | 无 | $19.90 |
| XIAO 1.14'' IPS Display (ESP32-S3) | 1.14" 135×240 | 无 | 无 | 有 | $16.90 |
| XIAO 0.96'' IPS Display (ESP32-S3) | 0.96" 80×160 | 无 | 无 | 无 | $15.90 |

共同规格：ESP32-S3R8、16 MB Flash、8 MB PSRAM、Wi-Fi 2.4 GHz、BLE 5.0、LSM6DS3 六轴 IMU、PDM 麦克风、JST 2-pin 电池口；1.47 为 2 键，1.14 为 3 键，0.96 为 2 键。

同页的 3 款 **XIAO nRF52840 Plus** 显示套件**未入库**，因为主控不是 ESP32。

## 补入：Heltec WiFi LoRa 32 V2（2026-12-05）

来源：官方数据手册 `WiFi LoRa 32 (V2)` Rev 1.1（14 页，2020-05）+ 官方 `WIFI LoRa 32 (V2.1)` 引脚图 PDF。

| 项 | 值 |
|---|---|
| 主控 | ESP32 双核 240 MHz（Xtensa LX6）+ ULP |
| LoRa | SX1276/SX1278；V2-L 470–510 MHz（EU433/CN470）、V2-F 863–928 MHz |
| 存储 | 8 MB SPI Flash，520 KB SRAM，无 PSRAM |
| 显示 | 板载 0.96" OLED 128×64（I²C） |
| 供电 | Micro-USB（CP2102）或 SH1.25-2P 锂电池，带充放电管理；休眠 800 µA |
| 接口 | GPIO 22、18 路 ADC、2 路 DAC、10 路触摸、I²C×2 / SPI×2 / UART×3 / I²S×1 |
| 尺寸 | 51 × 25.5 × 10.6 mm；-20…70 ℃ |

未收录的 Heltec 型号仍在 [COVERAGE-GAPS.md](COVERAGE-GAPS.md) 中；本板官网商品页只剩家族页（`/project/wifi-lora-32/`），无独立报价，故 `price` 留空、`data_status` 记 `partial`。

## 补入：DFRobot 开发板目录（2026-12-05）

来源：DFRobot 官网 Development Boards 分类（134 款）整理出的产品资料库，逐款取 `data/catalog.json` 的参数表 + 官方 wiki。

| 型号 | 主控 | Flash / PSRAM | 关键特性 | 价格（USD） |
|---|---|---|---|---|
| FireBeetle 2 ESP32-S3 (N4) | ESP32-S3 | 4 / 0 | GDI 屏口，无摄像头 | 9.9 |
| FireBeetle 2 ESP32-S3-U (N16R8) | ESP32-S3 | 16 / 8 | 可拆 GC2145 摄像头、外置天线 | 20.9 |
| FireBeetle 2 ESP32-E (N16R2) | ESP32（LX6） | 16 / 2 | 2×DAC、7 路触摸、GDI | 12.9 |
| FireBeetle 2 ESP32-UE (N16R2) | ESP32（LX6） | 16 / 2 | 同 E 版 + IPEX 天线座 | 12.9 |
| FireBeetle 2 ESP32-P4 | ESP32-P4 | 16 / 32 | MIPI CSI/DSI、Wi-Fi 6、麦克风 | 16.5（预售） |
| ESP32-S3 Round Touch Display 1.85" | ESP32-S3 | 16 / 8 | 1.85" 360×360 圆屏、触摸、Qi 充电、SD | 32.9 |
| LoRaWAN ESP32-S3 with Display | ESP32-S3 | 4 / 0 | SX1262 850–930MHz、0.96" 屏、电池 | 18.5 |
| Romeo ESP32-S3 | ESP32-S3 | 16 / 8 | 2.5A 电机驱动、OV3660、7–24V 输入 | 46.9 |
| Romeo Mini ESP32-C3 | ESP32-C3 | 4 / 0 | 双路电机 + 舵机、47×38.5mm | 19.9 |
| Beetle ESP32 | ESP32 | 2 / 0 | 35×34mm 可穿戴、4 数字 IO | 9.9 |
| FireBeetle ESP32 | ESP32 | 16 / 0 | 低功耗老款、安装孔、-40~85℃ | 8.9 |
| FireBeetle 2 ESP32-C5-U (N4) | ESP32-C5 | 4 / 0 | 双频 Wi-Fi 6、Thread/Zigbee、太阳能 | 8.4 |

同批还补了两块 Espressif 官方板与一颗裸模组（均经 DFRobot 页取数、来源指向 Espressif 文档）：
`ESP32-C6-DevKitM-1`、`ESP32-S2-DevKitC-1-N8R2`、裸模组 `ESP32-S2-MINI-1`。

未单列的 SKU：`DFR0654-F`（FireBeetle 2 ESP32-E 带排针版）、`DFR1236`/`DFR1284`（C5 / C5-U 的 IO 扩展套件）、`DFR1096`（Arduino Nano ESP32，品牌不在本库 12 个之列）。

## 下一批

1. Seeed：Grove / XIAO Gadgets 里的其余 **ESP32 兼容显示与扩展板**（逐页核对主控）。
2. M5Stack：Core / Stick / Atom / Unit 的 ESP32 产品线，区分板卡与 Unit 模组。
3. LilyGO / Waveshare / Heltec：按官方产品索引补齐 ESP32 板卡与显示型号。
4. DFRobot / Adafruit / SparkFun：ESP32 板卡 + Gravity / STEMMA QT / Qwiic 模组。
5. WeAct / Unexpected Maker / Elecrow：小批量，按官方仓库/商店核对。

每批必须：官方 URL、非空字段来源、图片、三语页面、`validate.py` 0 error；不接受只有电商标题、没有规格页的记录。

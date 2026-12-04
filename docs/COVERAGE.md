# 官方产品覆盖清单

> 目标：以厂商官网/官方 Wiki 为准，盘点 **ESP32 / ESP32-S3 板卡** 与 **ESP32 兼容扩展模组/显示配件**。  
> 不含 nRF52、RP2040、Raspberry Pi HAT 等非 ESP32 产品；同系列的非 ESP32 型号只记录、不入库。  
> 数据日期：2026-12-05
>
> **未完成全量盘点。** 当前缺口与下一轮优先级见 [COVERAGE-GAPS.md](COVERAGE-GAPS.md)。

## 当前规模

- 108 条板卡 = 100 款开发板 + 8 款裸模组
- 57 件扩展模组
- 12 个品牌

| 品牌 | 开发板记录 | 官方盘点入口 |
|---|---:|---|
| Espressif | 15 | https://www.espressif.com/en/products/devkits |
| M5Stack | 18 | https://shop.m5stack.com/collections/all |
| Seeed Studio | 8 | https://www.seeedstudio.com/Seeed-Studio-XIAO-c-2428.html |
| LilyGO | 11 | https://lilygo.cc/collections/all |
| DFRobot | 6 | https://www.dfrobot.com/ |
| Adafruit | 7 | https://www.adafruit.com/ |
| Waveshare | 16 | https://www.waveshare.com/product/esp32.htm |
| SparkFun | 6 | https://www.sparkfun.com/ |
| WeAct | 5 | https://github.com/WeActStudio |
| Heltec | 6 | https://heltec.org/products/ |
| Unexpected Maker | 5 | https://www.unexpectedmaker.com/ |
| Elecrow | 5 | https://www.elecrow.com/ |

模组记录按品牌：M5Stack 16、Seeed 17、DFRobot 7、Adafruit 7、SparkFun 7、Elecrow 3。

## 本轮补入：Seeed XIAO Display Gadgets

来源：[Seeed XIAO Display Gadgets](https://wiki.seeedstudio.com/cn/display_gadgets/) 与官方商品页。

| 型号 | 屏幕 | 触摸 | microSD | Grove | 价格（USD） |
|---|---|---|---|---|---|
| XIAO 1.47'' IPS Display (ESP32-S3) | 1.47" 172×320 | 有 | 有 | 无 | $19.90 |
| XIAO 1.14'' IPS Display (ESP32-S3) | 1.14" 135×240 | 无 | 无 | 有 | $16.90 |
| XIAO 0.96'' IPS Display (ESP32-S3) | 0.96" 80×160 | 无 | 无 | 无 | $15.90 |

共同规格：ESP32-S3R8、16 MB Flash、8 MB PSRAM、Wi-Fi 2.4 GHz、BLE 5.0、LSM6DS3 六轴 IMU、PDM 麦克风、JST 2-pin 电池口；1.47 为 2 键，1.14 为 3 键，0.96 为 2 键。

同页的 3 款 **XIAO nRF52840 Plus** 显示套件**未入库**，因为主控不是 ESP32。

## 下一批

1. Seeed：Grove / XIAO Gadgets 里的其余 **ESP32 兼容显示与扩展板**（逐页核对主控）。
2. M5Stack：Core / Stick / Atom / Unit 的 ESP32 产品线，区分板卡与 Unit 模组。
3. LilyGO / Waveshare / Heltec：按官方产品索引补齐 ESP32 板卡与显示型号。
4. DFRobot / Adafruit / SparkFun：ESP32 板卡 + Gravity / STEMMA QT / Qwiic 模组。
5. WeAct / Unexpected Maker / Elecrow：小批量，按官方仓库/商店核对。

每批必须：官方 URL、非空字段来源、图片、三语页面、`validate.py` 0 error；不接受只有电商标题、没有规格页的记录。

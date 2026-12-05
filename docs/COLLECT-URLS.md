# 待补资料 URL 清单

> 用途：请按下面链接打开官方页面，保存 **规格页 HTML/PDF + 产品图原图 + 价格/SKU**。  
> 不需要只发商品标题；没有规格页的型号先跳过。  
> 更新：2026-12-05

## 1. Heltec（优先）

| 型号 | 官方资料 URL | 状态 |
|---|---|---|
| WiFi LoRa 32 V2 | https://resource.heltec.cn/download/WiFi_LoRa_32/WiFi%20Lora32.pdf | ✅ 已入库（2026-12-05）；图片用同一 PDF 第 7 页引脚图里的官方实拍裁切 |
| WiFi LoRa 32 V2 引脚图 | https://resource.heltec.cn/download/WiFi_LoRa_32/WIFI_LoRa_32_V2.1.pdf | ✅ 已作为第二来源 |
| WiFi LoRa 32 V2 产品图 | https://heltec.org/wp-content/uploads/2024/07/wifi-lora-32-v2-1.png | ❌ 该链接已失效（现在是站点 HTML） |
| Wireless Stick Lite V2 | https://heltec.org/project/wireless-stick-lite-v2 | 待取 |
| WiFi Kit 32 V3 | https://wiki.heltec.org/docs/platform/f&t/devices/esp32/ | 待取；该页目前只有 V3/V4 |
| Heltec ESP32 产品索引 | https://heltec.org/products/ | 待取 |

> Heltec 的 V2 独立商品页已 404，`/project/wifi-lora-32/` 只剩家族页，没有报价，因此 V2 记录 `price` 留空。
> 仍缺：Wireless Stick Lite V2、WiFi Kit 32 V3 的规格页与产品图。

## 2. Unexpected Maker

| 型号 | 官方资料 URL |
|---|---|
| FeatherS3[D] | https://www.unexpectedmaker.com/product/feathers3d |
| TinyS3[D] | https://www.unexpectedmaker.com/product/tinys3d |
| ProS3[D] | https://www.unexpectedmaker.com/product/pros3d |
| EdgeS3[D] | https://www.unexpectedmaker.com/product/edges3d |
| TinyWATCH S3 | https://www.unexpectedmaker.com/product/tinywatch-s3 |
| BLING | https://www.unexpectedmaker.com/product/bling |

需要：规格、产品图、价格、天线/电池/屏幕/连接器信息。

## 3. Waveshare

| 型号 | 官方文档 URL |
|---|---|
| ESP32-S3-Touch-LCD-1.46 | https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.46 |
| ESP32-S3-Touch-LCD-1.54 | https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.54 |
| ESP32-S3-Touch-LCD-1.85B | https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.85B |
| ESP32-S3-Touch-LCD-1.85C | https://docs.waveshare.com/ESP32-S3-Touch-LCD-1.85C |
| ESP32-S3-Touch-LCD-2.1 | https://docs.waveshare.com/ESP32-S3-Touch-LCD-2.1 |
| ESP32-S3-Touch-LCD-3.49 | https://docs.waveshare.com/ESP32-S3-Touch-LCD-3.49 |

需要：屏幕尺寸/分辨率、触摸、Flash/PSRAM、电池、SD、IMU/RTC、音频、产品图。

## 4. LilyGO

| 型号 | 官方 Wiki URL |
|---|---|
| T-Deck | https://wiki.lilygo.cc/products/t-deck-series/t-deck/ |
| T-Watch 2019 | https://wiki.lilygo.cc/products/t-watch-series/t-watch-2019/ |
| T-Display S3 Long | https://wiki.lilygo.cc/products/t-display-series/t-display-s3-long/ |
| T-Beam 1W | https://wiki.lilygo.cc/products/t-beam-series/t-beam-1w/ |
| T-Camera S3 | https://wiki.lilygo.cc/products/t-camera-series/t-camera-s3/ |

需要：主控/Flash/PSRAM、LoRa 频段、GPS、屏幕/触摸、电池、尺寸、产品图。

## 5. 其余品牌补充入口

| 品牌 | 官方入口 | 说明 |
|---|---|---|
| M5Stack | https://docs.m5stack.com/en/products | Atom Echo / CoreS3 SE / TimerCamera 等；在页面内定位具体型号 |
| WeAct S3-Mini | https://docs.zephyrproject.org/4.4.2/boards/weact/esp32s3_mini/doc/index.html | 规格 + 官方图 |
| WeAct 全部仓库 | https://github.com/WeActStudio | 找未收录的 ESP32-S3/C6/H2 型号 |
| DFRobot C5 套件 | https://www.dfrobot.com/product-2977.html | FireBeetle 2 C5 IO Expansion Kit |
| Seeed ESP32 搜索 | https://www.seeedstudio.com/catalogsearch/result/?q=ESP32 | 找 XIAO/Grove 遗漏型号 |
| Adafruit ESP32 搜索 | https://www.adafruit.com/search?q=ESP32 | 找未收录 Feather/Metro/STEMMA |
| SparkFun ESP32 搜索 | https://www.sparkfun.com/search/results?term=ESP32 | 找未收录 Thing Plus/RedBoard/Qwiic |
| Elecrow CrowPanel | https://www.elecrow.com/wiki/ | CrowPanel 其余尺寸 / Advance 系列 |

## 取资料的格式

最省事的方式：

1. 浏览器打开页面，`⌘S` 保存为 **Web Archive** 或完整 HTML；
2. 右键产品图，另存原图（不要截图缩略图）；
3. 把页面里的 **SKU / 价格 / 关键规格表** 一并复制；
4. 文件按 `品牌-型号` 命名，例如 `heltec-wifi-lora-32-v2.pdf`。

拿到后我再按现有规则补 `boards.json` / `modules.json`、图片、来源和筛选。

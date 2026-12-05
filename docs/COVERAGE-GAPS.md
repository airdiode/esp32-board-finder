# 覆盖缺口与后续盘点

> 状态：**未完成“所有产品”**。当前是可运行的阶段性覆盖，不是厂商全量目录。  
> 数据日期：2026-12-05  
> 范围：ESP32 / ESP32-S3 板卡 + ESP32 可用的扩展模组/显示配件；不含 nRF52、RP2040、纯 Raspberry Pi HAT。

## 当前规模

- 108 条板卡 = 100 款开发板 + 8 款裸模组
- 57 件扩展模组
- 12 个品牌

| 品牌 | 开发板 | 模组 | 已知未收/待核对（示例，不是全部） |
|---|---:|---:|---|
| Espressif | 15 | 0 | 部分 DevKit / 模组变体、旧版 DevKitM/C 变体 |
| M5Stack | 18 | 16 | Atom Echo、CoreS3 SE、TimerCamera、部分 Unit/Module |
| Seeed | 8 | 17 | 更多 XIAO Gadgets、Grove 显示/传感、Wio 系列（先核对主控） |
| LilyGO | 11 | 0 | T-Deck、T-Watch 2019、T-Display S3 Long、T-Beam 1W、T-Camera |
| DFRobot | 6 | 7 | FireBeetle/Beetle 其他 C3/C5/C6 变体、更多 Gravity 模组 |
| Adafruit | 7 | 7 | 更多 Feather / Metro / STEMMA QT 型号 |
| Waveshare | 16 | 0 | 1.46/1.54/1.85B/1.85C、2.1、3.49、4/5/7 寸等大量 LCD/AMOLED 变体 |
| SparkFun | 6 | 7 | 更多 Thing Plus / RedBoard / Qwiic 型号 |
| WeAct | 5 | 0 | ESP32-S3-Mini、C3/C6/H2 的更多版本 |
| Heltec | 6 | 0 | WiFi Kit 32 V3、WiFi LoRa 32 V2（旧款）、Wireless Stick Lite V2 |
| Unexpected Maker | 5 | 0 | Series[D]（FeatherS3[D]/TinyS3[D]/ProS3[D]/EdgeS3[D]）、TinyWATCH S3、BLING |
| Elecrow | 5 | 3 | CrowPanel 其余尺寸、Advance 系列、Crowtail 更多模组 |

## 为什么还没结束

1. 厂商目录是持续更新的，且同一名下有大量尺寸/天线/外壳/套餐变体，不能把每个 SKU 都当成独立板卡。
2. 部分官网（Waveshare、Heltec 等）对自动访问有 Cloudflare 限制，必须逐页人工/浏览器核对。
3. 部分产品只有电商标题、没有公开规格页；这类记录不能凭标题入库。
4. 当前价格多为官方美元价折算的人民币参考区间，不是实时人民币售价。
5. 部分新产品图片来自厂商官方文档 CDN，已记录 `source_page` 与 `image_url`；仍需在上线前做商标/图片授权确认。

## 资料收集入口

可直接打开 [COLLECT-URLS.md](COLLECT-URLS.md) 按品牌取规格页和产品图。

## 下一轮优先级

1. Heltec：WiFi Kit 32 V3、WiFi LoRa 32 V2、Wireless Stick Lite，先解决官方图源。
2. Unexpected Maker：Series[D] 四款、TinyWATCH S3、BLING。
3. Waveshare：按尺寸系列补 1.46 / 1.54 / 1.85B / 1.85C / 2.1 / 3.49，不重复已有型号。
4. LilyGO：T-Deck、T-Watch 2019、T-Display S3 Long、T-Beam 1W。
5. 其余品牌做一次“官网在售列表 vs 本地记录”的差集审计，补图片与来源后再入库。

> 不会为了数量把非 ESP32 产品、只有电商标题的产品或未核实的克隆板塞进数据。

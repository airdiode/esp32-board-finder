# 批次进度（长线任务）

> 目标：把 `~/Downloads/板子` 下的品牌官方资料逐批整理入库。
> 每批完成标准：`validate.py` 0 error、`build.py --check` 逐字节一致、文档同步、**不推送 GitHub**。
> 数据来源盘点：2026-12-05。

## 资料源清单

| 目录 | 规模 | 结构 | 状态 |
|---|---|---|---|
| `adafruit_esp32_library` | 117 MB / 771 文件 | xlsx + catalog.json（209 款）+ images/（640×480）+ `_raw` 产品页 | ✅ 已完成 28 条 |
| `dfrobot_catalog` | 217 MB / 1277 文件 | catalog.json（134 款）+ images/<pid>/ + wiki 链接 | ✅ 批次 30（15 条） |
| `elecrow_catalog` | 519 MB / 8078 文件 | xlsx + catalog.json（517 款）+ wiki 规格表 | 进行中（8 条） |
| `heltec_library` | 1.0 GB / 2189 文件 | catalog.json + wiki 镜像 + products/ | ✅ 批次 35（9 条）+ 83（4 条）；余为 nRF / HaLow 网关 / 配件 |
| `heltec_product_library` | 752 MB / 1358 文件 | 与上一个同源（85 款），未重复处理 | 跳过（同源） |
| `lilygo_catalog` | 121 MB / 973 文件 | catalog.json（115 款、参数表完整）+ images/ | ✅ ESP32 系列 92 款全收 |
| `m5stack_product_library` | 271 MB / 3198 文件 | catalog.json（523 款、参数表）+ 商店 Shopify 价格 | 进行中（8 条） |
| `seeed_xiao_catalog` | 135 MB / 235 文件 | data/products.json（23 款 XIAO）+ images/<SKU>/ | ✅ 已收全 6 款 ESP32 |
| `sparkfun_esp32_library` | 1.1 GB / 2313 文件 | catalog.json（92 款）+ products/<slug>/ | 进行中（8 条） |
| `um_library` | 266 MB / 3338 文件 | xlsx 总表 + catalog/ + 精选 `products.json` + images/ | ✅ 批次 34（7 条）+ 83（7 条）；ESP32 开发板基本收全 |
| `waveshare_catalog` | 146 MB / 2030 文件 | catalog.json（574 款，74 款 ESP32 有参数表）+ images/ | 进行中（12 条） |
| `zephyr_catalog` | 272 MB / 4545 文件 | 1215 块板 + 234 Shields + 本地图 | ✅ 取出 WeAct 2 条 |
| `vendor` | 50 MB / 966 文件 | 打包的 Python 依赖库，**不是产品资料** | 跳过 |
| `bookmark_cleanup` | 5.1 MB / 187 文件 | 浏览器书签整理项目，**与选板器无关** | 跳过 |

## 批次记录

| 批次 | 日期 | 来源 | 内容 | 结果 |
|---|---|---|---|---|
| 29 | 2026-12-05 | WiFi Lora32.pdf | Heltec WiFi LoRa 32 V2 | 1 条，0 error |
| 30 | 2026-12-05 | dfrobot_catalog | DFRobot 12 款 + Espressif 3 条 | 15 条，0 error |
| 31 | 2026-12-05 | adafruit_esp32_library | 第 1 组 Feather/QT Py/ItsyBitsy/HUZZAH32 11 款 | ✅ 11 条 |
| 32 | 2026-12-05 | adafruit_esp32_library | 第 2 组 Metro S2 / Metro P4 Hydra / FunHouse / MagTag / Matrix Portal S3 / Qualia S3 / MEMENTO | ✅ 7 条 |
| 33 | 2026-12-05 | adafruit_esp32_library | 第 3 组 Sparkle Motion ×3 + ESP32-S3-BOX-3（BOX-3B 并入） | ✅ 4 条 |
| 34 | 2026-12-05 | adafruit + um（Adafruit 页面） | Unexpected Maker [D] 五款 + FeatherS2 Neo + TinyPICO | ✅ 7 条 |
| 35 | 2026-12-05 | heltec_library | 9 条 Heltec | ✅ 9 条 |
| 36 | 2026-12-05 | elecrow_catalog | CrowPanel 墨水屏 6 款 + 1.28 圆屏 + 2.1 旋钮 | ✅ 8 条 |
| 37 | 2026-12-05 | lilygo_catalog | 10 条 LilyGO | ✅ 10 条 |
| 38 | 2026-12-05 | m5stack_product_library | 8 条 M5Stack | ✅ 8 条 |
| 39 | 2026-12-05 | seeed_xiao_catalog + waveshare_catalog | XIAO ESP32-C5、Waveshare 1.46 / 1.85B / 3.49 | ✅ 4 条 |
| 40 | 2026-12-05 | sparkfun_esp32_library | 8 条 SparkFun | ✅ 8 条 |
| 41 | 2026-12-05 | zephyr_catalog | WeAct ESP32-S3-Mini、WeAct CAN485 DevBoard V1 | ✅ 2 条 |
| 42 | 2026-12-05 | adafruit_esp32_library（模组） | Adafruit 模组 10 件 | ✅ 10 条模组 |
| 43 | 2026-12-05 | m5stack_product_library（Unit） | M5 Unit 14 件 | ✅ 14 条模组 |
| 44 | 2026-12-05 | sparkfun_esp32_library（Qwiic） | 9 条模组 | ✅ 9 条模组 |
| 45 | 2026-12-05 | lilygo_catalog（第 2 批） | 10 条 | ✅ 10 条 |
| 46 | 2026-12-05 | lilygo_catalog（第 3 批） | 10 条 | ✅ 10 条 |
| 47 | 2026-12-05 | lilygo_catalog（第 4 批） | 10 条 | ✅ 10 条 |
| 48 | 2026-12-05 | m5stack_product_library | 4 条（含 C61） | ✅ 4 条 |
| 49 | 2026-12-05 | lilygo_catalog（第 5 批） | 10 条 | ✅ 10 条 |
| 50 | 2026-12-05 | lilygo_catalog（第 6 批） | 10 条 | ✅ 10 条 |
| 51 | 2026-12-05 | lilygo_catalog（第 7 批） | 10 条 | ✅ 10 条 |
| 52 | 2026-12-05 | lilygo_catalog（第 8 批·收尾） | 11 条 | ✅ 11 条 |
| 53 | 2026-12-05 | waveshare_catalog（第 2 批） | 9 条 | ✅ 9 条 |
| 54 | 2026-12-05 | waveshare_catalog（第 3 批） | 10 条 | ✅ 10 条 |
| 55 | 2026-12-05 | waveshare_catalog（第 4 批） | 8 条（2 条重号已剔除） | ✅ 8 条 |
| 56 | 2026-12-05 | waveshare_catalog（显示模组） | 10 件 | ✅ 10 件 |
| 57 | 2026-12-05 | waveshare_catalog（触控墨水屏 + 传感器/执行器） | 11 件 | ✅ 11 件 |
| 58 | 2026-12-05 | m5stack_product_library（总线/存储单元） | Unit RS485、Unit RS485-ISO、Unit CAN、Unit Mini CAN、Atomic TFCard Base、Atomic RS485 Base、Atomic CAN Base；**并修了模块分类漏 rs485/can 的 bug** | ✅ 7 件模组，963 产物 |
| 59 | 2026-12-05 | waveshare_catalog（第 5 批） | C6-Relay-1CH-U、e-Paper ESP32 Driver Board、S3 Touch-AMOLED 1.43C / LCD 7C-BOX / LCD 1.47B / Touch-LCD 2、C6 Touch-AMOLED 1.64、C3-LCD 1.47、S3-LCD 1.47、ETH-8DI-8RO-C、Servo Driver | ✅ 11 条（1 条重号已剔除），996 产物 |
| 60 | 2026-12-05 | waveshare_catalog（GEEK/LCD + 显示模组收尾） | 4 板 + 7 模组 | ✅ 1008 产物 |
| 61 | 2026-12-05 | lilygo_catalog（价格回填） | 12 条缺价回填（含一次撤回重做） | ✅ 缺价 88 → 76 |
| 62 | 2026-12-05 | adafruit_esp32_library（传感器/执行器模组） | 8 件模组 | ✅ 8 件 |
| 63 | 2026-12-05 | sparkfun_esp32_library（Qwiic Mini dToF）+ 校验器查重 | 2 件模组 | ✅ 2 件 |
| 64 | 2026-12-05 | 站点层：三语一致性 | 修 10 个 i18n 漏键 + 加检查 | ✅ 0 error |
| 65 | 2026-12-05 | 站点层：交互实测 | 验收 62–67 | ✅ 1008 产物 |
| 66 | 2026-12-05 | lilygo_catalog（价格回填·变体级） | 12 条 | ✅ 缺价 76 → 64 |
| 67 | 2026-12-05 | waveshare（CN 商城价格） | 36 条，缺价 64 → 28 | ✅ 1008 产物 |
| 68 | 2026-12-05 | elecrow_catalog（商城价格） | 5 条，缺价 28 → 23 | ✅ |
| 69 | 2026-12-05 | 文档一致性校对 | 新增 `tools/check-docs.py`，修 4 处数字 | ✅ docs OK |
| 70 | 2026-12-05 | zephyr_catalog（交叉核对补缺） | 5 款 Waveshare；板卡 319 → 324 | ✅ |
| 71 | 2026-12-05 | 收尾：出处与口径 | 出处对照表 + check-docs 品牌行核对 | ✅ 三条检查全绿 |
| 72 | 2026-12-05 | 模组图片管线 + Waveshare 墨水屏模组 6 件 | 123/141 件有图 | ✅ |
| 73 | 2026-12-05 | 模组无图占位 | 18 件占位卡 | ✅ |
| 74 | 2026-12-05 | **资料矩阵**（独立库索引） | `/matrix/` 三语页 + matrix.json + scan_matrix | ✅ 1026 产物 |
| 75 | 2026-12-05 | **12 个库移入 `libraries/`** | 用 APFS 克隆（`cp -cR`，不额外占盘）把 12 个库放进本站目录树，矩阵页改为站内相对链接；移除 `/libs/` 别名；`libraries/` 加入 .gitignore；删掉矩阵页底部说明 | ✅ 0 error，1026 产物 |
| 76 | 2026-12-05 | 裁掉库内非网页文件 | 首版：删 PDF/表格/源码/文档目录；4.8 → 1.7 GB | ✅ |
| 77 | 2026-12-05 | 文档区块整块移除 | 2,607 区块 / 177 徽标 / 93 页文案 | ✅ 2.3 GB |
| 78 | 2026-12-05 | 子站返回入口 + 厂家库链接 | 5,722 页注入返回按钮 | ✅ |
| 79 | 2026-12-05 | 未引用大文件审计 | 缓存 619 MB + 无引用大图 165 MB | ✅ 1.5 GB |
| 80 | 2026-12-05 | 子站收缩为纯索引 | 卡片改指官网 861 条、删 838 详情页 | ✅ 1.4 GB |
| 81 | 2026-12-05 | 修 Heltec 失效 .md 链接 | wikiPages 改指官网，删 wiki/ 13 MB | ✅ 0 死链 |
| 82 | 2026-12-05 | **收口：推送 + 部署 + 文档** | `DEPLOY_LIBRARIES=0` 把库链接改指官网；新增 `docs/MATRIX-AND-LIBRARIES.md`；仓库 public + Pages 上线；HANDOFF/README/CHANGELOG 定稿 | ✅ 线上 13 页全 200 |
| 83 | 2026-12-05 | heltec_library（RadioCore / WSL / HaLow）+ um_library 精选数据 | 11 款开发板：Wireless Stick Lite V3、RadioCore RC32 / RCC6、HT-HC33 V2；EdgeS3[D]、OMGS3、FeatherS3 Neo、TinyWATCH S3、BLING!、TinyS2、TinyPICO Nano V4。板卡 324 → **335**，产物 1026 → **1059** | ✅ 0 error
| 84 | 2026-12-23 | 新品巡检（2026-12-22 报告）→ 21 款：Waveshare 7（S31-Zero / S31-4.3C / S3-RLCD-4.2C / C5-1.54 / C5-2.73 / C6-2.73 / P4-POE）、M5Stack 4（M5StampC6 / M5StampS3 Mini / 两款 AtomS3R Chatbot）、DFRobot 2（C5 N16R8 / C5-U N16R8）、UM 2（FeatherS31[D] / Smart 6 Port USB Hub）、WeAct 1（ESP32-S31-A）、Espressif 3（ESP-Mosaico / S31-CoreBoard-1 / S31-Korvo-1）、Elecrow 2（CrowPanel Advance 7.0 / 9inch HA Panel）；`SOCS` 加 `esp32-s31`，开发板上限 340→360、usb_ports 上限 4→8 | ✅ 0 error；板卡 335→**356**，产物 1059→**1122** |
| 85 | 2026-12-26 | 新品牌 **FoloToy** + 第 13 个资料库 | 5 款：AI Passport（ESP32-C3）、小葵 2.0 / Sunflower Buddy 2.0（S3）、旅伴博博 Bobo F-801（S3）、MagicBox M09（S3）、MagicBox M301（C5）；板卡 356 → **361**（开发板 345 → 350），产物 1122 → **1140**；新库 `folotoy_catalog` 9 款产品 | ✅ 0 error |
| 86 | 2026-12-26 | **AI Passport Motion (P-20)** 补入 | QMI8658A 六轴 → `imu: 6-axis`；定价 249 元 / 早鸟 139 元；板卡 361 → **362**（开发板 350 → 351），产物 1140 → **1143**；folotoy_catalog 9 → 10 款 | ✅ 0 error |
| 87 | 2026-12-29 | 每周巡检：Waveshare 4 + M5Stack 1 | Waveshare ESP32-C5-Touch-AMOLED-1.8 / ESP32-P4-WIFI6-Touch-LCD-3.5 / ESP32-S3-LCD-2.8 / ESP32-S3-Touch-AMOLED-2.16；M5Stamp ESP32P4X Module；板卡 362 → **367**（开发板 351 → 356），产物 1143 → **1158** | ✅ 0 error |

### 批次 31 剩余清单（Adafruit）

- [ ] 不排除：PyPortal / Metro M4 AirLift / Metro M7（混合主控）、AirLift 协处理器板

## 每批的处理顺序

1. 读该目录 `README.md` 与 `catalog.json` 的字段结构。
2. 筛 ESP32 系列产品，按 URL/SKU 与 `data/boards.json` 去重；SKU 变体（只换排针/天线/外壳）不单列。
3. 只填资料里写明的字段；缺的留 `null`，`data_status` 记 `partial` 并在 note 里写明缺什么。
4. 图片走 `tools/import_images_manifest.py`（1000×750 WebP、纸色底），`source_page` 记产品页。
5. `validate.py` → 修数据不改校验器（除非枚举确实不够，像 P4 的 5 路 UART）。
6. `build.py` + `build.py --check`，抽查详情页/品牌页渲染（headless Chrome 截图）。
7. 更新 `CHANGELOG.md`、`COVERAGE.md`、`COVERAGE-GAPS.md`、`SOURCES.md`、`验收记录.md`、`HANDOFF.md` 与本文件。

## 已知判断口径

- 品牌按**厂商**记，不按经销商：Adafruit 卖的 Espressif 板记 `espressif`，Unexpected Maker 的板记 `unexpected-maker`。
- 混合主控板（SAMD51 / i.MX RT + ESP32 协处理器，如 PyPortal、Metro M4 AirLift）**不入库**：主控不是 ESP32 系列。
- AirLift / WiFi 协处理器小板属于「给别的板加 Wi-Fi」，也不作为独立板卡入库。
- 只换排针、天线接口、外壳的 SKU 合并到主记录，在 editorial.note 里说明。

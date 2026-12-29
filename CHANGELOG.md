# CHANGELOG

## 2026-12-29 · v1.3.6

### feat: 新品标志 + 只看新品筛选

- `data/boards.json` 每个板卡新增 `new` bool；批次 87 新入库的 5 款为 `true`（其余 false）。`tools/validate.py` 的 `BOARD_KEYS` 加入 `new` 并做 bool 校验。
- 首页卡片、详情页的「新品」徽标（`.pill.new`，三语：新品 / 新品 / New）。
- 「更多条件 → 状态」新增「只看新品」复选框，`?new=1` URL 同步；已选条件条可移除，`bestRemoval` 也会算它。
- 首页 500 → **503 KB**（gzip 42.1 → 42.2 KB）；index 的 board 增 `nw` 字段供筛选；build 仍 1158 文件。
- `docs/DATA.md` 补 `new` 字段说明、README 筛选清单、验收记录 30c。
- 校验：`validate.py` 0 error、`build.py --check` 1158 文件一致、`check-docs.py` docs OK。

## 2026-12-29 · v1.3.5

### 批次 87：每周巡检发现 5 款新品

- Waveshare 4 款：`waveshare-esp32-c5-touch-amoled-1-8`、`waveshare-esp32-p4-wifi6-touch-lcd-3-5`、`waveshare-esp32-s3-lcd-2-8`、`waveshare-esp32-s3-touch-amoled-2-16`（docs sitemap lastmod 12-28/29）。
- M5Stack 1 款：`m5stack-m5stamp-esp32p4x-module`（ESP32-P4NRW32X，400MHz 双核，16MB/32MB，USD 12.95，created_at 12-25）。
- 计数：板卡 362 → **367**（开发板 351 → **356**）；产物 1143 → **1158**；首页 494 → **500 KB**（gzip 41.6 → 42.1）；图片 / CSS 367；≥2 来源 344/367；缺价 38 → 42。
- 4 款 Waveshare 价格未抓到 → `price: null`、`data_status: partial`；M5Stamp 用 `soc: esp32-p4`（现约定）并在 note 写 P4X。
- 文档：`docs/NEW-PRODUCT-CHECK-2026-12-29.md`、SOURCES §21、HANDOFF / COVERAGE / GAPS / README / 验收记录 / DATA-QUALITY。
- 校验：`validate.py` 0 error、`build.py --check` 1158 文件一致、`check-docs.py` docs OK。

## 2026-12-27 · v1.3.4

### feat: 屏幕类型筛选增加「无屏幕」

- `assets/filter.js`：`DTYPES` 加 `none`，新增 `dtypeLabel()`；已选条件条与「去掉后能恢复最多结果」的建议都显示「无屏幕」。
- `tools/build.py`：「更多条件 → 屏幕类型」现在有 5 个复选项（OLED / TFT / 电子墨水屏 / LCD / 无屏幕）；索引里每板的 `dt` 对无屏板从 `null` 改成 `"none"`，这样筛选能命中。
- i18n 新键 `enum.dtype_none`：无屏幕 / 無螢幕 / No screen。
- URL：`?dtype=none` → 171 张（默认不含 11 个裸模组；勾「包含需另购的扩展模组」后 182）；`?dtype=oled,none` → 209（同一条件内 OR）。
- 首页 493 → 494 KB（gzip 41.6 不变）；产物 1143 不变。
- 校验：`validate.py` 0 error、`build.py --check` 1143 文件一致、`check-docs.py` docs OK。

## 2026-12-26 · v1.3.3

### 补 AI Passport Motion (P-20)：六轴体感版

- 新板卡 `folotoy-ai-passport-motion`（FoloToy AI Passport Motion，P-20）：ESP32-C3 · 8MB Flash · 无 PSRAM · 240×320 屏 · 3 键 · ES8311 · 500mAh · 60×95×8.5mm，与 P-10 同模；差别是 **QMI8658A 六轴传感器**（`imu: 6-axis`）。
- 定价 249 元、早鸟 139 元写进 note 与 price（CNY 249）；新增来源：ai-passport 仓库 `motion-input-games.zh_CN.md`（Motion 版 / 标准版对比）+ P-20 官方指南。
- 原 `folotoy-ai-passport` 的 editorial.note 改为「标准版无体感传感器，Motion P-20 另列」；P-10 的 good/bad 文案不变。
- 资料库 `folotoy_catalog` 加 P-20 卡片：9 → **10 款产品**、新增 `images/ai-passport-motion.webp`（53 KB）、封面重拍；`data/matrix.json` 合计 3,620 → **3,621 条**。
- 计数：板卡 361 → **362**（开发板 350 → **351**），产物 1140 → **1143**，首页 493 KB（gzip 41.6），图片 / CSS 362，≥2 来源 339/362。
- `validate.py` 0 error、`build.py --check` 1143 文件一致、`check-docs.py` docs OK。

## 2026-12-26 · v1.3.2

### 新品牌 FoloToy：5 款板卡 + 第 13 个资料库

- 新品牌 `folotoy`：`data/brands.json` 加品牌介绍（2023 · 上海）；`tools/lib.py` 的 `BRANDS` 加 `folotoy`（12 → 13 个）；`tools/validate.py` 的品牌数校验改为对齐 `lib.BRANDS`。
- 5 款板卡：`folotoy-ai-passport`（ESP32-C3）、`folotoy-sunflower-buddy`（小葵 2.0，ESP32-S3）、`folotoy-bobo`（旅伴博博 F-801，ESP32-S3）、`folotoy-magicbox-m09`（ESP32-S3）、`folotoy-magicbox-m301`（ESP32-C5）。
- 新资料库 `libraries/folotoy_catalog/`：9 款产品（AI Passport、4 款毛绒玩具、4 款 DIY 硬件）的独立资料页 + `data/products.json` + 9 张官网图 + 封面 `assets/img/matrix/folotoy_catalog.webp`；`data/matrix.json` 13 个库、合计 3,620 条记录。`tools/scan_matrix.py` 的 `ENTRIES` / `BRANDS` / `HOME` / `COUNT_JSON` 与 `tools/check-docs.py` 的 `LABEL` 同步登记。
- 数据：板卡 356 → **361**（开发板 345 → **350**，裸模组仍 11）；产物 1122 → **1140**；首页 486 → **492 KB**（gzip 41.0 → 41.5 KB）；图片 / CSS 356 → **361**；≥2 来源 333 → **338/361**；缺价 35 → 38。
- 5 张 1000×750 WebP 走 `import_images_manifest.py`；`board-images.json` 与 `board-thumbs.css` 只用 `html:not(.js) …,.card[data-id=…].in-view` 双选式规则。
- 文档：HANDOFF / COVERAGE / COVERAGE-GAPS / SOURCES §20 / BATCH-PROGRESS 85 / 验收记录 / DATA / MATRIX-AND-LIBRARIES / DATA-QUALITY；新增 `docs/FOLOTOY-2026-12-26.md`。
- 校验：`validate.py` 0 error、`build.py --check` 1140 文件逐字节一致、`check-docs.py` docs OK。

## 2026-12-23 · v1.3.1

### fix: 屏幕形状归类（圆形被记成方形）

- **7 款圆形屏 → `circle`**（原先 `square`）：`lilygo-t-watch-2021`、`lilygo-t-circle-s3`、`lilygo-t-circle`、`lilygo-t-display-s3-amoled-1-43`、`lilygo-t-encoder-pro`、`waveshare-esp32-s3-touch-amoled-1-43c`、`waveshare-esp32-s3-epaper-1-69-er2`。依据：LilyGO wiki 的「圆形」表述、Waveshare 商品页「1.43 英寸圆形触控 AMOLED」、ePaper 1.69 的 round 说明与产品图。
- **7 款 1:1 屏 → `square`**（原先 `rect`，多为批次 84 默认值）：`unexpected-maker-squixl`、`adafruit-funhouse`、`waveshare-esp32-c5-touch-lcd-1-54`、`waveshare-esp32-c5-touch-lcd-2-73`、`waveshare-esp32-c6-touch-lcd-2-73`、`m5stack-atoms3r-ai-chatbot`、`m5stack-atoms3r-cam-ai-chatbot`。
- 顺带修正 editorial 措辞：`lilygo-t-display-s3-amoled-1-43` 的「方形」→「圆形」、`lilygo-t-encoder-pro` 的「方屏」→「圆屏」、`lilygo-t-watch-s3-plus` 中文「小圆表盘」→「小方表盘」（英文原本就是 square）。
- 计数变化：circle 13 → **20**、square 24 → **24**（+7 进 −7 出）、rect 141 → **134**、无屏 178 不变。build 仍 1122 文件。
- 校验：`validate.py` 0 error、`build.py --check` 1122 文件一致、`check-docs.py` docs OK。

## 2026-12-23 · v1.3.0

### 批次 84：2026-12-22 新品巡检的 21 款全部入库

- 板卡 335 → **356**（开发板 324 → 345，裸模组仍 11）；产物 1059 → **1122**；首页 458 → 486 KB（gzip 38.7 → 41.0 KB）。
- **新 SoC**：`SOCS` 加 `esp32-s31`（三语 enum 标签同步）；开发板上限 340 → **360**；`usb_ports` 上限 4 → **8**（Smart USB Hub 有 7 个 USB-C 口）。
- Waveshare 7：ESP32-S31-Zero、ESP32-S31-Touch-LCD-4.3C、ESP32-S3-Touch-RLCD-4.2C、ESP32-C5-Touch-LCD-1.54 / 2.73、ESP32-C6-Touch-LCD-2.73、ESP32-P4-WIFI6-DB-POE-ETH。
- M5Stack 4：M5StampC6、M5StampS3 Mini、AtomS3R AI Chatbot Kit、AtomS3R-CAM AI Chatbot Kit（5 个 V1B 改版不单列）。
- DFRobot 2：FireBeetle 2 ESP32-C5 / C5-U 的 N16R8 版（套装不单列）。
- Unexpected Maker 2：FeatherS31[D]、Smart 6 Port USB Hub。WeAct 1：ESP32-S31-A。
- Espressif 3：ESP-Mosaico、ESP32-S31-Function-CoreBoard-1、ESP32-S31-Korvo-1。
- Elecrow 2：CrowPanel Advance 7.0-HMI、9inch Home Assistant Smart Control Panel（ESP32-P4）。
- 21 张 1000×750 WebP 入库；`board-images.json` / `board-thumbs.css` 同步 +21；每板来源 2 条（UM Hub 与 WeAct S31-A 各 1 条），333/356 有 ≥2 条。
- 7 款没有公开价（4 个 Waveshare、WeAct、Espressif CoreBoard-1/Korvo-1）→ `price: null`、`data_status: partial`；口径写进 `docs/SOURCES.md` 第 4 节。
- 文档：HANDOFF / COVERAGE / COVERAGE-GAPS / SOURCES / BATCH-PROGRESS / 验收记录 / README / DATA-QUALITY 同步；`docs/NEW-PRODUCT-CHECK-2026-12-22.md` 保留为巡检原报告。
- 校验（`DEPLOY_LIBRARIES=0`）：`validate.py` 0 error / 0 warning、`build.py --check` 1122 文件逐字节一致、`check-docs.py` docs OK。

## 2026-12-05 · v1.2.0（本地，未推送）

### 批次 83：Heltec 4 款 + Unexpected Maker 7 款

- 板卡 324 → **335**（开发板 313 → 324，裸模组仍 11）；产物 1026 → **1059**；首页 445 → 458 KB（gzip 37.5 → 38.7 KB）。
- Heltec（`heltec_library` 的 catalog 与面板正文）：Wireless Stick Lite V3（S3 + SX1262，无 OLED）、RadioCore RC32（S3R8 + 可选 LoRa/HaLow 模块）、RadioCore RCC6（C6 + SX1262）、HT-HC33 V2（S3R8 + MM6108Q 的 Wi-Fi HaLow 摄像头板）。
- Unexpected Maker（`um_library` 精选 `products.json` + 官方店/文档页）：EdgeS3[D]、OMGS3、FeatherS3 Neo、TinyWATCH S3（P10）、BLING!（Full 版）、TinyS2（`legacy`）、TinyPICO Nano V4。
- 每条都带 2 条来源（官方产品/商店页 + esp32s3.com、help.unexpectedmaker.com、tinys2.io 或 Pimoroni 经销商页），价格按官方 USD 折人民币参考区间。
- 图片：11 张 1000×750 WebP（原图取自两个本地库；带 alpha 的按内容裁边，避免卡片里图案过小）；`board-images.json` 与 `board-thumbs.css` 同步 +11。
- 数据口径写进 `docs/SOURCES.md` 第 4 节：FeatherS3 Neo 的 GPIO 22/21 冲突、TinyWATCH 无官方三维、Heltec 1.25 mm 电池座归 `jst-gh1.25`、EdgeS3[D]/OMGS3 双天线只能记 `pcb`。
- 文档同步：HANDOFF / COVERAGE / COVERAGE-GAPS / SOURCES / BATCH-PROGRESS / 验收记录 / README 的数字与优先级。
- 校验（`DEPLOY_LIBRARIES=0`）：`validate.py` 0 error / 0 warning、`build.py --check` 1059 文件逐字节一致、`check-docs.py` docs OK。
- 仍未推送 GitHub。

## 2026-12-05 · v1.1.0（收口）

### 推送、部署、文档定稿

- 仓库上线：https://github.com/airdiode/esp32-board-finder（public）。
- GitHub Pages 发布：https://airdiode.github.io/esp32-board-finder/ ，`main` 根目录，`.nojekyll` 已加。
- 新增 [docs/MATRIX-AND-LIBRARIES.md](docs/MATRIX-AND-LIBRARIES.md)：12 个离线库的清单、体积、处理流水线（scan → prune → audit → flatten → backlink）、上线策略、恢复方法、已知问题。
- `docs/HANDOFF.md` 更新为「已推送、已部署」口径，并写明**线上构建必须 `DEPLOY_LIBRARIES=0`**、本地与线上产物不同这一坑。
- README 补上线上地址、资料矩阵条目与 `DEPLOY_LIBRARIES` 规则。
- 收口状态：324 条板卡 / 141 件模组 / 1,026 个产物 / 12 个库（1.4 GB，不入库）/ 13 个品牌映射到 10 个库。
- 校验：`validate.py` 0 error、`build.py --check` 1026 文件一致、`check-docs.py` docs OK、线上 13 个关键页面全 200。

## 2026-12-05 · v1.0.99（本地）

### 准备上 GitHub：站点与 1.4 GB 资料库分离

- `libraries/`（12 个库，1.4 GB / 12,609 文件）不进仓库，已在 `.gitignore`；站点里原本指向它的 960 个链接会在构建时改写。
- 构建新增 `DEPLOY_LIBRARIES` 开关（默认 `1`，本地预览用）：
  - `DEPLOY_LIBRARIES=0` 时，矩阵页 12 张卡片指向各库官网（Zephyr 文档、M5Stack docs、Waveshare、Elecrow、LilyGO、Heltec、DFRobot、Seeed、SparkFun、Unexpected Maker、Adafruit），板卡/品牌页的「厂家资料库」按钮指向品牌官网。
  - `data/matrix.json` 为此新增 `home` 字段（12 条官网地址）。
- 提交前复查：生成站点里残留的 `libraries/` 内链 **0**。
- 新增 `.nojekyll`，避免 GitHub Pages 走 Jekyll 处理。
- 校验（均带 `DEPLOY_LIBRARIES=0`）：`validate.py` 0 error、`build.py --check` 1026 文件一致、`check-docs.py` docs OK。

## 2026-12-05 · v1.0.98（本地）

### 修：Heltec 库里失效的 .md 链接

- 那些链接来自 `wikiPages` 数据：每条既有本地 `path`（`wiki/**.md`，文件已随资料清理删除），也有官网 `url`。渲染时优先用了本地路径，所以整片点不开。
- 处理方式不是硬删，而是**改指官网**：模板改成 `href="${w.url||w.path}"`，并把数据里 147 条 `"path": "wiki/**.md"` 字段删掉——现在不存在可回退到本地的可能。
- 浏览器实测：打开任意产品弹层，页面内 `wiki` / `.md` 链接 3 条**全部是 `https://wiki.heltec.org/...`**，本地死链 **0**。
- 顺带删掉只剩图片、页面零引用的 `wiki/` 目录（243 个文件 / 13 MB）。
- 全库复查：12 个库、1,475 个页面的本地引用 **0 死链**。
- `validate.py` 0 error、`build.py --check` 1026 文件逐字节一致、`check-docs.py` docs OK。

## 2026-12-05 · v1.0.97（本地）

### 子站收缩成「纯索引」：删掉产品详情页，卡片直接跳官网

按你的意见——我们只做资料索引，真要看资料去官网。

- 新增 `tools/flatten_libraries.py`：把有产品详情页的库改成「卡片 → 官网产品页」。
- **改写卡片链接**：`products/<slug>/index.html` → 该产品的官网 URL（取自 `metadata.json` 的 `url`，Seeed 取自 `data/products.json` 的 `buy_url/wiki_url`），并加 `target="_blank" rel="noopener"`。
  - heltec_product_library 85、lilygo_catalog 115、m5stack_product_library 523、sparkfun_esp32_library 92、seeed_xiao_catalog 46
- **删除详情页 838 个** + `documents/` 全部资料（77 个目录，29+38 个文件），再删掉只给详情页用的 `metadata.json` / `documents.json` / `images.json`（4.3 MB）。
- 你举的那个例子 `/products/wifi-lora-32-v4-r2/index.html` 及其 pinmap PNG 现在返回 **404**，卡片改跳 `https://heltec.org/project/wifi-lora-32-v4-r2`。
- 文案同步：SparkFun 的「数据手册与原理图（PDF 已离线归档）」改成「点开卡片直达官网产品页」；Seeed 的「PDF 与数据手册 / 全部下载」整段删除，保留一句「官方数据手册在 files.seeedstudio.com」的指引。
- 保留：卡片要用的产品图、各库自己的筛选与搜索、以及全部**外部**官网/文档链接（未动）。
- zephyr_catalog 的 1,215 个板卡页未动：它没有下载文件，那些页面本身是该站的规格索引，索引页靠 JS 动态链过去，删了会断。
- 体积：1.5 GB → **1.4 GB**（12,609 个文件）；复查 12 个库入口全部 200、逐页引用 0 缺失。
- `validate.py` 0 error、`build.py --check` 1026 文件逐字节一致、`check-docs.py` docs OK。

## 2026-12-05 · v1.0.96（本地）

### 审计：12 个库里没人用的大文件，回收 784 MB

新增 `tools/audit_libraries.py`：把每个库里所有 html/css/js/json 的文本拼起来，逐个图片文件检查「相对路径 / 文件名 / URL 编码形式」是否出现在任何页面里；同时单独统计下载缓存目录。

| 类别 | 内容 | 回收 |
|---|---|---:|
| 下载缓存 | `_raw/`、`raw/`、`.venv/`、`__pycache__/` 共 4,177 个文件（含 sparkfun 一个 29 MB 的 gif 缓存） | **619 MB** |
| 无人引用的大图 | ≥100 KB 且页面从不提及，最大的是 heltec `wiki/_assets` 里的 3.6 MB PNG、um_library 的 3 MB 商品图、各库根目录的 `preview-*.png` 截图 | **165 MB** |

- 删除前逐一验证过：`grep` 确认没有任何页面引用 `_raw/`、`raw/`、`wiki/_assets/`（heltec 259 个页面里 0 处提及）。
- 删后复查：12 个库入口全部 200，逐页爬引用 **0 缺失**。
- **顺带修了 heltec_library 的文档残留**：它的卡片徽标和统计是 JS 模板渲染的（`${p.docs.length} 文档`），之前的清理没覆盖到；已删掉徽标、文档段落与「Wiki」标签，并把头部硬编码的「899.4 MB」改成实时计算的 271.5 MB。sparkfun 的「549.0 MB 离线资料体积」同理改为 163.3 MB。
- 体积：2.3 GB → **1.5 GB**（14,500 个文件）；矩阵页合计 1,499 MB。
- `validate.py` 0 error、`build.py --check` 1026 文件逐字节一致、`check-docs.py` docs OK。

## 2026-12-05 · v1.0.95（本地）

### 修：详情页「同芯片的另外几块」图片不显示

两个原因叠加，都修了：

1. **缩略图样式表没加载**：`board-thumbs.css` 之前只在首页和品牌页引入，详情页的关联卡片因此拿不到 `background-image`。现在 `page in ("home","brand","board")` 三个页面都引入。
2. **缩略图脚本也没加载**：`thumbs.js`（负责给可视区卡片加 `.in-view`）只在 `home` 和 `brand` 页 import，详情页永远加不上这个类，即使 CSS 在也没用。`app.js` 里改成 `page === 'brand' || page === 'board'`。

顺手加固：**禁用 JS 时也能看到图**——`<html>` 上加了 `js` 标记类，规则改成
`html:not(.js) .card[data-id=X] .card-media, .card[data-id=X].in-view .card-media{…}`，
无 JS 直接显示、有 JS 仍按可视区懒加载。

- 期间我第一版把两条选择器写成了 `s1{…},s2{…}`（CSS 非法），第二条被浏览器整条丢弃，页面依旧空白；用探测页读 `getComputedStyle` 才发现，改成 `s1,s2{…}` 后正常。
- 验证：详情页关联卡片 3 张图全部显示（M5Stack CoreS3 页 → Adafruit Feather / Heltec Capsule Sensor / Elecrow 2.1" 旋钮屏）；品牌页在 `--disable-javascript` 下同样显示。
- `validate.py` 0 error、`build.py --check` 1026 文件逐字节一致、`check-docs.py` docs OK。

## 2026-12-05 · v1.0.94（本地）

### 子站加「← 资料矩阵」返回，选板器加「厂家资料库」

- **每个子站页面都加了返回入口**：`tools/inject_matrix_backlink.py` 在 5,732 个 HTML 的 `</body>` 前插入一个浮动胶囊按钮（左下角、内联样式、无外部依赖），按页面深度自动算相对路径（`../../matrix/`、`../../../matrix/` …），已注入 **5,722 页**（10 个无 `</body>` 的跳过）。
- **选板器指向厂家独立站**：`data/matrix.json` 每条库记录新增 `brands` 字段（如 `waveshare_catalog → ["waveshare"]`），构建据此生成 `BRAND_LIBRARY` 映射。
  - 板卡详情页的动作按钮新增「**厂家资料库 ↗**」（与 官方页面 / 官方文档 并列），指向该品牌库的**首页**，不指向具体产品。
  - 品牌页头部同样加了「厂家资料库 ↗」。
  - 三语标签：厂家资料库 / 廠家資料庫 / Brand library。
  - 无独立库的品牌（Espressif、WeAct）不显示该按钮。
- 12 个品牌里的 10 个已有库；`heltec` 同时存在两个库时取 `heltec_library`。
- 构建仍 1026 个文件；`validate.py` / `build.py --check` / `check-docs.py` 全绿。

## 2026-12-05 · v1.0.93（本地）

### 文档区块整块移除，而不是留个空文件名

- 上一版把指向已删 PDF 的链接改成了纯文本（如 `HT-HC01_V2_SDIO.PDF`），名字还在、点了没用——按你的意见**整块删掉**，让用户直接去官网找。
- 具体清掉三类痕迹：
  1. **产品页的「产品文档」区块**：表格行逐条移除，表格空了就连同 `<h2>产品文档 <small>3 份</small></h2>` 与整个 `<section id="docs">` 一起删。
  2. **卡片上的「· N 文档」徽标**：清掉后卡片只剩「11 图」。
  3. **页头的统计与文案**：「387 文档 / 485.5 MB 文档体积」整项删除，副标题从「图片与文档，已离线归档，可直接检索与下载」改为「图片，已离线归档」；「按文档数」排序项也去掉。
- 一共移除 **2,607 个文档区块**、**177 处徽标**、**93 页的文档措辞**。
- 中途踩了一个坑并回退：第一版清理把 59 万个普通链接当成失效链接删了（路径解析没有 URL 解码、也没限定扩展名）。**整目录重新克隆后重做**，改成只处理「文档类扩展名 + 目标确实不存在」，并对 `/`、`?`、`http` 开头的一律跳过。
- 新规则同时保证：文档目录里**被页面显示的图片**（pinmap 接线图）保留，PDF 一律不保留。
- 体积：4.8 GB → **2.3 GB**（19,123 个文件，PDF/MD 各 0）；12 个库入口与逐页引用复查 **0 缺失**。

## 2026-12-05 · v1.0.92（本地）

### 裁掉 12 个库里的非网页文件（4.8 GB → 1.7 GB）

- 新增 `tools/prune_libraries.py`：只保留网页需要的内容（HTML/CSS/JS/JSON/图片/字体），删掉 **PDF 1,965 MB**、表格（xlsx/csv）、源码（py/pyc/so/dylib）、CAD（step/stl/dwg）、演示文稿，以及 `_raw/`、`raw/`、`scripts/`、`_pylib/`、`_build/`、`documents/` 这些下载目录，共 **11,191 个文件 / 2,610 MB**。
- 删文件会让页面上的「下载文档」链接变死链，所以同一步把 **2,531 条本地文档链接**（pdf/md/xlsx/csv/zip…）改成纯文本并标注「本地文档已随资料清理移除」。
- **修了一个我自己造成的回归**：`documents/` 里有页面要显示的 pinmap PNG，整目录删掉后 27 张图 404；已从原件恢复（只回图片，不回 PDF），复查后 12 个库的本地引用 **0 缺失**。
- 矩阵页封面用清理后的页面重拍，尺寸/条目数同步刷新（合计 1,661 MB）。

## 2026-12-05 · v1.0.91（本地）

### 资料矩阵：12 个独立库并排索引（不合并数据）

- 按反馈删掉矩阵页标题下的说明段（「这里并排放着 12 个独立的产品资料库…」）与底部说明（「点开任意一张卡片会进入那个库自己的页面…」），三语同步移除 `matrix.lede` / `matrix.note` 键及其 CSS 规则；页面现在只有标题 + 合计 + 卡片。
- **12 个库移入本站目录树**：`libraries/<库名>/`（≈4.8 GB，用 `cp -cR` APFS 克隆，磁盘占用未增加）。矩阵页链接改为站内相对路径（`../libraries/...`），`serve.py` 的 `/libs/` 别名随之移除；`libraries/` 已加入 `.gitignore`，不进入版本库。
  - 说明：沙箱不允许删除 `~/Downloads` 下的内容，所以是**克隆**而非真正移动，原件仍在原处；你确认无误后自行删除 `~/Downloads/板子` 下这 12 个目录即可（`vendor`、`bookmark_cleanup` 未动）。

按你的要求，**各库保持完全独立**：不复制、不重做、不并入 `boards.json` / `modules.json`。本站只做一张索引页。

- 新增 `/matrix/`（三语）：12 张卡片，每张有**该库自己首页的真实截图**、条目数、磁盘占用、更新日期、一句话范围说明，点开直接进入那个库自己的页面。
- 新增 `tools/scan_matrix.py` → `data/matrix.json`：扫描 `~/Downloads/板子` 下 12 个库，读各自 `index.html` 标题与 catalog JSON 的真实条目数，`--covers` 会用无头 Chrome 重拍封面（720×452 WebP，共 292 KB）。
- `tools/serve.py` 增加**只读 `/libs/` 别名**指向 `~/Downloads/板子`，本站页面里的库链接在本地预览时可直接打开；做了路径穿越校验（`/libs/../../etc/passwd` → 404）。
- 索引里的数字（条目数合计 **3,611**）：

| 库 | 条目 | 磁盘 |
|---|---:|---:|
| Zephyr 支持硬件 | 1215 | 263 MB |
| Waveshare 产品目录 | 574 | 142 MB |
| M5Stack 产品资料库 | 523 | 263 MB |
| Elecrow 产品目录 | 517 | 551 MB |
| Adafruit ESP32 | 209 | 115 MB |
| DFRobot 开发板 | 134 | 215 MB |
| LILYGO 产品资料库 | 115 | 119 MB |
| SparkFun ESP32 | 92 | 1082 MB |
| Heltec 资料库 / 产品库 | 85 / 85 | 1002 / 745 MB |
| Unexpected Maker | 39 | 259 MB |
| Seeed XIAO | 23 | 135 MB |

- 导航新增「资料矩阵」；构建 1023 → **1026** 个文件；`validate.py` / `build.py --check` / `check-docs.py` 全绿。

## 2026-12-05 · v1.0.90（本地）

### 无图模组用占位卡，不再留空

- 18 件没有产品图的模组，原来卡片顶部是一片空白；现在构建统一输出 `.module-media.is-empty`——浅色斜纹底 + 右下角「暂无产品图 / 暫無產品圖 / No product photo yet」（三语走 i18n 新增键 `modules.no_photo`）。
- 占位是**纯 CSS + 一行标记**，不加图片资源；以后补到图只要再跑 `tools/import_module_images.py`，`image` 一填上占位自动消失，模板不用改。

### 一次失败的尝试，已回退

- 顺手想自动裁掉产品图的白边（Adafruit 的图底色其实是灰 178，Seeed 有些是 210×157 的小缩略图）。
- 第一版阈值 18 对灰底无效；改成"边框像素中位数 + 自适应容差"后又**过裁**：部分图只留下一个小色块，主体占比从 23% 掉到 9%。
- 结论：**不做默认裁剪**。`--trim` 保留为可选开关并注明"对低对比度图会过裁"，123 张图已按原样重新导入。
- 另记：`grove-oled-0-96` 等 3 张 Seeed 图源文件本身只有 210×157，放大后主体偏小，属源图质量问题，后续可换更大的官方图。

- 模组 141 件（123 有图 / 18 占位）；板卡 324；构建 1023 文件；三条检查全绿。

## 2026-12-05 · v1.0.89（本地）

### 模组也能看产品图了（123/141 件）+ 再补 6 件墨水屏模组

**模组图片管线（新）**

- 新增 `tools/import_module_images.py`：和板卡图片同一套做法（4:3、1000×750、`#F4F1E8` 底、WebP q84），但写到 `assets/img/modules/`，并回填 `modules.json` 的 `image`、`data/module-images.json`、`assets/module-thumbs.css`。
- 模组卡片新增 `.module-media`（4:3 缩略图）与 `align-items: start`，**没有图的卡片不会被有图的拉高**。
- `validate.py`：`MODULE_KEYS` 加入可选 `image`；`image` 不作为必填（有的型号只有文档页、没有产品图）。

**图片来源（123 件）**

1. **80 件**用本地目录里已有的官方产品图：M5Stack `products/<slug>/images`、SparkFun `products/<slug>/images`、DFRobot `images/<pid>/00.jpg`、Elecrow `images/<slug>/1.jpg`、Waveshare `images/<slug>.jpg`、Adafruit `images/<pid>-0.jpg`。
2. **37 件**按官方页面抓：Adafruit / DFRobot / SparkFun 用页面自己的 `og:image`（天然属于该产品）；Seeed 的 wiki 页 `og:image` 只是通用 logo，改为要求图片路径包含该页 slug，**自动丢掉抓到的"相关产品"错图**（第一版就踩了：4 位显示抓到了 Raspberry Pi Base HAT 的图）。
3. **18 件仍无图**：M5Stack 6（文档站是 JS 应用，抓不到静态图）、Seeed 3、Adafruit 3（老产品 `og:image` 已 404）、Elecrow 3（产品页 404）、SparkFun 3。

**新增 6 件模组**（都带图）：2.13" e-Paper (B) 黑白红 250×122、2.15" HAT+ (G) 四色 296×160、3.6" HAT+ (E) E6 全彩 600×400、4.26" HAT 800×480、6" HD 1448×1072、7.8" 1872×1404。

- 扩展模组 135 → **141 件**；板卡 324；构建 **1023** 文件不变（模组页是单页）；首页 445 KB。
- `check-docs.py` 又抓出 5 处模组数失效 + 1 处 Waveshare 品牌行，已同步。

## 2026-12-05 · v1.0.88（本地）

### 收尾：出处说明与口径统一

- `COVERAGE-GAPS.md` 的品牌表有多处过期：Espressif 写 17（实际 10）、M5Stack 模组写 16（实际 37）、Adafruit 模组 7（实际 25）、SparkFun 模组 7（实际 18）。已全部改正。
- 新增 **「12 个目录 → 品牌」出处对照表**，把两件容易被误解的事写清楚：
  - `vendor` 是 pdfplumber / Pillow 等 **Python 依赖**，`bookmark_cleanup` 是**浏览器书签**——都不是品牌资料，跳过；
  - **Espressif（10 板）与 WeAct（7 板）的出处不在 `~/Downloads/板子` 里**，来自 espressif.com 官方 devkit/module 页与 weactstudio.com / 官方 GitHub，已在表里注明。
  - `zephyr_catalog` 的定位写清楚：**交叉核对源**，其余 ESP32 板属 Olimex / Wemos / Kincony / Makerfabs 等不在 12 个品牌内，按范围规则不收。
- `tools/check-docs.py` 增加**品牌行核对**（每个品牌的开发板数与模组数）。写这条检查时发现它自己有个 bug：先算出 `brand_bad`，随后又被原来的 `bad = []` 清空，导致断言失败被吞掉。已修；修完用"把 M5Stack 模组改成 16"做注入测试，能正确报出 `M5Stack: modules 16 → real 37`。
- 三条检查现在全绿（退出码均为 0）：`validate.py` 0 error、`build.py --check` 1023 文件逐字节一致、`check-docs.py` docs OK。
- 数据未变：板卡 324、模组 135、图片 324、构建 1023 文件。

## 2026-12-05 · v1.0.87（本地）

### 用 Zephyr 板级定义反查缺口，补 5 款 Waveshare 板

- 之前把 `zephyr_catalog` 当成"别的 RTOS 的板卡清单"没细看。这轮把它当**交叉核对源**：1215 条板级定义里筛出 123 条含 ESP32 的，与我们 319 条记录按名称比对，去掉命名变体后仍有真缺口。
- 补 5 款（只有这 5 款同时满足"本地有产品图 + 属 12 个品牌"）：
  - **ESP32-P4-WIFI6**（32MB Flash、以太网、CAN，Zephyr 定义里**没有** Wi-Fi/蓝牙条目）
  - **ESP32-P4-WIFI6-Dev-Kit**（16MB、Zephyr 定义里**有** Wi-Fi 与蓝牙——与基础板不同）
  - **ESP32-S3-Matrix**（4MB、Zephyr 有 Display + LED strip，点阵尺寸未标注）
  - **ESP32-S3-RLCD-4.2**（16MB、RTC、SDHC；英寸取自型号名）
  - **ESP32-S3-Touch-LCD-2.8B**（16MB、RTC、SD；英寸与触摸取自型号名）
- **没有硬填的字段**：分辨率、尺寸、价格一律留空（Waveshare 参数表未发布、CN 商城无此型号），`data_status=partial` 并在 note 写明"字段取自 Zephyr 板级定义"。P4-WIFI6 基础板的 `wifi` 记为空数组而不是猜成有 Wi-Fi。
- 顺手修了一个枚举错误：`display.interface` 我写了 `mipi-dbi`，校验器不接受（只允许 spi/i2c/rgb/mipi/parallel/qspi），已改为 `mipi`。
- 板卡 319 → **324**（313 开发板 + 11 裸模组）；Waveshare 61 → 66；构建 1008 → **1023**；首页 445 KB / 37.5 KB gzip；缺价 23 → 28（新增 5 条都没价）。
- `check-docs.py` 当场抓出 6 处因这次改数据而失效的文档数字，已全部同步。

## 2026-12-05 · v1.0.86（本地）

### 文档一致性校对 + 新增 `tools/check-docs.py`

- 发现 4 处文档数字与实际不符（都是"改了数据没回头改文档"造成）：
  1. `COVERAGE.md` 的 Espressif 仍写 **17** 款开发板，实际 **10** 款（表格合计 315 ≠ 真实 308）。
  2. `README.md`、`HANDOFF.md`、`验收记录.md` 的首页体积仍写 **448 KB**，实际 **438 KB**（上一批补价格后首页反而变小了，因为"未标价"标签变少）。
  3. `HANDOFF.md` 的 CSS 规则数写 320，实际 **319**（320 是含注释行的误计）。
- **新增 `tools/check-docs.py`**：从 `boards.json` / `modules.json` / 产物直接算 11 个真实值（板卡、开发板、裸模组、模组、图片、CSS 规则、产物数、首页 KB、gzip KB、来源比例、缺价数），再按 21 条正则比对 README / HANDOFF / COVERAGE / SOURCES / 验收记录，**不一致退出码 1**。今天跑出来正好抓住上面 4 处。
- 修完后 `python3 tools/check-docs.py` 输出 `docs OK: all key numbers match the data`。
- 板卡 319、模组 135、构建 1008 文件、`validate.py` 0 error 均不变。

## 2026-12-05 · v1.0.85（本地）

### Elecrow 价格：Magento 搜索页 + 商品页 itemprop（5 条）

- Elecrow 商城是 Magento，**搜索页与商品页用 `curl` 就能拿到服务端渲染的价格**（不像 Waveshare 要无头渲染）。
- 做法：搜索 `catalogsearch/result/?q=<型号>` → 从 `a.product-item-link` 里挑标题同时含"尺寸"和"e-paper/round/rotary"的项 → 打开商品页取 `itemprop="price" content="…"`。
- 回填 5 条：CrowPanel 2.13" $11.90 → ¥110–120、4.2" $26.90 → ¥245–275、5.79" $31.90 → ¥295–325、1.28" 圆屏 $16.90 → ¥155–170、2.1" 旋钮屏 $35.70 → ¥330–365。
- **1.54 / 2.9 / 3.7 英寸三款商城已无对应 CrowPanel 商品**（搜索只返回裸屏与 2.13/4.2/5.79 三款 HMI），确认后留空。
- 缺价 28 → **23 条**（LilyGO 8、Waveshare 9、Elecrow 3、WeAct 2、Heltec 1）。
- 板卡 319、模组 135、构建 1008 文件不变。

## 2026-12-05 · v1.0.84（本地）

### 突破 Waveshare 价格封锁：改用 CN 商城 + 无头渲染（36 条）

- 之前一直以为 Waveshare 价格拿不到：`www.waveshare.com` 被 Cloudflare 拦（403 `Just a moment...`）。
- 这轮换了三个入口重试，发现 **`www.waveshare.net/shop/<型号>.htm`（中国商城）返回 200**；价格由 Vue 客户端渲染（HTML 里只有 `v-html="tax_price(sale_price)"`，没有数字），所以用无头 Chrome `--dump-dom` 渲染后再取 `.line-right sale-price`。
- 回填 **36 条人民币价**（直接是 CNY，不需要 USD 折算）：例如 ESP32-S3-Touch-LCD-5 ¥199、Touch-LCD-7 ¥199、Relay-6CH ¥159、ETH-8DI-8RO ¥248、C6-Relay-1CH-U ¥116、C3-LCD-1.47 ¥53、PhotoPainter ¥474。
- 价格随屏幕尺寸单调递增，抽查一列即可验证合理（¥53 起、¥199 中段、¥474 最大）。
- **9 条仍无价**：industrial 系列的 RS485/CAN/Relay 变体、e-Paper 驱动板、7C-BOX、Servo Driver —— CN 商城没有同型号页面（搜 `-1CH` 等变体全 404）。
- 缺价 64 → **28 条**（LilyGO 8、Waveshare 9、Elecrow 8、WeAct 2、Heltec 1）；来源 ≥2 从 260 → **298/319**。
- 板卡 319、模组 135、构建 1008 文件不变。

## 2026-12-05 · v1.0.83（本地）

### 价格回填：按“变体名”精确取价（12 条）

上一轮的宽松匹配错了一批，这轮改成**看变体名**：同一个商品页下列出多个变体时，按变体标题里的尺寸/型号取价，不再整页取区间。

| 板卡 | 依据的变体 | 价格 |
|---|---|---|
| T-Display S3 AMOLED 1.75 | `1.75 inch [H741-01]` + `1.75 inch Half Circle Convex Mirror` | ¥255–310 |
| T-Display S3 AMOLED 1.43 | `1.43 inch [H741]` | ¥220–245 |
| T-Camera S3 | `T-Camera S3 OV2640 / Fisheye / OV5640`（排除外壳 $2.99、线材 $0.39） | ¥160–255 |
| T-ETH-Lite S3 | `ESP32 S3 [H674]`（另两款是 Shield、另有经典 ESP32 版） | ¥135–150 |
| T-2CAN-FD | `T-2CAN FD [H784-A]`（另一变体是无 FD 的 T-2CAN） | ¥230–255 |
| T-Panel S3 Lite | `Lite S3 [H702]`（另有 RS485 / CANFD 版） | ¥330–365 |
| T-Circle S3 | `T-Circle S3 [H738]`（另有经典 T-Circle $8.40） | ¥220–240 |
| T-Dongle-S3-Dual | `T-Dongle S3 Dual` | ¥140–155 |
| T-PCIE | `T-PCIE 4MB / 16MB`（SIM 模块是另售变体，不计入） | ¥100–120 |
| T-Embed | 7 个机身变体（排除仅外壳/配件） | ¥260–335 |
| T3 LoRa32 | `T3 LoRa32 V1.6.1` 中国区变体 | ¥145–210 |
| T-SIM7600X | `SIM7600E-H / G-H 4MB / G-H 16MB` 中国区变体 | ¥600–845 |

- 关键发现：**1.43 与 1.75 英寸不是独立商品**，而是 `T-Display S3 AMOLED (DS)` 这个商品下的尺寸变体 —— 上一轮"搜不到就不填"其实漏了这条路径。
- 过程中被 Shopify **限流 429**，先回填已完整读到的 9 条，等 45 秒后补齐剩下 3 条并核对完整变体列表（避免用截断的前 6 个变体当区间）。
- 缺价 76 → **64 条**：LilyGO 20 → **8**（T-Watch 2019、T3S3、T3-TXCO、T7、T7 C6、T-A7670X、T5 2.7、T5 S3 Lite 确认商店里没有对应商品）；Waveshare 45、Elecrow 8、WeAct 2、Heltec 1。
- 板卡 319、模组 135、构建 1008 文件不变。

## 2026-12-05 · v1.0.82（本地）

### 交互实测：筛选、对比、移动端（数据未变，全部是验证）

- **筛选 URL 参数**：`?brand=lilygo&soc=esp32-c6` 实测可见卡片恰好 **4 张**（T-Knob / T-QT C6 / T-LoRa C6 / T7-C6），与数据统计一致；计数显示 4。
- **空状态**：`?brand=weact&soc=esp32-p4` → 0 结果、0 可见卡片，并给出可操作建议"去掉「weact」能恢复最多结果（9 款）"。
- **对比页**：`?ids=a,b,c` 渲染 3 列表头、**92 行矩阵**（41 行相同 / 51 行不同）；传 6 个 id 只保留前 **4**（4/4）；非法 id 被忽略（`not-a-real-board` 不报错，剩 1 块时提示"还没有选够对比的板子"）。
- **移动端**：新增 `tools/layout-probe.html`——同源 iframe 量 360/390/768px × 7 个页面。结果：所有页面 `scrollWidth == clientWidth`（无横向滚动），越界元素只出现在 `.chips` 横向条与对比表（`.compare-table-wrap { overflow-x:auto }` + `min-width:760px`，**设计如此**，可横滑）。
- 一开始我以为 390px 截图里被切掉的"≥2 按键""光照"是布局 bug，实测后确认那是 `.chips` 横滑条，滚一下就能看到——**没有改 CSS**。
- 验收记录新增 6 条（62–67）；板卡 319、模组 135、构建 1008 文件不变。

## 2026-12-05 · v1.0.81（本地）

### 修三语漏键：页面上曾出现 `board.field.cellular` 这种原始键名

- 症状：详情页"来源覆盖"一行在简体/繁体/英文里都出现了 `覆盖: 板载充电、蓝牙、board.field.cellular、…`。原因是 `spec_label()` 对未登记的 cover 值回退成 `board.field.<值>`，而 i18n 里根本没有这些键。
- 受影响的不止 `cellular`：扫全站后一共 **10 个** cover 值没有标签 —— `cellular`、`touch`、`laser`、`fingerprint`、`radar`、`rs232`、`ultrasonic`、`relay`、`motor`、`depth`（后 9 个都在模组来源里）。共 36 处页面显示错。
- 修复：三语各补 10 个 `board.field.*` 标签（蜂窝网络 / 觸控 / 激光测距 / 指纹 / 毫米波雷达 / RS232 / 超声波 / 继电器 / 电机驱动 / 深度相机）。
- **防复发**：把 cover → i18n key 的映射从 `build.py` 内联字典提成 `lib.COVER_LABEL_KEYS`（唯一来源），并给 `validate.py` 加检查——每个 cover 值必须在三种语言里都有标签，否则 error。已验证：删掉 zh-Hant 的 `cellular` 标签，校验器立刻报 `cover 'cellular' has no label in zh-Hant`。
- 顺带做了三语结构比对：319 块板 × 3 语言的规格行数、来源条数、功能卡数两两相等，**0 处不一致**。
- 板卡 319、模组 135、构建 1008 文件均不变。

## 2026-12-05 · v1.0.80（本地）

### 校验器加查重（结构性）+ SparkFun dToF 模组 2 件

- **`validate.py` 新增两项检查**：
  1. **同品牌同名**：把品牌前缀与符号去掉后比较，若两块板归一化名称相同 → error（防"同一块板录两次"）。
  2. **图片重复**：对 319 张产品图做 md5，不同板卡用同一张图 → error（防复制粘贴错图）。
  已验证不是死代码：往库里塞一条 `waveshare-esp32-s3-geek-copy` 后，校验器立刻报 `2 boards share the normalised name 'esp32s3geek'`；删除后恢复 0 error。
- 加检查前先做了人工审计：319 张图**无一张重复**、**无一张缺文件**；按名称做模糊比对列出的 60 多组"相似"经核对**都是不同型号**（尺寸不同、SoC 不同、带壳/不带壳），没有真重复。
- 新增 2 件模组：SparkFun Qwiic Mini dToF TMF8820（$15.50）、TMF8821（$16.50）。
- 这轮也确认了 **DFRobot 的 134 条目录里没有新的 ESP32 板**：DFR1221 / DFR1195 早已入库，DFR1120 LoRaWAN 终端未标明主控、DFR0222 Xboard 是 ATmega32u4——都不猜、不入库。
- 扩展模组 133 → **135 件**；板卡 319；构建 1008；首页 449 KB / 37.7 KB gzip；模组上限 140 → **170**。

## 2026-12-05 · v1.0.79（本地）

### Adafruit 传感器/执行器模组（8 件）

- 新增：CAN Pal（CAN 收发器）、DRV2605L 触觉驱动、MAX98357 立体声 3W 功放、VEML7700 光照、VL53L5CX 与 VL53L7CX（8×8 ToF，后者 90° 广角）、ADXL343 三轴加速度计、ChronoDot（DS3231 RTC）。
- 这批价格都是 Adafruit 官网实价折算（$3.95 ~ $19.95），不是估的。
- 分类计数：传感 35 → **40**、音频 6 → **7**、工业与总线 7 → **8**、存储 2 → **3**、全部 125 → **133 件**。
- **Elecrow 的 8 条缺价这轮没补上**：Elecrow 的 xlsx 目录没有价格列，官网页要按 Magento 搜索路径逐条找 URL，试了一条是 404，没继续猜 URL——宁可留着空价。
- 扩展模组 125 → **133 件**；板卡 319；构建 1008；首页 449 KB / 37.7 KB gzip。

## 2026-12-05 · v1.0.78（本地）

### LilyGO 价格回填，以及一次“填错又撤销”的教训

- 用 LILYGO 商店的 `search/suggest.json` 补价格：先搜到商品、再取 `.js` 变体价格，过滤掉 Only / Case / Cable / Antenna / Shield / Module / Adapter 这类配件变体，并要求 `max/min ≤ 3` 才写入。
- **第一版匹配太松，填错 15 条**：用了"去掉 s3 等词再比集合"的规则，于是
  `T-Encoder` 被配到 `T-Encoder Pro`、`T8`→`T8-C3`、`T-Dongle`→`T-Dongle-C5`、`T7`→`T7-S3`、`T-ETH-Lite-S3`→`T-ETH-Lite`（经典 ESP32 版）、`T-Circle`→`T-Circle-S3`。
  这些是**不同产品**，价格差一倍以上。
- 处理方式：**15 条全部撤销**（价格清空、source 的 price 覆盖移除、状态退回 partial 并注明缺价），然后改成**标题 token 完全相等**才接受，重跑得到 12 条。
- 最终缺价 88 → **76**（LilyGO 32 → 20、Waveshare 45、Elecrow 8、WeAct 2、Heltec 1）。
- 板卡 319、模组 125、构建 1008 文件均不变；首页 448 KB / 37.6 KB gzip。

## 2026-12-05 · v1.0.77（本地）

### Waveshare 收尾（4 板 + 7 模组）

- 新增板卡：ESP32-C6-GEEK、ESP32-S3-GEEK（USB 直插 + 1.14" ST7789）、ESP32-C6-LCD-1.3（240×240 方屏）、ESP32-S3-LCD-3.16（320×820 长条 RGB565 屏）。
- 新增模组：0.96 英寸**透明** OLED（SSD1312）、1.47 / 1.9 英寸触摸屏、0.85 / 1.83 英寸 IPS LCD、1.44 英寸 LCD HAT、**LR1121 多频段 LoRa 模组**（19×22mm 邮票孔，最高 22dBm）。
- **剔除 2 条不该入库的**：`ESP32-S3-Nano` 的参数表是三列对比表（R7FA4 / S3 / S3R8）串行混在一起，无法判断哪一列属于本板，**不入库**；`UGV-Rover-M2` 是整台 ROS2 履带车（上位机要自备树莓派），不是 ESP32 板卡，**不入库**。两条都记进 COVERAGE-GAPS 说明原因。
- 又剔除 1 条模组重号（`1.3inch LCD HAT` 已在库里）。
- 板卡 315 → **319**（308 开发板 + 11 裸模组）；扩展模组 118 → **125 件**；构建 996 → **1008**；首页 448 KB / 37.5 KB gzip。

## 2026-12-05 · v1.0.76（本地）

### Waveshare 第 5 批（11 条）

- 新增：ESP32-C6-Relay-1CH-U、e-Paper ESP32 Driver Board、S3-Touch-AMOLED-1.43C、S3-ETH-8DI-8RO-C、S3-Touch-LCD-7C-BOX、S3-Touch-LCD-2、S3-LCD-1.47 / 1.47B、C6-Touch-AMOLED-1.64、C3-LCD-1.47、Servo Driver with ESP32。
- **e-Paper ESP32 Driver Board 不含屏幕**：它是给"已有 Waveshare 墨水屏"的人用的驱动板，note 里明说，避免以为买了就有屏。
- **S3-LCD-1.47 用 USB Type-A 插头**（另几块是 Type-C），`usb_types` 如实写 `usb-a`。
- **C6-Relay-1CH-U 的 Wi-Fi 6 只有 2.4GHz**（对比 C5 那块的 2.4+5GHz 双频），note 里区分。
- 又剔除 1 条重号（`ESP32-S3-Touch-LCD-1.47` 早就在库里），批次从 12 条变 11 条。
- 板卡 304 → **315**（304 开发板 + 11 裸模组）；Waveshare 46 → 57；构建 963 → **996**；首页 442 KB / 37.3 KB gzip。
- 缺价 73 → **84 条**（Waveshare 41、LilyGO 32、Elecrow 8、WeAct 2、Heltec 1）。

## 2026-12-05 · v1.0.75（本地）

### M5Stack 总线/存储单元（7 件）+ 修模块分类漏项

- **修 bug：`工业与总线` 分类只统计 `rs232` 和 `mbus`**，导致 RS485 / CAN / 以太网 / PoE 模组**不出现在任何能力分类下**，只能用"全部"翻到。`tools/build.py` 的模组分类组补上 `rs485`、`can`、`ethernet`、`poe` 后，该分类 1 → **7 件**。
- 新增 M5Stack 单元：Unit RS485、Unit RS485-ISO（1000V 隔离、256 节点）、Unit CAN（CA-IS3050G）、Unit Mini CAN（TJA1051T/3）、Atomic TFCard Base（microSD）、Atomic RS485 Base、Atomic CAN Base。
- 分类计数：存储 1 → **2**（其余 sd_card 模组归在显示/其他组），工业与总线 1 → **7**；全部 111 → **118 件**。
- 扩展模组 111 → **118 件**；板卡 304；构建 963；首页 428 KB / 36.6 KB gzip。

## 2026-12-05 · v1.0.74（本地）

### Waveshare 模组第 2 批（11 件）+ 模组分类补齐

- 显示类：2.13 / 2.9 英寸 **触摸**墨水屏 HAT、3.97 英寸 e-Paper HAT+（800×480 4 级灰度）、7.5 英寸 e-Paper HAT、1.3 英寸 IPS LCD、2.23 英寸 OLED（128×32）、LCD1602 I2C（AiP31068L）。
- 传感/执行类：TOF MINI 测距（940nm VCSEL，0.02–4m）、UART 指纹模块 (F)（508 DPI，1000 枚）、Modulino 锁存继电器（掉电保持）、Modulino 电机驱动（MAX22211，3.8A/通道）。
- 模组分类计数变化：显示 30 → **37**、传感 33 → **35**、执行器 8 → **10**。
- **存储 1 / 工业与总线 1 没能补上**：Waveshare 目录里没有独立的 SD 卡模块或 RS485/CAN 转接模块（只有整块板和 USB 转换器），这两类要换 Seeed Grove 或 Adafruit 的货源，已记进 COVERAGE-GAPS。
- 扩展模组 100 → **111 件**；板卡 304；构建 963；首页 427 KB / 36.6 KB gzip；模组上限 110 → **140**。

## 2026-12-05 · v1.0.73（本地）

### Waveshare 显示模组（10 件，进 modules.json）

- 新增模组：1.22 英寸 e-Paper（192×176）、1.54 英寸 e-Paper (E)（**E6 全彩** 240×240）、5 英寸 e-Paper（960×552）、7.5 英寸 e-Paper (E)（**E6 全彩** 1024×600）、1.46 英寸 Touch LCD（412×412 圆屏）、1.85 英寸 Touch LCD（360×360）、1.83 英寸 Touch LCD（240×284）、0.71 英寸 DualEye LCD（160×160 双圆）、2.42 / 1.54 英寸 OLED（128×64，SSD1309）。
- 这些是**排针 SPI/I2C 面板**，`compatible_brands=null`（任意品牌都能接），没有硬绑 Waveshare 板子。
- `provides` 按实际能力填：纯显示只写 `display`，带触摸的写 `display` + `touch`；E6 全彩与黑白墨水屏在 note 里区分清楚。
- 扩展模组 90 → **100 件**；板卡仍 304；构建仍 963 个文件；首页 424 KB / 36.5 KB gzip。
- 模组上限 110，当前 100 —— **下一批前要把上限调到 140**。

## 2026-12-05 · v1.0.72（本地）

### Waveshare 第 4 批（8 条）

- 新增：S3-Touch-LCD-5（5" 800×480/1024×600）、-4.3、-7（7" 800×480）、-7B（7" 1024×600）、S3-RS485-RS232（隔离 RS485 + 隔离 RS232）、C5-Relay-1CH-U（C5 双频 + 10A 继电器 + 隔离 RS485）、S3-ETH-8DI-8RO、S3-POE-ETH-8DI-8DO。
- **重号自查**：写脚本时先按 slug 查了既有 46 条 Waveshare 记录，发现 `ESP32-S3-Touch-AMOLED-1.43` 与 `ESP32-S3-Touch-LCD-1.85` 已存在（只是官方 slug 与我的 id 不一致），直接剔除，避免同一块板出现两条记录。
- 触摸可选的两块（Touch-LCD-4.3）`display.touch=null` 而不是硬写 true；7B 的参数表没写接口与尺寸，只有屏和内存，相应字段留空。
- 板卡 296 → **304**（293 开发板 + 11 裸模组）；Waveshare 38 → 46；构建 939 → **963**；首页 423 KB / 36.5 KB gzip。
- 缺价 65 → **73 条**（Waveshare 30、LilyGO 32、Elecrow 8、WeAct 2、Heltec 1）。

## 2026-12-05 · v1.0.71（本地）

### Waveshare 第 3 批（10 条）

- 新增：C6-LCD 1.28（圆屏）/ 1.47、C6-Touch-LCD 1.28（圆屏触摸）/ 1.54、S3-LCD 1.28（圆屏 + IMU）/ 1.85（IMU + RTC + PCM5101 + 麦）/ 2、S3-ePaper 1.69-ER2（**E6 全彩 400×400，32MB Flash**）、S3-RS485-2CH（双路隔离）、S3-Relay-1CH（10A + 隔离 RS485）。
- 参数表信息量差别很大：1.47 与 2 英寸两页只给了屏幕驱动与 SD 位，**分辨率如实留空**，没有按同系列"应该也是 240×240 / 320×240"去补。
- 这批全部 `price=null`（Waveshare 官网 Cloudflare 拦截），`data_status=partial` 并在 note 写明"缺官方报价"。
- 板卡 286 → **296**（285 开发板 + 11 裸模组）；Waveshare 28 → 38；构建 909 → **939**；首页 413 KB / 36.0 KB gzip。
- 缺价记录 55 → **65 条**（LilyGO 32、Waveshare 22、Elecrow 8、WeAct 2、Heltec 1）。

## 2026-12-05 · v1.0.70（本地）

### Waveshare 第 2 批（9 条）+ 价格回填

- 新增：ESP32-S3-RS485-CAN、ESP32-S3-CAN-2CH（双路隔离 CAN）、ESP32-S3-Relay-6CH、ESP32-C6-Touch-AMOLED-2.16、ESP32-C6-LCD-1.9、ESP32-S3-Touch-LCD-4.3B（4.3" 800×480 + CAN/RS485 + 隔离 IO）、ESP32-S3-PhotoPainter（7 色 800×480 墨水屏）、ESP32-C5-LCD-1.47、ESP32-S3-AUDIO-Board（ES8311 + ES7210）。
- **Waveshare 的价格抓不到**：官网被 Cloudflare 拦截，`shop` 与文档页都没有可读价格，这 9 条 `price=null`。
- 顺带回填 6 条 LilyGO 价格（T-Display S3 Long、T-Beam 1W、T-Display S3 AMOLED 1.64、T-Display C5、T-Dongle C5、T-TWR-Plus）：之前 handle 猜错，这轮按名称匹配商店页并校验标题重合。
- **回填时拦下两个错误价**：T-Camera S3 最低 $2.99、T-Embed 最低 $1.96 都是**配件变体**（摄像头/天线单卖），不是整板价，已改回 `null` 而不是让页面显示 ¥27。
- 板卡 277 → **286**（275 开发板 + 11 裸模组）；Waveshare 19 → 28；构建 882 → **909**；首页 400 KB / 35.4 KB gzip。
- 全站缺价 61 → **55 条**（LilyGO 32、Waveshare 12、Elecrow 8、WeAct 2、Heltec 1），已在 COVERAGE-GAPS 记为已知缺口。

## 2026-12-05 · v1.0.69（本地）

### LilyGO 收尾（11 条）——ESP32 系列 92 款全部收完

- 新增：T-Display S3 AMOLED 1.43、T-Encoder Pro、T-Relay S3（6 路 10A）、T-Relay（4 路）、T-A7670X（LTE Cat-1）、T-PCIE（mPCIe 通用 4G 底板）、T-SIM7000G（NB-IoT/Cat-M1）、T5 E-Paper 2.7、T-Circle（经典 ESP32 版）、T-TWR（SA868 UHF/VHF）、T5 E-Paper S3 Lite。
- **T-TWR 的 SA868 是 UHF 400–480 / VHF 134–174MHz 调频收发，不是 LoRa**，与 T-TWR-Plus 同样处理：`lora=false`。
- **T-Circle 与 T-Circle S3 是两块板**（经典 ESP32 版 vs S3 版），各自一条记录，note 互相指认。
- **T5 E-Paper S3 Lite 移除了 GPS/LoRa**（官方参数表明确写 ❌ 移除），`lora=false`、`gps=false`，没有沿用 T5 系列的配置。
- 板卡 266 → **277**（266 开发板 + 11 裸模组）；LilyGO 81 → **92**；构建 849 → **882**；首页 388 KB / 34.5 KB gzip；开发板上限 260 → **300**。

### 品牌进度

LilyGO 的 115 款目录里 ESP32 系列（S3/S2/C3/C5/C6/C61/P4/经典）**92 款已全部入库**；剩下 23 款是 nRF52840 / K210 / SF32 / STM32WL55 / RP2350 等非 ESP32 主控，按范围规则不收。

## 2026-12-05 · v1.0.68（本地）

### 修一个显示 bug：未知 PSRAM 被渲染成 "0 MB"

- `tools/build.py` 的芯片行原来用 `b.get('psram_mb') if ... else '0'`，`null` 会落到 0，等于把"未标注"说成"没有 PSRAM"。T-Display-P4 页面就显示了 `0 MB PSRAM`。
- 改成：`null` → `—`，`0` → `0 MB`，有值 → `N MB`；Flash 同样处理。重建后 T-Display-P4 显示 `16 MB Flash / — PSRAM`，CoreS3 仍是 `16 MB Flash / 8 MB PSRAM`。

### LilyGO 第 7 批（10 条）

- 新增：T-Display-Keyboard、T-Display-P4、T-Display S3 Pro LR1121、T3-S3 MVSR、T-Lora-Dual、T-Dongle、T-Dongle-S3-Dual、T-Halow-P4、T7、T5 E-Paper Basic。
- **T-Dongle-S3-Dual 是两颗 S3**（各 16MB Flash、无 PSRAM），`cores` 记 4 是两颗之和，note 写明"双芯片协作"，没有写成一颗四核。
- **T-Display-P4 的 Wi-Fi/蓝牙来自板载 C6**（P4 无射频），两个 USB-C 分工（P4.U 烧录 / 左侧供电充电），PSRAM 容量官方没标 → 留空。
- **T-Halow-P4 没有屏幕**，只有 MIPI-DSI 接口，`display.type=none`；它的 HaLow 是 730–950MHz，和 T-Halow 的 859–894 / 902–928 两版不同。
- T-Lora-Dual 的 Flash/PSRAM 官方未标，`null`；它有两颗 LR1121 + AT2401 天线切换。
- 板卡 256 → **266**（255 开发板 + 11 裸模组）；LilyGO 71 → 81；构建 819 → **849**；首页 375 KB / 33.8 KB gzip；开发板上限 260 已接近（255）。

## 2026-12-05 · v1.0.67（本地）

### LilyGO 第 6 批（10 条）

- 新增：T5 E-Paper S3 Pro（4.7" 960×540 16 级灰度 + GT911 触摸 + MagSafe 充电）、T5 V2.4（2.13" 墨水屏）、T-Knob（BLDC 力反馈旋钮）、T-2CAN（MCP2515 + TWAI 双路 CAN）、T-SPE（**10BASE-T1S** 单对以太网）、T-Connect（RS485/CAN/10A 继电器）、T-Display S3 AMOLED Plus、T3-S3 LR1121（400–945MHz + 2.4G）、T-Embed SI4732（AM/FM/SW 收音机）、T-Panel S3 Lite。
- **T-SPE 的以太网不是 RJ45 PHY**，是 Microchip LAN8671 的 10BASE-T1S 单对以太网，note 里写清，避免被当成普通网口。
- **T-Panel S3 Lite 明确无触摸**（`display.touch=false`），也没有 RS485/CAN 模块位，和 T-Panel S3 区分开。
- T5 V2.4 工作温度只有 0–50℃，照实记，没套用其它板的 -40~85℃。
- 板卡 246 → **256**（245 开发板 + 11 裸模组）；LilyGO 61 → 71；构建 789 → **819**；首页 363 KB / 33.0 KB gzip；来源 ≥2 达 232/256。

## 2026-12-05 · v1.0.66（本地）

### LilyGO 第 5 批（10 条）

- 新增：T-Beam BPF、LoRa32、T3-S3 V1.3、T3-TXCO、T-LoRa C6、T7-C5、T7-C6、T-2CAN-FD、T-CAN485-C5、T-Glass。
- **T-Beam BPF 的频段是 VHF 144–148MHz**（SX1278 + TCXO + 带通滤波），不是常见的 433/868/915 ISM 频段，`lora_band` 如实写 144-148MHz，note 里提醒这一点。
- T-CAN485-C5 同时有 CAN（S3 TWAI + SN65HVD251）、RS485（MAX13487E）、W5500 以太网与 microSD，四个字段都记 true；以太网 note 注明**不支持 PoE**。
- T-Glass 是智能眼镜形态（1.1" AMOLED 294×126 + BHI260AP + 麦克风 + 振动），触摸是**侧面按键**不是屏幕触摸，`display.touch=false`。
- 板卡 236 → **246**（235 开发板 + 11 裸模组）；LilyGO 51 → 61；构建 759 → **789**；首页 351 KB / 32.3 KB gzip；来源 ≥2 达 222/246。

## 2026-12-05 · v1.0.65（本地）

### M5Stack 补充（4 条）+ SoC 枚举扩到 ESP32-C61

- **新增 ESP32-C61**：`lib.SOCS` 加 `esp32-c61`，三语 i18n 加 `enum.esp32-c61` 标签；前端芯片筛选自动多出一项（`data-soc value="esp32-c61"` 已出现在首页）。
- 新增 M5Stack CoreMatrix（C61HR8、16MB/8MB、16×16 LED 点阵、BMI270、SD、蜂鸣器）、AtomS3R-M12（S3-PICO N8R8、OV3660、九轴）、Atom Voice（ESP32-PICO-D4、PDM 麦 + 0.8W 喇叭）、StickC-Plus SE（PICO-D4、1.14" 135×240、120mAh）。
- 板卡 232 → **236**（225 开发板 + 11 裸模组）；M5Stack 26 → 30；构建 747 → **759**；首页 339 KB / 31.5 KB gzip。
- 来源质量：212/236 有 ≥2 条来源，M5Stack 这批同样补了官方商店页作第二来源。

## 2026-12-05 · v1.0.64（本地）

### LilyGO 第 4 批（10 条）+ 来源质量修复

- 新增：T-ETH ELite（PoE + W5500 + 40 针）、T-ETH-Lite、T-SIM7600X（LTE Cat-4）、T-SIMCam（mPCIe 4G + 摄像头）、T-Watch S3 Plus、T-Embed CC1101、T-Camera Plus S3、T-Circle S3、T-Mini E-Paper S3、T-QT C6。
- **CC1101 不是 LoRa**：T-Embed CC1101 的 Sub-GHz 收发是通用调频芯片，`lora=false`，note 写明。
- 可选模块继续留空：T-Watch S3 Plus 的 SX1262/SX1280 是选项 → `lora=null`。
- **修了一个会触发校验失败的隐患**：LilyGO 板子都只挂了一条 wiki 来源，单来源比例降到 178/232（<80%），`validate.py` 直接报错。给 30 条 LilyGO 记录补上 **官方商店页**（lilygo.cc/products/<slug>）作为第二来源：有价格的覆盖 `price`，没价格的覆盖 `tags`。现在 208/232。
- 板卡 222 → **232**（221 开发板 + 11 裸模组）；LilyGO 41 → 51；构建 717 → **747**；首页 333 KB / 31.2 KB gzip；开发板上限 220 → **260**。

## 2026-12-05 · v1.0.63（本地）

### LilyGO 第 3 批（10 条）

- 新增：T5 E-Paper（4.7" 540×960 触摸墨水屏 + 树莓派 40 针 IO）、T7-S3（39×31mm 16/8 核心板）、T8（WROVER 4MB/8MB、Micro-USB）、T-ETH-Lite S3（W5500）、T-SIM7670G-S3（LTE Cat-1 + GNSS）、T-Halow（Wi-Fi HaLow 双频段 + 摄像头）、T-Watch Ultra（2.06" AMOLED + GNSS/NFC）、T-Panel S3（4" 480×480 + H2 协处理器）、T-Dongle S3 Plus（USB-A + 屏 + PDM 麦）、T-Connect Pro（以太网 + LoRa + CAN FD + RS485 + RS232）。
- **可选模块一律留空不写成支持**：T-Watch Ultra 的射频模块是选项 → `lora=null`；T-Panel S3 的 RS485 / CAN FD 是可选模块 → `rs485=null`、`can=null`。
- T-Dongle S3 Plus 的 Qwiic 口默认是串口（需外部上拉才当 I2C），note 里写明，`i2c` 没填。
- 价格：5 条从 LILYGO 商店 Shopify 接口取到（T7-S3 $7.93、T-Halow $26.00–28.62、T-Watch Ultra $90.34、T-Panel S3 $35.99–59.10、T-Dongle S3 Plus $16.71、T-Connect Pro $60.74–70.36）；T5 / T8 / T-ETH-Lite / T-SIM7670G 四个 handle 取不到价，`price=null`。
- 板卡 212 → **222**（211 开发板 + 11 裸模组）；LilyGO 31 → 41；构建 687 → **717**；首页 321 KB / 30.3 KB gzip；开发板上限 220 已接近，下一批前要调。

## 2026-12-05 · v1.0.62（本地）

### LilyGO 第 2 批（10 条）

- 新增：T-Display、T-Display AMOLED Lite、T-Display Bar、T-Display S3 AMOLED 1.75、T-Deck MAX、T-Deck Pro、T3S3、T3-S3 E-paper、T-LoraPager、T4-S3。
- **价格这次是真的**：LILYGO 商店也是 Shopify，`/products/<handle>.js` 能取到官方价；但直接取 `price_min` 会被"仅外壳/仅屏蔽罩"这类配件变体拉低（T4-S3 最低 $1.10、T-LoraPager $5.82），所以按变体标题过滤掉 Only/Case/Cable/Antenna/Shield 后再取区间。
- T-Deck MAX 的 4G 是标配（A7682E）记 `cellular=true`；T-Deck Pro 的 4G 是**可选件**，记 `cellular=null` 而不是硬说支持。
- T3S3 / T3-S3 E-paper / T-Display S3 AMOLED 1.75 三个 handle 在商店里取不到价，`price=null` + `partial`，note 写明缺报价。
- 板卡 202 → **212**（201 开发板 + 11 裸模组）；LilyGO 21 → 31；构建 657 → **687**；首页 309 KB / 29.4 KB gzip。

## 2026-12-05 · v1.0.61（本地）

### 扩展模组批次（9 件，SparkFun Qwiic）

- 新增：Qwiic OLED 1.3、dToF TMF8821、Mini ToF VL53L5CX、ToF Imager VL53L5CX、9DoF IMU ICM-20948、VR IMU BNO086、空气质量 BMV080、CO2 STC31、OV5640 鱼眼摄像头。
- 8 件走 Qwiic，OV5640 是 DVP 排线摄像头、没有 Qwiic 口，连接器记 `headers-soldered`（没有硬塞成 qwiic）。
- BMV080 与 STC31 都记 `environment_sensor`，但 note 里写明一个测颗粒物、一个是 NDIR CO2，避免被当成同类。
- 模组 81 → **90**；SparkFun 模组 7 → 16；上限 90 → **110**；构建 657 个产物不变。

## 2026-12-05 · v1.0.60（本地）

### 扩展模组批次（14 件，M5Stack Unit）

- 新增：Unit NFC、Unit RFID2、Unit CO2、Unit ENV Pro、Unit Thermal2、Unit Mini ToF-90、Unit 4Relay、Unit 2Relay、Unit AudioPlayer、Unit Synth、Unit LoRaE220-920、Unit CatM GNSS、Unit RTC、Unit 8Servos。
- 价格用 M5Stack 商店 Shopify 接口取官方价（$3.95–69.90），按「M5Stack 官方店（USD 折算）」记。
- `provides` 只记模组真正提供的能力：热成像记 `camera`、ToF 记 `laser`、CatM GNSS 记 `cellular+gps`、继电器记 `relay`、舵机驱动记 `motor`。
- 模组 67 → **81**；M5Stack 模组 16 → 30；构建 657 个产物不变；首页 294 KB / 28.6 KB gzip。

## 2026-12-05 · v1.0.59（本地）

### 扩展模组批次（10 件，Adafruit）

- 新增：2.13" 单色墨水屏、2.9" 灰度墨水屏、3.5" 480×320 触摸 TFT、Mini Color TFT + 摇杆、I2S MEMS 麦克风 ICS-43434、OV5640 摄像头（120°）、LoRa RFM95W 433 / 900MHz、Music Maker 带功放、Prop-Maker。
- `provides` 按实际能力记：触摸屏记 `display+touch`、麦克风记 `mic`、LoRa 两件记 `lora`、音乐扩展记 `speaker`、道具板记 `motor`。
- 连接器：FeatherWing 记 `featherwing`、纯排针小板记 `headers-soldered`；`compatible_brands` 记 `adafruit`。
- 模组 57 → **67**；上限 60 → **90**（`validate.py` 与 HANDOFF 同步）。
- 构建 657 个产物不变（模组页是单页聚合）；首页 294 KB / 28.6 KB gzip。

## 2026-12-05 · v1.0.58（本地）

### Zephyr 目录 → WeAct（2 条）

- 新增 **WeAct ESP32-S3-Mini**（长期缺口的型号）：ESP32-S3-MINI-1-N4R2、4MB Flash + 2MB PSRAM、USB-C、RGB LED、BOOT。
- 新增 **WeAct CAN485 DevBoard V1**：ESP32 LX6、8MB Flash、隔离 CAN 2.0（CA-IS2062A）+ RS485/Modbus（CA-IS2092A），2.5kV 隔离。
- 来源是 Zephyr 官方板级文档（`zephyr_catalog` 的本地镜像）：zephyr.pdf 那份 2107 页的主文档确实没有板级页，但这个目录里有 **1215 块板的独立页面**，WeAct 的 ESP32 板全在里面。
- 注意 "Not actively maintained" 是 **Zephyr 对该板的支持状态**，不是产品停产，`status` 仍记 `active`。
- 板卡 200 → **202**（191 开发板 + 11 裸模组）；WeAct 5 → 7；构建 651 → **657**；首页 294 KB / 28.5 KB gzip。

### 12 个来源全部过了一遍

`adafruit / dfrobot / elecrow / heltec(×2) / lilygo / m5stack / seeed / sparkfun / um / waveshare / zephyr` 都已入库；`vendor`（Python 依赖）与 `bookmark_cleanup`（浏览器书签）确认与选板器无关，跳过。剩余的是各品牌的"余项"（LilyGO ~40、Waveshare 无参数表页、Elecrow 无参数表页、M5Stack C61），已在 `BATCH-PROGRESS.md` 与 `COVERAGE-GAPS.md` 记录。

## 2026-12-05 · v1.0.57（本地）

### SparkFun 批次（8 条）

- 新增 ESP32-C3 Mini、ESP32-C3 WROOM、IoT RedBoard - ESP32-P4 & C5、IoT RedBoard - ESP32-P4 (PoE)、Pro Micro - ESP32-C3、Qwiic Pocket - ESP32-C6、Thing Plus - ESP32-C5、Qwiic Pro Mini - ESP32。
- 规格来自 SparkFun 产品页的 features 列表（`spec_rows` 在资料里是空的，逐条从 features 提取并交叉核对）。
- **IoT RedBoard P4 两款是双芯片**：P4 负责主逻辑，C5 版由板载 C5 提供 Wi-Fi/BLE/Zigbee；PoE 版**没有无线芯片**，`wifi` 记空数组。P4 的 Flash 未标注，留空。
- 不确定的连接器不填：C3 Mini 与 Qwiic Pro Mini 的 USB 接口型号官方没写，`usb_ports=null`、`usb_types=[]`，而不是按 "SparkFun 一般用 USB-C" 猜。
- 板卡 192 → **200**（189 开发板 + 11 裸模组）；SparkFun 6 → 14；构建 627 → **651**；首页 291 KB / 28.3 KB gzip。

## 2026-12-05 · v1.0.56（本地）

### Seeed + Waveshare 补入（4 条）

- Seeed：**XIAO ESP32-C5**（C5HR8、8MB Flash + 8MB PSRAM、双频 Wi-Fi 6 + Thread/Zigbee、11 GPIO、21×17.8mm、$6.90）。至此 XIAO 系列 6 款 ESP32 全收齐。
- Waveshare：**ESP32-S3-Touch-LCD-1.46**（PCM5101 + SD + QMI8658 + PCF85063）、**1.85B**（16/8、360×360 QSPI、ES8311 + ES7210 双麦、BQ27220）、**3.49**（172×640 QSPI、AXS15231B）。
- Waveshare 这 3 条**没有价格**：`catalog.json` 无售价、页面无 buy 链接；没有拿同类面板价顶替，`price=null` + `partial` + note 说明。
- Waveshare 1.46 与 3.49 的 Flash/PSRAM 官方参数表没写，留空；没有按"S3 通常 16/8"推断。
- 未收：Waveshare 1.54 / 1.85C / 2.1 —— 这三页**没有结构化参数表**（规格在图片里），解析不出字段。
- 板卡 188 → **192**（181 开发板 + 11 裸模组）；构建 615 → **627**；首页 281 KB / 27.3 KB gzip。

## 2026-12-05 · v1.0.55（本地）

### M5Stack 批次（8 条）

- 新增 Tab5（ESP32-P4 + C6）、CoreP4X（P4 400MHz + 以太网）、CoreS3-SE、CoreS3-Lite、ToughC5（C5 防水 + RS485）、StickS3、AtomS3-Lite、AtomS3R-CAM。
- **这一批有真实价格**：M5Stack 的 `catalog.json` 不含售价，但商店是 Shopify，用 `/products/<handle>.js` 拿到官方价（如 Tab5 $55–60、AtomS3-Lite $7.50），按「M5Stack 官方店（USD 折算）」记。
- 规格全部来自 docs.m5stack.com 的参数表（SoC/Flash/PSRAM/屏幕/音频/传感器/尺寸/电池座型号）。
- **Tab5 的 Wi-Fi 6 由板载 ESP32-C6 提供**（P4 无自带无线），`wifi` 记 802.11ax、`thread/zigbee` 记 true，note 里写清。
- **CoreP4X 出厂没有 Wi-Fi**，需要另配 Stamp-AddOn C6，`wifi` 记空数组而不是编一个。
- Core 系列三款（P4X / S3-SE / S3-Lite）官方页没单列电池座型号，按 Core 系列惯例记 `jst-ph2.0` 并标 `partial` + note 说明；其余 5 条 `complete`。
- 未收：CoreMatrix（**ESP32-C61**，`SOCS` 枚举还没有 C61，硬塞会污染筛选）。
- 板卡 180 → **188**（177 开发板 + 11 裸模组）；M5Stack 18 → 26；构建 591 → **615**；首页 276 KB / 26.8 KB gzip。

## 2026-12-05 · v1.0.54（本地）

### LilyGO 批次（10 条）

- 新增 T-Watch 2019、T-Display S3 Long、T-Beam 1W、T-Camera S3、T-Display S3 AMOLED 1.64、T-Display C5、T-Dongle C5、T-Embed、T-Encoder、T-TWR-Plus。
- 规格取自 LILYGO wiki 的结构化参数表（MCU/Flash/PSRAM/屏幕/触摸/LoRa/GNSS/电池/尺寸），这是目前参数最齐的一份资料。
- **T-TWR-Plus 的 SA868 是 UHF 调频收发，不是 LoRa**，`lora=false`、`lora_band=null`，没有当成 LoRa 板。
- **T-Beam 1W 不支持充电**（资料明写），`battery_charger=false`，电池 7.4V（2S），note 里写明。
- 这 10 条只有官方 wiki 一个来源（LilyGO 不提供独立产品页 + 数据手册入口），所以全站"≥2 条来源"从 180/180 变成 170/180；`validate.py` 的 80% 门槛仍通过。
- 板卡 170 → **180**（169 开发板 + 11 裸模组）；LilyGO 11 → 21；构建 561 → **591**；首页 264 KB / 25.9 KB gzip。
- 开发板上限 180 → **220**。

### Elecrow 说明

- Elecrow 余下的 Advance 2.4–7.0、ESP32-P4 5/7/9/10.1、ThinkNode G3/M5/M7、机械键盘等：wiki 页面**没有参数表**（只有引脚表，规格在图片里），`catalog.json` 的 `specs` 为空，因此这批没做，等有结构化资料再补。

## 2026-12-05 · v1.0.53（本地）

### Elecrow 第 1 组（8 条）

- 新增 CrowPanel 墨水屏 HMI 六款（1.54 / 2.13 / 2.9 / 3.7 / 4.2 / 5.79）、CrowPanel ESP32 1.28" 圆屏、CrowPanel 2.1" 旋钮屏。
- 规格取自 Elecrow wiki 的参数表（MCU、Flash/PSRAM、分辨率、接口、按键）；墨水屏系列都是 ESP32-S3-WROOM-1-N8R8（8MB/8MB），1.28 圆屏是 ESP32-C3。
- **这一组没有价格**：Elecrow 的 wiki 目录不含售价，官方商店页与 wiki 不同名，未逐一去抓，因此 `price=null`、页面显示「未标价」，`data_status=partial` 并在 note 写明「缺官方报价」。
- 第二来源用 Espressif 的模组数据手册（S3 用 ESP32-S3-WROOM-1、C3 用 ESP32-C3-MINI-1），只覆盖 soc/cores/clock/flash/psram/wifi/ble 这些手册确实写了的字段；其余字段仍由 Elecrow wiki 覆盖。
- 板卡 162 → **170**（159 开发板 + 11 裸模组）；Elecrow 5 → 13；构建 537 → **561**；首页 252 KB / 25.0 KB gzip。

## 2026-12-05 · v1.0.52（本地）

### Heltec 批次（9 条）

- 新增：WiFi Kit 32 V3、Capsule Sensor V3、HT-CT62 Wi-Fi LoRa SoM、Vision Master E213、Vision Master E290、Wireless Paper、Wireless Bridge、Wireless Shell V3、WiFi LoRa 32 V4.3 R2。
- 资料来自 `heltec_library`（85 款产品 + wiki 镜像）：参数取自 wiki 的 "Important parameters" 表，图片取 `products/<slug>/images/01.png`。
- **WiFi Kit 32 V3 是 ESP32-S3**，不是经典 ESP32（wiki 参数表写明 ESP32-S3FN8 + CP2102），按 S3 记。
- 电池座型号没写的（Vision Master E213/E290、Wireless Paper）按 Heltec 常用的 SH1.25 记 `jst-gh1.25`，并在 note 与 `data_status=partial` 里标明"型号未标注"；Wireless Bridge 的 wiki 明确写 SH1.25，同值。
- HT-CT62 与 Wireless Shell V3 是邮票孔模组，记 `type: module`（裸模组 9 → 11）。
- 未单列：V4.3 的两种 Expansion Kit（R2 钢化玻璃款、R8 触摸屏款）属于 V4 的扩展套件，不是独立主控板。
- `heltec_product_library` 与 `heltec_library` 同源（同样 85 款），不重复处理。
- 板卡 153 → **162**（151 开发板 + 11 裸模组）；Heltec 7 → 14；构建 510 → **537**；首页 242 KB / 24.4 KB gzip。

## 2026-12-05 · v1.0.51（本地）

### Adafruit 收尾 + Unexpected Maker [D] 系列

- Adafruit 第 3 组 4 条：Sparkle Motion、Mini Sparkle Motion、Sparkle Motion Stick、ESP32-S3-BOX-3。BOX-3 记 `espressif` 品牌，BOX-3B 精简版并入；Sparkle Motion 的 wFL 版（6167）与端接块版（6314）、Stick 的带壳套装（6333）都并入主记录。
- Unexpected Maker 7 条：FeatherS3[D]、ProS3[D]、TinyS3[D]、TinyC6[D]、TinyPICO[D]、FeatherS2 Neo、TinyPICO。`[D]` = 板载 + u.FL 双天线，与已有单天线版本分开记录。
- UM 的第二来源用 Adafruit 商品页，标 `type: distributor`，因为 Adafruit 是经销商而非厂商；主来源仍指 unexpectedmaker.com。
- TinyC6[D] 的 Thread/Zigbee 官方页没写，字段留 `null` 而不是填 `false`。
- 数据状态：Sparkle Motion、Metro S2、BOX-3 等缺尺寸的记 `partial` 并在 note 写明缺什么。
- 板卡 142 → **153**（144 开发板 + 9 裸模组）；Adafruit 25 → 28、Unexpected Maker 5 → 12；构建 477 → **510**；首页 231 KB / 23.5 KB gzip。

### Adafruit 批次小结（31–33）

- 共 22 条 Adafruit 记录（含 1 条 Espressif BOX-3），覆盖 Feather / QT Py / ItsyBitsy / HUZZAH32 / Metro / FunHouse / MagTag / Matrix Portal / Qualia / MEMENTO / Sparkle Motion。
- 未收：AIRLift 协处理器 4 款、PyPortal ×2、Metro M4/M7 AirLift（混合主控）、My Little Hacker（$0 停售）。

## 2026-12-05 · v1.0.50（本地）

### Adafruit 开发板第 2 组（Metro / 一体机 / 大屏）

- 新增 7 条：Metro ESP32-S2、Metro ESP32-P4 Hydra、FunHouse、MagTag、Matrix Portal S3、Qualia ESP32-S3、MEMENTO Camera Board。
- Matrix Portal S3 的 PSRAM 官方页只写 "8 MB flash, 2 MB of SRAM"，存疑未填，`data_status=partial` 并在 note 说明。
- FunHouse 长期缺货但未停产，状态记 `active`，note 写明缺货与"触摸是独立焊盘、屏幕不支持触摸"。
- 板卡 135 → **142**（133 开发板 + 9 裸模组）；构建 456 → **477**；首页 217 KB / 22.6 KB gzip。
- 开发板上限 130 → **180**（`validate.py` 与 HANDOFF 同步）。

## 2026-12-05 · v1.0.49（本地）

### Adafruit 开发板第 1 组（Feather / QT Py / ItsyBitsy / HUZZAH32）

- 新增 11 条：ESP32 Feather V2、Feather V2 w.FL、QT Py ESP32-S2、QT Py ESP32-S2 uFL、QT Py ESP32 Pico、QT Py ESP32-C3、ItsyBitsy ESP32、ItsyBitsy ESP32 wFL、HUZZAH32 ESP32 Breakout、HUZZAH32 ESP32 Feather、ESP32-S2 TFT Feather。
- 数据全部来自官方产品页正文 + Technical Details（尺寸/重量）+ 学习指南；正文没写的字段（GPIO/ADC/I2C/SPI/UART 计数）留 `null`，不按同系列推断。
- USB 类型以产品页正文与产品图核对：Feather V2 为 USB-C（正文写明），HUZZAH32 / ItsyBitsy 为 Micro-USB（产品图确认）。
- 合并 SKU：Feather V2 带排针版（5900）并入主记录；HUZZAH32 Feather 的预焊排针版（3591/3619）并入。
- 未收：QT Py S3 2MB PSRAM（5700）与已有 QT Py S3（5426）同板，不重复建条目。
- 板卡 124 → **135**（126 开发板 + 9 裸模组）；构建 423 → **456**；首页 208 KB / 21.9 KB gzip。
- 新增 `docs/BATCH-PROGRESS.md`：13 个资料来源的进度、口径与批次 31 剩余清单。

### 工程

- `tools/import_images_manifest.py` 接入第二批（11 张）。
- 开发板上限提示：126/130，下一批前需调到 180。

## 2026-12-05 · v1.0.48（本地）

### DFRobot 开发板目录批次

- 按 DFRobot 官网 Development Boards 分类（134 款）整理的产品资料库录入 **15 条**：DFRobot 开发板 12 款 + Espressif 2 款（C6-DevKitM-1、S2-DevKitC-1-N8R2）+ 裸模组 1 颗（ESP32-S2-MINI-1）。
- 新增型号：FireBeetle 2 ESP32-S3 (N4) / S3-U (N16R8) / E (N16R2) / UE (N16R2) / P4 / C5-U (N4)、ESP32-S3 Round Touch 1.85"、LoRaWAN ESP32-S3（SX1262）、Romeo ESP32-S3、Romeo Mini ESP32-C3、Beetle ESP32、FireBeetle ESP32。
- 板卡 109 → **124**（115 开发板 + 9 裸模组）；DFRobot 6 → 18、Espressif 15 → 17；构建 378 → **423**；首页 194 KB / 21 KB gzip。
- 来源两条：DFRobot 产品页 + 对应 `wiki.dfrobot.com/dfrXXXX/`；Espressif 三款改用官方 user guide / datasheet 作第二来源，品牌仍记 `espressif`。

### 数据修正

- `dfrobot-firebeetle-2-esp32-c6` 的 `url_official` 从 `product-2795` 改为 `product-2771`：原 URL 现在打开的是 **C4001 24GHz 毫米波雷达**，DFRobot 改过商品编号。
- `dfrobot-firebeetle-2-esp32-s3` 补 `camera=true`（DFR0975 带 GC2145）与 `gpio=26`、`adc_channels=20`、`i2c=2`、`spi=2`、`uart=3`。

### 工程

- 新增 `tools/import_images_manifest.py`：按清单增量导入产品图（1000×750 WebP、纸色底），只追加/替换对应 `board-images.json` 条目与 CSS 规则，不重排已有 109 条。
- `validate.py` 的 `uart` 上限 4 → 6（ESP32-P4 实际 5 路 UART + LP UART）。
- 未单列：`DFR0654-F`（带排针版）、`DFR1236` / `DFR1284`（C5 / C5-U 扩展套件）、`DFR1096`（Arduino Nano ESP32，品牌不在 12 个之列）。

### 未处理

- Adafruit 209 款（77 款开发板/模组）资料已齐，尚未入库，留作下一批。
- `heltec_library`、`heltec_product_library`、`elecrow_catalog` 三个目录仍为空。
- 未推送、未部署。

## 2026-12-05 · v1.0.47（本地）

### Heltec WiFi LoRa 32 V2（按官方 PDF 录入）

- 新增 `heltec-wifi-lora-32-v2`：ESP32 + SX1276/SX1278、8 MB Flash（无 PSRAM）、0.96" OLED 128×64、22 GPIO / 18 ADC / 2 DAC / 10 触摸、CP2102、SH1.25-2P 锂电池与充电管理、51 × 25.5 × 10.6 mm，状态 `legacy`。
- 来源两条，均为官方文档：数据手册 Rev 1.1（14 页）与 `WIFI LoRa 32 (V2.1)` 引脚图；频段分 V2-L（470–510 MHz）与 V2-F（863–928 MHz）。
- 官网独立商品页已 404，`/project/wifi-lora-32/` 只剩家族页且无报价，因此 `price` 留空、`data_status=partial`，`editorial.note` 说明缺报价与 SH1.25 电池座。
- 产品图取自同一 PDF 第 7 页引脚图中央的官方实拍（裁切 → 1000×750 WebP，纸色底），来源与裁切方式记入 `data/board-images.json`。
- 板卡 108 → **109**（101 开发板 + 8 裸模组）；构建 375 → **378**；首页 174.5 KB / 19.3 KB gzip。

### 工程

- `tools/validate.py` 开发板上限 100 → **130**（仍是"品牌至少 3 款"规则）。
- 补 `common.no_price` 三语文案（此前只存在 `card.no_price`，详情页无报价时会显示原始 key）。
- `data/site.json` 的 `dataset_updated` 同步到 2026-12-05（详情页日期 pill、sitemap lastmod、about 页）。

### 未处理

- `zephyr.pdf` 是 Zephyr 4.4.2 **主文档**全本（2107 页），不含 `boards/weact/esp32s3_mini` 板级页面，取不到 WeAct S3-Mini 的规格；需另给板级文档或产品页。
- Adafruit 资料库（xlsx + 209 个产品页 + 图片）仍在校验中，等拷贝完成后单独一批处理。
- 未推送、未部署。

## 2026-12-05 · v1.0.46（文档）

### 交接整理

- 新增 `docs/HANDOFF.md`：当前规模、目录地图、数据规则、上限、下一批步骤。
- 新增 `docs/COLLECT-URLS.md`：待补官方资料 URL 清单。
- 新增 `docs/COVERAGE-GAPS.md`：明确未完成全量盘点及缺口。
- 未改数据，未推送。

## 2026-12-05 · v1.0.45（本地）

### Waveshare 1.85 touch LCD

- 新增 1.85" 240×280 触摸板：16/8、RTC、SH1.0 电池。
- 板卡 107 → **108**（100 开发板 + 8 裸模组）；构建 372 → **375**。
- 首页 173.3 KB / 19.2 KB gzip。

## 2026-12-05 · v1.0.44（本地）

### Waveshare ESP32-S3-Zero

- 新增 ESP32-S3-Zero：ESP32-S3-FH4R2、4MB Flash / 2MB PSRAM、半孔/排针、USB-C。
- 板卡 106 → **107**（99 开发板 + 8 裸模组）；构建 369 → **372**。
- 首页 171.9 KB / 19.1 KB gzip。

## 2026-12-05 · v1.0.43（本地）

### Waveshare 1.83 touch LCD

- 新增 1.83" 240×284 触摸板：16/8、QMI8658、PCF85063 RTC、MX1.25 电池。
- 板卡 105 → **106**（98 开发板 + 8 裸模组）；构建 366 → **369**。
- 首页 170.7 KB / 19.0 KB gzip。

## 2026-12-05 · v1.0.42（本地）

### SparkFun IoT RedBoard ESP32

- 新增 Arduino 形态 ESP32：4MB Flash、microSD、Qwiic、LiPo、TWAI/CAN、IR。
- 板卡 104 → **105**（97 开发板 + 8 裸模组）；构建 363 → **366**。
- 首个可筛选 CAN 的板卡；首页 169.3 KB / 18.9 KB gzip。

## 2026-12-05 · v1.0.41（本地）

### Waveshare LCD 1.9

- 新增 1.9" 170×320 非触摸板：16/8、QMI8658、TF、MX1.25 电池。
- 板卡 103 → **104**（96 开发板 + 8 裸模组）；构建 360 → **363**。
- 首页 167.9 KB / 18.8 KB gzip。

## 2026-12-05 · v1.0.40（本地）

### Unexpected Maker SQUiXL

- 新增 SQUiXL：4" 480×480 触摸、ESP32-S3 16/8、RV-3028 RTC、MAX98357A 音频、1500mAh、SD/音频复用。
- 板卡 102 → **103**（95 开发板 + 8 裸模组）；构建 357 → **360**。
- 首页 166.6 KB / 18.7 KB gzip。

## 2026-12-05 · v1.0.39（本地）

### WeAct ESP32-S3-B

- 新增 ESP32-S3-B：S3R8、16MB Flash / 8MB PSRAM、21 GPIO、RGB LED、用户键。
- 板卡 101 → **102**（94 开发板 + 8 裸模组）；构建 354 → **357**。
- 首页 165.2 KB / 18.6 KB gzip。

## 2026-12-05 · v1.0.38（本地）

### Elecrow CrowPanel 7.0

- 新增 7.0" 800×480 触摸 HMI：ESP32-S3-WROOM-1-N4R8、4MB Flash / 8MB PSRAM、GT911、Crowtail、电池。
- 板卡 100 → **101**（93 开发板 + 8 裸模组）；构建 351 → **354**。
- 首页 164.1 KB / 18.6 KB gzip。

## 2026-12-05 · v1.0.37（本地）

### Waveshare 2.8 touch LCD

- 新增 2.8" 240×320 触摸板：16/8、喇叭、QMI8658、RTC、TF、MX1.25 电池。
- 板卡 99 → **100**（92 开发板 + 8 裸模组）；构建 348 → **351**。
- 首页 162.7 KB / 18.5 KB gzip。

## 2026-12-05 · v1.0.36（本地）

### Waveshare 1.69 touch LCD

- 新增 1.69" 240×280 触摸板：16/8、QMI8658 六轴、PCF85063 RTC、MX1.25 电池。
- 板卡 98 → **99**（91 开发板 + 8 裸模组）；构建 345 → **348**。
- 首页 161.3 KB / 18.4 KB gzip。

## 2026-12-05 · v1.0.35（本地）

### Waveshare AMOLED 1.43

- 新增 1.43" 466×466 圆形 AMOLED 触摸板：ESP32-S3R8、16/8、RTC、六轴 IMU、mx1.25 电池。
- 板卡 97 → **98**（90 开发板 + 8 裸模组）；构建 342 → **345**。
- 首页 159.9 KB / 18.3 KB gzip。

## 2026-12-05 · v1.0.34（本地）

### Waveshare ESP32-S3-Touch-LCD-1.47

- 新增 1.47" 172×320 触摸板：ESP32-S3R8、16/8、JD9853 + AXS5106L、TF、USB-C。
- 无电池接口；板卡 96 → **97**（89 开发板 + 8 裸模组）；构建 339 → **342**。
- 首页 158.5 KB / 18.2 KB gzip。

## 2026-12-05 · v1.0.33（本地）

### ESP32-S3-DevKitM-1

- 新增 ESP32-S3-DevKitM-1：8/8、S3-MINI-1、双 USB（Micro-USB UART + USB-C 原生）、CP2102N。
- 官方已 EOL；状态标记 discontinued，不推荐新项目首选。
- 板卡 95 → **96**（88 开发板 + 8 裸模组）；构建 336 → **339**。

## 2026-12-05 · v1.0.32（本地）

### DFRobot FireBeetle 2 ESP32-C5

- 新增 FireBeetle 2 ESP32-C5：ESP32-C5 240MHz、4MB Flash、18 IO、双频 Wi-Fi 6、BLE 5 / Thread / Zigbee、PH2.0 电池 + 太阳能充电。
- 板卡 94 → **95**（87 开发板 + 8 裸模组）；构建 333 → **336**。
- 首页 155.9 KB / 18.0 KB gzip。

## 2026-12-05 · v1.0.31（本地）

### DFRobot Beetle ESP32-C6

- 新增 Beetle ESP32-C6：ESP32-C6 160MHz、4MB Flash、13 IO、Wi-Fi 6 / BLE 5 / Thread / Zigbee、25×20.5mm、电池焊盘。
- 板卡 93 → **94**（86 开发板 + 8 裸模组）；构建 330 → **333**。
- 首页 154.6 KB / 17.9 KB gzip。

## 2026-12-05 · v1.0.30（本地）

### SparkFun Qwiic 执行/识别模组

- 新增 Qwiic Relay、Qwiic Ultrasonic、Qwiic Dynamic NFC/RFID Tag。
- 扩展模组 54 → **57 件**；SparkFun 模组 4 → **7 件**。
- 板卡 93 不变，首页不受影响。

## 2026-12-05 · v1.0.29（本地）

### Adafruit ESP32-S3 Reverse TFT Feather

- 新增 Reverse TFT Feather：ESP32-S3、4/2、1.14" 240×135 背面 TFT、三按键、LiPo、STEMMA QT。
- 屏幕不是触摸；`f=display` 43。
- 板卡 92 → **93**（85 开发板 + 8 裸模组）；构建 327 → **330**。

## 2026-12-05 · v1.0.28（本地）

### LilyGO T-Beam / T-Watch 2021

- 新增 T-Beam：ESP32、4 MB、SX1276 LoRa、NEO-6M GPS、0.96 OLED、AXP192、18650。
- 新增 T-Watch 2021：ESP32、4/8、1.54 240×240 触摸、S76G GNSS、BMA423、380 mAh、振动马达。
- 板卡 90 → **92**（84 开发板 + 8 裸模组）；构建 321 → **327**。
- GPS 8 款、LoRa 10 款、触摸 23 款。

## 2026-12-05 · v1.0.27（本地）

### LilyGO T-SIM7080X-S3

- 新增 T-SIM7080X-S3：ESP32-S3 16/8、SIM7080G Cat-M/NB-IoT、GNSS、18650、太阳能 4.4–6V、TF、双 USB。
- 板卡 89 → **90**（82 开发板 + 8 裸模组）；构建 318 → **321**。
- 首个板载蜂窝板：`f=cellular` 1；GPS 6；GNSS 与蜂窝数据不可同时使用。

## 2026-12-05 · v1.0.26（本地）

### LilyGO T-Display S3 Pro

- 新增 T-Display S3 Pro：ESP32-S3R8、16/8、2.2" 222×480 触摸、SY6970 PMU、LTR553、SD、DVP 摄像头扩展、2× STEMMA/QWIIC。
- 板卡 88 → **89**（81 开发板 + 8 裸模组）；构建 315 → **318**。
- 开发板上限从 80 调到 100，给后续批次留空间。

## 2026-12-05 · v1.0.25（本地）

### M5Stack Core2 v1.1

- 新增 Core2 v1.1：ESP32-D0WDQ6-V3、16/8、2.0 触摸、AXP2101+INA3221、RTC 电池、振动马达、SD、麦克风/喇叭。
- 板卡 87 → **88**（80 开发板 + 8 裸模组）；构建 312 → **315**。
- 首页 147.0 KB / 17.3 KB gzip。

## 2026-12-05 · v1.0.24（本地）

### M5Stack CoreInk

- 新增 CoreInk：ESP32-PICO-D4、4 MB Flash、1.54" 200×200 电子墨水屏、BM8563 RTC、390 mAh 电池、Grove/M5-Bus/HAT。
- 板卡 86 → **87**（79 开发板 + 8 裸模组）；构建 309 → **312**。
- 电子墨水屏筛选 `dtype=eink` 现在 2 款（M5Paper、CoreInk）。

## 2026-12-05 · v1.0.23（本地）

### M5Stack Tough

- 新增 M5Stack Tough：ESP32-D0WDQ6-V3、16 MB Flash / 8 MB PSRAM、2.0" 触摸屏、IP54 外壳、RS485、6–24 V 输入、BM8563 RTC、microSD。
- 板卡 85 → **86**（78 开发板 + 8 裸模组）；构建 306 → **309**。
- 首页 144.2 KB / 17.1 KB gzip。

## 2026-12-05 · v1.0.22（本地）

### Seeed Grove 执行/识别模组

- 新增 Grove Relay、Grove Ultrasonic Ranger、Grove Fingerprint Sensor、Grove NFC (PN532) 四件。
- 扩展模组 50 → **54 件**；模组目录「执行器」「传感」「NFC」分类同步。
- 板卡 85 不变，首页不受影响。

## 2026-12-05 · v1.0.21（本地）

### M5Stack Basic

- 新增 M5Stack Basic：ESP32-D0WDQ6-V3、16 MB Flash、2.0" 320×240 屏、喇叭、3 键、110 mAh 内置电池、Grove/M5-Bus。
- 板卡 84 → **85**（77 开发板 + 8 裸模组）；构建 303 → **306**。
- 首页 142.6 KB / 17.0 KB gzip。

## 2026-12-05 · v1.0.20（本地）

### M5Stack StampS3 / AtomS3U

- 新增 StampS3：ESP32-S3FN8、8 MB Flash、23 GPIO 核心板。
- 新增 AtomS3U：ESP32-S3FN8、USB-A OTG、SPM1423 麦克风、红外、Grove。
- 板卡 82 → **84**（76 开发板 + 8 裸模组）；构建 297 → **303**。

## 2026-12-05 · v1.0.19（本地）

### M5Stack AtomS3R

- 新增 AtomS3R：ESP32-S3-PICO-1-N8R8、8 MB Flash / 8 MB PSRAM、0.85" 128×128 屏、BMI270 + BMM150 九轴、红外、Grove。
- 板卡 81 → **82**（74 开发板 + 8 裸模组）；构建 294 → **297**。
- 首页卡片 feature 图标仍由前端注入，首页保持 139 KB。

## 2026-12-05 · v1.0.18（本地）

### M5Stack Atom 与卡片瘦身

- 新增 M5Stack Atom Lite、Atom Matrix 两款超小 ESP32 板。
- 卡片 feature 图标改为由前端从 `app-index` 注入，服务端不再输出 15 个图标/卡；首页 137 KB，给后续批量补产品留出空间。
- 板卡 79 → **81**（73 开发板 + 8 裸模组）；构建 288 → **294**。

## 2026-12-05 · v1.0.17（本地）

### Seeed Grove 显示模组

- 新增 Grove 4-Digit Display、LCD RGB Backlight、0.54" Red Dual Alphanumeric、OLED 1.12" 四件显示模组。
- 扩展模组 46 → **50 件**；模组目录「显示」分类可直接筛选。
- 这些是 Grove 通用连接器，兼容所有带 Grove 口的板卡；不是 Seeed 专用。

## 2026-12-05 · v1.0.16（本地）

### Seeed Display Gadgets 补齐

- 补入 XIAO 1.47'' / 1.14'' / 0.96'' IPS Display（ESP32-S3）3 款板卡；1.47 才有触摸与 microSD，1.14 才有 Grove。
- 同页 3 款 XIAO nRF52840 Plus 显示套件不收录（主控不是 ESP32）。
- 新增 `docs/COVERAGE.md`：12 品牌官方盘点入口、当前覆盖、下一批范围。
- 板卡 76 → **79**（71 开发板 + 8 裸模组）；构建 279 → **288**。
- 首页卡片去掉一句话描述以控制体积；描述仍在详情页。

## 2026-12-05 · v1.0.15（本地）

### 首屏统计移除

- 移除首屏右侧的 76 款板 / 12 品牌 / 46 扩展模组 / 68 开发板统计块，以及其下的更新时间和排序说明。
- 首屏只保留标题「ESP32 选板器」；数据规模仍在 about 页和页脚。
- 相关未使用文案和 CSS 一并清理；首页体积 296.8 KB / 21.7 KB gzip。

## 2026-12-04 · v1.0.14（本地）

### 首屏与导出清理

- 首屏只保留 H1「ESP32 选板器」和统计数字；移除 kicker、说明文案、「开始筛选」和「下载全量数据」。
- 搜索框从 hero 移到筛选面板内，作为文本搜索条件与功能 chip 叠加。
- 「你要验证什么？」改为「筛选」；删除六组功能说明和模组开关的说明小字。
- 移除所有下载/数据导出：首页下载、about 导出区、footer 导出、`data/boards.csv`、对比页 Markdown 导出。
- 构建产物 280 → **279**；首页 297.6 KB / 21.9 KB gzip。

## 2026-12-04 · v1.0.13（本地）

### 移除向导，场景下放到筛选

- 完全移除五步向导：首页 teaser、对话框、顶栏入口、`wizard.js`、相关 CSS/i18n 和截图。
- 向导唯一独有的**场景**选项移到「更多条件 → 场景排序」：8 个场景，只影响推荐顺序，不改变结果集；URL 参数 `scenario`。
- 向导其余选项已在筛选器里：功能 chip、模组开关、价格上限、电池/充电/PoE/宽压、工业温度；无需重复入口。
- 首页主按钮从「开始向导」改为「开始筛选」，直接跳到筛选面板。

## 2026-12-04 · v1.0.12（本地）

### 排序修正

- 选「屏幕」并打开扩展模组时，50 款里 31 款板载屏现在**排在最前**，19 款仅模组方案排在后；不会再把无屏板排到有屏板前面。
- 结果副标题显示「板载 31 款优先」，推荐顺序说明同步改为「板载命中优先」。
- 数据本身没有丢板：31 款板载屏全部在结果里，已逐一核对 ID。

## 2026-12-04 · v1.0.11（本地）

### 屏幕类型筛选

- 「更多条件」新增 **屏幕类型**：OLED / TFT / 电子墨水屏 / LCD，多选取并集，与矩形/方形/圆形和功能条件取交集。
- URL 参数 `dtype`，支持 `?dtype=eink`、`?dtype=oled,tft`；已选条件、重置、空结果建议同步。
- 实测：`eink` 1 款（M5Paper）、`oled` 8 款、`tft` 22 款、`oled,tft` 30 款。

## 2026-12-04 · v1.0.10（本地）

### 产品图替换

- 使用用户提供的 76 张板卡图，统一转为 **1000×750 WebP**（约 2.5 MB），替换之前的 SVG 示意图。
- 卡片缩略图保持滚动懒加载；详情页显示产品大图、alt、来源域名与来源页链接。
- 来源记录在 `data/board-images.json`；导入脚本 `tools/import_board_images.py`。
- 公开上线前需确认图片授权与商标使用范围，见 `docs/IMAGE-NOTES.md`。

## 2026-12-04 · v1.0.9（本地）

### 板卡图片

- 为 76 块板卡首版生成本地 SVG 示意图（v1.0.10 已替换为用户提供的产品图）。
- 生成器当时可重复生成；v1.0.10 起改用 `tools/import_board_images.py`。
- `validate.py` 增加每块板图片存在性检查。

## 2026-12-04 · v1.0.8（本地）

### 深度相机

- 模组目录新增 DFRobot **3D ToF Depth Sensor Camera（SEN0581）**：BL702 + 100×100 ToF，0.15–1.5 m 深度图，USB-C/UART，带 1.14 英寸预览屏。
- 新增 `headers-soldered` 模组连接器，允许排针直连的模组进入目录；兼容性按板卡 `headers-soldered` 生态判断。
- 扩展模组 45 → **46 件**；首页 chip 仍 35 个。
- M-Bus 仍无可靠通用模组来源，继续留空，不用网关产品充数。

## 2026-12-04 · v1.0.7（本地）

### 工业与执行器模组

- 模组目录新增 **工业与总线**、**执行器** 两个分类。
- 新增 M5Stack Module13.2 RS232F（RS232）、Unit Ultrasonic（超声波）、Unit Relay（继电器）、Unit EncoderMotor Driver（电机驱动）。
- 扩展模组 41 → **45 件**；首页 chip 仍为 35 个，模块层不再挤占板级筛选。
- M-Bus 目前没有找到可核实的通用模组，暂留空位，不把网关产品冒充成模组。

## 2026-12-04 · v1.0.6（本地）

### 模组目录与索引瘦身

- 新增三语 `/modules/` 扩展模组目录：41 件模组，按显示/摄像/无线与定位/NFC/传感/音频/存储分类，支持能力多选、连接器、品牌和搜索筛选。
- 顶栏新增「模组」入口；sitemap 增加三语模块页。
- 首页 facet 索引的状态串改为 2 bit/项 + base64，索引从 35.8 KB 压到 **34.1 KB**，为后续 RS232/超声波/执行器 chip 留出空间。

## 2026-12-04 · v1.0.5（本地）

### 板级网络与供电

- 新增 **PoE 供电** chip：`ESP32-S3-POE-ETH` 1 款板载。
- 新增 **蜂窝网络（Cat-M/NB-IoT）** chip：默认 0 款板载，M5Stack Unit CatM（SIM7080G）可让 9 款 M5Stack 板命中。
- 扩展模组 40 → **41 件**；功能 chip 33 → **35 个**。索引已接近 35 KiB 上限，下一批筛选项需要先做索引瘦身。

## 2026-12-04 · v1.0.4（本地）

### 传感与标注

- IMU 的 `6-axis` / `9-axis` 改为带中文注脚：**6 轴（加速度计 + 3 轴陀螺仪）**、**9 轴（加速度计 + 3 轴陀螺仪 + 磁力计）**。
- 新增 **激光测距 / 毫米波雷达 / 指纹识别** 三个 chip；板载默认 0 款，打开扩展模组后按生态命中。
- 新增 M5Stack Unit ToF、M5Stack Unit Finger、DFRobot Gravity C4001 三件模组；NFC 继续由 M5Stack Unit RFID 覆盖。
- 扩展模组 37 → **40 件**。

## 2026-12-04 · v1.0.3（本地）

### 筛选

- 新增**屏幕形状**筛选：矩形 / 方形 / 圆形，位于「更多条件 → 屏幕形状」，支持多选（OR）并与其它条件取交集。
- URL 支持 `?shape=rect`、`?shape=circle,square`；已选条件、重置、空结果建议同步支持。
- 详情与对比矩阵新增「屏幕形状」行；无屏板显示「不适用」，未知显示「未标注」。

## 2026-12-04 · v1.0.2（本地）

### 对比

- 「加入对比」改为不限数量的**候选池**；候选池可放任意多块，真正进入对比的始终最多 4 块。
- 首页底部、对比页顶部都能看到候选池；点板名切换是否选中，点 × 从池中移除。
- 第 5 块加入时不再拒绝，只提示「已加入候选池；同时对比已满 4 块」；开始对比需要选 2–4 块。
- 对比页移除一块只取消选中，不删除候选池；「清空已选」保留候选池，底部「清空候选池」才清空全部。

## 2026-12-04 · v1.0.1（本地）

### 功能

- 首页功能组补入 **GPS/GNSS、NFC、红外、振动马达** 四个 chip（共 30 个），解决「数据里有 GPS、筛选里找不到」的问题；向导、对比矩阵、详情页同步。
- GPS 过滤默认命中 2 块板载板；打开「包含扩展模组」后，同时命中 Grove / STEMMA QT / FeatherWing / Qwiic / M5 Unit / Gravity 六类 GPS 模组。

### 数据

- 新增 M5Stack **Unit GPS v1.1**（AT6668，Grove）、DFRobot **Gravity GNSS GPS/BeiDou Module with RTC**（L76K + SD3031，Gravity）与 Heltec **Wireless Tracker V2**、LilyGO **T-Deck Plus** 开发板。
- 扩展模组从 35 件增加到 **37 件**，开发板从 64 款增加到 **68 款**，仍在 60–80 的目标区间。
- 新增 Waveshare **ESP32-S3-Touch-AMOLED-1.75**：ESP32-S3R8、16 MB Flash / 8 MB PSRAM、1.75 英寸 466×466 AMOLED 触摸屏、QMI8658 IMU、PCF85063 RTC、AXP2101、双麦/喇叭、microSD、MX1.25 电池口；同日补 **-G** GPS 版（内置 LC76G）。

## 2026-12-04 · v1.0.0（本地首版）

### 数据

- 新建 `data/boards.json`：64 款开发板 + 8 款裸模组，覆盖 12 个品牌。
- 新建 `data/modules.json`：35 件扩展模组，覆盖 M5Stack Unit、Seeed Grove/XIAO、Adafruit STEMMA QT/FeatherWing、SparkFun Qwiic、DFRobot Gravity、Elecrow Crowtail。
- 新建 `data/brands.json`、`data/scenarios.json`、`data/site.json`。
- 每块板带三语编辑短评、来源与核对日期；`docs/SOURCES.md` 记录来源优先级与批次。
- 已知取舍：海外品牌价格按官方美元价折算人民币并在渠道中注明；部分厂商未公开字段留 `null`。

### 功能

- 六组 26 个功能 chip（AND）、扩展模组开关、facet 计数、三态 + 未知态图标。
- 搜索（忽略大小写/空格/连字符、200ms 防抖、建议）、8 种排序。
- 四态对比矩阵（板载 / 需模组 / 无 / 未标注）、差异高亮、相同行折叠、堆叠视图、Markdown 导出、最多 4 块。
- 五步向导：功能、场景、供电、预算、结果；场景只加权，功能与预算为硬条件。
- URL 状态、`replaceState`、分享链接、对比栏 localStorage。
- 三语静态页树、`hreflang`、canonical、Open Graph、JSON-LD、sitemap、robots、404。
- 亮/暗/跟随系统三态主题，首屏内联脚本防闪白；本地偏好一键清除。

### 工程

- `tools/validate.py`：schema、枚举、日期、来源覆盖、功能一致性、模组兼容、文案长度与禁用词；`--report` 生成 `docs/DATA-QUALITY.md`。
- `tools/build.py`：静态页、sitemap、CSV（UTF-8 BOM）、可复现 `--check`。
- `tools/serve.py`：本地预览，默认 8000 端口。
- 首页 267 KB / gzip 21 KB；facet 索引 32 KB。

### 修正

- **关键字段复核修正**：Adafruit Metro S3 改为 16 MB/8 MB、补电池与 microSD；SparkFun Thing Plus S3 改为 4 MB/2 MB、补 microSD/GPIO/ADC；Unexpected Maker FeatherS3 改为 16 MB/8 MB；Waveshare 1.28 改为 16 MB/2 MB；T-Display S3 补充电与 1.25 mm 电池接口；Elecrow CrowPanel Advance 四款改为 16 MB Flash；M5Stack AtomS3 / Cardputer 改为无 PSRAM，M5Stack Dial 补 8 MB PSRAM；M5Stack Fire 补到 8 MB PSRAM；T-Dongle S3 与 Heltec Wireless Tracker 改为无 PSRAM；Unexpected Maker NanoS3/TinyS3 改为 8 MB/8 MB、ProS3 改为 16 MB/8 MB。
- `battery_connector` 增加 `jst-gh1.25`、`mx1.25` 两个实际接口值，避免把 1.25 mm 误写成 JST-SH1.0。
- 修正 Espressif / M5Stack / Seeed / SparkFun / LilyGO 等若干失效或过时的官方链接。
- 修正 T-Beam S3 Supreme 的 Flash 容量为 8 MB；XIAO ESP32S3 Plus 为 16 MB。
- 补 `gravity` 连接器到数据枚举：提示词附录 B 要求覆盖 DFRobot Gravity，但附录 A7 的连接器枚举漏了它，按附录 B 补齐并在 `docs/DATA.md` 记录。

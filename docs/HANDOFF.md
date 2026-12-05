# 交接与继续开发

> 给下一个对话/下一个接手的人。  
> 最后核对：2026-12-05（收口）  
> 分支：`main`，已推送 **https://github.com/airdiode/esp32-board-finder**，线上 **https://airdiode.github.io/esp32-board-finder/**。  
> 资料矩阵与 12 个离线库的来龙去脉见 [MATRIX-AND-LIBRARIES.md](MATRIX-AND-LIBRARIES.md)。

## 1. 当前状态

- 站点：纯静态 ESP32 选板器，三语（`/`、`/en/`、`/zh-hant/`）。
- 板卡：**335 条** = 324 款开发板 + 11 款裸模组。
- 扩展模组：**141 件**（其中 **123 件有产品图**）。
- 品牌：12 个。
- 构建产物：**1059 个**（335 板 × 三语 + `/matrix/`、`/modules/` 等页面）。
- 首页：**458 KB / 38.7 KB gzip**。
- Lighthouse：**99 / 100 / 96 / 100**。
- 数据校验：`validate.py` **0 error / 0 warning**。
- 重复构建：`build.py --check` **1059 文件逐字节一致**。
- 线上：GitHub Pages（`main` 根目录），**构建时必须 `DEPLOY_LIBRARIES=0`**，否则 960 个库链接指向本机路径。
- 资料矩阵：`/matrix/` 三语索引 12 个厂商资料库（合计 3,611 条记录）。
- 离线库：`libraries/` 12 个库、≈1.4 GB、12,609 个文件，**已 `.gitignore`，不上线**；原件在 `~/Downloads/板子`（4.9 GB，用户将移到移动硬盘）。

### 这不是“全量产品库”

当前是**可运行的阶段性覆盖**。厂商全量目录尚未收完，缺口和下一批优先级见 [COVERAGE-GAPS.md](COVERAGE-GAPS.md)，需要用户提供的官方资料链接见 [COLLECT-URLS.md](COLLECT-URLS.md)。

## 2. 目录地图

```
data/
  boards.json          335 条板卡；含 sources、editorial、功能字段
  modules.json         141 件扩展模组（含可选 image 字段）
  module-images.json   123 条模组图记录
  module-thumbs.css    模组图样式（CSS 规则 124 条）
  data/matrix.json       12 个独立资料库的索引（名称/条目数/封面/链接），**不并入 boards/modules**
  libraries/             **12 个独立库的站点本体（≈1.4 GB）**，各库数据仍各自独立。**不进 git 仓库、不随站点上线**（`.gitignore` 已排除）；构建线上版本必须带 `DEPLOY_LIBRARIES=0`，此时矩阵页与厂家资料库按钮改指各库官网。
  assets/img/matrix/     12 张资料库首页截图（720×452 WebP）
  tools/scan_matrix.py   扫描 libraries/ 生成 matrix.json（`--covers` 重拍封面）
  tools/prune_libraries.py  裁掉 libraries/ 里的 PDF/表格/源码与「产品文档」区块（含卡片徽标、页头统计），只留图片/H5/数据
  tools/inject_matrix_backlink.py  给每个库页面插入「← 资料矩阵」返回按钮（按深度算相对路径）
  tools/audit_libraries.py  审计库内「大但无人引用」的文件：删下载缓存 + 无引用大图（--apply）
  tools/flatten_libraries.py 把库改成纯索引：卡片改指官网、删产品详情页与 documents/
  assets/img/matrix/     12 张库封面（720×452 WebP）
  docs/MATRIX-AND-LIBRARIES.md  矩阵与 12 个离线库的完整记录
  tools/layout-probe.html  开发用：同源 iframe 量各页在 360/390/768px 下的 scrollWidth 与越界元素（不参与构建）
  brands.json          12 品牌
  scenarios.json       8 个场景排序
  board-images.json    335 条产品图记录
  site.json            站点元信息
assets/
  img/boards/*.webp    本地产品图（1000×750）
  board-thumbs.css     卡片图 CSS，335 条规则
  filter.js            筛选/排序/卡片 feature 图标注入
  compare.js           对比候选池
  i18n/*.json          zh-Hans / zh-Hant / en
templates/             页面模板
tools/
  validate.py          数据校验
  build.py             静态构建
  serve.py             本地预览
docs/
  HANDOFF.md           本文件
  COVERAGE.md          品牌覆盖
  COVERAGE-GAPS.md      明确缺口
  BATCH-PROGRESS.md     长线批次进度（续做先看这个）
  COLLECT-URLS.md       待取官方资料 URL
  DATA.md / SOURCES.md  数据口径与来源
  验收记录.md           验收用例与指标
```

## 3. 数据规则（必须保持）

### 板卡

- 只收 **ESP32 / ESP32-S3 / ESP32-C3/C5/C6/H2/P4** 等 ESP32 系列。
- 非 ESP32（nRF52、RP2040、纯 Raspberry Pi HAT）**不入库**。
- 每块板卡至少 **2 条 source**；当前 `validate.py` 要求 ≥80% 板卡至少有 2 条，实际已做到 314/335（Seeed 1、SparkFun 8、WeAct 2 仍是单一入口；LilyGO / M5Stack / Waveshare 均已补官方商店页作第二来源）。
- `sources[].covers` 必须覆盖所有非空关键字段；不能只写一个产品链接。
- 价格是官方美元价折算的人民币参考区间，不是实时人民币售价。
- `status` 可为 `active` / `legacy` / `discontinued`；EOL 型号要如实标注（例：ESP32-S3-DevKitM-1）。
- 没有规格页、没有可核实产品图的型号，不要凭电商标题入库。

### 图片

- 每块板卡必须有 `assets/img/boards/<id>.webp`。
- 统一 1000×750，浅色底 `#F4F1E8`，WebP。
- `data/board-images.json` 记录 `source_page`、`image_url`、`kind`、`notes`。
- `assets/board-thumbs.css` 追加对应 `.card[data-id="<id>"].in-view .card-media` 规则。
- 新图入库前确认来源/授权；现有图多为用户提供或厂商官方文档 CDN。

### 模组

- `modules.json` 目前 validator 上限 **60 件**；当前 57，最多还能加 3 件，加第 4 件前先改上限。
- 模组需要 `connector`、`compatible_brands`（`null` 表示连接器通用）和 `sources`。
- 模组目录的显示分类来自 `provides`。
- **来源 `covers` 的显示名统一走 `lib.COVER_LABEL_KEYS` → `board.field.<key>` 三语标签**；新增 cover 值时必须同时补三种语言的标签，否则页面会显示 `board.field.xxx` 原样（`validate.py` 有检查兜底）。

### 数量上限

- `tools/import_module_images.py`：把模组产品图转成 1000×750 WebP 写入 `assets/img/modules/`，并回填 `modules.json` 的 `image`、`data/module-images.json` 与 `assets/module-thumbs.css`。无图的模组由构建输出 `.module-media.is-empty` 占位卡（斜纹 + 「暂无产品图」），后续补图只需再跑一次本脚本。`--trim` 是实验性的白边裁剪开关，默认关闭（对低对比度图会过裁）。
- `tools/check-docs.py`：比对文档里的关键数字（板卡/模组/图片/CSS/产物数/首页体积/来源比例）与真实数据，不一致就退出码 1 —— 每批收尾跑一次，防止文档漂移。
- `tools/validate.py`：开发板上限当前 **340**，当前 324；到 340 之前再调高，并保留“品牌至少 3 款”的规则。
- 模组上限当前 **170**（当前 141），到 170 之前再调高。
- 首页体积目前有空间；卡片 feature 图标由前端从 `#app-index` 注入，服务端不再输出图标按钮，不要改回全量 SSR 图标。

## 4. 三条命令

```bash
python3 tools/validate.py
python3 tools/build.py
python3 tools/build.py --check
python3 tools/serve.py 8000   # http://127.0.0.1:8000/
```

验收记录和用例在 [验收记录.md](验收记录.md)。

## 5. 下一批怎么做

用户会先提供官方资料（HTML/PDF/原图/SKU/价格），收到后按品牌小批量处理：

1. 核对型号是否 ESP32 系列，是否已存在（避免只改名字的重复记录）。
2. 写 `sources`（产品页 + 规格/文档页），确保 `covers` 覆盖所有非空字段。
3. 处理图片：1000×750 WebP，写 `board-images.json` + CSS。
4. 跑 `validate.py`；有错先修数据，不要改 validator 放水。
5. 跑 `build.py`、`build.py --check`，抽查详情页/筛选/三语。
6. 更新 `COVERAGE.md` / `COVERAGE-GAPS.md` / `CHANGELOG.md` / `验收记录.md`。
7. **未经用户明确同意不 push GitHub。**

### 下一批优先级

1. Heltec：已到 18 款开发板（2026-12-05 批次 83 补 4 款：Wireless Stick Lite V3、RadioCore RC32 / RCC6、HT-HC33 V2）。本地库剩下的 ESP32 机型是 RadioCore 载板与套件（RD01 / RD-GA01 / RD-GB01 / RDC1 / RS-CP01）、Wireless Aggregator、HRI-4851L、ESP32-C3 Arduino Dev Board 与 HT-M01S 网关；nRF52840 的 Mesh Node 系列按范围规则不收。
2. Unexpected Maker：已到 19 款（Series[D] 全收、TinyWATCH S3、BLING!、OMGS3、FeatherS3 Neo、TinyS2、TinyPICO Nano V4）。本地库剩下的 ESP32 品是 RGB Touch Mini、Light Crystals Kit、Omni Controller、W.O.P.R. Display Kit、RGB Laser & Galvo、Smart 6 Port USB Hub，多为显示屏/套件形态。
3. Waveshare：1.54 / 1.85C / 2.1 仍未收（1.46 / 1.85B / 3.49 已入库）。
4. LilyGO：已补 T-Watch 2019 / T-Display S3 Long / T-Beam 1W / T-Camera S3 等 10 款（2026-12-05）。
5. Adafruit：209 款里 ~40 块 ESP32 开发板待补（资料已就位，见 `~/Downloads/板子/adafruit_esp32_library`）。
6. 其余品牌做“官网在售 vs 本地记录”差集审计。

## 6. 当前已知风险

- 30 轮补齐后，`COVERAGE-GAPS.md` 仍有大量未收型号；“所有产品”目标**没有完成**。
- 部分第二条 source 是为了满足来源数量补的同一官方入口，后续应补成独立规格页。
- 部分新产品的图片来自厂商文档 CDN，商用发布前需确认商标/图片授权。
- 部分价格是估算区间，不是实时报价。
- **线上与本地构建产物不同**：线上是 `DEPLOY_LIBRARIES=0`（库链接指官网），本地默认 `=1`（指 `libraries/`）。提交前务必用线上口径重建并跑上面的 grep 复查，否则会把本机链接推上线。
- `libraries/` 不在版本库里，只有本地一份网页版；原件若被移动或删除，网页版就没有第二份备份了。

## 7. 新对话开场建议

```text
先读 esp32-board-finder/docs/HANDOFF.md、
docs/MATRIX-AND-LIBRARIES.md、docs/COVERAGE-GAPS.md、docs/COLLECT-URLS.md。
仓库已推送到 GitHub 并部署在 https://airdiode.github.io/esp32-board-finder/；
线上构建用 DEPLOY_LIBRARIES=0（libraries/ 不进仓库）。下面是新一批官方资料，按批次补数据。
```

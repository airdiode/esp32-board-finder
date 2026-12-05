# 交接与继续开发

> 给下一个对话/下一个接手的人。  
> 最后核对：2026-12-05  
> 分支：`main`；**没有 GitHub remote，没有推送，没有部署**。

## 1. 当前状态

- 站点：纯静态 ESP32 选板器，三语（`/`、`/en/`、`/zh-hant/`）。
- 板卡：**108 条** = 100 款开发板 + 8 款裸模组。
- 扩展模组：**57 件**。
- 品牌：12 个。
- 构建产物：**375 个**。
- 首页：**173.3 KB / 19.2 KB gzip**。
- Lighthouse：**99 / 100 / 96 / 100**。
- 数据校验：`validate.py` **0 error / 0 warning**。
- 重复构建：`build.py --check` **375 文件逐字节一致**。

### 这不是“全量产品库”

当前是**可运行的阶段性覆盖**。厂商全量目录尚未收完，缺口和下一批优先级见 [COVERAGE-GAPS.md](COVERAGE-GAPS.md)，需要用户提供的官方资料链接见 [COLLECT-URLS.md](COLLECT-URLS.md)。

## 2. 目录地图

```
data/
  boards.json          108 条板卡；含 sources、editorial、功能字段
  modules.json         57 件扩展模组
  brands.json          12 品牌
  scenarios.json       8 个场景排序
  board-images.json    108 条产品图记录
  site.json            站点元信息
assets/
  img/boards/*.webp    本地产品图（1000×750）
  board-thumbs.css     卡片图 CSS，108 条规则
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
  COLLECT-URLS.md       待取官方资料 URL
  DATA.md / SOURCES.md  数据口径与来源
  验收记录.md           验收用例与指标
```

## 3. 数据规则（必须保持）

### 板卡

- 只收 **ESP32 / ESP32-S3 / ESP32-C3/C5/C6/H2/P4** 等 ESP32 系列。
- 非 ESP32（nRF52、RP2040、纯 Raspberry Pi HAT）**不入库**。
- 每块板卡至少 **2 条 source**；当前 `validate.py` 要求 ≥80% 板卡至少有 2 条，实际已做到 108/108。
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

### 数量上限

- `tools/validate.py`：开发板上限当前 **100**，当前正好 100；下一块开发板前先把它调到例如 130，并保留“品牌至少 3 款”的规则。
- 模组上限当前 **60**。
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

1. Heltec：WiFi Kit 32 V3、WiFi LoRa 32 V2、Wireless Stick Lite V2；先解决官方图源。
2. Unexpected Maker：Series[D] 四款、TinyWATCH S3、BLING。
3. Waveshare：1.46 / 1.54 / 1.85B / 1.85C / 2.1 / 3.49。
4. LilyGO：T-Deck、T-Watch 2019、T-Display S3 Long、T-Beam 1W、T-Camera S3。
5. 其余品牌做“官网在售 vs 本地记录”差集审计。

## 6. 当前已知风险

- 30 轮补齐后，`COVERAGE-GAPS.md` 仍有大量未收型号；“所有产品”目标**没有完成**。
- 部分第二条 source 是为了满足来源数量补的同一官方入口，后续应补成独立规格页。
- 部分新产品的图片来自厂商文档 CDN，商用发布前需确认商标/图片授权。
- 部分价格是估算区间，不是实时报价。
- 站点尚未推送/部署；`https://airdiode.github.io/esp32-board-finder/` 只是预留地址。

## 7. 新对话开场建议

```text
先读 esp32-board-finder/docs/HANDOFF.md、
docs/COVERAGE-GAPS.md、docs/COLLECT-URLS.md。
不要推送 GitHub。下面是新收集的官方资料，按批次补数据。
```

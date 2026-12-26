# 资料矩阵与 13 个离线资料库

> 记录 `/matrix/` 索引页、`libraries/` 里 13 个厂商资料站的处理过程与当前状态。
> 最后核对：2026-12-26（新增 FoloToy 资料库）。
> 相关代码：`tools/scan_matrix.py`、`prune_libraries.py`、`audit_libraries.py`、`flatten_libraries.py`、`inject_matrix_backlink.py`。

## 1. 这套东西是什么

选板器本身（362 条板卡 / 141 件模组）只覆盖「我们要推荐的板子」；`libraries/` 是**另外 13 个厂商资料库的完整站点**：跨厂商的 Zephyr 索引、Waveshare / M5Stack / Elecrow 全目录、Heltec / LilyGO / SparkFun / Seeed / Adafruit / DFRobot / Unexpected Maker 的产品库。

设计原则（用户明确要求，不要推翻）：

- **各库完全独立**：不把它们的记录并进 `data/boards.json` / `modules.json`，不重写它们的数据，不统一 schema。
- **我们只做索引**：`/matrix/` 是一张索引页，指向各库；库内只保留「看图 + 检索 + 跳官网」，不承载资料的深水区。
- **要看资料去官网**：PDF、数据手册、原理图、Wiki 正文都已移除，链接指向厂商站点。

## 2. 13 个库一览

| 库目录 | 名称 | 条目 | 体积 | 入口 |
|---|---|---:|---:|---|
| `zephyr_catalog` | Zephyr 支持硬件 | 1215 板 + 234 shield | 98 MB | `index.html` |
| `waveshare_catalog` | Waveshare 产品目录 | 574 | 67 MB | `网页版/index.html` |
| `m5stack_product_library` | M5Stack 产品资料库 | 523 | 238 MB | `index.html` |
| `elecrow_catalog` | Elecrow 产品目录 | 517 | 52 MB | `build/index.html` |
| `adafruit_esp32_library` | Adafruit ESP32 产品目录 | 209 | 87 MB | `build/catalog.html` |
| `dfrobot_catalog` | DFRobot 开发板产品目录 | 134 | 103 MB | `index.html` |
| `lilygo_catalog` | LILYGO 产品资料库 | 115 | 69 MB | `library/index.html` |
| `sparkfun_esp32_library` | SparkFun ESP32 产品资料库 | 92 | 158 MB | `index.html` |
| `heltec_library` | Heltec 开源硬件资料库 | 85 | 272 MB | `index.html` |
| `heltec_product_library` | Heltec 产品资料库 | 85 | 234 MB | `index.html` |
| `um_library` | Unexpected Maker 产品库 | 39 | 73 MB | `catalog/catalog.html` |
| `seeed_xiao_catalog` | Seeed XIAO 目录 | 23 | 10 MB | `index.html` |
| `folotoy_catalog` | FoloToy 产品资料库 | 10 | 1 MB | `index.html` |

合计 **3,621 条**记录、**≈1.4 GB**、12,576 个文件。元数据在 `data/matrix.json`（含 `count` / `size_mb` / `cover` / `brands` / `home`）。

## 3. 文件在哪（两处副本）

| 位置 | 内容 | 状态 |
|---|---|---|
| `libraries/`（仓库内） | 13 个库的**网页化**版本，1.4 GB | **被 `.gitignore` 排除，不上线** |
| `~/Downloads/板子/`（仓库外） | 原始资料 4.9 GB / 31,461 个文件，含已删掉的 PDF、`_raw`、脚本 | 用户会拷到移动硬盘备用 |

两者关系：`libraries/` 是从 `~/Downloads/板子` **克隆**（`cp -cR`，APFS 写时复制）后裁剪出来的；原件当时因沙箱限制无法删除，所以还在。原件被移走后，`libraries/` 是唯一的「网页版」，原件是唯一的「资料版」。

**不要把 `libraries/` 提交进 git**：超过 GitHub 仓库与 Pages 的建议上限。

## 4. 处理流水线（按顺序）

```bash
# 1) 从 13 个库扫描元数据 + 拍封面（读 libraries/，写 data/matrix.json）
python3 tools/scan_matrix.py --covers

# 2) 删掉非网页文件，并把「产品文档」区块、卡片徽标、页头统计一起拿掉
python3 tools/prune_libraries.py --apply

# 3) 审计：删下载缓存目录 + 页面从不引用的大图
python3 tools/audit_libraries.py --apply

# 4) 收缩成纯索引：卡片改指官网，删产品详情页与 documents/
python3 tools/flatten_libraries.py --apply

# 5) 每个库页面加「← 资料矩阵」返回按钮
python3 tools/inject_matrix_backlink.py --apply
```

各步的产物与副作用：

| 步骤 | 做了什么 | 体量变化 |
|---|---|---|
| `prune_libraries.py` | 删 PDF / 表格 / 源码 / CAD / 文档目录；移除「产品文档」表格与整节、卡片「· N 文档」徽标、页头文档统计；指向已删文件的本地链接改纯文本或删除 | 4.8 GB → 2.3 GB |
| `audit_libraries.py` | 删 `_raw/`、`raw/`、`.venv/`、`__pycache__/`（619 MB）+ ≥100 KB 且无任何页面引用的图（165 MB） | 2.3 GB → 1.5 GB |
| `flatten_libraries.py` | 5 个库的卡片改指官网（861 条），删 838 个产品详情页、`documents/`、遗留 `metadata.json` | 1.5 GB → 1.4 GB |
| `inject_matrix_backlink.py` | 5,722 个页面插入「← 资料矩阵」悬浮按钮，按深度算相对路径 | — |

`flatten_libraries.py` 只处理这 5 个有独立详情页的库：`heltec_product_library`、`lilygo_catalog`、`m5stack_product_library`、`seeed_xiao_catalog`、`sparkfun_esp32_library`。

**刻意保留没动的**：

- `heltec_library`：单页 + 弹层结构，没有独立详情页，弹层里已无文档，只留产品图与官网 Wiki 链接。
- `zephyr_catalog`：1,449 个板卡页**保留**。它没有任何下载文件，那些页面本身就是该站的规格索引（SoC/RAM/Flash/特性），索引页靠 JS 动态链过去，删了会断。

## 5. 上线策略（重要）

线上站点 https://airdiode.github.io/esp32-board-finder/ 用 GitHub Pages 从仓库根目录发布，**不包含 `libraries/`**。因此线上版本必须这样构建：

```bash
DEPLOY_LIBRARIES=0 python3 tools/build.py
DEPLOY_LIBRARIES=0 python3 tools/build.py --check
```

`DEPLOY_LIBRARIES=0` 时：

- `/matrix/` 13 张卡片的链接改为 `data/matrix.json` 的 `home` 字段（各厂商官网）。
- 板卡页、品牌页的「厂家资料库」按钮改为品牌官网（`data/brands.json` 的 `url`）。

本地想看离线库（例如继续裁剪/补图）：

```bash
python3 tools/build.py          # 默认 DEPLOY_LIBRARIES=1，链接指 libraries/
python3 tools/serve.py 8000     # http://127.0.0.1:8000/
```

提交前复查（应输出 0）：

```bash
grep -rho 'href="[^"]*libraries/[^"]*"' --include="*.html" . | grep -v '^./libraries' | wc -l
```

## 6. 如果想恢复某个库的原始内容

原件在 `~/Downloads/板子/<库目录>`（用户将移到移动硬盘）。恢复单个库：

```bash
rm -rf libraries/<库目录>
cp -cR /Volumes/<移动硬盘>/板子/<库目录> libraries/    # APFS 上会写成时复制，不额外占盘
python3 tools/scan_matrix.py --covers
DEPLOY_LIBRARIES=0 python3 tools/build.py
```

若要重新把某个库「网页化」，按第 4 节的 2→5 步对该目录重跑一遍即可（脚本都作用于整个 `libraries/`，已处理过的库再跑是幂等的）。

## 7. 已知问题与后续方向

- **没有托管离线库**：1.4 GB 只在本地。若之后想让人在线访问，建议放 Cloudflare Pages / 对象存储，构建时把 `matrix.json` 的 `entry` 换成绝对基址，代码无需改。
- **zephyr_catalog 未收缩**：仍带 1,449 个板卡详情页（14 MB）。若要它也「只留列表」，需要先给 1,215 块板建立官方页映射（跨 100+ 厂商，工作量不小）。
- **Heltec 两个库内容高度重叠**（`heltec_library` 85 款 / `heltec_product_library` 85 款，一个偏 Wiki、一个偏产品图）。矩阵页同时列了两个，是否合并由用户决定。
- **封面截图**在 `assets/img/matrix/`（13 张 720×452 WebP，约 300 KB），重拍要跑 `scan_matrix.py --covers`。
- **库内文案**已被改动过（去掉了「文档/离线归档/可直接下载」等描述）。若原件恢复，这些改动会一起被覆盖，需要重跑流水线。

## 8. FoloToy 资料库（2026-12-26 新建）

第 13 个库 `libraries/folotoy_catalog/` 不是从 `~/Downloads/板子` 的旧快照裁剪来的，是
2026-12-26 随 FoloToy 品牌入库一起新建的独立资料站：

- 结构：`index.html`（三产品线 · 10 款产品卡片 + 参数速览）、`assets/style.css`、
  `data/products.json`、`images/` 10 张官网产品图（713 KB，13 个文件）。
- 数据源：folotoy.com 官方产品页（`/zh/products/` 及 bobo / magicbox / fofo / panda / teddy）、
  docs.folotoy.com 文档、GitHub `FoloToy` 组织的公开 BSP 仓库、ai-passport.folotoy.cn。
- 产品：AI Passport 与 AI Passport Motion (P-20)；AI 毛绒玩具 4 款（小葵 2.0、旅伴博博、熊猫萌萌、小熊乐乐 / Kumma）；
  DIY 硬件 4 款（MagicBox、火火兔 G6 改造板、米兔 C1 改造板、八爪鱼电路板）。
- 已经在 `tools/scan_matrix.py` 的 `ENTRIES` / `BRANDS` / `HOME` / `COUNT_JSON` 里登记；
  `data/matrix.json` 里 `count: 10`、`unit: 款产品`、`brands: ["folotoy"]`、`home: folotoy.com/zh/products/`。
- 封面：`assets/img/matrix/folotoy_catalog.webp`（`scan_matrix.capture` 拍的 720×452 WebP）。

其它 12 个库的原始快照与处理流水线不变（第 4 节）。FoloToy 库后续直接改 `index.html` 与
`data/products.json` 即可，不用再跑 prune/flatten 流水线。

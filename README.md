# ESP32 选板器 · ESP32 Board Finder

按**板载功能**筛、按场景问、并排对比的 ESP32 开发板选型站。纯静态、无后端、无追踪。

> 线上站点：**https://airdiode.github.io/esp32-board-finder/**（GitHub Pages，仓库根目录发布）。

## 现在有什么

- 13 个品牌、356 款开发板、11 款裸模组、141 件扩展模组（共 367 条板卡记录）。
- 六组功能筛选（35 个 chip，AND 组合）、扩展模组开关、facet 计数、搜索、8 种排序。
- 独立 `/modules/` 扩展模组目录：90 件模组，按能力、连接器、品牌筛选，标注兼容板与官方来源。
- 资料矩阵 `/matrix/`（三语）：索引 13 个厂商资料库，合计 3,621 条记录；离线库本体在 `libraries/`（1.4 GB，不进仓库）。说明见 `docs/MATRIX-AND-LIBRARIES.md`。
- 官方产品覆盖清单：`docs/COVERAGE.md`（按品牌记录盘点入口）；未收型号与下一轮优先级见 `docs/COVERAGE-GAPS.md`。
- 交接与继续开发：`docs/HANDOFF.md`（当前状态、数据规则、下一批步骤）。
- 每块板卡配本地 WebP 产品图（用户提供，来源记录在 `data/board-images.json`）；说明见 `docs/IMAGE-NOTES.md`。
- 四态对比（候选池不设上限，同时最多 4 块；板载 / 需模组 / 无 / 未标注）、差异高亮、相同行折叠、堆叠卡片。
- 屏幕形状筛选：矩形 / 方形 / 圆形，可多选；位于「更多条件 → 屏幕形状」。
- 屏幕类型筛选：OLED / TFT / 电子墨水屏 / LCD / 无屏幕，可多选；与形状、功能条件取交集（`?dtype=none`）。
- 新品标志：最近一轮巡检（批次 87）新入库的 5 款在卡片和详情页带「新品」标；「更多条件 → 状态 → 只看新品」或 `?new=1` 只看这些新品。
- PoE 供电与蜂窝（Cat-M / NB-IoT）筛选；蜂窝目前为模组方案。
- 应用场景排序（8 个场景；只影响推荐顺序，不筛掉板子）。
- 简体中文 / 繁体中文 / 英文三棵静态页面树；亮色 / 暗色 / 跟随系统。
- 每个数值带来源与核对日期；缺失字段如实留空。
- 纯静态构建，页面与数据同源可复现。

## 环境

- Python 3.9+（只用标准库）
- 不需要 Node/npm、数据库或后端

## 三条命令

```bash
python3 tools/validate.py      # 数据校验，必须 0 error
python3 tools/build.py         # 生成全部页面、sitemap、robots
python3 tools/serve.py         # 本地预览 http://127.0.0.1:8000/
```

可选：

```bash
python3 tools/validate.py --report   # 重新生成 docs/DATA-QUALITY.md
python3 tools/build.py --check       # 验证重复构建逐字节一致
python3 tools/serve.py 8765          # 指定端口
```

## 目录

```
.
├── index.html / en/ / zh-hant/       构建产物：三语首页
├── boards/<id>/index.html            板卡详情（三语）
├── brands/<id>/index.html            品牌页（三语）
├── compare/ about/                   对比页、数据说明（三语）
├── 404.html
├── assets/
│   ├── style.css                     唯一 CSS
│   ├── app.js                        唯一 JS 入口（按页懒加载）
│   ├── i18n.js / ui.js / filter.js / modules.js / compare.js / modules-page.js
│   └── i18n/{zh-Hans,zh-Hant,en}.json
├── data/
│   ├── boards.json                   板卡事实源
│   ├── modules.json                  扩展模组事实源
│   ├── brands.json / scenarios.json / site.json
├── templates/                        HTML 模板（字符串拼装）
├── tools/                            build.py / validate.py / serve.py / lib.py
├── docs/                             DATA / DESIGN / SOURCES / DATA-QUALITY / 验收记录
└── sitemap.xml / robots.txt / .nojekyll
```

## 部署到 GitHub Pages

线上地址 **https://airdiode.github.io/esp32-board-finder/**，仓库根目录发布（classic Pages，`main` / `/`）。

### 13 个独立资料站不上线

`libraries/` 是 13 个厂商资料库的站点本体，约 **1.4 GB / 12,576 个文件**，超过 GitHub 仓库与 Pages 的建议上限，已写进 `.gitignore`。

因此**线上版本必须这样构建**（否则矩阵页与「厂家资料库」按钮会指向本机路径）：

```sh
DEPLOY_LIBRARIES=0 python3 tools/build.py
DEPLOY_LIBRARIES=0 python3 tools/build.py --check
```

`DEPLOY_LIBRARIES=0` 时，矩阵页 13 张卡片与板卡/品牌页的「厂家资料库」按钮都指向各厂商官网（地址来自 `data/matrix.json` 的 `home` 字段）。

本地预览想看离线库时，不带这个变量重新构建即可：

```sh
python3 tools/build.py && python3 tools/serve.py
```

提交前复查（应输出 0）：

```sh
grep -rho 'href="[^"]*libraries/[^"]*"' --include="*.html" . | grep -v '^./libraries' | wc -l
```

## 新增一块板（7 步）

1. 在 `data/brands.json` 确认品牌 id 存在（12 个之一）。
2. 在 `data/boards.json` 的 `boards` 数组里加一条记录；可复制相邻板卡后逐字段改。
3. 必填键一个都不能少（值可为 `null`）；枚举见 `docs/DATA.md`。
4. 每个非 null 的规格/功能字段，都要写进某条 `sources[].covers`。
5. 写三语 `editorial`（good / bad / note，各 8–80 字；英文 5–40 词）。
6. 跑 `python3 tools/validate.py`，按报错修到 0 error。
7. 跑 `python3 tools/build.py`，在 `python3 tools/serve.py` 里检查详情页、筛选、对比。

## 新增一个扩展模组（7 步）

1. 在 `data/modules.json` 的 `modules` 数组里加一条记录。
2. `connector` 必须是板卡 `ecosystem` 里的值（`grove` / `qwiic` / `stemma` / `xiao` / `m5bus` / `featherwing` / `crowtail` / `gravity`）。
3. `provides` 只能取功能键：`display`、`touch`、`camera`、`mic`、`speaker`、`sd_card`、`imu`、`rtc`、`environment_sensor`、`light_sensor`、`gps`、`nfc`、`ir`、`haptic`、`lora`、`ethernet`、`can`、`rs485`、`psram`。
4. 连接器通用就写 `compatible_brands: null`，否则列出品牌 id；只适用某些板就写 `compatible_boards`。
5. 写 `note_zh` / `note_hant` / `note_en`，并补 `sources`。
6. 跑 `validate.py`；它会检查品牌/板卡引用与连接器是否匹配。
7. 跑 `build.py`，打开对应板卡详情页确认模组块（每板最多 3 条）。

## 数据口径（摘要）

- 只记录厂商明确写出的值；三档功能：**板载** > **扩展模组** > **仅引脚**（不计入筛选）。
- 缺失一律 `null`，页面显示「—（未标注）」，不推断、不补全。
- 价格是核对当日的官方渠道参考价，可能变动；海外品牌为 USD 折算人民币，渠道里注明。
- 扩展模组只收官方/同生态成品件；兼容判定必须同时满足连接器、品牌、板卡三条。
- 这与 `docs/DATA.md`、`tools/validate.py`、`data/*.json` 三处一致。

## 已知边界

- 数据由人工整理，功能字段做了抽检，但没有逐页复核全部 356 条；`docs/SOURCES.md` 记录了批次、冲突与抽检方式。
- 部分海外品牌价格为 USD 折算，不是官方人民币定价。
- Waveshare / LilyGO / M5Stack 商店对脚本返回 403（Cloudflare），链接在浏览器中正常；`validate.py` 不把 403 当死链。
- Lighthouse（移动端，gzip）：Performance 99 / Accessibility 100 / Best Practices 96 / SEO 100；首页 ≈503 KB，gzip ≈42.1 KB。
- 站点与 Espressif 及各厂商无隶属关系，品牌与商标归各自所有者。

## 许可

- 代码：MIT（`LICENSE`）
- 数据与文案：CC BY 4.0（`LICENSE-DATA`），署名「ESP32 选板器 contributors」

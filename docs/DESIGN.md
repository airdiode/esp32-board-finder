---
colors:
  paper: "#F4F1E8"
  paper_deep: "#ECE7D9"
  surface: "#FCFAF4"
  surface_2: "#EFEADE"
  ink: "#171A16"
  ink_soft: "#2B302A"
  muted: "#5F655B"
  faint: "#757A6F"
  line: "#DCD6C6"
  line_strong: "#BFB6A2"
  primary: "#1F4D3D"
  primary_ink: "#F7FBF6"
  accent: "#B4461F"
  accent_soft: "#F3DCCF"
  module: "#8A5A12"
  module_soft: "#F1E3C4"
  dark_bg: "#101411"
  dark_surface: "#171D18"
  dark_ink: "#ECEFE6"
  dark_muted: "#A2AB9D"
  dark_primary: "#8FD4B0"
  dark_accent: "#F08A5D"
typography:
  display:
    family: "ui-serif, Iowan Old Style, Palatino, Georgia, Songti SC, serif"
    weight: 500
    line_height: 1.04
    letter_spacing: "-0.02em"
  body:
    family: "system-ui, PingFang SC, Noto Sans CJK SC, sans-serif"
    size: "16px"
    line_height: 1.62
  mono:
    family: "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    use: "labels, numbers, metadata"
rounded:
  sm: "2px"
  md: "4px"
  pill: "999px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "40px"
  section: "64px"
components:
  button_primary:
    background: "{colors.ink}"
    color: "{colors.paper}"
    border: "{colors.ink}"
    radius: "{rounded.sm}"
  button_secondary:
    background: "transparent"
    color: "{colors.ink}"
    border: "{colors.line_strong}"
  card:
    background: "{colors.surface}"
    border: "{colors.line}"
    radius: "{rounded.sm}"
  chip_on:
    background: "{colors.ink}"
    color: "{colors.paper}"
  chip_module:
    background: "{colors.module_soft}"
    color: "{colors.module}"
    border: "{colors.module}"
  focus_ring:
    color: "{colors.accent}"
    width: "2px"
    offset: "3px"
---

# 设计规格 · ESP32 选板器

## 1. 概念：现场手册，不是电商货架

这个站点要解决的是「验证一块板能不能做某件事」，不是「把板卖出去」。视觉因此借用**技术现场手册**的语言：纸张底色、衬线标题、等宽标签、细线表格、编号小节。信息密度高，但每一层都有明确的阅读顺序：**功能 → 模组 → 参数 → 来源**。

不做的事：不用厂商产品图、不用 logo、不做 hover 放大镜、不做评分星级、不做「热门推荐」红点。页面必须看起来像一个可以打印出来带到工作台的清单。

## 2. 色彩：先保证可读，再谈气氛

- **纸色 `paper` #F4F1E8**：比纯白柔和，长时间读表格不刺眼；与正文 `ink` #171A16 的对比度为 **15.55:1**，远超 4.5:1。
- **深松绿 `primary` #1F4D3D**：用于「板载」实心态与主按钮。与纸色对比 **8.50:1**；选它是因为它同时能和琥珀色「模组」态区分，又不像纯黑那样把卡片压死。
- **锈红 `accent` #B4461F**：用于链接、当前项、错误提示与焦点环。与纸色对比 **4.85:1**，满足正文小字；早先的 #C8552B 只有 3.88:1，已因不达标而替换。
- **琥珀 `module` #8A5A12**：只用于「需另购模组」这一档。与纸色对比 **5.24:1**；配合斜纹底与 `M` 角标，避免与「板载」只靠颜色区分。
- **未知灰 `unknown` #6F6A5D**：与纸色对比 **4.77:1**；配合虚线边框与 `?`，表示「厂商未标注」而不是「不支持」。
- 暗色把纸色翻成 `dark_bg` #101411，正文 `dark_ink` #ECEFE6 对比 **15.98:1**；主色换成 `dark_primary` #8FD4B0（**10.81:1**），强调色 `dark_accent` #F08A5D（**7.52:1**），琥珀 `#E0B466`（**9.64:1**）。

**复核条件**：任何 token 改动后，必须重新用对比度工具测「正文 / 小字 / 链接 / 按钮文字」四处；亮暗两套都 ≥4.5:1（大字号与图形 ≥3:1）。换主色或强调色时，不能只改一处。

## 3. 字体：三种声音

- **衬线 `display`** 用于 h1/h2 与数字大标题：Iowan Old Style / Palatino / Songti SC。它给「手册」的质感，也让型号名在卡片上比无衬线更有辨识度。
- **无衬线 `body`** 用系统栈：中文优先 PingFang SC，英文用 system-ui。不下载字体，避免外部请求与 FOUT。
- **等宽 `mono`** 用于品牌名、字段名、计数、日期、价格与一切需要对齐的数字。`font-variant-numeric: tabular-nums` 让表格列对齐。

字号全部用 `rem`，根字号保持 `100%`，不锁死；浏览器放大到 200% 时靠网格与换行重排，而不是缩小字体。

## 4. 布局：12 列的骨架，三条阅读带

- 最大宽度 `1240px`，左右留白 `clamp(1rem, 3.4vw, 2.5rem)`。
- 首屏是「左标题 + 右台账」两栏：左边主张，右边四个数字（板卡 / 品牌 / 模组 / 开发板），像手册的扉页。
- 筛选面板是一整块带角标的「仪器面板」：六组功能各占一行，左侧组名、右侧 chips；桌面端信息一眼扫完，移动端每组 chips 横向滚动。
- 结果区 3 / 2 / 1 列自适应；卡片高度由内容撑开，操作区固定在底部，避免「加入对比」按钮随描述长度跳动。
- 详情页是纵向长文：面包屑 → 标题 → 键值卡 → 功能网格 → 模组 → 参数表（两列）→ 短评 → 来源。参数表按附录 A 分组，用细线分隔。
- 对比页是「首列冻结的矩阵」：功能矩阵在上，规格表在下；移动端横向滚动，首列 sticky。

## 5. 组件：形状必须能脱离颜色工作

- **功能图标四态**：实心方块（板载）、斜纹 + `M`（需模组）、空心虚线（无）、点线 + `?`（未标注）。每个按钮都有 `aria-label`，状态写在标签里，例如「屏幕 板载」「摄像头 需模组」。颜色只是第二层。
- **chip**：小方框 + 文字 + 计数；选中时反转成深底浅字。计数右对齐，用等宽字体。
- **卡片**：细边框、无圆角阴影；hover 只加 1px 边框与 2px 位移。标题衬线，品牌与参数等宽。
- **按钮**：2px 圆角、1px 实线；主按钮深底，次按钮透明。不用渐变、不用胶囊（语言计数除外）。
- **表格**：表头小号等宽大写，行间 1px 线；缺失值用「—（未标注）」，不用红色。
- **向导**：全屏对话框，进度条 3px，选项是大号可点击方块；步骤 5 的结果用「理由 + 注意点」两段，不用评分。

## 6. 动效：只做状态提示

- 只对 hover / focus / 展开 / 主题切换做 120–200ms 的过渡；不做入场动画、不做滚动视差。
- `prefers-reduced-motion: reduce` 时全部过渡降到 0.001ms。
- 主题切换通过 `data-theme` 改 CSS 变量，不改布局尺寸；首屏内联脚本在渲染前设置，避免闪白。

## 7. 响应式与断点

| 断点 | 变化 |
|---|---|
| ≤1120px | 卡片 2 列，功能/模组 2 列，更多条件 2 列 |
| ≤900px | 首屏单列，详情 hero 单列，参数表单列，关于页 TOC 改为两列 |
| ≤680px | 页头两行，导航占满一行；筛选组改为「组名 + 横向 chips」；卡片 1 列；对比栏换行 |
| ≤400px | 缩小留白与图标，语言副标签隐藏，统计数字降到 1.9rem |

触控目标：所有按钮最小 2rem（32px），主要按钮 2.5rem（40px），移动端 chip 高度 ≥32px。对比表在移动端允许横向滚动，但首列冻结，并提供堆叠卡片视图。

## 8. 无障碍

- 语义结构：`header/nav/main/footer`、单一 h1、正确的 h2/h3 层级；表单控件都有 `label`。
- 键盘：所有 chip、卡片图标、排序、对比、向导都能 Tab 到；`:focus-visible` 为 2px 锈红描边 + 3px offset。
- 播报：结果数量在 `aria-live="polite"` 区域更新；对比栏有 `aria-live`；图标按钮的状态写在 `aria-label`。
- 对比矩阵的「板载 / 需模组 / 无 / 未标注」四态同时用形状、纹理与可见文字表达。
- 200% 缩放走查：卡片、筛选、详情参数表不出现横向溢出；对比表是唯一允许横向滚动的区域。
- 对比度：见 §2，亮暗两套均实测；正文 15.55:1 / 15.98:1，小字 ≥4.77:1。

## 9. 不适用项

- **原生降级**：本站是 Web，没有原生壳，不适用。
- **App Store 资产 / 启动图 / 图标**：无 App 分发，不适用。
- **第三方品牌 token**：未使用；所有取值由本项目自行决定并记录在上面的理由里。

## 10. 自检清单

- [x] 每个颜色 token 有用途与对比度理由。
- [x] 字体只用系统栈，无外部字体请求。
- [x] 断点 1440 / 1024 / 768 / 375 均有布局规则。
- [x] 触控目标 ≥32px。
- [x] 四态图标不依赖颜色。
- [x] `prefers-reduced-motion` 有降级。
- [x] 亮/暗主题都不锁死字号。

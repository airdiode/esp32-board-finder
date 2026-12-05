# 板卡图片说明

站内 76 块板卡使用**用户提供的产品图**，已转为本地 WebP。

## 文件与来源

- 原图目录：`/Users/jianghui/Downloads/板子配图_76款`（不随仓库提交）
- 站内文件：`assets/img/boards/<board-id>.webp`
- 统一画布：1000×750（4:3），纸色背景，等比缩放留白
- 来源清单：`data/board-images.json`
  - `source_page`：图片来源页
  - `image_url`：原始图片 URL
  - `kind`：photo / render
  - `notes`：原图说明
- 详情页图注会显示来源域名，并链接到 `source_page`。

## 重新导入

```sh
python3 tools/import_board_images.py --src "/path/to/板子配图_76款"
```

脚本需要 Pillow；本机可用 DSH 自带 Python：

```sh
/Users/jianghui/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/bin/python3 \
  tools/import_board_images.py --src "/Users/jianghui/Downloads/板子配图_76款"
```

输出 `assets/img/boards/*.webp`、`assets/board-thumbs.css` 和 `data/board-images.json`。

## 注意

- 这些是产品展示图，不是引脚图；不能代替原理图/尺寸图。
- 原图来自厂商页面或用户整理；公开上线前请确认图片授权与商标使用范围。
- 卡片缩略图按滚动懒加载；原图不随仓库保存，只保留优化后的 WebP。

## 增量导入（按清单）

新增批次不必重建全部图，用清单逐条追加：

```sh
python3 tools/import_images_manifest.py --manifest /tmp/batch-images.json
```

清单是 JSON 数组，每项 `{id, file, source_page, image_url, kind, notes}`。脚本只处理清单里的条目，
按 id 追加或替换 `data/board-images.json` 记录与 `assets/board-thumbs.css` 规则，已有 109+ 条不受影响。

DFRobot 批次（2026-12-05）的图片即由此方式导入：原图取 `dfrobot_catalog/images/<product_id>/00.jpg`，
`source_page` 记产品页，`image_url` 记官网主图地址。

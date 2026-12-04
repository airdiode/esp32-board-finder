# 板卡图片说明

站内 76 块板卡使用 **本地生成的示意图**，不是厂商实拍照片。

## 为什么不用官网图

- 各厂商商品图有版权，且 Waveshare / LilyGO / SparkFun 等站点有防盗链或 403；
- 直接热链会引入外部请求、隐私和可用性问题；
- 生成图可以随仓库离线分发，不依赖第三方 CDN。

## 图上有什么

- 品牌色、板卡类型（DEVKIT / ENCLOSED / MODULE）；
- 屏幕形状（矩形 / 方形 / 圆形）或“无屏”模块；
- 排针、USB、天线等轮廓；
- 少量 headline 能力（Wi-Fi / LoRa / GPS / ETH / CAM / SD / BAT）。

**它不是引脚图，也不是按比例的产品图。** 详情页图注写的是「示意图 · 非实拍」。

## 如何重新生成

```sh
python3 tools/make_board_images.py
```

输出：

- `assets/img/boards/<board-id>.svg`（76 个）
- `assets/board-thumbs.css`（卡片缩略图规则）

## 以后换官方图

需要逐张确认授权并记录来源；替换时保留同样的 `<board-id>.svg` 或改用 `.webp` 并同步 `board-thumbs.css`，同时在卡片/详情页加来源与 credit。

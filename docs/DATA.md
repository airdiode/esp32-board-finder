# 数据字典与口径

> 版本 1.2.0｜与 `data/boards.json`、`data/modules.json`、`tools/validate.py` 一一对应。
> 事实源只有 `data/` 下的 JSON；页面、sitemap 都由构建脚本生成，构建脚本不回写数据。

## 1. 文件结构

`data/boards.json`：

```json
{ "schema_version": "1.2.0", "dataset_updated": "2026-12-04", "count": 72, "boards": [ ... ] }
```

`count` 必须等于 `boards.length`。`dataset_updated` 是最近一次实际修改数据的日期，由人工确认后写入。

`data/modules.json`：

```json
{ "version": "1.0", "modules": [ ... ] }
```

## 2. 板卡字段

类型写法：`str` / `int` / `bool` / `enum` / `array` / `object` / `null`。「必填」= 键必须存在，值可以是 `null`。

### 2.1 身份

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `id` | str | ✓ | 全局唯一，kebab-case，只含 `[a-z0-9-]`；用于 URL，不随改名变化 |
| `brand_id` | enum | ✓ | 13 个品牌之一，见 §5 |
| `name` | str | ✓ | 厂商型号原文 |
| `name_zh` | str/null | ✓ | 中文名；没有就 `null` |
| `type` | enum | ✓ | `devkit` / `module` / `kit` / `enclosed` |
| `status` | enum | ✓ | `active` / `legacy` / `discontinued` |
| `released_year` | int/null | ✓ | 发布年份 |
| `url_official` | str | ✓ | 官方产品页或官方资料页 |
| `url_docs` | str/null | ✓ | 官方文档、wiki、数据手册 |

### 2.2 商务

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `price` | object/null | ✓ | `{min,max,currency,channel,checked_at}` |
| `price.min` / `price.max` | int | ✓ | 同一渠道的参考价区间 |
| `price.currency` | enum | ✓ | 主价用 `CNY`；海外品牌主价按 USD 折算人民币，渠道中注明 |
| `price.channel` | str | ✓ | 渠道名，例如「M5Stack 官方店」 |
| `price.checked_at` | str | ✓ | `YYYY-MM-DD`，不早于 `released_year` |

### 2.3 芯片与存储

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `soc` | enum | ✓ | `esp32` / `esp32-s2` / `esp32-s3` / `esp32-c3` / `esp32-c5` / `esp32-c6` / `esp32-h2` / `esp32-p4` |
| `cores` | int | ✓ | 核数 |
| `clock_mhz` | int | ✓ | 最高主频 |
| `flash_mb` | int | ✓ | 板载 Flash（MB） |
| `psram_mb` | int/null | ✓ | 板载 PSRAM（MB）；无则 `0`，未标注则 `null` |

### 2.4 无线与网络

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `wifi` | array/null | ✓ | 例如 `["802.11b/g/n"]`；无 Wi-Fi 用 `[]`；未标注 `null` |
| `ble` | str/null | ✓ | 例如 `"5.0"`；无蓝牙用 `null` |
| `thread` / `zigbee` | bool/null | ✓ | 是否支持 802.15.4 |
| `lora` | bool | ✓ | 是否板载 LoRa |
| `lora_band` | str/null | ✓ | 例如 `"868/915MHz"`；`lora=true` 时不得为 null |
| `ethernet` | bool | ✓ | 板载网口或 PHY |

### 2.5 接口与供电

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `usb_ports` | int | ✓ | 用户可及 USB 口数量 |
| `usb_types` | array | ✓ | `usb-c` / `micro-usb` / `usb-a`，无重复 |
| `usb_native` | bool | ✓ | SoC 内置 USB 直连 |
| `usb_bridge` | str/null | ✓ | 桥片型号，例如 `CP2102N` |
| `battery_connector` | enum | ✓ | `jst-ph2.0` / `jst-sh1.0` / `jst-gh1.25` / `mx1.25` / `solder-pads` / `none` |
| `battery_charger` | bool | ✓ | 板载充电管理 |
| `vin_range` | str | ✓ | 例如 `"5V"` / `"5–12V"` |
| `usb_pd` | bool | ✓ | 支持 USB PD |
| `solar` | bool | ✓ | 太阳能输入 |
| `gpio` | int/null | ✓ | 厂商标注的可自由使用 GPIO 数；厂商给区间时取保守值并在 note 说明 |
| `adc_channels` | int/null | ✓ | ADC 通道 |
| `dac` | bool | ✓ | 内置 DAC |
| `touch_pads` | int/null | ✓ | 电容触摸通道 |
| `i2c` / `spi` / `uart` | int/null | ✓ | 可用控制器数量 |
| `can` / `rs485` | bool | ✓ | 板载收发器（只有控制器、没有收发器不算） |
| `sd_card` / `camera` / `i2s` | bool | ✓ | 板载接口或可用引脚 |

### 2.6 显示、传感、音频、物理

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `display` | object | ✓ | `{type,shape,size_in,resolution,touch,interface}` |
| `display.type` | enum | ✓ | `none` / `oled` / `tft` / `eink` / `lcd` |
| `display.shape` | enum/null | ✓ | `rect` / `square` / `circle`；无屏时为 `null` |
| `display.size_in` | number/null | ✓ | 对角线英寸 |
| `display.resolution` | str/null | ✓ | 例如 `"320x240"` |
| `display.touch` | bool | ✓ | 触摸 |
| `display.interface` | enum/null | ✓ | `spi` / `i2c` / `rgb` / `mipi` / `parallel` / `qspi` |
| `mic` / `speaker` | bool/null | ✓ | 板载麦克风 / 喇叭 |
| `audio_codec` | str/null | ✓ | 例如 `ES7210` |
| `imu` | enum/null | ✓ | `none` / `6-axis` / `9-axis`；未标注 `null` |
| `rtc` / `environment_sensor` / `light_sensor` | bool/null | ✓ | 板载 RTC / 温湿度气压 / 光照 |
| `gps` / `nfc` / `ir` / `haptic` | bool/null | ✓ | GNSS / NFC / 红外 / 振动马达 |
| `poe` | bool/null | ✓ | IEEE 802.3af PoE 供电；无 PoE 为 `false` |
| `buttons` | int | ✓ | 用户按键数（不含复位/BOOT） |
| `dimensions_mm` | object | ✓ | `{l,w,h}`，毫米 |
| `antenna` | enum | ✓ | `pcb` / `ipex` / `ceramic` / `none` |
| `operating_temp_c` | object/null | ✓ | `{min,max}`，°C |
| `mounting_holes` | bool | ✓ | 安装孔 |

### 2.7 生态、标签、内容、来源

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `ecosystem` | array | ✓ | `grove` / `qwiic` / `stemma` / `xiao` / `m5bus` / `featherwing` / `crowtail` / `gravity` / `headers-soldered` / `breadboard` |
| `tags` | array | ✓ | 固定 14 个词，最多 3 个 |
| `editorial` | object | ✓ | `zh-Hans` / `zh-Hant` / `en`，每语 `good` / `bad` / `note` |
| `sources` | array | ✓ | `[{url,type,checked_at,covers}]` |
| `data_status` | enum | ✓ | `complete` / `partial`；`complete` 表示必填键齐全且非 null 值有来源，不代表所有选填字段都有值；`partial` 须在 note 说明缺什么 |
| `new` | bool | ✓ | 新品标志：最近一轮巡检新入库为 `true`（当前批次 87 的 5 款），其余 `false`；未在 UI 的「只看新品」筛选（`?new=1`）和「新品」徽标里使用 |

`tags` 词表：`beginner-friendly`、`docs-complete`、`interface-rich`、`best-value`、`compact`、`industrial`、`display-builtin`、`battery-ready`、`lora-builtin`、`native-usb`、`dual-usb`、`ecosystem-rich`、`audio-ready`、`camera-ready`。

`sources[].type`：`official-product` / `official-doc` / `official-store` / `distributor`。

## 3. 扩展模组字段

| 字段 | 类型 | 必填 | 说明 |
|---|---|---|---|
| `id` | str | ✓ | kebab-case 唯一 |
| `brand_id` | enum | ✓ | 13 个品牌之一 |
| `name` | str | ✓ | 官方名称 |
| `provides` | array | ✓ | 功能键，至少 1 项 |
| `connector` | enum | ✓ | `m5bus` / `grove` / `qwiic` / `stemma` / `xiao` / `featherwing` / `crowtail` / `gravity` / `headers-soldered` |
| `compatible_brands` | array/null | ✓ | `null` = 连接器通用 |
| `compatible_boards` | array/null | ✓ | `null` = 不限具体板 |
| `url_official` | str | ✓ | 官方页 |
| `price` | object/null | ✓ | 同板卡；无价 `null` |
| `note_zh` / `note_hant` / `note_en` | str | ✓ | 一句说明 |
| `sources` | array | ✓ | `covers` 取 `provides` + `price` |

`provides` 只能取：`display`、`touch`、`camera`、`mic`、`speaker`、`sd_card`、`imu`、`rtc`、`environment_sensor`、`light_sensor`、`gps`、`nfc`、`ir`、`haptic`、`lora`、`ethernet`、`can`、`rs485`、`psram`、`laser`、`radar`、`fingerprint`、`cellular`、`rs232`、`ultrasonic`、`relay`、`motor`、`depth`。

**兼容判定**（三条同时满足）：
1. `module.connector ∈ board.ecosystem`；
2. `compatible_brands` 为 `null` 或包含该板 `brand_id`；
3. `compatible_boards` 为 `null` 或包含该板 `id`。

## 4. 口径规则

1. **只写厂商明确写出的值**。来源优先级：数据手册 > 官方产品页 > 官方 wiki/文档 > 授权经销商 > 社区。冲突按优先级取值，并在 `docs/SOURCES.md` 记录。
2. **功能字段一律表示「板载」**。`display` / `mic` / `speaker` / `camera` / `sd_card` / `lora` / `can` / `rs485` / `imu` / `rtc` / `environment_sensor` / `light_sensor` / `gps` / `nfc` / `ir` / `haptic` 为 true 或非 null，表示板上有器件或接口。
3. **可外接不算**。只能接 GPIO、需要接线或焊接的，不计入 `true`，也不计入筛选。
4. **缺失一律 `null`**：不用 `""`、`"未知"`、`"N/A"`、`0` 或「约」冒充有值。UI 显示「—（未标注）」。
5. **屏幕**：无屏写 `{"type":"none",...}`；未知 `null`；`type=none` 时 `size_in`/`resolution` 必须为 null。
6. **无线**：Wi-Fi 协议写数组；没有 Wi-Fi 用 `[]`；`ble` 没有写 `null`。ESP32-P4 无内置无线、ESP32-H2 无 Wi-Fi，必须如实标注。
7. **GPIO**：按厂商标注的可自由使用数量；厂商给区间取保守值，并在 note 说明。**不自行扣除 Flash/PSRAM 占用脚**。
8. **USB**：只数用户可及口；`usb_native` 仅当 SoC 内置 USB 直连。
9. **CAN/RS485**：只有控制器、没有板载收发器 → `false`，因为实际接线还需要外部收发器。
10. **价格**：官方渠道参考价，带 `channel` 与 `checked_at`；海外品牌用 USD 折算人民币并在渠道注明；不抓实时价。
11. **状态**：`active` 在售；`legacy` 仍在售但已被新款取代；`discontinued` 停产，仍保留供参考。
12. **来源覆盖**：每个非 null 的规格/功能字段必须出现在某条 `sources[].covers`。`false`/`[]`/`none` 不需要来源。
13. **编辑短评**：三语齐备，good/bad/note 各 8–80 字（英文 5–40 词），必须写一条缺点或注意点，不得只用营销词。
14. **禁用词**：最强、最好、闭眼入、神器、吊打、碾压、性价比之王、必买、唯一选择、官方推荐。
15. **扩展模组**：只收官方/同生态的成品件，经板载连接器连接、无需焊接或飞线；不收第三方通用模块、转接板、自制板。

## 5. 品牌与场景

13 个 `brand_id`：`espressif`、`m5stack`、`seeed`、`lilygo`、`dfrobot`、`adafruit`、`waveshare`、`sparkfun`、`weact`、`heltec`、`unexpected-maker`、`elecrow`、`folotoy`。

`scenarios.json` 的 `prefer` 是加权 token，不是硬条件。支持：
`tag:<tag>`、`feature:<key>`、`max-price:<n>`、`min-gpio:<n>`、`min-adc:<n>`、`min-psram:<n>`、`soc:<soc>`、`not:<feature>`、`antenna:<value>`。

场景只影响推荐排序，不改变结果集；硬条件是功能、预算、屏幕类型/形状等筛选。

## 6. 与提示词的偏差

提示词附录 A7 的 `ecosystem` 枚举没有 DFRobot 的 Gravity，但附录 B 明确要求覆盖 DFRobot（Gravity）生态。本项目在 `ecosystem` 与模组 `connector` 中补了 `gravity`，并在校验器与本文档同步；这是为了满足附录 B 的覆盖要求，不是新增第三方生态。

同样，`battery_connector` 在原枚举之外补了 `jst-gh1.25` 与 `mx1.25`：T-Display S3 系列使用 1.25 mm 2-pin，Waveshare 1.28/1.8 使用 MX1.25。若强行归入 `jst-sh1.0` 会写错间距，故按实际接口记录。

## 7. 校验规则

`python3 tools/validate.py` 检查：id 唯一/kebab-case、品牌合法、必填键、未知键、枚举、数值范围、日期、URL、来源覆盖、展示一致性、文案长度与禁用词、标签数量、模组兼容、品牌覆盖、板卡数量、模组数量、场景格式、`count` 与 schema。构建一致性由 `build.py --check` 检查。

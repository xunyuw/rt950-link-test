# rt950-link 1.4.1 · APRS 雷达详情弹窗与收包唤醒修复

独立语义版本 `1.4.1`，Android `versionCode 10401`，配套固件构建 `pairdc2742208d09`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.4.1`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.4.1.apk`：10,866,863 字节，SHA-256 `ddf9753182d6bac9c0ee077c0d09f196759e27f30d9c5cdfe118cb2aef8844d2`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件。
- `rt950-link-1.4.1.ffw`：1,488,254 字节，SHA-256 `1802dc63895956cb33599f6d17760570c2969117dd98903a580c427a4b0b95a4`。固件 `firmware.btf` 884736 B，未签名本地构建。
- `RT950-Flash-zh-1.4.1-win-x64.zip`：16,182,069 字节，SHA-256 `b7a8ec92ddf31bcf1ae9b0dcb3265e67a2a83d8b6037e220d6b5bd0071acb2ae`。内含 `RT950-Flash.exe` 与同一份 `RT950-Pro-ZH.ffw`。
- `RT950-Link-1.4.1-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **APRS 收包弹窗唤醒修复**：所有成功解码的非本台 APRS 包都会在当前屏幕中央显示 5 秒；当 `MENU 0 7 4 4 Wake on` 允许接收唤醒（默认 Keys and RX）时，即使屏幕处于休眠或变暗状态也会亮起并显示弹窗。发给本台的 APRS 消息仍保留未读角标、事件日志、提示音和唤醒；自己的回显不弹窗。
- **APRS 雷达详情弹窗**：弹窗不再是只有呼号和坐标的小框，改为完整详情卡片。左侧以本台 GPS 定位为中心绘制雷达图（距离环、北向、本台绿点、对方蓝点、方位虚线和量程；无定位或无位置时显示对应提示）；右侧和下方显示呼号、APRS 符号和状态、包内容、距离/方位、航向/速度、天气/高度、坐标、备注、路径、收听时间和次数等已知信息；天气站解析后的温度、湿度、气压和雨量单独整行显示。未知台站、无位置或无 GPS 定位时也能正常显示降级内容，弹窗结束后整块大卡片会正确清除并重绘底层画面。
- **Windows Flasher 工具修复**：Flasher 默认勾选「允许未签名本地构建」（本非官方工具随包固件均为未签名构建），避免制作备份或烧录时因未传 `--dev-unsigned` 而拒绝；串口下拉优先排列并自动预选唯一的 WCH/CH340 或其他 USB 串口，忽略蓝牙虚拟串口，并修正 COM 端口自然排序；若只看到蓝牙/虚拟串口，日志直接提示检查 USB 编程线和设备管理器中的 `USB-SERIAL CH340`。
- **保留 1.4.0 能力**：保留固定频点长期后台驻守（FT8 / FT4 / JS8 Normal 可由 Android 前台服务布防、锁屏/退后台继续接收、断线重连、开机恢复约 60 秒 UTC 补时、后台 JS8 JSC 展开和电池优化白名单入口）、1.3.2 统一频谱工作台/触发回看、1.3.0 JS8Call Normal、1.2.0 探空仪 RS41/DFM/M10/M20、频率/亚音巡检、POCSAG 长文本、后台同步及全部既有功能。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10401`；「关于 → 固件配套」应显示 `1.4.1` / `pairdc2742208d09`。本次弹窗改动在固件内，需同时烧录配套 `1.4.1` 固件（或使用随包固件）；仅升级 App 不会更新电台弹窗。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.4.1 build pairdc2742208d09 (tx, layout 3), UNSIGNED: firmware.btf 884736 B`，烧录后核对电台 `MENU 0 9 8` 版本行和构建号。
3. 已验证：`ferrite-app --features zh,app-ft8,app-beam,app-filter,app-cards` 全量单元测试（含 `any_aprs_packet_is_a_popup`、`any_aprs_packet_wakes_screen_when_wake_on_allows_rx`、`aprs_packet_popup_draws_radar_and_details_and_clears` 和 RAM 限额）、固件 `cargo build --release --features tx,zh` 与 slow/stack/stall 审计、`ffw.py check --dev-unsigned`、Android `gradlew testDebugUnitTest assembleRelease`、`showcase/prepare_release.py` 签名/包名/版本/双语言固件一致性校验、`showcase/build.py` 站点构建。
4. **本轮未在真实电台/手机上做硬件实测**：APRS 弹窗由单元渲染测试验证了有台站/雷达/详情与无台站降级两种路径及大卡片清除；实机收到真实 APRS 包后雷达方位、唤醒亮度和 5 秒弹窗时长请连接电台后确认。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口）、关闭其他占用串口的程序，并在 30 秒等待期间按提示给电台断电/重新开机或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

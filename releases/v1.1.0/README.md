# rt950-link 1.1.0 · 频率/亚音巡检、POCSAG 长文本与后台同步

沿用独立语义版本编号：`1.1.0`，Android `versionCode 10100`（`major*10000 + minor*100 + patch`），配套固件构建 `pairfff95853551d`（Link 协议 1，布局 3，非官方未签名本地构建），APK 已内置同一份 `.ffw`。发布标签为 `rt950-link-v1.1.0`。

## 本次更新

- **频率 / 亚音巡检（PATROL 0x6C）**：Android 侧栏新增「巡检」页，可设置起止频率（18 MHz 以上、同一接收频段）、步进与每频点停留时间；固件让活动槽以临时 FM、无亚音设置逐频点停留，不改动原槽位和信道，停止、按键或 PTT 时恢复原设置。20B 遥测 `0x03` 信令事件现在携带当前接收频率（Hz u32le）；CTCSS、DCS、DTMF、5-Tone、MDC1200 命中按频点列出，支持导出 CSV。APRS 槽被占用时拒绝并提示使用 A/B 槽。
- **POCSAG 长文本分片**：固件在 `0x05` 摘要后以 11 字节分片回传超过 5 字节摘要预览的完整页面文本；Android 解析器将摘要元数据（capcode、功能、RSSI、波特率）附加到长文本事件，完整显示。修复了 5 字符 POCSAG 预览无 NUL 时的解析越界问题。
- **同步页后台服务与导出**：新增 `TelemetryService` 前台服务，可锁屏/切后台持续接收 20B 遥测（CLOCK 同步、PHONE_POS 推送、自动重连，通知栏可停止）；同步页新增「后台同步」开关和「导出 CSV」。其他页面/Console 会在后台同步运行时提示先停止。
- **保留**：1.0.5 的 APRS 暂停/中继修复、ACARS 消息、统一地图与全部既有功能。

## 校验与测试

1. 从 1.0.5 覆盖安装：同一调试签名证书 `9aa874e7…`，`versionCode 10100`；「关于 → 固件配套」应显示 `1.1.0` / `pairfff95853551d`。
2. 烧录 `rt950-flasher-v1.1.0` 或 `rt950-link-1.1.0.ffw`：日志应显示 `Ferrite 1.1.0 build pairfff95853551d (tx, layout 3), UNSIGNED: firmware.btf 864256 B`。
3. 已验证：频率巡检 link 测试 `patrol_starts_steps_reports_and_restores`、Watch 属性测试、`cargo test -p ferrite-sim --test golden`（金屏已更新）、固件 slow/stack/stall 审计、`ffw.py check --dev-unsigned`、Android 单元测试与 `gradlew clean testDebugUnitTest assembleDebug`、模拟器巡检页演示数据（中英文）。
4. **未在真实电台/手机上做本轮硬件实测**：实际频点扫描的 CTCSS/DCS/DTMF/5-Tone/MDC 命中、后台同步锁屏长时间稳定性和 POCSAG 实收需连接电台后复测；真实 RS41/M10/DFM 探空仪协议与 JS8Call 仍属于后续 DSP 里程碑。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

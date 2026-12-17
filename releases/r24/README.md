# rt950-link 0.9.13 · 全新品牌、FT4 与共享蓝牙（r24）

Android 8.0 起，应用版本代码 24，应用名 `rt950-link`。配套固件构建 `pair0c3919a799f3`（Link 协议 1，布局 3，非官方未签名本地构建）。
APK 已内置同一份 `.ffw` 固件；如需使用新的开机画面、双语切换、FT4/FT8、APRS 和频谱功能，请用 USB 编程线烧录配套固件。

## 本次更新

- **统一 rt950-link 品牌**：固件开机画面改为 rt950-link 电台/波形徽标与字标；首页、关于、提示、SSTV 测试卡、APRS 状态/版本回复、翻译表同步更新；Android 应用名、Console/网页标题、烧录工具、README、手册与网站统一改为 rt950-link。保留上游 Ferrite 的版权、许可和非官方声明。
- **应用结构**：标准中文固件只内置 FT8、FT4 两个电台应用；其余 10 个离线工具迁至 Android「工具」页。修复 12 项可选应用列表的显示与快捷键（新增 `#`，自动压缩行高，避免越界/卡死）。
- **切换与显示稳定性**：新增 `crates/ferrite-app/src/tests/stability.rs` 切换压力测试（全部 destination、应用、共享硬件模式与实时数据流）；新增 FT8/FT4 直接切换重绘测试；修复带瀑布频谱在滞后超过 26 次扫描时把刚写入的旧行再次清黑导致的闪烁。
- **Android 与传输**：保留 r23 的共享蓝牙 `BleHub`、1/2/3/5/8 秒退避自动重连、`PHONE_POS` 手机定位推送、FT8/FT4 同步页、原生 Tools/Sync/Spectrum 页面、双语 Console、更新校验与 APRS 定时信标修复。更新 APK 命名为 `rt950-link-...apk`，同时兼容旧 `RT950-Link-...apk` 文件名。
- **文档与截图**：重写中文使用手册、README/Android/工具/站点说明，新增《技术实现说明》`docs/zh/技术实现说明.md`；更新模拟器、烧录工具与 Android 截图、网页内容和公测仓库链接。

## 校验与测试

1. 从 r23 或更早版本覆盖安装 r24 APK（同签名，无需卸载），确认版本代码 24、应用名与启动图标显示 `rt950-link`；在「关于 → 固件配套」核对固件构建 `pair0c3919a799f3`。
2. 电台烧录配套 `.ffw` 后，确认开机画面显示 rt950-link 徽标与字标；`MENU 0 7 3 6` 可切换中文/English；Apps 列表含 FT8、FT4。
3. 在 Console ↔ 频谱 ↔ 电台同步 ↔ FT8/FT4 页面间切换，确认蓝牙复用、断线自动重连和状态恢复；打开「工具」页可离线使用 10 个工具。
4. FT8 与 FT4 互切确认标题、模式标签、频谱与解码列表刷新；APRS 定时信标按配置间隔发送，`Beacon sent` 日志包含手机推送的经纬度。
5. 测试：`cargo test`、`cargo test -p ferrite-app --lib --features zh,app-rfcalc,app-antcalc,app-bandplan,app-swstations,app-hamclock,app-foxfinder,app-qsolog,app-ft8,app-beam,app-filter,app-cards`、`cargo test -p ferrite-core -p ferrite-ui`、Android `gradlew testDebugUnitTest assembleDebug`；固件审计通过 `slowcheck.py`、`stackcheck.py`、`stallcheck.py` 与 `ffw.py check --dev-unsigned`。
6. 可选：`python tools/ferrite_link.py COM8 log` 查看日志；App 内检查更新应指向公测仓库 `xunyuw/rt950-link-test`。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

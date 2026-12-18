# rt950-link 1.0.1 · FT8/FT4 自动切换、APRS 发送与界面修复

沿用独立语义版本编号：`1.0.1`（不再是 `0.9.13` / `rN` / `bundle.N`），Android `versionCode` 自动为 `10001`（`major*10000 + minor*100 + patch`），配套固件构建 `pair04807e22908b`（Link 协议 1，布局 3，非官方未签名本地构建），APK 已内置同一份 `.ffw`。发布标签为 `rt950-link-v1.0.1`。

## 本次修复

- **FT8/FT4 自动打开与跳频**：进入原生同步页会自动通过共享蓝牙连接电台（或记住的电台），连接按钮改为「连接电台」/「Connect radio」，握手后自动布防，不再需要额外点「连接电台并同步」。固件收到 `FT8 0x68` 布防请求后会自动选择可用槽、按所选协议跳到标准呼号频率（已在对应波段时保留该波段，否则默认 20 m：FT8 14.074 MHz / FT4 14.080 MHz），把音频窗口和模式写入电台，并自动打开电台的 FT8 或 FT4 解码画面；手机切换 FT8/FT4 或音频窗口时电台同步切换，无需手动跳频率。
- **APRS 消息发送修复**：手机 App 发送 APRS 消息时，固件会先准备电台：退出会暂停自动发射的 HF/FT8、频谱、计数器、音调搜索或卫星画面回到主页；APRS 模式处于 Off/Tracker 时自动切到 On；当前槽在 HF 时自动切换到与 APRS 同侧的 VHF/UHF 槽。KISS（手机网关）或 Pager 开启、低功耗模式等无法发送的情况会直接返回错误提示，不再把消息永远留在 `pending`。
- **主题切换高亮可读性**：修复主题菜单选中项被组件作用域样式覆盖为与高亮背景相同的 `--blue` 问题，选中项文字现在使用 `--blue-fg`（浅色主题为白色），高亮下的文字清晰可见。
- **「统一地图」改名「地图」**：Console 侧栏和页面标签改为「地图」/「Map」，APRS 收到的电台页按钮调整为「APRS 地图」/「地图」，提示与文档同步更新。
- **继承 1.0.0**：独立版本编号与自动 `versionCode`、中文 `BI4AOQ` / 英文 `VR2WZI` 演示呼号、Flasher 随包正确固件，以及 r25 的全部功能（APRS 历史/图标、高德地图、FT8/FT4 同步、手机定位与信标、BLE 稳定性、固件 `ACARS 0x69`）。

## 校验与测试

1. 从 1.0.0 覆盖安装：同一调试签名证书 `9aa874e7…`，`versionCode 10001 > 10000`；「关于 → 固件配套」应显示 `1.0.1` / `pair04807e22908b`。
2. 烧录 `rt950-flasher-v1.0.1` 或 `rt950-link-1.0.1.ffw`：日志应显示 `Ferrite 1.0.1 build pair04807e22908b (tx, layout 3), UNSIGNED: firmware.btf 862208 B`。若出现 `no answer from the bootloader`，确认使用 CH340 USB 编程串口（通常 COM8，不是蓝牙 COM3/COM4），电台开机并有足够电量，等待期间可断电重启或按住 SIDE1+SIDE2 开机约 2 秒。
3. FT8/FT4：从 App 侧栏进入页面应自动连接并布防，电台屏幕自动切到 FT8/FT4 解码画面与 14.074/14.080 MHz（或在当前 HF 波段的标准频率）；切换 FT8/FT4 或音频窗口时电台同步变化。
4. APRS：在 APRS 消息页发送消息，电台应将 APRS 模式切到 On（必要时退出 HF/FT8 或切换槽），消息进入发射/重试；仅在 KISS/Pager 或低功耗阻止时显示错误而不是长期 `pending`。设置页主题菜单选中项在浅色/深色主题下文字应清晰可读；侧栏入口显示「地图」。
5. 本轮已通过：`cargo test -p ferrite-app --lib`（默认 1315 项、全功能特性 1331 项）、固件 `cargo fw --features tx,zh` 与 `slowcheck.py` / `stackcheck.py` / `stallcheck.py`、`ffw.py check --dev-unsigned`、Console 构建及 Android `gradlew clean testDebugUnitTest assembleDebug`、启动画面版本检查。**本轮未在真实电台/手机上做端到端实测**（COM8 未连接）；请按上面步骤在真机确认烧录、FT8/FT4 自动切换与 APRS 发射。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

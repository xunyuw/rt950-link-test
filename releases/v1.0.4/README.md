# rt950-link 1.0.4 · ACARS 消息页面与地图显示

沿用独立语义版本编号：`1.0.4`，Android `versionCode 10004`（`major*10000 + minor*100 + patch`），配套固件构建 `pair51fa311a3739`（Link 协议 1，布局 3，非官方未签名本地构建），APK 已内置同一份 `.ffw`。发布标签为 `rt950-link-v1.0.4`。

## 本次更新

- **新增 Android「ACARS 消息」原生页**：侧栏新增入口；选择航空波段频率（9 个预设或手输 118–137 MHz）点「开始收听」，通过新增链路命令 `ACARS_RX 0x6B`（需 1.0.4 配套固件）让电台打开 ACARS 界面并调谐；页面轮询 `ACARS 0x69` 显示航班/注册号、标签、块、模式、频率、收到时间与完整分页解码文本。点「停止」退出收听；离开页面后电台保持收听，供地图继续读取同一份日志。
- **固件 ACARS 收听控制 `ACARS_RX 0x6B`**：`[1, freq Freq10 u32le]` 打开并调谐 ACARS、`[0]` 停止并回主屏、`[]` 返回 `[active u8, freq u32le]`（包括手动在电台打开的 ACARS 状态），频率限制 118–137 MHz；同时修正 ACARS 频率单位显示与无文本短消息解析。
- **统一地图 ACARS 显示**：ACARS 图层顶部新增消息数量、最新消息摘要、空状态提示与「打开 ACARS 页」按钮；消息日志与地图弹窗补充频率、时间和文本；ACARS 刷新间隔缩短至 4 秒。
- **双语与网站**：中英文展示页分别更新 ACARS 页面截图与 1.0.4 说明；使用手册与技术实现说明同步更新。保留 1.0.3 的 APRS 发送、地图弹窗、FT8/FT4 频点收听、CW 解码与全部既有功能。

## 校验与测试

1. 从 1.0.3 覆盖安装：同一调试签名证书 `9aa874e7…`，`versionCode 10004`；「关于 → 固件配套」应显示 `1.0.4` / `pair51fa311a3739`。
2. 烧录 `rt950-flasher-v1.0.4` 或 `rt950-link-1.0.4.ffw`：日志应显示 `Ferrite 1.0.4 build pair51fa311a3739 (tx, layout 3), UNSIGNED: firmware.btf 863232 B`。
3. 已验证：ACARS 24 项固件测试、`ffw.py check --dev-unsigned`、`slowcheck.py` / `stackcheck.py` / `stallcheck.py`、Console 双语构建与 21 项 JavaScript 测试、Android `gradlew clean testDebugUnitTest assembleDebug`；模拟器实测原生 ACARS 页面（中英文演示数据）与统一地图 ACARS 摘要、空状态提示和「打开 ACARS 页」跳转。默认 `cargo test` 中模拟器随机 `monkey_4` 重绘用例出现既有已知类型的屏幕帧差异，其余通过。
4. **未在真实电台/手机上做本轮硬件实测**：从 App 开启/停止电台 ACARS 收听、实际航空波段解码与蓝牙消息读取需在有电台和航空信号时补做验证。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

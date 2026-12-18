# rt950-link 1.0.2 · 地图卫星弹窗稳定与全屏观看

沿用独立语义版本编号：`1.0.2`，Android `versionCode 10002`（`major*10000 + minor*100 + patch`），配套固件构建 `paire470739cc69b`（Link 协议 1，布局 3，非官方未签名本地构建），APK 已内置同一份 `.ffw`。发布标签为 `rt950-link-v1.0.2`。

## 本次更新

- **卫星弹窗不再闪烁、背景正常绘制**：地图对卫星图层改为原地更新（位置、覆盖圈、提示、弹出框内容），不再因为点击选中卫星或每 15 秒卫星位置刷新而删除并重建全部图层；弹出框 DOM 在高亮轨迹与卫星移动更新时保持不变，也不再因卫星移动自动重新缩放地图。弹出框使用应用主题的 `--surface` / `--text` 背景和文字（深色主题为深色底浅色字），关闭按钮与边框同步主题。
- **地图全屏观看**：地图页工具栏新增「全屏观看」/「Fullscreen」与「退出全屏」/「Exit fullscreen」按钮（也支持 Esc 退出）；全屏时地图铺满页面可视区域，保留图层开关/全屏工具栏，隐藏状态行和 ACARS 列表，并调用 Leaflet `invalidateSize()` 正确重排；退出后恢复原布局。Console 的「地图」与 APRS 地图共用同一组件，两处都支持全屏。
- **包含 1.0.1 修复**：FT8/FT4 自动连接与自动打开解码/跳频、APRS 消息发送自动准备电台并避免长期 `pending`、主题切换高亮文字颜色修复、「统一地图」改名「地图」，以及独立版本编号与 r25 的全部功能。
- **文档与启动画面**：使用手册、展示页说明和启动画面同步为 1.0.2。

## 校验与测试

1. 从 1.0.1 覆盖安装：同一调试签名证书 `9aa874e7…`，`versionCode 10002 > 10001`；「关于 → 固件配套」应显示 `1.0.2` / `paire470739cc69b`。
2. 烧录 `rt950-flasher-v1.0.2` 或 `rt950-link-1.0.2.ffw`：日志应显示 `Ferrite 1.0.2 build paire470739cc69b (tx, layout 3), UNSIGNED: firmware.btf 862208 B`。
3. 地图页点击卫星：弹出框应一次出现并保持稳定，轨迹与覆盖圈显示，继续等待超过 15 秒刷新周期后弹出框不消失、不重建；深色/浅色主题下背景和文字清晰。点击「全屏观看」地图铺满屏幕，点「退出全屏」或按 Esc 恢复。
4. 本轮已通过：`cargo test -p ferrite-app --lib`（默认 1315 项）、固件 `cargo fw --features tx,zh` 与 `slowcheck.py` / `stackcheck.py` / `stallcheck.py`、`ffw.py check --dev-unsigned`、Console 构建与 Node 地图测试、Android `gradlew clean testDebugUnitTest assembleDebug`。模拟器实测地图页 12 个卫星标记、点击 ISS 弹出框后等待 17 秒：弹出框为同一 DOM、被移除次数 0、背景 `rgb(20, 43, 49)`、高亮 1 个；全屏按钮切换后地图容器铺满可视区域并可恢复。**未在真实电台/手机上做本轮硬件实测**（COM8 未连接）。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

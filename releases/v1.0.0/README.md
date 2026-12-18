# rt950-link 1.0.0 · 全新版本编号与显示/烧录修复

从本版开始 rt950-link 使用独立的语义版本编号，不再沿用上游 Ferrite 的 `0.9.13` 或 `r25` 发布序号：

- 固件、Android App 与展示页版本统一为 **1.0.0**；
- Android `versionCode` 由 `versionName` 自动计算：`major * 10000 + minor * 100 + patch`，因此 **1.0.0 = 10000**；
- Release 标签改为 `rt950-link-v1.0.0`（后续为 `rt950-link-v1.x.y`），Flasher 标签改为 `rt950-flasher-v1.0.0`，不再追加 `rN` / `bundle.N`；
- 配套固件构建标识仍为 `pair604d058f60c2`（Link 协议 1，布局 3，非官方未签名本地构建），APK 已内置同一份 `.ffw`。

## 本次更新

- **版本号重新管理**：工作区与固件版本改为 1.0.0，Android `versionName` 从配套固件元数据读取，`versionCode` 自动派生；手册与工具包文件名也读取项目版本，启动画面、关于页与展示页显示 1.0.0。
- **呼号按语言区分**：固件模拟器/Android 演示与中英文截图使用中文 `BI4AOQ`、英文 `VR2WZI`；英文 iGate 示例改为 `VR2WZI-10`，Android 演示电台不再显示上流通用占位呼号。
- **烧录包修复**：`rt950-flasher-v1.0.0` 随包的 `RT950-Pro-ZH.ffw` 已替换为 1.0.0 配套固件（`pair604d058f60c2`，1,465,042 字节）。此前 `bundle.1` 误带 r10 旧固件的问题已消除；网站和 README 下载链接统一指向本包。
- **包含 r25 的全部功能与修复**：APRS 收到时间/本地历史与符号图标、高德统一地图（APRS/航点/FT8/FT4/卫星/ACARS）、FT8/FT4 时钟同步与自动重试、手机融合定位与 `PHONE_POS` 信标推送、BLE GATT busy 重试与保活、固件 `ACARS 0x69` 链路读取、禁用按钮对比度修复。
- **文档与截图**：使用手册 HTML/PDF、展示页中英文内容、启动画面与 Android 截图已按 1.0.0 与新呼号更新。

## 校验与测试

1. 从 r25 覆盖安装：同一调试签名证书 `9aa874e7…`，`versionCode 10000 > 25`，应用内更新应识别 1.0.0；在「关于 → 固件配套」核对 `1.0.0` / `pair604d058f60c2`。
2. 烧录 `rt950-flasher-v1.0.0` 或 `rt950-link-1.0.0.ffw`：工具日志应显示 `Ferrite 1.0.0 build pair604d058f60c2 (tx, layout 3), UNSIGNED: firmware.btf 862208 B`。若出现 `no answer from the bootloader`，确认使用 USB 编程串口（CH340，通常 COM8；不是蓝牙 COM3/COM4），电台开机并有足够电量，等待期间可断电重启或按住 SIDE1+SIDE2 开机约 2 秒。
3. 电台 `MENU 0 9 8` 应显示版本 1.0.0 与构建 `pair604d058f60c2`；`MENU 0 7 3 6` 可切换中文/English；开机与 SSTV 测试卡中文显示 `BI4AOQ`、英文显示 `VR2WZI`。
4. 本轮已通过：`cargo test -p ferrite-app --lib`（1314 项）、固件 `cargo fw --features tx,zh` 及 `slowcheck.py` / `stackcheck.py` / `stallcheck.py`、`ffw.py check --dev-unsigned`、Console 构建与 Android `gradlew clean testDebugUnitTest assembleDebug`、模拟器启动画面检查。**本轮未在真实电台/手机上做端到端实测**（COM8 未连接）；请按上面步骤在真机确认烧录与蓝牙功能。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

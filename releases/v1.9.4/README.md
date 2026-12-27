# rt950-link 1.9.4 · 手机工作台改版、数字解码与蓝牙界面修复

独立语义版本 `1.9.4`，Android `versionCode 10904`，配套固件构建 `pair9a022154b558`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.4`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.4.apk`：11,231,215 字节，SHA-256 `0161797d8829a264458924cffbb4f5352af5443018d7b74dfbfc618e4424bbb1`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件。
- `rt950-link-1.9.4.ffw`：1,536,253 字节，SHA-256 `67a31dd3eb8e643279bacdb1bd13ea3c6c316c75c691535ff20a1e6c1b89f614`。配套固件（`tx,zh`，含 FT8/FT4/JS8/WSPR-2 接收与 FT8 自动通联/单帧发射），未签名本地构建。
- `RT950-Flash-zh-1.9.4-win-x64.zip`：16,211,682 字节，SHA-256 `400b2bb90da74eec5d3ab03d7cf1d8a24d415ad0b561edd04fa767c67027e9aa`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.4-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **手机界面与交互改版**：首页以地图为核心，地图页、数字监听页（FT8 / FT4 / CW / ACARS）和「收听设置」成为主要入口；底部保留地图、频谱、收听、工具等入口。新增图层控制（APRS、ACARS、数字网格可独立开关），台站详情气泡、地图悬浮控件和顶部连接条重排，避免遮挡选中标记和列表。
- **APRS 接收弹窗提速**：电台收到 APRS 包时的弹窗绘制与图层唤醒流程优化；手机端台站详情从点击到完整显示更快，详情面板不再盖住选中标记。
- **ACARS 接收与地图显示**：接收端跟踪频偏并修补校验位标记的位错误，提升弱信号下的整帧解码率；修正频率/解调参数后，通过 CRC 的带位置报文可在「地图」的 ACARS 图层与列表中查看原文、时间和标签。
- **FT8 / FT4 接收链路修复**：统一电台与手机的音频采样、频偏窗口和时隙对齐参数，修正解码窗口中频率/时间对齐与重启后状态复位问题；FT8、FT4 共享同一解码器槽，切换模式时正确释放前一模式资源。验收步骤见 `android/TESTING-1.9.4.md`（仓库内）。
- **FT8 自动通联配置**：自动通联页改为常用预设（频段/模式/呼号/网格预填），目标呼号留空即呼叫 CQ，仅保留必要参数项，减少手工填写。
- **文字与排版修复**：修复手机端部分中文、数字/单位混排在窄列被竖排或截断的问题；统一卡片、按钮和标签居中与间距，中文页面按字典补全。
- **保留全部既有能力**：中文界面、APRS 发送修复、USB 救援/OTG 烧录、蓝牙频谱与触发事件、卫星过境与电台联动、本地中继库、FT8 自动通联/单帧发射与 WSPR 等。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10904`；「关于 → 固件配套」应显示 `1.9.4` / `pair9a022154b558`。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.4 build pair9a022154b558 (tx, layout 3), UNSIGNED: firmware.btf 920576 B`，烧录后核对电台 `MENU 0 9 8` 版本行和构建号。
3. 已验证（打包机）：主机单元测试（ferrite-ui、ferrite-app English 与 zh/app-all 配置、ferrite-checks 规则 18/18、模拟器 golden/flicker/repaint/sweep/journeys/parts_files/apps_ui）、Console JS 测试 48/48、固件编译与 slowcheck/stackcheck/stallcheck/regcheck、`ffw.py check --dev-unsigned`、Android `testDebugUnitTest` 130/130 与 `assembleRelease`、`showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验、`showcase/build.py` 站点构建。
4. **未在真实电台/手机上做硬件实测**：APRS 发送/ACK、ACARS CRC 与地图位置、FT8/FT4 实收解码、弹窗体感耗时、FT8 自动通联预设等需按 `android/TESTING-1.9.4.md` 在实机验收。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

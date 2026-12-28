# rt950-link 1.9.9 · ACARS 长报文与 H2 坐标、DMR 符号中心采样与工具自动采集

独立语义版本 `1.9.9`，Android `versionCode 10909`，配套固件构建 `paircc92098d9f1c`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.9`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.9.apk`：11,265,923 字节，SHA-256 `ae547fdd4cbd3b5a4f0275af84e96c906c102edb69f58b92a7c469fefa2f1f11`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件。
- `rt950-link-1.9.9.ffw`：1,547,592 字节，SHA-256 `ce23ba1c8ca1316afd2efffd655fcdd0b1145816505d4997c196ce4de7ead6bf`。配套固件（`tx,zh`，含 ACARS 预键 AFC/位滑移修复/坏副本合并、DMR RRC 符号中心采样、工具页自动采集，以及既有 HF 短波带扫描/频谱、FT8/FT4/JS8/WSPR-2 接收、FT8 自动通联/单帧发射与 DMR 呼叫信息解码），未签名本地构建。
- `RT950-Flash-zh-1.9.9-win-x64.zip`：16,222,058 字节，SHA-256 `267f12349107959ffde3420e61ee29d14c2e8dcbadb0096d6575a68ea8414ac4`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.9-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **ACARS 长报文与频偏修复**：解调器在预键阶段估计并跟踪约 ±600 Hz 载波频偏，长报文不再在固定位置开始乱码；新增数据极性翻转（位滑移）整帧修复，只有整帧 CRC 通过后才显示为正常报文；同一单块下行报文的多次坏 CRC 副本合并为一条，优先保留 CRC 正确、其次奇偶错误更少的副本。
- **ACARS H2 坐标上地图**：地图解析器识别 H2 气象/位置报文中的 `N31499E1205532537M340280084G` 这类记录，CRC 通过后在首页 ACARS 图层显示飞机标记。
- **DMR 符号中心采样**：同步命中后延后一个采样读取突发，补偿 3 采样匹配平均与 RRC 成形带来的码间串扰，修复真实 DMR 信号无法解析呼叫信息的问题。
- **工具页自动采集**：时钟页自动填入手机经纬度与梅登黑德网格，测向页显示电台实时 S 表/静噪并记录峰值，波束页以手机网格为起点，FT8 单帧发射自动填入手机网格与电台呼号。
- **文档与测试计划**：中文使用手册及 PDF 更新至 1.9.9，新增 `android/TESTING-1.9.9.md` 配套打包与实机验收清单。
- **既有能力保留**：18 MHz 以下 HF 短波带扫描/频谱、DMR 呼叫信息解码、APRS 发消息/ACK、ACARS 接收统计与地图、FT8 自动通联/单帧发射、SSTV、POCSAG、JS8Call Normal 接收、WSPR-2、探空仪、本地中继库、离线工具等。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10909`；「关于 → 固件配套」应显示 `1.9.9` / `paircc92098d9f1c`。ACARS 长报文/频偏、DMR 符号中心采样与工具自动采集需同时烧录配套 `1.9.9` 固件（或使用随包固件）；H2 坐标上地图在 App 侧。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.9 build paircc92098d9f1c (tx, layout 3), UNSIGNED: firmware.btf 931840 B`，烧录后核对电台 `MENU 0 9 8` 版本行和构建号。
3. 已验证（打包机）：固件编译与 slowcheck/stackcheck/stallcheck/regcheck 通过；Android `testDebugUnitTest` 与 `assembleRelease` 通过；Console 配套构建与 JS 测试 50/50 通过；Rust 定向回归 term 58/58、ACARS 48/48、DMR 3/3 通过；`tools/tests/test_showcase_build.py` 3/3 通过；Flasher ZIP 打包、`showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验通过。
4. **尚未在真实电台/手机上做硬件实测**：ACARS 长报文/频偏与位滑移修复、DMR 真实信号解析、工具页自动采集需按 `android/TESTING-1.9.9.md` 实机验收。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

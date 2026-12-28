# rt950-link 1.9.10 · hiram 扩展数字解码（RAD950、RTTY、BPSK31、FM-Hell、CW 频谱与散射模式）

独立语义版本 `1.9.10`，Android `versionCode 10910`，配套固件构建 `pair2cc7741407e7`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.10`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.10.apk`：11,329,669 字节，SHA-256 `ba35f3ac74ebd6c1320528e6b978f42d3f05d5086bf853724199830ac8c0140f`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件。
- `rt950-link-1.9.10.ffw`：1,586,549 字节，SHA-256 `1b55d77d67157d8727059a3d720c80f3ddd38c2c4c383952bbc2bdac050d0307`。配套固件（`tx,zh,hiram`，含 hiram 扩展数字解码、既有 ACARS/DMR/FT8/APRS/SSTV/POCSAG/探空仪与 HF 短波带扫描/频谱），未签名本地构建。
- `RT950-Flash-zh-1.9.10-win-x64.zip`：16,254,343 字节，SHA-256 `f215f861c2a043c26861d4423a20738df5b43160ae9d2407b0cf1875414064ea`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.10-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **hiram 扩展数字解码**：参照 hiram 代码移植 RAD950/RAD950-60 双模式寻呼、ToneCal 泄漏音频校准、WWV/CHU 时间信号同步、Phased、MSK144、ISCAT-A/B、JT4-A-G、FT4、RTTY 45.45、BPSK31、FM-Hell 105 与多台 CW 频谱（CW Skim），共 14 种模式。
- **电台「数字解码」菜单与 20B 遥测**：新增 `Digital` 屏幕列出 14 种解码器，选中后按 OK 启停；解码文本（CW/RTTY/BPSK31/FM-Hell/CW Skim/散射报文）经 20B 遥测 0x06 文本帧送到手机，WWV/CHU 状态保留在固件。
- **CW 频偏估计修复**：频偏抛物估计只在已判定有音调的谱线上取峰，键控间隙的噪声峰值不再把频偏估计拉到 276 Hz。
- **共享解码槽**：`ferrite-core` 新增 `hiram` 特性（依赖 `uft8`/`urad950`/`urtcw`），共享解码槽预算提升到 24 KB；标准 `zh` 构建启用 `hiram`。
- **文档与测试计划**：中文使用手册及 PDF 更新至 1.9.10，新增 `android/TESTING-1.9.10.md` 配套打包与实机验收清单。
- **既有能力保留**：18 MHz 以下 HF 短波带扫描/频谱、DMR 呼叫信息解码、APRS 发消息/ACK、ACARS 长报文修复/H2 坐标上地图/统计、FT8 自动通联/单帧发射、SSTV、POCSAG、JS8Call Normal 接收、WSPR-2、探空仪、本地中继库、离线工具等。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10910`；「关于 → 固件配套」应显示 `1.9.10` / `pair2cc7741407e7`。hiram 扩展数字解码需同时烧录配套 `1.9.10` 固件（或使用随包固件）。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.10 build pair2cc7741407e7 (tx, layout 3), UNSIGNED: firmware.btf 970752 B`，烧录后核对电台 `MENU 0 9 8` 版本行和构建号。
3. 已验证（打包机）：Rust 整个工作区测试通过；Android `testDebugUnitTest` 与 `assembleRelease` 通过；Console 配套构建通过并与固件 SHA-256 一致；`tools/tests/test_showcase_build.py` 3/3 通过；Flasher ZIP 打包、`showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验通过；固件构建 slowcheck/stackcheck/stallcheck/regcheck 通过。
4. **尚未在真实电台/手机上做硬件实测**：hiram 扩展数字解码的实收效果需按 `android/TESTING-1.9.10.md` 实机验收；手机端解码文本展示沿用现有 0x06 遥测通道。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

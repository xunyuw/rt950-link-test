# rt950-link 1.9.10 · hiram 扩展数字解码（RTTY、BPSK31、FM-Hell、CW 频谱与散射模式）

独立语义版本 `1.9.10`，Android `versionCode 10910`，配套固件构建 `pair10c5e7a524f1`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.10`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

> **修订说明（替换首批 1.9.10 资产）**：首批 1.9.10 固件镜像为 969,728 字节，加上 Flasher 捆绑的 15,832 字节 SSB 补丁与 64 字节头后共 985,624 字节，超过 948 KB（970,752 字节）的 MCU flash 上限，Flasher 在「只检查文件」时报告 `image plus SSB patch does not fit in MCU flash`。本次重新构建将 RAD950/RAD950-60 接收器（`urad950`）移出标准镜像（保留在 `ferrite-core` 的 `rad950` 特性中），删除 hiram 解码槽里标准构建从不使用的 FT8/WSPR 重复分支（FT8/FT4/JS8/WSPR 仍由既有路径提供），并把 `uft8`/`urad950` 的 release 优化改为 `-Oz`。新镜像为 954,368 字节，加 SSB 补丁后 970,264 字节，通过 Flasher 大小检查（余量 488 字节）。电台「数字解码」菜单因此为 12 种模式，不含 RAD950/RAD950-60。

## 资产

- `RT950-Link-1.9.10.apk`：11,302,905 字节，SHA-256 `005c26e8af3f2fa17d60a0ff86e2e79eb31e71acea150f17cf7584db8533f03d`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件（`pair10c5e7a524f1`）。
- `rt950-link-1.9.10.ffw`：1,571,189 字节，SHA-256 `27a595e67304c581e6acccd103b2351e967da6c1aa5ef298db03beaa8172f89e`。配套固件（`tx,zh,hiram`，含 hiram 扩展数字解码、既有 ACARS/DMR/FT8/APRS/SSTV/POCSAG/探空仪与 HF 短波带扫描/频谱），未签名本地构建。
- `RT950-Flash-zh-1.9.10-win-x64.zip`：16,240,722 字节，SHA-256 `f5932d69025bd3b54677d99dedd99e04dbaea726a6e4690901a9a99df0eedd55`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.10-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **固件体积修正**：移除标准镜像中的 RAD950/RAD950-60（`urad950`，约 12 KB）与未使用的 hiram FT8/WSPR 分支，并改用 `-Oz`；新固件 `.btf` 955,392 字节，镜像 954,368 字节，加 15,832 字节 SSB 补丁后 970,264 字节 ≤ 970,752 字节上限，Flasher 检查通过。
- **hiram 扩展数字解码**：参照 hiram 代码移植 ToneCal 泄漏音频校准、WWV/CHU 时间信号同步、Phased、MSK144、ISCAT-A/B、JT4-A-G、FT4、RTTY 45.45、BPSK31、FM-Hell 105 与多台 CW 频谱（CW Skim），共 12 种模式。RAD950/RAD950-60 接收器代码保留在 `digimodes/urad950` 与 `ferrite-core` 的 `rad950` 特性中，标准 1.9.10 镜像未启用。
- **电台「数字解码」菜单与 20B 遥测**：`Digital` 屏幕列出 12 种解码器，选中后按 OK 启停；解码文本（CW/RTTY/BPSK31/FM-Hell/CW Skim/散射报文）经 20B 遥测 0x06 文本帧送到手机，WWV/CHU 状态保留在固件。
- **CW 频偏估计修复**：频偏抛物估计只在已判定有音调的谱线上取峰，键控间隙的噪声峰值不再把频偏估计拉到 276 Hz。
- **共享解码槽**：`ferrite-core` 新增 `hiram` 特性（依赖 `uft8`/`urtcw`，可选 `rad950` 再加 `urad950`），共享解码槽预算提升到 24 KB；标准 `zh` 构建启用 `hiram`，不启用 `rad950`。
- **文档与测试计划**：中文使用手册及 PDF 更新至 1.9.10，`android/TESTING-1.9.10.md` 配套打包与实机验收清单（数字解码菜单为 12 项）。
- **既有能力保留**：18 MHz 以下 HF 短波带扫描/频谱、DMR 呼叫信息解码、APRS 发消息/ACK、ACARS 长报文修复/H2 坐标上地图/统计、FT8 自动通联/单帧发射、SSTV、POCSAG、JS8Call Normal 接收、WSPR-2、探空仪、本地中继库、离线工具等。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10910`；「关于 → 固件配套」应显示 `1.9.10` / `pair10c5e7a524f1`。hiram 扩展数字解码需同时烧录配套 `1.9.10` 固件（或使用随包固件）。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.10 build pair10c5e7a524f1 (tx, layout 3), UNSIGNED: firmware.btf 955392 B`，烧录后核对电台 `MENU 0 9 8` 版本行和构建号。选择 `--ssb-from` 抽取的 15,832 字节 SSB 补丁时，捆绑后的镜像为 970,264 字节，Flasher 大小检查通过。
3. 已验证（打包机）：`ferrite-core --lib` 585 通过；`ferrite-core --features hiram --lib` 与 `--features hiram,rad950 --lib` 均 613 通过；`ferrite-app --features zh,app-hiram,app-ft8,app-wspr --lib` 1345 通过/1 忽略；`uft8` 47 通过/1 忽略、`urad950` 19 通过、`urtcw` 16 通过；固件构建 slowcheck/stackcheck/stallcheck/regcheck 通过；Android `testDebugUnitTest` 与 `assembleRelease` 通过；Console 配套构建通过并与固件 SHA-256 一致；`tools/tests/test_showcase_build.py` 3/3 通过；Flasher ZIP 打包、`showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验通过。
4. **尚未在真实电台/手机上做硬件实测**：hiram 扩展数字解码的实收效果需按 `android/TESTING-1.9.10.md` 实机验收；手机端解码文本展示沿用现有 0x06 遥测通道。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

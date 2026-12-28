# rt950-link 1.9.8 · ACARS 接收统计、蓝牙链路修复与 FT8/DMR 改进

独立语义版本 `1.9.8`，Android `versionCode 10908`，配套固件构建 `pair043e5cc48392`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.8`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.8.apk`：11,250,255 字节，SHA-256 `1b74e45e137715df7b9d9575b81f37bbea991324630a38d634660dff76c5b03a`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件。
- `rt950-link-1.9.8.ffw`：1,544,520 字节，SHA-256 `054c7374baa1479b03f71b6db53dbfeb1d5f8ab2e3edf48a2b97301f0b312e64`。配套固件（`tx,zh`，含 ACARS 六路盲解调与接收统计、FT8 自动音频窗口扫描、DMR 电台持续采集修复、频谱接收边界与恢复、HF 短波带扫描/频谱、FT8/FT4/JS8/WSPR-2 接收、FT8 自动通联/单帧发射与 DMR 呼叫信息解码），未签名本地构建。
- `RT950-Flash-zh-1.9.8-win-x64.zip`：16,220,435 字节，SHA-256 `d2ab0ca563c4121a15d1833af50fff531118112afb077b822fa7837abbfc30bb`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.8-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **蓝牙 115200 协商与握手修复**：`BleClient` 解锁后发送 `FF31` 速度请求时逐帧过滤电台回显的 `!!!!` 解锁应答，避免应答污染后续 `HELLO` 解析；同时保留超时回退。修复 App 在频谱等页面点击后经常出现「连接失败，电台未完成 LINK 握手」的问题，各数字功能页统一使用协商后的链路速度。
- **ACARS 接收质量与统计**：电台 ACARS 解调扩为六路互补链（其中两路自适应跟踪频偏/音频时钟误差），提升弱信号和频偏下的整帧通过 CRC 概率；新增 LINK `0x73` 查询，电台与 App 显示自开机（或清空日志）以来的接收帧数、坏 CRC、重复、空重复合并、解析失败、丢失行/半条消息以及 DSP→UI 队列丢弃计数。App「收听 → ACARS」在列表顶部展示统计，便于判断是否漏收；CRC 错误和截断记录仍保留并带标记。
- **APRS 网关回传选项**：修复 Console 的 APRS 网关「允许网络回传射频」勾选无法启用的问题；现在网关监听与 IS→RF 回传可正确选择，启用回传时关闭监视模式（两者互斥），`allowTx` 正确传给后端。
- **信道页频段筛选**：Android Console 信道页新增 2m、70cm、航空、海事、广播频段快捷筛选，只显示对应频率范围的信道；默认广播/航空/海事频道可直接归类查看。
- **FT8 自动音频窗口扫描**：FT8 自动通联按 UTC 时隙在 200–2400 Hz 内扫描七个重叠音频窗口，电台自动选择解码窗口，App 隐藏手动窗口控件；解码器在音频切片未变化时保留上一次结果；发射前校验配对固件构建、频率、偏移、幅度与八档增益。
- **DMR 电台持续采集修复**：DMR 收听时电台钉住当前 FM/NFM 活动槽并持续提供鉴频基带，避免寻呼、带扫描、APRS、静噪/自动休眠打断采集；只向 App 转发匹配当前 DMR 源的结果，退出或断开后停止。D-Star/YSF 仍为后续功能，不在本次发布范围。
- **文档与测试计划**：中文使用手册及 PDF 更新至 1.9.8，新增 `android/TESTING-1.9.8.md` 配套打包与实机验收清单；发布校验修复 `ferrite-checks` 将 `rxaudio::` 误判为 DAC 路径 `audio::` 的规则。
- **既有能力保留**：18 MHz 以下 HF 短波带扫描/频谱、频谱接收边界与恢复、DMR 呼叫信息解码、APRS 发消息/ACK、ACARS 地图、FT8 自动通联/单帧发射、SSTV、POCSAG、JS8Call Normal 接收、WSPR-2、探空仪、本地中继库、离线工具等。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10908`；「关于 → 固件配套」应显示 `1.9.8` / `pair043e5cc48392`。蓝牙握手、ACARS 统计、APRS 网关选项和信道筛选在 App/Console 内；FT8 自动窗口和 DMR 采集修复在固件内，需同时烧录配套 `1.9.8` 固件（或使用随包固件）。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.8 build pair043e5cc48392 (tx, layout 3), UNSIGNED: firmware.btf 928768 B`，烧录后核对电台 `MENU 0 9 8` 版本行和构建号。
3. 已验证（打包机）：Rust 全工作区 `cargo test --no-fail-fast`（2893 passed、0 failed、27 ignored，133 个测试套件），驱动全部特性测试通过，Android `testDebugUnitTest` 132/132 与 `assembleRelease` 通过，Console 配套构建 `Paired Console verified` 与 JS 测试 7/7 通过，`tools/tests/test_showcase_build.py` 通过，`tools/zh/verify.py` ALL CHECKS PASSED，固件编译与 slowcheck/stackcheck/stallcheck/regcheck 通过，Flasher ZIP 打包、`showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验及 `ffw.py check --dev-unsigned` 通过。
4. **尚未在真实电台/手机上做硬件实测**：蓝牙 115200 握手稳定性、ACARS 统计与 CRC 改善、APRS 网关 IS→RF 回传、信道频段筛选、FT8 自动音频窗口扫描及 DMR 持续采集需按 `android/TESTING-1.9.8.md` 实机验收。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

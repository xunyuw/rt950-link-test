# rt950-link 1.9.7 · 频谱边界、恢复与瀑布图改进

独立语义版本 `1.9.7`，Android `versionCode 10907`，配套固件构建 `pair4c7e1a92d305`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.7`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.7.apk`：11,239,127 字节，SHA-256 `39269cc54f0001bad127649d2696802495512e4ebb020a8b37d2fa4634bfcfb6`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件。
- `rt950-link-1.9.7.ffw`：1,543,496 字节，SHA-256 `b3f6b3757fe1b0b4796bf52109ee5a9aa415898b98b7dbf322b61e6fcc308208`。配套固件（`tx,zh`，含频谱接收边界与恢复、DMR 鉴频偏置跟踪、HF 短波带扫描/频谱、FT8/FT4/JS8/WSPR-2 接收、FT8 自动通联/单帧发射与 DMR 呼叫信息解码），未签名本地构建。
- `RT950-Flash-zh-1.9.7-win-x64.zip`：16,219,232 字节，SHA-256 `2306f5dc098fa140afc472f7a0cf9dab76f4b9d8c42b423ce1439b8650281b70`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.7-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **频谱接收边界与恢复**：手机频谱跨 18/64 MHz 等接收频段时统一以 `Cause::Spectrum` 切换继电器并为停止预留回切（电台继电器保护仍会限速）；继电器保护拒绝时立即停止本轮并恢复原接收，不再用旧路径发布谱线。带扫描的 SIDE1 收听、触发监听只允许落在当前接收路径内且可接收的频点，越界提示 `out of range`；标记或中心低于 18 MHz 时 PTT 一律拒绝为仅接收（固件与 App 双侧校验）。停止手机扫频后电台带扫描恢复原来的中心频率，重复或延迟停止指令不再误停已恢复的本地扫描；手机占用带扫描时按 MENU 提示在 App 停止。
- **瀑布图改进**：每行按当前底噪归一化着色，最新一行的左侧 3 像素蓝色游标与该行数据在同一次 `window/push_buf` 中写入，避免单独覆盖造成闪烁；安静频段也能看出新行刷新。修复带扫描瀑布图后一行的重绘布局。
- **DMR 鉴频偏置跟踪**：同步检测改用运行中点估计消除 FM 鉴频直流偏置，再按同步字推导四电平，提高带偏置接收机上的同步成功率。
- **FT8/FT4 页面反馈**：音频起点标题改为「音频范围起点 / Audio range start」，统计行显示起止范围（FT8/JS8 562 Hz、FT4 469 Hz）；发射能力探测遇到需要 PIN 的电台时明确提示先在首页输入 PIN；其它失败改为提示核对配套 APK 与固件版本。
- **电台菜单与 App 布局**：`list_row` 的文本测量与字体适配移到录制之外，中文/FT8 小缓冲区构建的录制溢出时仍能完整绘制菜单行；工作台首页与地图在手机端自适应高度不再保留 320 px 最小高度；地图页底栏顺序更新为 消息 / 收听 / 频谱 / QSO / 工具。
- **展示页**：`build.py` 会清理上一版本已退役的 `app-third-party*.png` 截图，新增 `tools/tests/test_showcase_build.py` 覆盖清理与异常文件保护；新增截图说明提示部分截图为演示或旧导航。
- **1.9.6 既有能力保留**：18 MHz 以下 HF 短波带扫描/频谱（SI4732 AM 逐点测量）、首页规格行窄屏修复、16 页中英文 App 截图统一、DMR 呼叫信息解码、APRS 弹窗、ACARS、FT8 单帧发射/自动通联、USB OTG 救援烧录、本地中继库、离线工具等。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10907`；「关于 → 固件配套」应显示 `1.9.7` / `pair4c7e1a92d305`。频谱边界、瀑布图与 DMR 改动在固件内，需同时烧录配套 `1.9.7` 固件（或使用随包固件）。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.7 build pair4c7e1a92d305 (tx, layout 3), UNSIGNED: firmware.btf 927744 B`，烧录后核对电台 `MENU 0 9 8` 版本行和构建号。
3. 已验证（打包机）：主机测试（ferrite-app zh+app-ft8 1344、ferrite-core 585、ferrite-ui 各测试、ferrite-sim 全量含 golden 17/17 与 flicker、Console JS 测试 50/50、showcase 构建单元测试 3/3、固件编译与 slowcheck/stackcheck/stallcheck/regcheck、`ffw.py check --dev-unsigned`、Android `testDebugUnitTest` 130/130 与 `assembleRelease`、`showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验、`showcase/build.py` 站点构建与截图校验）。
4. **未在真实电台/手机上做硬件实测**：跨频段手机频谱的继电器切换与恢复、带扫描越界提示与 PTT 拒绝、瀑布图游标、DMR 偏置解码、FT8 范围显示与菜单行绘制需按 `android/TESTING-1.9.7.md` 实机验收。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

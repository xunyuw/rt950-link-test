# rt950-link 1.9.6 · HF 短波带扫描与频谱修复

独立语义版本 `1.9.6`，Android `versionCode 10906`，配套固件构建 `pair5718da611f1f`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.6`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.6.apk`：11,237,411 字节，SHA-256 `13a02b126da849e9131632c0c146527ea62045a0d67bc542c9f25ac642f74e59`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件。
- `rt950-link-1.9.6.ffw`：1,542,472 字节，SHA-256 `2c5c05053b1781834815efdc1692715ab00538c2eefb187e55650d175a39cae1`。配套固件（`tx,zh`，含 18 MHz 以下 HF 短波带扫描/频谱、FT8/FT4/JS8/WSPR-2 接收、FT8 自动通联/单帧发射与 DMR 呼叫信息解码），未签名本地构建。
- `RT950-Flash-zh-1.9.6-win-x64.zip`：16,218,771 字节，SHA-256 `5d7918a55aa0ad9b31c69360defb035c5a1841a63648984d60f2d0f8065b5809`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.6-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **HF 短波带扫描与手机频谱（10.436 MHz 等 18 MHz 以下频率）**：带扫描（`MENU 0 3 1`）与手机蓝牙频谱的中心频率低于 18 MHz 时，改由 SI4732 的 AM 调谐器逐点测量：释放 HF 继电器到 SI4732 输入、两片 BK4829 休眠、`si_spectrum_begin` 以 AM 上电；每个频点使用普通 `tune_start`（修正 FAST 位导致调谐状态不更新、全部柱值为空的问题），轮询 `tune_poll` 后用 `rsq` 读 RSSI 映射为柱值。标记处按 SIDE1 以 AM 收听，标记框显示「仅接收 / Receive only」；该频段为纯接收，App 与固件均拒绝 PTT 并给出原因。带扫描中心频率可直接输入 18 MHz 以下频率（如 `10.436`），退出后恢复原接收状态。
- **首页规格行窄屏裁切修复**：展示页首页 `.intro` 由固定高度改为 `min-height`（桌面与两档窄屏断点），规格行在窄屏与中英文下完整显示，不再被 hero 区域裁切。
- **App 截图统一**：16 页中英文 App 截图全部以 1.9.6 调试包在 Android 模拟器按当前浅色圆角工作台重拍（遥控、信道、电台设置、APRS 手机网关、卫星、同步，以及既有的地图、ACARS、FT8、频谱、工具、CW、巡检）；移除 1.9.5 已删除的第三方接口页面卡片。
- **卫星页演示电台提示**：中英文 Console 统一在演示电台连接时提示「可浏览卫星目录，读写需连接实际电台」，不再出现 `unknown type` 错误。
- **1.9.5 既有能力保留**：DMR 呼叫信息解码、APRS 弹窗逐行裁剪提速、ACARS 多副本合并、FT8 单帧发射/自动通联、统一 App 工作台、中继与卫星联动、USB OTG 救援烧录、本地中继库、离线工具等。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10906`；「关于 → 固件配套」应显示 `1.9.6` / `pair5718da611f1f`。HF 带扫描/频谱改动在固件内，需同时烧录配套 `1.9.6` 固件（或使用随包固件）。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.6 build pair5718da611f1f (tx, layout 3), UNSIGNED: firmware.btf 926720 B`，烧录后核对电台 `MENU 0 9 8` 版本行和构建号。
3. 已验证（打包机）：主机测试（ferrite-app zh+app-ft8 1342、ferrite-core/ferrite-ui 各测试、ferrite-sim 默认特性全量含 golden 17/17、si4732 驱动测试、Console JS 测试 50/50、固件编译与 slowcheck/stackcheck/stallcheck/regcheck、`ffw.py check --dev-unsigned`、Android `testDebugUnitTest` 130/130 与 `assembleRelease`、`showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验、`showcase/build.py` 站点构建与截图校验）。
4. **未在真实电台/手机上做硬件实测**：18 MHz 以下 HF 带扫描与频谱柱值、SIDE1 AM 收听、PTT 拒绝提示和手机频谱 HF 显示需按 `android/TESTING-1.9.6.md` 实机验收。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

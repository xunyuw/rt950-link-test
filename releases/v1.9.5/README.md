# rt950-link 1.9.5 · DMR 呼叫信息解码与统一 App 工作台

独立语义版本 `1.9.5`，Android `versionCode 10905`，配套固件构建 `pair2d0c5bc60bea`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.5`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.5.apk`：11,235,115 字节，SHA-256 `f867d006b9ca1502bbce6e42a36751fe325788b9cddb3208dfb6f46fa2e65ddd`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件。
- `rt950-link-1.9.5.ffw`：1,541,373 字节，SHA-256 `940ab0bb79c1655345fa32ab41b4a20aa64e21c745996e5803772a427cd9b215`。配套固件（`tx,zh`，含 FT8/FT4/JS8/WSPR-2 接收、FT8 自动通联/单帧发射与 DMR 呼叫信息解码），未签名本地构建。
- `RT950-Flash-zh-1.9.5-win-x64.zip`：16,217,588 字节，SHA-256 `9aba1baf723575aa209d0481ce435b3d1bbff9407d4b02c667000a1b38b22efa`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.5-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **DMR 呼叫信息解码（电台 + App）**：电台在 FM/NFM 活动槽上用 24 kHz 鉴频基带做 DMR 4FSK 同步与突发解码，通过槽类型、CACH 与 Link Control 校验后输出色码、时隙、源 ID、目标 ID/话组以及呼叫/结束帧（不含语音，也不支持 DMR 语音/数据发射）。电台弹出简短提示并保留最近 4 条；App「收听 → DMR」每 0.65 秒续租同步，保存在本机（最多 100 条），点「+ QSO」可把频率、UTC 与源 ID 带入通联日志。
- **App 统一工作台样式**：地图作为首页，底部导航改为「地图 / 频谱 / 收听 / QSO / 工具」；各页统一圆角卡片、12 dp 控件/14 dp 面板圆角、双行紧凑标题栏与悬浮操作按钮（地图、工具、频谱、DMR、FT8 等）。地图点台站或 ACARS 飞机时底部详情自动避开标记。
- **APRS 弹窗绘制提速**：电台 APRS 收到弹窗按可见行裁剪绘制，减少弱性能下逐行测量/翻译开销，缩短弹窗完整出现的时间。
- **ACARS 解码增强**：电台解调器在多路独立解调副本之间做互补合并（仅替换奇校验距 1 位的可疑字节并以整块 CRC 通过为准），提高通过 CRC 的整帧率；App ACARS 分页校验同一报文身份与时间，避免新消息插入造成串页，失败自动重试。
- **FT8 单帧发射与自动通联修正**：单帧发射以电台确认为准，30 秒内按住 PTT A 才在所选时隙发送；能力查询失败时自动重试并显示状态码，自动通联/单帧对话框在准备前先同步 UTC。
- **移动端收听与 QSO 日志改进**：首页与收听页精简操作；QSO 日志支持搜索过滤、呼号计数，并可从 DMR 记录预填频率/UTC/模式；DMR 记录与 QSO 日志联动。
- **保留全部既有能力**：中文界面与双语切换、APRS 雷达详情弹窗、中继/卫星电台联动、USB OTG 救援烧录、蓝牙频谱与触发事件、WSPR 接收、FT8 自动通联/单帧发射、本地中继库、离线工具等。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10905`；「关于 → 固件配套」应显示 `1.9.5` / `pair2d0c5bc60bea`。DMR 与 APRS 弹窗/ACARS 解码改动在固件内，需同时烧录配套 `1.9.5` 固件（或使用随包固件）。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.5 build pair2d0c5bc60bea (tx, layout 3), UNSIGNED: firmware.btf 925696 B`，烧录后核对电台 `MENU 0 9 8` 版本行和构建号。
3. 已验证（打包机）：主机单元测试（ferrite-ui 76/78、ferrite-app English 1328 与 zh 1327、zh+app-all 1342、ferrite-core 574/577、ferrite-checks 规则 18/18、模拟器 golden/flicker/repaint/sweep/parts_missing/journeys/parts_files/apps_ui）、Console JS 测试 50/50（含 DMR 解析）、固件编译与 slowcheck/stackcheck/stallcheck/regcheck、`ffw.py check --dev-unsigned`、Android `testDebugUnitTest` 130/130 与 `assembleRelease`、`showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验、`showcase/build.py` 站点构建。
4. **未在真实电台/手机上做硬件实测**：DMR 实机信号强度/静噪/鉴频滤波下的解码成功率、APRS 发消息与 ACK、ACARS CRC 与地图位置、FT8 单帧发射、弹窗耗时等需按 `android/TESTING-1.9.5.md` 实机验收。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

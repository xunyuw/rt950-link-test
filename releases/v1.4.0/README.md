# rt950-link 1.4.0 · FT8/FT4/JS8 固定频点后台驻守

独立语义版本 `1.4.0`，Android `versionCode 10400`，配套固件构建 `pair3a25fce0115d`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.4.0`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.4.0.apk`：10,851,948 字节，SHA-256 `69ccdf227691b85328f581d32d1a2778506ea164188204556b9ef8eb0fc24d5f`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件。
- `rt950-link-1.4.0.ffw`：1,484,158 字节，SHA-256 `2e523b4b0719595699ee48d43d12c4ab5e56ece4d44a6a24d5ee8010b2d34a69`。固件 `firmware.btf` 880640 B，未签名本地构建。
- `RT950-Flash-zh-1.4.0-win-x64.zip`：16,177,641 字节，SHA-256 `08c8ce34650463d1d1906fd728bd2e0f70bf8ce40d054823b75ab6438c2e4c89`。内含 `RT950-Flash.exe` 与同一份 `RT950-Pro-ZH.ffw`。
- `RT950-Link-1.4.0-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **固定频点长期后台驻守（FT8 / FT4 / JS8 Normal）**：Android「FT8 / FT4 / JS8 收听」页新增「后台驻守 · 锁屏/退后台继续」按钮。前台服务先通过扩展的 LINK `FT8 0x68 [3, lo, hi, mode, freq10 u32le]` 为电台设置无过期的后台布防：电台自动调谐到目标 HF USB 频率、不打开 FT8 画面、主屏可保持 Home；固件 `wanted_mode` 在 Home 等普通画面仍保持 `Mode::Hf`，让 SI4732 USB 音频持续供共享解码槽按 15 秒/7.5 秒时隙解码。电台离开目标频率会暂停，返回后继续；`0x68 [0]` 同时清除临时布防与持久驻守。
- **后台服务增强**：`TelemetryService` 保存并恢复驻守频率/窗口/模式（`telemetry-standby` SharedPreferences），握手时在切换 20B 原始流前发送持久布防，随后后台接收 20B 事件；使用 `START_STICKY` 与新增 `BootReceiver` 在手机重启后恢复上次后台同步/驻守配置（需系统允许自启动）。保持 1.5 秒 keepalive、`PHONE_POS` 推送、断线自动重连，并每约 60 秒单向补发 `CLOCK 0x63` 保持 UTC 时隙对齐。
- **后台 JS8 展开与常驻入口**：`TelemetryDecode` + `Js8Codec` 在后台服务和同步页实时会话中都会把 `0x06 kind=7` 原始 JS8 帧展开成完整消息（保留 `raw` 原始字段）；通知栏标题区分「后台驻守」并显示最新解码内容与条数，通知动作和同步页均可停止驻守；同步页新增「加入电池优化白名单（长期驻守）」按钮；停止时先发送 `FT8 0x68 [0]` 再发 `TELEMETRY [0]` 并清除保存配置。
- **统一频谱工作台**：合并 1.3.2 的 Android 工作台首页、统一频谱页、触发事件/回看和录音断线恢复改进；常规版 App 直接包含频谱功能，并统一使用同一份配套固件和原签名发布流程。
- **保留与边界**：保留 1.3.0 的 JS8Call Normal 接收与 FT8/FT4/JS8 统一页面、1.2.0 的真实探空仪协议 RS41 / DFM / M10 / M20、频率/亚音巡检、POCSAG 长文本、后台同步、APRS/ACARS/地图/卫星与全部既有功能。固定频点驻守不自动轮巡多个频率、不发射；电台离开目标频率会暂停；同一时刻共享解码槽只能运行一个主要协议（与 APRS AFSK、探空、CW、5-Tone 等互斥），需要已安装 SI4732 SSB 补丁；JS8 仅 Normal 子模式。长期运行需要外接供电，Android 侧建议加入电池优化白名单/允许自启动。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10400`；「关于 → 固件配套」应显示 `1.4.0` / `pair3a25fce0115d`。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.4.0 build pair3a25fce0115d (tx, layout 3), UNSIGNED: firmware.btf 880640 B`。
3. 已验证：`ferrite-app --features app-ft8`（含 `ft8_persistent_watch_runs_from_home_without_expiry`）、`ferrite-core --features ft8`、`ferrite-radio`、模拟器黄金截图；固件 `cargo fw --features tx,zh` 构建与 slow/stack/stall 审计、`ffw.py check --dev-unsigned`；Android `DigitalProtocolTest`、`TelemetryDecodeTest`、`TelemetryFormatterTest`、`AppUpdateTest` 等单元测试与 `gradlew clean testDebugUnitTest assembleRelease`；`showcase/prepare_release.py` 签名/包名/版本/双语言固件一致性校验与 `showcase/build.py` 站点构建。
4. **未在真实电台/手机上做本轮硬件实测**：固定频点后台驻守的 Home+HF USB 自动解码、前台服务锁屏/退后台常驻、开机自启/电池白名单、真实 HF 信号 JS8 展开与 60 秒时钟续订需连接电台后验证；多频点轮巡驻守和驻守发射不在本版范围。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

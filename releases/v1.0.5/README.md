# rt950-link 1.0.5 · APRS 暂停/中继状态稳定与持续接收

沿用独立语义版本编号：`1.0.5`，Android `versionCode 10005`（`major*10000 + minor*100 + patch`），配套固件构建 `pair53b13c26c7e3`（Link 协议 1，布局 3，非官方未签名本地构建），APK 已内置同一份 `.ffw`。发布标签为 `rt950-link-v1.0.5`。

## 本次更新

- **修复主页槽位状态来回闪烁**：Battery Save 的睡眠/唤醒周期会改变监听听证掩码，原先使 APRS 槽 C 在「暂停 / 空闲」间闪烁，另一个需要相反继电器侧的槽在「中继 / 空闲」间闪烁。现在「中继」标志由固定的观看集合与活动槽继电器侧计算，不受 Battery Save 睡眠周期影响；与活动槽继电器侧冲突的 APRS 保活槽也不再于睡眠期半周期监听。
- **修复 APRS 槽 C 被其他观看槽误暂停**：当 APRS 槽 C 与活动槽位于同一继电器侧（如 2 m / 70 cm），而另一个被观看槽位于 HF 短波侧时，WATCH-11 继电器取消原先会排除全部观看槽并让 C 显示「暂停」、停止解码。现在只排除继电器侧冲突的观看槽，同一侧的 APRS 优先槽 C 继续接收并处理 APRS 报文（APRS-21.1），冲突槽稳定显示「中继」。
- **HF 活动槽限制与操作指引**：若活动槽本身位于 HF 短波侧，硬件同一时刻只能选择一个频段继电器侧，C 无法同时接收，界面会稳定显示「暂停」而不再闪烁。要持续处理 APRS，请把活动槽放在 VHF/UHF（与 APRS 同侧），或直接切换到 APRS 槽 C；如需同时使用 HF，请把它放在另一个观看槽并接受该槽显示「中继」不参与轮询。使用手册与中英文网站已补充说明。
- **保留**：1.0.4 的 ACARS 消息页面、`ACARS_RX 0x6B`、统一地图 ACARS 摘要和全部既有功能。

## 校验与测试

1. 从 1.0.4 覆盖安装：同一调试签名证书 `9aa874e7…`，`versionCode 10005`；「关于 → 固件配套」应显示 `1.0.5` / `pair53b13c26c7e3`。
2. 烧录 `rt950-flasher-v1.0.5` 或 `rt950-link-1.0.5.ffw`：日志应显示 `Ferrite 1.0.5 build pair53b13c26c7e3 (tx, layout 3), UNSIGNED: firmware.btf 863232 B`。
3. 已验证：`cargo test -p ferrite-core`（555 项及新增的 `relay_mismatch_keeps_a_compatible_aprs_priority_slot` 测试）、`ffw.py check --dev-unsigned`、`slowcheck.py` / `stackcheck.py` / `stallcheck.py`、`cargo test -p ferrite-sim --test golden`（金屏已更新）、Console 双语构建与 21 项 JavaScript 测试、Android `gradlew clean testDebugUnitTest assembleDebug`。
4. **未在真实电台/手机上做本轮硬件实测**：APRS C 在省电周期与继电器冲突下的实际接收、HF 活动槽暂停状态和蓝牙界面显示需连接手台后复测。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

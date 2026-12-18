# rt950-link 1.0.3 · APRS 发送、地图弹窗、FT8 频点收听与 CW 解码

沿用独立语义版本编号：`1.0.3`，Android `versionCode 10003`（`major*10000 + minor*100 + patch`），配套固件构建 `pair5cb871440b1e`（Link 协议 1，布局 3，非官方未签名本地构建），APK 已内置同一份 `.ffw`。发布标签为 `rt950-link-v1.0.3`。

## 本次更新

- **APRS 消息发送修复**：手机端和电台端发送前统一自动开启 APRS 模式、退出 HF/FT8 等暂停自动发射的界面，并把活动槽位切到与 APRS 同继电器侧的信道（必要时直接使用 APRS 槽 C）；KISS、寻呼、低功耗模式有明确提示。消息不再停在待发或反复失败。
- **地图 APRS 台站体验**：APRS 台站名称移到图标下方并与图标/选中框分离；点击台站弹窗保持显示（支持主题背景、最后一次收听时间、历史/本地时间标记和收听次数），并新增「发送消息」按钮，直接跳转到该台站的消息界面并预填收件人。地图保留卫星弹窗原地更新和全屏观看。
- **FT8 / FT4 收听页**：移除多余的「连接电台」按钮，改为自动连接与「开始收听」；页面内新增 160–10m 频段选择、精确频率（MHz）输入和 FT8/FT4 调制模式选择，点开始后自动把电台切到所选频点打开解码窗口，并按窗口累积同步解析结果。Console 的 FT8 / FT4 页面同步支持相同参数。
- **CW 摩斯解码**：新增 Android 原生「CW 解码」页，支持 160–10m 频段与精确频率选择、开始/停止收听和同步解码文本；固件新增 CW 链路控制（0x6A，caps CW_RX），自动切到 HF CW 并沿用 20 字节 BLE 遥测文本流；需要电台已安装 SI4732 SSB 补丁。
- **双语与网站**：中英文网站分别更新截图（APRS 地图弹窗/发消息、FT8/FT4 收听、CW 解码）和功能说明、FAQ；补齐 APRS-IS 状态、文件保存、FT8 解析等原生错误的中英切换。保留 1.0.2 的全部功能。

## 校验与测试

1. 从 1.0.2 覆盖安装：同一调试签名证书 `9aa874e7…`，`versionCode 10003`；「关于 → 固件配套」应显示 `1.0.3` / `pair5cb871440b1e`。
2. 烧录 `rt950-flasher-v1.0.3` 或 `rt950-link-1.0.3.ffw`：日志应显示 `Ferrite 1.0.3 build pair5cb871440b1e (tx, layout 3), UNSIGNED: firmware.btf 863232 B`。
3. 本轮已通过：`cargo test -p ferrite-app --lib`（默认功能 1318 项）、新增的 APRS 广播准备/CW 链路/FT8 指定频点测试、固件 `slowcheck.py` / `stackcheck.py` / `stallcheck.py`、`ffw.py check --dev-unsigned`、Console 双语构建与地图测试、Android `gradlew clean testDebugUnitTest assembleDebug`。模拟器实测英文/中文原生 FT8、CW 页面控件与演示结果；Demo 地图实测 APRS 弹窗显示最后收听时间、标签在图标下方且不重叠、等待和点击地图后弹窗保持、发送消息跳转到 `#/aprs-messages?to=...` 并预填收件人。网站中英文页面更新、图片 320×640 校验与构建通过。
4. **未在真实电台/手机上做本轮硬件实测**：APRS 实发、FT8/FT4 频点切换、CW 实际 HF 接收和蓝牙遥测流需在有电台时补做验证。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

# rt950-link 0.9.13 · APRS 历史、统一地图与 FT8/FT4 同步修复（r25）

Android 8.0 起，应用版本代码 25，应用名 `rt950-link`。配套固件构建 `pair50e8cc015730`（Link 协议 1，布局 3，非官方未签名本地构建）。
APK 已内置同一份 `.ffw` 固件；本轮固件新增链路 `ACARS 0x69` 读取，**统一地图中的 ACARS 图层需要先刷入本版配套固件**，旧固件会在页面提示更新。

## 本次更新

- **APRS 收到时间与历史**：连接时自动用 `CLOCK 0x63` 同步手机 UTC 时间并等待固件应用后再读取 `HEARD/MSGS`；收到台站记录写入本机历史（默认 14 天），电台无时钟/重启后时间未知时以本地收到时间兜底；当前列表与本地历史合并显示。
- **APRS 图标**：收到的台站列表和地图改为 APRS 符号图标（汽车、住宅、数字中继、气象站、手持台、iGate、卡车、船只），不再使用普通圆点。
- **统一地图**：Console 新增「统一地图」页，APRS 地图也复用同一组件；一张高德地图（`style=7`，WGS-84→GCJ-02）叠加 APRS（符号图标）、航点、本电台/手机位置、FT8/FT4 网格定位台站、卫星位置/轨道/覆盖圈与 ACARS 地面台及消息列表；图层可分别开关，右键可添加航点、拖动可移动航点。
- **卫星地图修复**：中文/英文版统一改用高德瓦片，国内可直接加载；修复低缩放空白瓦片（`style=8` 改为 `style=7`，最小缩放 2）。
- **FT8/FT4 同步修复**：原生同步页握手时同步 `CLOCK 0x63`，布防失败/电台未切到 HF USB 时每 4 秒自动重试；增加缺少 SSB 补丁、未切到短波 USB 的中文提示；Console 解码页与统一地图共享解码状态和本地历史。
- **手机 GPS 与 APRS 信标**：修复时钟同步注入导致的 `PHONE_POS` 推送未启动问题；增加融合定位（Android 12+ `FUSED_PROVIDER`）、GPS、网络和 PASSIVE provider；权限被拒绝后可再次触发授权；`PHONE_POS`（带 `SEND`）约每 5 秒推送，供无自身 GPS 的电台用于 APRS 信标（位置源 `MENU 0 5 5 4` 设为 Fixed 时仍按固定位置）。
- **蓝牙稳定性**：写入遇到瞬时 GATT busy 时最多重试约 3 秒而不是 160 ms 即判失败；保活页面不再重复收到错误提示；原生同步/FT8 页面保持屏幕常亮；Android 页面定位桥接改为原生 LocationManager（不再依赖 WebView geolocation）。
- **ACARS 链路读取（固件 `ACARS 0x69`）**：Console 可读取电台 ACARS 消息列表并保存历史，在地图上显示 squitter 地面台位置。
- **界面配色修复**：修复禁用按钮对比度，原生页面与 Console 共用主题 token（包含上一版 `af465c07` 的修复）。
- **文档与截图**：更新 `android/README.md`、`docs/zh/使用手册.md`（HTML/PDF 已重新生成）、`docs/zh/技术实现说明.md` 和展示页截图/内容。

## 校验与测试

1. 覆盖安装 r25 APK（与 r24 同签名证书 `9aa874e7…`，无需卸载），确认应用版本代码 25、应用名 `rt950-link`；在「关于 → 固件配套」核对固件构建 `pair50e8cc015730`。
2. 烧录配套 `.ffw` 后，确认电台开机、HF 模式、FT8/FT4 和 APRS/ACARS 菜单正常；`MENU 0 7 3 6` 可切换中文/English。
3. 验证 APRS 收到台站显示符号图标和收到时间；断线/重启后本机历史仍可查看；统一地图可切换 APRS、FT8/FT4、卫星、ACARS、航点图层；卫星页内嵌地图可加载高德底图。
4. 验证手机授权定位后电台首页 APRS 卡片出现手机位置/信标可发送当前位置（位置源设为 GPS）；开启蓝牙/频谱/同步/FT8 页面连续使用观察连接稳定性；连接 HF USB 后 FT8/FT4 同步页可布防并显示解码。
5. 本轮已通过：`cargo test -p ferrite-app --lib`（1314 项）、Console Node 测试 17 项、Android `gradlew clean testDebugUnitTest assembleDebug`、固件 `slowcheck.py` / `stackcheck.py` / `stallcheck.py`、`ffw.py check --dev-unsigned`；模拟器检查统一地图/APRS 历史/卫星地图/手机定位桥接。**本轮未在真实电台/手机上做端到端实测**（COM8 未连接）；请按上面步骤在真机确认蓝牙稳定性、APRS 信标与 ACARS 链路。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

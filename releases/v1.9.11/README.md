# rt950-link 1.9.11 · DMR 真实信号解码（MLSE）、电台解码屏与每槽位 Decode 解码模式

独立语义版本 `1.9.11`，Android `versionCode 10911`，配套固件构建 `pair876ba3bc0cbd`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.11`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.11.apk`：15,741,419 字节，SHA-256 `7c999e12c9e57c610e28cf48188cb3e61be5b0aaf413e8b6d23eb457d14ab626`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件（`pair876ba3bc0cbd`）。
- `rt950-link-1.9.11.ffw`：1,571,756 字节，SHA-256 `131cabd8127a454bcbd7aa2e30b334723dd0b0a7bc225693155913d1bc86627a`。配套固件（标准 `zh` 构建，feature `tx,zh`，无 `sat-predict`），含 DMR MLSE 解码、每槽位 Decode 模式、电台端 Digital 解码屏与编号解码器菜单，以及既有的 FT4/JT4/RTTY/BPSK31/FM-Hell/CW Skim/WWV/Phased/ToneCal 解码、ACARS/DMR/FT8/APRS/SSTV/POCSAG/探空仪与 HF 短波带扫描/频谱；未签名本地构建。
- `RT950-Flash-zh-1.9.11-win-x64.zip`：16,239,533 字节，SHA-256 `f37cc2ac721c53b2636efd694d6d98e3105b2b810bd93e4b5fd6f0545173a5c6`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.11-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **DMR 真实信号解码（MLSE）**：修复 439.95 MHz 等 DMR 转发台真实信号无法解出呼叫记录的问题。实测电台鉴频音频存在严重码间干扰，原逐符号切片眼图闭合；解码器现从 SYNC 符号估计 3 抽头信道并用 64 状态 Viterbi（MLSE）联合判决 144 个符号，合成/理想波形仍由原切片路径处理；DMR 接收时中频滤波器改为 25 kHz 宽 IF（槽位制式仍显示 FM/NFM）。实机在 439.950 MHz（CC1）解出 TG 91/46001/46008 等组呼与源 ID，30 秒新增 26 条记录。
- **电台端 Digital 解码屏与历史列表**：Apps 列表中的 Digital（解码）打开后主视图是解码历史列表，合并显示最近的 DMR 记录（组呼/单呼头帧与结束帧，最多 8 条）与 hiram 文本解码（RTTY、BPSK31、CW Skim）最近 6 条文本行，按时间从新到旧排列；上下键或旋钮选择（两端回绕），按 OK 打开详情。DMR 详情显示源 ID 与所属国家/地区（离线内置国家/地区表）、目标 TG/ID 与话群名、CC/时隙、呼叫类型（组呼/单呼/结束帧）、频率（含信道名）与时间；文本行详情显示解码器、频率、时间与完整文本。按 `#` 打开编号解码器菜单：`1` DMR、`2` FT4、`3` JT4、`4` RTTY、`5` BPSK31、`6` FM-Hell、`7` CW Skim、`8` WWV、`9` Phased、`0` ToneCal，可直接按数字键选择并以 OK 启停；DMR 项与活动槽的 Decode 设置联动。DECODE 屏打开时电台会继续解码（DMR 仍需槽位 Decode=DMR），能力受共享解码槽限制：同一时刻只能运行一个主要解码器。
- **快捷菜单重排**：快捷设置精简为 10 行，Decode 移到第 9 行并可直接按 `9` 选择，末行仍为 `0 More`；Battery Save 仍在设置菜单（`0 7`）中。
- **DMR 姓名与地理位置信息**：电台固件内置由 RadioID.net 2026-12 快照生成的 220 个 DMR ID 段→181 个国家/地区映射，以及常见话群名（Local、Worldwide、Europe、North America、Asia、Parrot），离线显示。Android 控制台 DMR 页优先用 APK 内置的 RadioID 离线呼号快照（321,077 条）解析源 ID（呼号、姓名、城市、行政区、国家，离线查不到再联网查询 radioid.net 并缓存本机）；点按记录展开详情（呼号/姓名、目标话群、CC/TS/信道/频率/时间、地点与近似坐标）；用内置中继库按频率匹配站点并显示站点坐标，点「定位并按距离排序」后显示到各站点的距离与地区（读取手机位置需要定位权限）。
- **DMR 与 APRS 共存**：DMR 解码优先于 APRS；解码期间暂停 APRS 发送、接收与信标，结束后自动恢复，不再要求先关闭 APRS 模式。
- **Android 控制台 DMR 页优化**：Busy 原因提示（引导到快捷菜单把 Decode 设为 DMR）、监听状态文案、记录计数与清空、详情面板、名称解析、同频中继站点距离排序等。
- **Android Console 菜单重组**：侧栏（☰ 功能）改为与首页一致的圆角卡片分组——地图与通联（首页、QSO 通联日志、APRS）、数字接收（数字接收、ACARS 消息、CW 解码、SSTV）、发射与寻呼（FT8 / FT4 / JS8、寻呼）、接收与监测（频谱、巡检、卫星）、电台管理（信道与分区、本地中继、电台设置、遥控电台、同步、固件）、工具与支持（工具、事件日志、关于）。新增「数字接收」页集中列出数字语音制式：DMR（可用，点卡片进入 DMR 页）与 YSF、C4FM、D-STAR、P25、NXDN（暂未支持，待固件解码器）；FT8 原生页、标题与功能区按钮更名为 FT8 / FT4 / JS8；首页底栏「收听」菜单第一项改为「数字接收」。
- **固件体积**：标准 `zh` 固件关闭了默认的 `sat-predict`（电台内 SGP4 卫星过境预测），卫星过境列表由 Console/手机计算后写入电台，以便新解码界面与 SSB 补丁仍处在 948 KB 固件上限内；自行以 `--features tx,zh,sat-predict` 构建的固件仍可在电台内预测。
- **Android ACARS / CW 页面改版（与 DMR 页统一风格）**：ACARS 与 CW 解码页改为跟随主题的卡片式布局——顶部接收控制卡片内是频率输入与频点/波段选择、「开始收听 / 停止」整行高亮主按钮和条件出现的「应用频率」按钮，状态文案紧随其下；下方为消息/解码计数与「刷新 / 清空显示」次按钮、接收统计，再往下是可滚动的消息卡片（ACARS：航班/注册号标题、报文标签、信道/模式/频率、时间/标志与等宽正文；CW：时间标签与等宽电文，新条目只增量插入、清空时重置，不再整页重绘闪烁）。
- **FT8 自动校准修复**：ToneCal 校准的三相位泄漏音（纯载波、m=0、m=200）落在不同频谱 bin，原 SNR 估计只按累加谱的单一最大 bin 计算，被块数占比稀释约 3 倍（实测 9–10 dB），低于 18 dB 门限而返回失败，Android FT8 发送因此提示“FT8 自动校准未通过”。现改为对每个有效块的峰值与均值对比度先求和再平均，三相位都能通过门限；实机（COM5，21.074 MHz）两次校准返回 `slope 3485 / 3525`、`snr 20 / 21`、`blocks 17`，固件写入 REG_40 斜率后进入正常发射流程。
- **FT8 发送反馈与日志**：FT8 页「最近发送」显示发射状态与原因（待发、已准备、开始发射、完成/中止原因如松键、迟到、被占、取消或电台拒绝）；电台在帧就绪、进入发射、播完/中止时上报事件，App 与 Console 共用同一串口/蓝牙链路查询事件并追加到日志；FT8、ACARS、CW、DMR 页面新增「日志」按钮，显示最近操作、电台回答与失败原因，便于排查“无帧”、被拒绝或连接失败。固件同时收缩了为放入 948 KB 上限而调整的字符串，保留 SSB 补丁空间。
- **文档与测试计划**：新增 `android/TESTING-1.9.11.md`；中文使用手册（Markdown/HTML/PDF）、技术实现说明、DMR 接收设计更新至 1.9.11。说明：YSF/C4FM 等其它数字语音制式解码器尚未实现，当前列表新增的是 DMR 与既有 hiram 文本解码模式。

- **FT8 页面操作、ACARS 连接与 DMR 名称/坐标（本次）**：FT8 页面把常用操作放回主界面——「开始收听/停止」主按钮、仅频率改动时出现的「应用频率」、独立的「发射（FT8）」卡片（准备 FT8 发射帧、FT8 自动通联）以及后台驻守/WSPR 记录/清空，不再折叠在「收听设置」里；ACARS 页面遇到 GATT 瞬时拒绝数据订阅（状态 6）时自动重试最多 2 次再报错；DMR 详情新增「位置」行（地点与约略坐标，坐标由手机地理编码得到）以及中继站点的经纬度；中继站点仍按频率匹配，可能列出多个同频候选，请结合距离判断。

- **ACARS 误报 not airband / 收不到数据修复（本次）**：电台 ACARS 屏在 App 通过 `ACARS_RX [1,f]` 覆写为航空频点后仍显示 `Slot A 131.450 AM` 与 `not airband`、电台状态行的频率字段仍是槽位旧频率；同时 App 握手若发现电台 ACARS 跟随的槽位频率不在 118–137 MHz（如刚开机槽 A 停在 FM 广播），会把该频率当作收听频率下发而被固件拒绝，导致页面无法开始收听/收不到数据。现电台以有效收听频率判断：`acars_slot_off_band`/`freq_text`/`uistate` 仅在无 App 覆写时跟随槽位频率，覆写为航空频点后显示该频点并进入监听中；App 握手对非航空波段的槽位频率不再镜像，改用输入框中的航空频点重新开始收听。另：真实 ACARS 信号在 131.450 MHz 实测可解出帧（午后约 15 分钟收到 1 条 ZH9534 数据报但 CRC 错），收不到数据也可能是该频点当时信号弱/无信号，页面「日志」与接收统计会显示收到的帧数、坏 CRC 与解析失败。

- **消息历史留存、FT8 通联成功反馈与手动音频窗口（本次）**：① ACARS、CW 与 FT8/FT4/JS8 收到的消息不再只存在内存——App 用本机 SQLite（msg-history.db）保存历史，重新进入页面或重启 App 后仍显示（ACARS 最近 300 条、CW 最近 240 条、FT8/FT4/JS8 最近 4000 行/显示最近 60 个窗口）；FT8「清空」与 CW「清空显示」同时清除对应本机历史。② FT8 自动通联到达电台「完成」阶段时，页面统计行显示「✓ 通联成功 → 对方呼号」并弹出提示，同时保存一条通联记录；结果栏新增「通联记录」按钮，列出最近 120 条成功记录（时间、模式、本台→对方、频率、备注），本机保留最多 500 条。③ 移除 FT8 自动扫描窗口：音频窗口与 FT4/JS8 一样由用户手动选择（200–2400 Hz，默认 1000 Hz，步进 100 Hz），电台与 App 的预扫/轮换逻辑删除；链路 FT8 0x68 的 [1,…] 与 [3,…] 对窗口 0（旧的自动窗口）返回 BadArg，只接受 200–2400 Hz 的手动值。

- **卫星列表按当前位置可接收信号排序（本次）**：手机已定位时打开 Console「卫星」页，正在过境的卫星排在最前（按当前仰角从高到低，行内显示「过境中 · 当前 N° · 至 HH:MM」），其后是即将升起的过境（按升起时间从早到晚），两天内没有过境或未定位的卫星排在最后；该排序只在 App 端进行，电台固件不需要更新（写入电台的卫星与过境时间不变）。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10911`；「关于 → 固件配套」应显示 `1.9.11` / `pair876ba3bc0cbd`。DMR Decode 模式与解码屏需同时烧录配套 `1.9.11` 固件（或使用随包固件）。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.11 build pair876ba3bc0cbd (tx, layout 3), UNSIGNED: firmware.btf 955392 B`（镜像 953,876 字节 / 931.5 KB；加 15,832 字节 SSB 补丁与 64 字节头后 970,264 字节 ≤ 970,752 字节上限）。烧录后核对电台 `MENU 0 9 8` 版本行和构建号。
3. 已验证（打包机）：`ferrite-app --lib` 默认特性 1335 通过/1 忽略；`--features zh,app-hiram,app-wspr,ft8-rf` 1363 通过/1 忽略；`ferrite-core --lib` 588 通过；`ferrite-store --lib` 39 通过；`uft8` 47 通过/1 忽略；`ferrite-sim --test golden` 17 通过；固件构建 slowcheck/stackcheck/stallcheck/regcheck 通过；Android `assembleRelease` 通过；Console 配套构建通过并与固件 SHA-256 一致；Flasher ZIP 打包、`showcase/build.py` 与 `showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验通过。
4. 实机验证（COM5，RT-950 Pro）：Decode=Off 时 DMR 监听请求返回 Busy，无记录；把 Decode 设为 DMR 后电台自行解码（439.950 MHz CC1，30 秒新增 26 条记录）；APRS 模式开启时同样可解码；FT8 屏（21.074 MHz USB）直接链路两次自动校准返回 `ft8cal: slope 3485 freq 7408 snr 20 blocks 17` 与 `slope 3525 freq 7384 snr 21 blocks 17`（修复前为 `failed (freq 9019 snr 9 blocks 17)`）；测试后电台恢复 Home / NFM / Decode Off；ACARS 实机（本次）：电台 ACARS 跟随槽 A 87.900 MHz 时显示 `not airband`，App 改用航空频点后电台 ACARS 屏显示 `131.450 AM · 0 条消息 · 监听中`（链路 `ACARS_RX []` 返回 active=1、131.450 MHz）。解码屏列表/详情与 Android 名称查询的实机检查步骤见 `android/TESTING-1.9.11.md`。
5. 若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

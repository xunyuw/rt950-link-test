# rt950-link 1.9.12 · DMR 记录详情清理、呼号库更新按钮移至页首（含 1.9.11 全部修复）

独立语义版本 `1.9.12`，Android `versionCode 10912`，配套固件构建 `pair48cd38154c9d`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.12`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.12.apk`：15,855,756 字节，SHA-256 `b3f10d396915bc132e76c9f50fc00e9c6551e72c9904057c8cb0582330bafa0c`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件（`pair48cd38154c9d`）。
- `rt950-link-1.9.12.ffw`：1,556,396 字节，SHA-256 `90966025f591da30b75d79f2007102fd515944ea3958817f1337657bc49081b7`。配套固件（标准 `zh` 构建，feature `tx,zh`，无 `sat-predict`），含卫星过境轨道写入（`SAT_TRACK 0x74`）、DMR MLSE 解码、每槽位 Decode 模式、电台端 Digital 解码屏、FT8 自动校准抗干扰与单帧发射修复，以及既有的 FT4/JT4/RTTY/BPSK31/FM-Hell/CW Skim/WWV/Phased/ToneCal 解码、ACARS/DMR/FT8/APRS/SSTV/POCSAG/探空仪与 HF 短波带扫描/频谱；未签名本地构建。
- `RT950-Flash-zh-1.9.12-win-x64.zip`：16,248,779 字节，SHA-256 `bb3a6f4530d0efcc1ab618ba599b21643a7a7c2107d746c9a59d8d4488ae6cb8`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.12-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **DMR 记录详情不再显示同频中继候选**：DMR 页的记录卡片与下拉详情只显示当前记录的来源/目标呼号、姓名、国家与城市/地区、CC/TS/信道/频率/时间，有坐标时显示离线小地图（点击可打开全屏地图），不再显示任何「同频 DMR 中继候选」或模拟 FM 中继条目。
- **「更新呼号库」按钮移到页面上部**：呼号库状态与「更新呼号库」按钮统一放在 DMR 页顶部的操作栏、与「日志」按钮并排；记录详情内不再出现更新按钮。更新时的下载/解析进度条与百分比仍显示在顶部呼号库状态行。
- **版本号升级解决应用内更新不提示**：此前多个 1.9.11 重打包使用相同 `versionCode 10911`，应用内更新只提供比已安装版本更高的版本，所以手机上较旧的 1.9.11 构建不会收到更新提示。本次版本升至 `1.9.12`（`versionCode 10912`），安装后应用内更新可正常收到后续版本。
- **包含 1.9.11 的全部修复**：FT8 自动校准抗干扰（固定三相位窗口 + 候选三元组，15/17/12/10 米实机通过）、FT8 单帧发射 HF 继电器与中止原因、DMR 持续接收与离线 RadioID 呼号库（321,181 条，2026-12-30 快照，每周 Wi-Fi 自动更新 + 手动更新、负缓存修复）、FT8/FT4 通联地图、卫星过境上传 `SAT_TRACK 0x74`、机器 outliner 固件瘦身（镜像 938,220 字节，加原厂 SSB 补丁合体 954,904 ≤ 970,752 字节）。
- **固件与 1.9.11 相同体积**：镜像 938,220 字节（916.2 KB），BTF 940,032 字节；按 1 KB 边界对齐到 939,008 字节后加 64 字节头与 15,832 字节 SSB 补丁合体 954,904 字节 ≤ 970,752 字节上限（余 15,848 字节）。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10912`；「关于 → 固件配套」应显示 `1.9.12` / `pair48cd38154c9d`。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.12 build pair48cd38154c9d (tx, layout 3), UNSIGNED: firmware.btf 940032 B`（镜像 938,220 字节 / 916.2 KB）。若此前已烧录 1.9.11 `pair8e36ca4890f3` 固件，功能相同，可不重烧；为版本一致建议使用随包固件。
3. 已验证（打包机）：`node android/console/build.mjs --firmware target/ferrite-zh.ffw` 成功，APK 内置 JS 中 `同频`/`中继候选` 为 0 处、「更新呼号库」按钮位于顶部操作栏；`android/gradlew.bat assembleRelease testDebugUnitTest` 成功；Flasher ZIP 打包（含 SSB 补丁合体校验）成功；`showcase/build.py` 与 `showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验通过。
4. 若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

# rt950-link 1.9.14 · DMR 地图改为高德在线地图（含 1.9.13 / 1.9.12 修复）

独立语义版本 `1.9.14`，Android `versionCode 10914`，配套固件构建 `pair4f99248a2aa7`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.14`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.14.apk`：15,847,080 字节，SHA-256 `cb5e5a967c1e4b4bf62239acf003c742eaea66f559f41c3a5e3e1bbe60f0cbac`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件（`pair4f99248a2aa7`）。
- `rt950-link-1.9.14.ffw`：1,556,396 字节，SHA-256 `5288702b5d64b3e7f59e04073e28184e4cfa32bbed3847e212104991f791b9b7`。配套固件（标准 `zh` 构建，feature `tx,zh`，无 `sat-predict`），含卫星过境轨道写入（`SAT_TRACK 0x74`）、DMR MLSE 解码、每槽位 Decode 模式、电台端 Digital 解码屏、FT8 自动校准抗干扰与单帧发射修复，以及既有的 FT4/JT4/RTTY/BPSK31/FM-Hell/CW Skim/WWV/Phased/ToneCal 解码、ACARS/DMR/FT8/APRS/SSTV/POCSAG/探空仪与 HF 短波带扫描/频谱；未签名本地构建。功能与 1.9.13 固件相同，仅构建号随版本更新。
- `RT950-Flash-zh-1.9.14-win-x64.zip`：16,248,794 字节，SHA-256 `db8fdc6c85eaf88423722c37155cca84bc2c102355d69783ff1b8cc4271bdeaa`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.14-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **DMR 地图改为高德在线地图**：此前 DMR 记录详情里的小地图和点击放大后的全屏地图是 App 用内置陆地轮廓自行做的等距投影示意图（`DmrMap.kt` / `DmrMapActivity`，高纬度明显失真，也不是高德底图）。现改为与 App 其他地图一致的 Leaflet + 高德在线瓦片（`style=7`，中文/英文界面自动切换 `lang`，版权标注「高德地图」）：
  - 记录详情内显示带标记的高德位置小地图（不可拖动），点击打开全屏高德地图浮层，可拖动、双指捏合缩放、使用缩放按钮，右上角「关闭」或 Android 硬件返回键退出；
  - 标记坐标按基准纠偏：Android Geocoder 返回的坐标已是 GCJ-02（高德坐标）不重复转换，回退 OpenStreetMap Nominatim 的 WGS-84 坐标用 `wgs2gcj` 转为 GCJ-02，标记与高德底图上的城市/道路对齐；
  - 删除原生 `DmrMap.kt`、`DmrMapActivity`、`dmrMiniMap` / `dmrOpenMap` 桥接与清单条目；FT8/FT4 通联地图的离线世界地图不受影响。
- **包含 1.9.13 的修复**：DMR 桥接 `dmrUser` 参数 `id` 覆盖请求序号导致每次呼号查询 15 秒超时被丢弃的问题（现 `dmrUser` 传 `dmrId`、`androidCall` 固定 `{ ...params, id, op }` 顺序）；更新呼号库后历史记录未解析的 ID 自动重新查询并显示呼号、姓名；城市地理编码限时 8 秒；删除 DMR 详情底部关于离线呼号库/坐标来源的说明句。
- **包含 1.9.12 的改动**：DMR 记录详情不再显示同频中继候选；呼号库状态与「更新呼号库」按钮统一在 DMR 页页首「日志」旁，更新时显示百分比进度。
- **固件**：镜像 938,228 字节（916.2 KB），BTF 940,032 字节；按 1 KB 边界对齐到 939,008 字节后加 64 字节头与 15,832 字节原厂 SSB 补丁合体 954,904 字节 ≤ 970,752 字节上限（余 15,848 字节）。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10914`；「关于 → 固件配套」应显示 `1.9.14` / `pair4f99248a2aa7`。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.14 build pair4f99248a2aa7 (tx, layout 3), UNSIGNED: firmware.btf 940032 B`（镜像 938,228 字节 / 916.2 KB）。若此前已烧录 1.9.13 `pair70c6b8fe0d93` 或 1.9.12 `pair48cd38154c9d` 固件且呼号、卫星过境正常，本次地图改动在 App 内，可不重烧；为版本一致建议使用随包固件。
3. 已验证（打包机）：`node --test android/console/dmr-meta.test.mjs android/console/map-overlay.test.mjs android/console/android-bridge.test.mjs android/console/dmr.test.mjs android/console/sat-track.test.mjs` 26 项通过；`node android/console/build.mjs --firmware target/ferrite-zh.ffw` 成功，APK 内置 JS 含 `dmrId`、高德瓦片与 Leaflet，且不含 `DmrMapActivity` 与旧说明句；`android/gradlew.bat assembleRelease testDebugUnitTest` 成功；Flasher ZIP 打包（含 SSB 补丁合体校验）成功；`showcase/build.py` 与 `showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验通过。
4. 高德底图为在线瓦片：查看地图时手机需能访问 `webrd0{1-4}.is.autonavi.com`；完全断网时底图为空白但记录标记与坐标仍显示。若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

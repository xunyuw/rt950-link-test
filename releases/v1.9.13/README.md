# rt950-link 1.9.13 · DMR 呼号查询修复：更新呼号库后历史记录显示呼号与姓名

独立语义版本 `1.9.13`，Android `versionCode 10913`，配套固件构建 `pair70c6b8fe0d93`（Link 协议 1，布局 3）。发布标签为 `rt950-link-v1.9.13`；本 Release 同一批次提供签名 APK、Windows Flasher、独立固件与校验文件。

## 资产

- `RT950-Link-1.9.13.apk`：15,855,508 字节，SHA-256 `0dfa28f842416a1274cb9fecd2e144ad7184df1510eb33b973fbc9d4e3044092`。使用原常规版签名证书（SHA-256 `9aa874e7…`）签名的 release APK（非 debuggable），可直接覆盖安装 1.3.0 及之后同证书版本；内置与下方完全一致的配套固件（`pair70c6b8fe0d93`）。
- `rt950-link-1.9.13.ffw`：1,556,396 字节，SHA-256 `7b80513fbf5e13f0d2991177b093008f71e9ea5526286df81291f957d253f477`。配套固件（标准 `zh` 构建，feature `tx,zh`，无 `sat-predict`），含卫星过境轨道写入（`SAT_TRACK 0x74`）、DMR MLSE 解码、每槽位 Decode 模式、电台端 Digital 解码屏、FT8 自动校准抗干扰与单帧发射修复，以及既有的 FT4/JT4/RTTY/BPSK31/FM-Hell/CW Skim/WWV/Phased/ToneCal 解码、ACARS/DMR/FT8/APRS/SSTV/POCSAG/探空仪与 HF 短波带扫描/频谱；未签名本地构建。
- `RT950-Flash-zh-1.9.13-win-x64.zip`：16,248,806 字节，SHA-256 `9c0a697d85ac774c3c5c1f6b6197f07fb413e48d65b1bb5614647aa2906e13b2`。内含 `RT950-Flash.exe`、同一份 `RT950-Pro-ZH.ffw` 与烧录说明/手册。
- `RT950-Link-1.9.13-SHA256SUMS.txt`：以上三项的 SHA-256 清单。

## 本次更新

- **修复更新呼号库后历史记录仍不显示呼号/姓名**：Android Console 的桥接调用 `androidCall` 构造消息时原为 `{ id, op, ...params }`，而 `dmrUser` 查询把 DMR ID 作为参数 `id` 传入，覆盖了用于匹配回包的请求序号，导致电台侧回包与等待队列对不上、每次查询都要等到 15 秒超时被丢弃，因此无论呼号库是否更新，详情里的呼号、姓名、国家、城市都一直是 `—`。现改为 `{ ...params, id, op }`（请求序号与操作名不可被参数覆盖），`dmrUser` 改用 `dmrId` 参数、Android 端读取 `dmrId`；更新呼号库后历史记录会立即按新库重新查询并显示呼号与姓名。
- **更新呼号库后自动重查**：`applyCallbook` 在呼号库日期/条数或下载来源变化时清空未命中节流（包括同日期同条数的手动更新），当前列表所有未解析 ID 会重新查询。
- **地理编码限时 8 秒**：离线呼号库命中后，城市/地区到坐标的解析单独限时 8 秒，避免 Geocoder 卡住拖过桥接 15 秒超时导致整个呼号查询失败。
- **DMR 详情说明文字清理**：按反馈删除详情底部「呼号、姓名和城市/地区 来自手机上的 RadioID 离线呼号库…并非电台定位」说明句；无坐标时仍保留简短提示。
- **包含 1.9.12 / 1.9.11 的全部修复**：DMR 页移除同频中继候选、呼号库更新按钮统一在页首「日志」旁并带百分比进度、详情呼号/姓名/国家/城市与可点击放大的离线小地图、应用内更新版本号修复、DMR MLSE 实信号解码、卫星过境上传、FT8 自动校准抗干扰等。
- **固件**：镜像 938,212 字节（916.2 KB），BTF 940,032 字节；按 1 KB 边界对齐到 939,008 字节后加 64 字节头与 15,832 字节原厂 SSB 补丁合体 954,904 字节 ≤ 970,752 字节上限（余 15,848 字节）。

## 校验与测试

1. 覆盖安装：同一签名证书 `9aa874e7…`，`versionCode 10913`；「关于 → 固件配套」应显示 `1.9.13` / `pair70c6b8fe0d93`。
2. 烧录 Flasher 或 `.ffw`：日志应显示 `Ferrite 1.9.13 build pair70c6b8fe0d93 (tx, layout 3), UNSIGNED: firmware.btf 940032 B`（镜像 938,212 字节 / 916.2 KB）。若此前已烧录 1.9.12 `pair48cd38154c9d` 或 1.9.11 `pair8e36ca4890f3` 固件，功能相同，可不重烧；为版本一致建议使用随包固件。
3. 已验证（打包机）：`node --test android/console/android-bridge.test.mjs android/console/dmr-meta.test.mjs android/console/dmr.test.mjs` 9 项通过；`node android/console/build.mjs --firmware target/ferrite-zh.ffw` 成功，APK 内置 JS 含 `dmrId` 且不含原说明句；`android/gradlew.bat assembleRelease testDebugUnitTest` 成功；Flasher ZIP 打包（含 SSB 补丁合体校验）成功；`showcase/build.py` 与 `showcase/prepare_release.py` 签名/包名/版本/双语固件一致性校验通过。
4. 若 Flasher 提示 `no answer from the bootloader`，请确认选择 USB CH340 串口（不是蓝牙 COM 口），关闭其他占用串口的程序，并在提示的 30 秒内重启电台或按住 SIDE1+SIDE2 进入 bootloader。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

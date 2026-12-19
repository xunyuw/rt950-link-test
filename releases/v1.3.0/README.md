# rt950-link 1.3.0 · JS8Call Normal 接收

沿用独立语义版本编号：`1.3.0`，Android `versionCode 10300`（`major*10000 + minor*100 + patch`），配套固件构建 `pair0f1609d779d0`（Link 协议 1，布局 3，非官方未签名本地构建），APK 已内置同一份 `.ffw`。发布标签为 `rt950-link-v1.3.0`。

## 本次更新

- **JS8Call Normal 接收**：固件在现有 FT8 解码器中加入 JS8 Normal 物理层：与 FT8 相同的 15 秒时隙、6.25 Hz / 90 bin 瀑布图和 79 符号 8-FSK 结构，改为 JS8 Costas 同步（`[4,2,5,6,1,3,0]`）、无 Gray 映射的 tone 查表、LDPC(174,87) 与 CRC-12 校验（`digimodes/uft48/src/js8.rs`、`constants_js8.rs`，MIT，来自 ibelinp/ft8）。电台解码后输出 12 字符原始帧加 `i3`（例如 `SN5-lUuJkby0 1`）。
- **FT8 / FT4 / JS8 共用页面与链路**：电台 Apps 列表新增 JS8（快捷键 `3`，共内置 FT8 / FT4 / JS8 三个数字接收应用），FT8/FT4 页面、波段表与 LINK `FT8 0x68` 同步协议加入模式 `2`（JS8 Normal）及 JS8 呼叫频率（160–10 m，40 m 7.078 MHz、20 m 14.078 MHz 等）；手机端「FT8 / FT4 / JS8 收听」页增加 JS8 模式与波段选择，同步显示电台解码的原始帧，并通过内置 JSC 词表（`assets/js8_jsc_words.bin`，262,144 词，MIT，来自 ibelinp/js8）还原心跳/CQ、复合/定向指令、Normal Huffman 与 JSC 压缩自由文本。20B 遥测 `0x06` 文本片段新增 kind=7（JS8 原始帧）。
- **范围限制**：当前只支持 JS8 **Normal** 的纯接收（不发射）；JS8 Fast/Turbo/Slow 子模式（不同符号率/瀑布图几何）尚未包含；电台屏幕直接显示原始帧，完整消息展开在 Android App 端完成。
- **保留**：1.2.0 的真实探空仪协议 RS41 / DFM / M10 / M20、频率/亚音巡检、POCSAG 长文本、后台同步、APRS/ACARS/地图/卫星与全部既有功能。

## 校验与测试

1. 从 1.2.0 覆盖安装：同一调试签名证书 `9aa874e7…`，`versionCode 10300`；「关于 → 固件配套」应显示 `1.3.0` / `pair0f1609d779d0`。
2. 烧录 `rt950-flasher-v1.3.0` 或 `rt950-link-1.3.0.ffw`：日志应显示 `Ferrite 1.3.0 build pair0f1609d779d0 (tx, layout 3), UNSIGNED: firmware.btf 882688 B`。
3. 已验证：`uft48` JS8 编码/CRC/LDPC/Costas 单元测试与 12 kHz 合成音频经瀑布图解码、`ferrite-core` 合成 JS8 Normal 音频窗口到达结果（`--features ft8`）、`ferrite-app --features app-ft8`（JS8 模式布防/自动调谐/屏幕）、`ferrite-radio`、模拟器黄金截图、固件构建（`cargo fw --features tx,zh`）与 slow/stack/stall 审计、`ffw.py check --dev-unsigned`、Android `Js8CodecTest`（真实 JS8 帧/词表向量）与 `DigitalProtocolTest`、`gradlew clean testDebugUnitTest assembleDebug`、Console 双语构建（配套 `1.3.0` / `pair0f1609d779d0`）、手册与第三方许可更新。
4. **未在真实电台/手机上做本轮硬件实测**：JS8 Normal 实际 HF USB 音频的同步灵敏度、15 秒时隙对齐与手机端解码需连接电台后实测；Fast/Turbo/Slow 与发射仍属后续里程碑。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev；以及 ibelinp/ft8、ibelinp/js8 的 MIT 许可）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

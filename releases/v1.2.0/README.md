# rt950-link 1.2.0 · 真实探空仪协议 RS41 / DFM / M10 / M20

沿用独立语义版本编号：`1.2.0`，Android `versionCode 10200`（`major*10000 + minor*100 + patch`），配套固件构建 `pair02b75996245a`（Link 协议 1，布局 3，非官方未签名本地构建），APK 已内置同一份 `.ffw`。发布标签为 `rt950-link-v1.2.0`。

## 本次更新

- **真实探空仪协议解码（400–406 MHz）**：固件 `ferrite-core::sonde` 新增无标准库协议模块：RS41（4800 baud、8 字节头、64 字节白化、两路交织 RS(255,231) 纠错、TLV CRC-16、ECEF→WGS84 坐标/速度）、DFM（2500 baud Manchester、Hamming(8,4) 交织块、跨帧位置/温度/序列号累计、NTC 标称温度）、M10 / M10+ / M20（9608 chips/s 双相标记、校验和、坐标/高度/速度）。开启 20 字节 BLE 遥测并监听探空频段时，RS41 / DFM 由 BK4829 硬件 FSK 解调器按协议轮询抓取（无有效帧约 4 秒切换下一协议、有效帧后锁定 8 秒；Radio 任务使用 5 ms tick 以及时排空 8 字节 FIFO 阈值）；M10 / M20 的码片速率超过 BK4829 16 位 FSK 速率字上限，改由电台共享解码槽中的 48 kHz 原始音频软件解调器（`sonde::audio::SondeAudio`，10 条 ±240/±120/0 ppm 时钟假设的 Q24 积分清零通道、低通与双相标记恢复）解码。
- **20B 遥测显示**：`0x05` 新增 kind=3（`FSK_SONDE`）摘要（含协议码与温度/湿度/气压/高度存在标志）和 50 字节二进制详情分片（精确序列号文本、帧计数、经纬度、高度、速度/爬升/航向、温湿度/气压、电量、卫星数）。Android 同步页解析并在中英文界面显示，字段按协议实际提供（例如 M10/M20 不显示温湿度；RS41 的 PTU 校准字段暂不发布；DFM 温度按标称 NTC 曲线）。后台同步服务同样接收。
- **保留**：1.1.0 的频率/亚音巡检、POCSAG 长文本分片、后台同步/CSV 导出，以及 1.0.5 的 APRS 暂停/中继修复、ACARS、统一地图与全部既有功能。

## 校验与测试

1. 从 1.1.0 覆盖安装：同一调试签名证书 `9aa874e7…`，`versionCode 10200`；「关于 → 固件配套」应显示 `1.2.0` / `pair02b75996245a`。
2. 烧录 `rt950-flasher-v1.2.0` 或 `rt950-link-1.2.0.ffw`：日志应显示 `Ferrite 1.2.0 build pair02b75996245a (tx, layout 3), UNSIGNED: firmware.btf 877568 B`。
3. 已验证：`ferrite-core` 探空协议单元测试（RS41 合成帧含真实协议布局的 RS 纠错与反转抓取、M10 真实抓帧校验和与双相标记抓取、M20、DFM Hamming/跨帧位置序列号与 NTC 温度）、`ferrite-radio` FSK 配置测试、M10/M20 48 kHz 音频解调测试、20B 编码测试、固件构建与 slow/stack/stall 审计、`ffw.py check --dev-unsigned`、Android 单元测试与 `gradlew clean testDebugUnitTest assembleDebug`、Console 双语构建。
4. **未在真实电台/手机上做本轮硬件实测**：BK4829 在 4800 / 2500 / 9608 baud 下的实际接收灵敏度与 FIFO 排空时序、真实 RS41/DFM/M10/M20 空中信号解码、5 ms tick 下的射频/蓝牙稳定性需连接电台后用实际探空仪信号复测；JS8Call 接收仍属于后续 DSP 里程碑。

仅供非商业使用。包含上游版权和许可通知（Required Notice: Copyright 2026 Alex Harvey, https://ferritefw.dev）。项目支持 BI4AOQ / VR2WZI。基于 Ferrite，不由 FerriteFW 提供支持。

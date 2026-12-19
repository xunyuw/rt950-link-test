Windows x64 · Radtel RT-950 Pro · rt950-link 1.0.4 配套固件（构建 `pair51fa311a3739`）

RT950 Flasher 是配合 rt950-link 中文固件的 Windows 烧录工具，界面可切换中文 / English。本 ZIP 可直接运行，不需要单独安装 Python 或驱动。

- `RT950-Flash.exe`：启动器，窗口标题显示 rt950-link Flasher，校验配套文件后打开中文烧录界面；
- `RT950-Pro-ZH.ffw`：1.0.4 配套中文固件（1,466,750 字节，SHA-256 `a72ab664aef13bd49f47b805df69f9f2032341228f2671fb8b348d850cc6c64c`），构建 `pair51fa311a3739`。

本版与 `rt950-link-v1.0.4` 使用同一份配套固件；1.0.4 的 ACARS 消息页面、从 App 开启/停止电台 ACARS 收听（`ACARS_RX 0x6B`）与统一地图 ACARS 摘要都需要这份固件。请核对 `SHA256SUMS.txt` 后，把两个文件解压到同一个可写目录。打开 `RT950-Flash.exe`，工具会自动选中随包固件。此社区固件为未签名构建，校验后勾选「允许未签名本地构建」，点「只检查文件」，日志应显示 `Ferrite 1.0.4 build pair51fa311a3739 (tx, layout 3), UNSIGNED: firmware.btf 863232 B`，再按烧录指南继续。

首次烧录前必须先用只读 reader 读取整颗 SPI flash，保存整机备份与 `marker.bin`。工具不会写入电台校准区或 MCU 选项字节。烧录需 USB 编程线（CH340），过程中不要拔线或断电。

Extract both files into a writable folder. The EXE automatically selects the matching 1.0.4 firmware; verify the release checksum before enabling unsigned builds and running “Check file only”. If it says “no answer from the bootloader”, nothing was written: use the USB programming cable (CH340, usually COM8 — not the Bluetooth COM3/COM4 ports), keep the radio powered, close other serial tools and power-cycle the radio while the tool waits (or hold SIDE1+SIDE2 while powering on for about two seconds).

PolyForm Noncommercial 1.0.0. Required Notice: Copyright 2026 Alex Harvey (https://ferritefw.dev). Based on Ferrite; not supported by FerriteFW.

[烧录指南](https://rt950-cn.iot-c.com/#install) · [English guide](https://rt950-cn.iot-c.com/en.html#install) · [匹配的 rt950-link 发行版](https://github.com/xunyuw/rt950-link-test/releases/tag/rt950-link-v1.0.4)

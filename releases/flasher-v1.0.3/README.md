Windows x64 · Radtel RT-950 Pro · rt950-link 1.0.3 配套固件（构建 `pair5cb871440b1e`）

ZIP 内只有两个文件：

- `RT950-Flash.exe`：中英文烧录工具，内置运行库、串口组件和备份 reader。
- `RT950-Pro-ZH.ffw`：1.0.3 配套中文固件（1,466,750 字节，SHA-256 `8aac0c407cdb14e5ebb7538156d58cbc1ed6610c95b288bce95b1ac2e7cb09b5`），构建 `pair5cb871440b1e`。

本版与 `rt950-link-v1.0.3` 使用同一份配套固件；1.0.3 的 APRS 发送修复、FT8/FT4 频点收听、CW 解码、地图 APRS 弹窗与发消息功能都需要这份固件。请核对 `SHA256SUMS.txt` 后，把两个文件解压到同一个可写目录。打开 `RT950-Flash.exe`，工具会自动选中随包固件。此社区固件为未签名构建，校验后勾选「允许未签名本地构建」，点「只检查文件」，日志应显示 `Ferrite 1.0.3 build pair5cb871440b1e (tx, layout 3), UNSIGNED: firmware.btf 863232 B`，再按烧录指南继续。

若提示 `no answer from the bootloader`，没有写入任何内容：确认使用 USB 编程线（CH340 串口，通常为 COM8，不是 COM3/COM4 蓝牙串口）、电台已开机并有足够电量，关闭占用串口的其他软件；等待期间给电台断电重启，必要时关机后按住 SIDE1+SIDE2 再开机约 2 秒进入 bootloader，然后重新开始烧录。

Extract both files into a writable folder. The EXE automatically selects the matching 1.0.3 firmware; verify the release checksum before enabling unsigned builds and running “Check file only”. If it says “no answer from the bootloader”, nothing was written: use the USB programming cable (CH340, usually COM8 — not the Bluetooth COM3/COM4 ports), keep the radio powered, close other serial tools and power-cycle the radio while the tool waits (or hold SIDE1+SIDE2 while powering on for about two seconds).

[烧录指南](https://rt950-cn.iot-c.com/#install) · [English guide](https://rt950-cn.iot-c.com/en.html#install) · [匹配的 rt950-link 发行版](https://github.com/xunyuw/rt950-link-test/releases/tag/rt950-link-v1.0.3)

Community distribution for noncommercial use. [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/) · [Third-party notices](https://github.com/xunyuw/rt950-link-test/blob/zh-cn/THIRD-PARTY-LICENSES.md)

Required Notice: Copyright 2026 Alex Harvey (https://ferritefw.dev)

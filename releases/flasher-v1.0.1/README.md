Windows x64 · Radtel RT-950 Pro · rt950-link 1.0.1 配套固件（构建 `pair04807e22908b`）

ZIP 内只有两个文件：

- `RT950-Flash.exe`：中英文烧录工具，内置运行库、串口组件和备份 reader。
- `RT950-Pro-ZH.ffw`：1.0.1 配套中文固件（1,465,042 字节，SHA-256 `5e337b550cb0d2c4f9f5bffabcdb5a1fed5f8a036b36d7da55fb48ab51c82a54`），构建 `pair04807e22908b`，含 FT8/FT4 自动跳频打开解码、APRS 消息发送准备及全部中文语言包。

本版与 `rt950-link-v1.0.1` 使用同一份配对固件；请勿使用旧版 bundle.1 中的旧固件。

核对 `SHA256SUMS.txt` 后，把两个文件解压到同一个可写目录。打开 `RT950-Flash.exe`，工具会自动选中随包固件。此社区固件为未签名构建，校验后勾选「允许未签名本地构建」，点「只检查文件」，日志应显示 `Ferrite 1.0.1 build pair04807e22908b (tx, layout 3), UNSIGNED: firmware.btf 862208 B`，再按烧录指南继续。

若提示 `no answer from the bootloader`，没有写入任何内容：确认使用 USB 编程线（CH340 串口，通常为 COM8，不是 COM3/COM4 蓝牙串口）、电台已开机并有足够电量，关闭占用串口的其他软件；等待期间给电台断电重启，必要时关机后按住 SIDE1+SIDE2 再开机约 2 秒进入 bootloader，然后重新开始烧录。

Extract both files into a writable folder. The EXE automatically selects the matching 1.0.1 firmware; verify the release checksum before enabling unsigned builds and running “Check file only”. The log must show `Ferrite 1.0.1 build pair04807e22908b`. If it says “no answer from the bootloader”, nothing was written: use the USB programming cable (CH340, usually COM8 — not the Bluetooth COM3/COM4 ports), keep the radio powered, close other serial tools and power-cycle the radio while the tool waits (or hold SIDE1+SIDE2 while powering on for about two seconds).

[烧录指南](https://rt950-cn.pages.dev/#install) · [English guide](https://rt950-cn.pages.dev/en.html#install) · [匹配的 rt950-link 发行版](https://github.com/xunyuw/rt950-link-test/releases/tag/rt950-link-v1.0.1)

Community distribution for noncommercial use. [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/) · [Third-party notices](https://github.com/xunyuw/rt950-link-test/blob/zh-cn/THIRD-PARTY-LICENSES.md)

Required Notice: Copyright 2026 Alex Harvey (https://ferritefw.dev)

适用于 Radtel RT-950 Pro 的社区工具包，Windows x64。基于 Ferrite，非官方发行，不由 FerriteFW 提供支持。仅限非商业使用。

| 下载文件 | 用途 |
| --- | --- |
| [RT950-Flash-zh-0.9.13-win-x64.zip](https://github.com/xunyuw/ferrite/releases/download/rt950-tools-v0.9.13-zh.1/RT950-Flash-zh-0.9.13-win-x64.zip) | 中文烧录工具，含 Python、串口库、备份用 reader、中文说明与 PDF 手册 |
| [RT950-Console-0.9.13-win-x64.zip](https://github.com/xunyuw/ferrite/releases/download/rt950-tools-v0.9.13-zh.1/RT950-Console-0.9.13-win-x64.zip) | 上游英文便携版 Console 0.9.13，含中文说明与 PDF 手册，支持信道、分区、设置和 Live View 截图 |
| [SHA256SUMS.txt](https://github.com/xunyuw/ferrite/releases/download/rt950-tools-v0.9.13-zh.1/SHA256SUMS.txt) | 两个 ZIP 的 SHA-256 校验值 |

两个程序均无 Windows 数字签名。请核对完整性后解压整个 ZIP。请勿从压缩包内直接启动，两个程序请分开连接电台。

### 中文固件烧录

1. 请[自行构建中文 .ffw](https://github.com/xunyuw/ferrite/tree/afa60fec2fe994bf165ca71243f44ffbb8ba9fdc/showcase) 并备好本机原厂固件。工具包不含中文固件、原厂固件、SSB 补丁或个人备份。
2. 打开 `RT950-Flash.exe`，选择中文 .ffw。仅对可信的本地构建勾选“允许未签名”，点“只检查文件”。
3. 核对机型、USB 编程线和串口。已有本机备份可直接选择。首次制作备份会将 reader 写入 MCU 程序区并替换当前程序，再读取 SPI。把整机备份和同目录的 marker.bin 单独保管，勿上传或跨设备使用。
4. 核对文件和备份，点“烧录中文固件”。全程保持供电、连接，等重启后按 MENU 0 9 8 核对版本。

### Console 写频与截图

运行包内的原版英文程序。可从 Demo radio 开始。实际操作先读取并保存配置，再编辑信道，核对变更后写回。在 Live View 保存 PNG。配置文件不能代替整机备份。Install 安装上游官方固件。

[Console 官方发布页](https://github.com/FerriteFW/console/releases/tag/v0.9.13) 提供 macOS 和 Linux 版本。包内英文 EXE 未修改，SHA-256 为 `cfac1b4cf989d3c6defaa38992de34fb9d4c757ce8d91f7db61dbab33f2dc2a8`。

已验证两套工具在 Windows x64 解压启动、关闭和烧录工具离线文件检查。尚未验证实机备份、烧录、写频和实时截图。

[非商业许可](https://github.com/xunyuw/ferrite/blob/zh-cn/LICENSE.md)

Required Notice: Copyright 2026 Alex Harvey (https://ferritefw.dev)

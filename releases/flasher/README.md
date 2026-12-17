Windows x64 · Radtel RT-950 Pro · RT950 Link 0.9.13 r10 配套固件（`pairbd0be52e7deb`）

ZIP 内只有两个文件：

- `RT950-Flash.exe`：中英文烧录工具，内置运行库、串口组件和备份 reader。
- `RT950-Pro-ZH.ffw`：中文配套固件，SHA-256 与 RT950 Link r10 发布的 `.ffw` 一致。

核对 `SHA256SUMS.txt` 后，把两个文件解压到同一个可写目录。打开 EXE，工具自动选中固件。此社区固件为未签名构建，校验后勾选「允许未签名本地构建」，点「只检查文件」。实机操作前请按烧录指南准备本机备份。

Extract both files into a writable folder. The EXE automatically selects the matching firmware. Verify the release checksum before enabling unsigned builds and running “Check file only”. Windows launch and offline checks passed. Hardware flashing is pending field testing.

[烧录指南](https://rt950-cn.pages.dev/#install) · [English guide](https://rt950-cn.pages.dev/en.html#install) · [匹配的 RT950 Link 发行版](https://github.com/xunyuw/ferrite/releases/tag/rt950-link-v0.9.13-pairbd0be52e7deb-r10)

Community distribution for noncommercial use. [PolyForm Noncommercial 1.0.0](https://polyformproject.org/licenses/noncommercial/1.0.0/) · [Third-party notices](https://github.com/xunyuw/ferrite/blob/zh-cn/THIRD-PARTY-LICENSES.md)

Required Notice: Copyright 2026 Alex Harvey (https://ferritefw.dev)

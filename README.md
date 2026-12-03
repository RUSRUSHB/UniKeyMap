# UniKeyMap

跨平台 **Caps 导航层** 方案。语义定义在 [`generator/mapping.toml`](generator/mapping.toml)，Mac / Windows 由生成器出产物。

## 方案概览

| 项目 | 说明 |
|------|------|
| **`Caps Lock`** | 单击 → `Esc`；按住进入导航层（macOS 为 Karabiner 变量层；修饰键单击见各平台 README） |

各平台键位表与安装见子目录 README。技术说明见 `wip/kbd-layers/BRIEF.md`（本地导出，不入 Git）。

## 平台与用法

| 平台 | 说明 | 实现 |
|------|------|------|
| **Mac** | [Mac/README.md](Mac/README.md) | Karabiner，`Mac/unikeymap.json` |
| **Windows** | [Windows/README.md](Windows/README.md) | AutoHotkey v2；`capslock_enhance.ahk` 由 `generator/gen_ahk.py` 生成 |
| **Linux** | [Linux/README.md](Linux/README.md) | [keyd](https://github.com/rvaiya/keyd)（Caps 导航第一层） |

改映射：编辑 `generator/mapping.toml` → 运行 `generator/gen_mac_rules.py` / `generator/gen_ahk.py`（或与 `~/Work/kbd-layers` 同步后 `export.py`）。
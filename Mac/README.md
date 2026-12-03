# Mac 键位方案（变量层）

本目录规则由 **`generator/mapping.toml`** 生成（`generator/gen_mac_rules.py`），形状为 Karabiner 的预置规则包：`{"title","rules":[...]}`。**不是**旧的 Hyper（四修饰键）方案。

## 机制

| 操作 | 效果 |
|------|------|
| **单击 `Caps Lock`** | `Esc` |
| **按住 `Caps Lock`** | 进入 **caps 层**（Karabiner 变量 `caps_layer`，不输出任何修饰键） |
| **Caps 按住 + 单击 `Shift`** | `Shift+Enter` |
| **Caps 按住 + 单击 `Command`（未按其它键）** | 删除右侧一词（`⌥⌦`） |
| **Caps 按住 + 单击 `Control`** | 删除左侧一词（`⌥⌫`） |
| **Caps 按住 + 单击 `Option`** | `⌘+Enter` |
| **右 `Option` 单击**（未按 Caps） | 切换 Caps Lock（按住仍是 Option） |

大写锁定**打开**时映射仍有效（与 Hyper 方案不同）。

架构说明见仓库内 `wip/kbd-layers/BRIEF.md`（由 `~/Work/kbd-layers/export.py` 导出，不入 Git）。

## 第一层：导航 / 选中 / 鼠标

以下均为 **按住 Caps** 再按该键（未按住 Command）：

| 组合 | 效果 |
|------|------|
| `W` / `S` | 上 / 下 |
| `H` / `J` / `K` / `L` | 左 / 下 / 上 / 右（Vim 风格） |
| `U` / `N` | `Page Up` / `Page Down` |
| `Y` / `I` | 行首 / 行尾（`⌘←` / `⌘→`） |
| `[` / `]` | 上一级 / 下一级（`⌘↑` / `⌘↓`） |
| `A` / `D` | 词级跳跃（`⌥←` / `⌥→`） |
| `B` / `M` | 字符级选中 |
| `,` / `.` | 词级选中 |
| `Q` / `E` | 退格 / 向前删除 |
| `1` / `2` | `/` / `\` |
| `` ` `` / `Space` | 回车 |
| `Z` / `X` | 左 / 右 |
| `C` | 区域截图到剪贴板（`⌘⇧⌃4`） |
| `F` / `G` | 鼠标左 / 右键 |
| `R` / `V` | 滚轮上 / 下 |

## 安装

1. 打开 Karabiner-Elements → **Complex Modifications** → **Add predefined rule** → **Import more rules from the internet** 旁的 **Import**，选 `unikeymap.json`；或只导入文件内容。
2. 启用规则组（Caps 基础、修饰键单击、导航映射、右 Option 切 Caps Lock）。

改键请编辑 `generator/mapping.toml`（或与 `~/Work/kbd-layers` 同步）后运行：

```bash
./generator/gen_mac_rules.py
```
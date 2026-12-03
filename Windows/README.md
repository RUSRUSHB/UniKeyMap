# Windows 键位方案

**AutoHotkey v2**。入口：

| 文件 | 说明 |
|------|------|
| `unikeymap_noAdmin.ahk` | Caps 导航层（普通权限） |
| `unikeymap_admin.ahk` | 自动提权 + `capslock_enhance.ahk`（管理员窗口内也生效） |

`capslock_enhance.ahk` 由 **`../generator/gen_ahk.py`** 根据 `mapping.toml` 生成，勿手改。

> 在 mstsc（远程桌面）窗口中不启用，以免不稳定。

---

## Caps 层（单层）

- **单击 Caps** → `Esc`
- **按住 Caps** → 下表导航映射（与 Mac caps 层一致）

| 组合 | 效果 |
|------|------|
| `W` / `S`、`HJKL`、`Z` / `X` | 方向 |
| `U` / `N` | `Page Up` / `Down` |
| `Y` / `I` | `Home` / `End` |
| `[` / `]` | `Alt+Up` / `Alt+Down` |
| `A` / `D` | 词跳 `Ctrl+方向` |
| `B` / `M`、`,` / `.` | 字符 / 词选中 |
| `Q` / `E`、 `1` / `2`、 `` ` `` / `Space` | 删除、符号、回车 |
| `C` | `Win+Shift+S` 区域截图 |
| `F` / `G`、`R` / `V` | 鼠标点击 / 滚轮 |

### 按住 Caps + 单击修饰键

（Mac 上为 Command / Control / Option / Shift；Windows 对应 Win / Ctrl / Alt / Shift）

| 修饰键 | 效果 |
|--------|------|
| `Win`（⌘） | `Ctrl+Delete` 删右侧一词 |
| `Ctrl` | `Ctrl+Backspace` 删左侧一词 |
| `Alt`（⌥） | `Ctrl+Enter` 提交 |
| `Shift` | `Shift+Enter` |

## 重新生成

```bash
python3 generator/gen_ahk.py
```

然后重新编译 `*.exe`（若你使用预编译二进制）。
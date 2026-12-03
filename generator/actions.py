"""语义动作表：动作名 → 各平台的实现。

设计原则：mapping.toml 里只写「语义」（line_start / word_left / copy），
不写具体键码。这样同一张表可以生成 macOS(Karabiner) 和 Windows(AutoHotkey) 两套配置。

macos  : Karabiner complex_modifications 的 `to` 条目
windows: AutoHotkey v2 的 Send/Click 语句（本阶段未启用，先占位备查）
"""


def k(key, *mods):
    """Karabiner: 按键 + 修饰键"""
    d = {"key_code": key}
    if mods:
        d["modifiers"] = list(mods)
    return d


CMD = "left_command"
OPT = "left_option"
CTL = "left_control"
SFT = "left_shift"

# 动作名 → (中文描述, macOS 输出, Windows 输出)
ACTIONS = {
    # ---- 光标移动 ----
    "move_left":   ("←",              [k("left_arrow")],                ["{Left}"]),
    "move_right":  ("→",              [k("right_arrow")],               ["{Right}"]),
    "move_up":     ("↑",              [k("up_arrow")],                  ["{Up}"]),
    "move_down":   ("↓",              [k("down_arrow")],                ["{Down}"]),
    "page_up":     ("上翻页",          [k("page_up")],                   ["{PgUp}"]),
    "page_down":   ("下翻页",          [k("page_down")],                 ["{PgDn}"]),
    "line_start":  ("行首 Cmd+←",      [k("left_arrow", CMD)],           ["{Home}"]),
    "line_end":    ("行尾 Cmd+→",      [k("right_arrow", CMD)],          ["{End}"]),
    "parent_up":   ("上一级 Cmd+↑",    [k("up_arrow", CMD)],             ["!{Up}"]),
    "parent_down": ("下一级 Cmd+↓",    [k("down_arrow", CMD)],           ["!{Down}"]),
    "word_left":   ("词级左 Opt+←",    [k("left_arrow", OPT)],           ["^{Left}"]),
    "word_right":  ("词级右 Opt+→",    [k("right_arrow", OPT)],          ["^{Right}"]),

    # ---- 选中 ----
    "select_left":        ("选中 ←",        [k("left_arrow", SFT)],                  ["+{Left}"]),
    "select_right":       ("选中 →",        [k("right_arrow", SFT)],                 ["+{Right}"]),
    "select_word_left":   ("选中词 ←",      [k("left_arrow", SFT, OPT)],             ["^+{Left}"]),
    "select_word_right":  ("选中词 →",      [k("right_arrow", SFT, OPT)],            ["^+{Right}"]),
    "select_all":         ("全选 Cmd+A",    [k("a", CMD)],                           ["^a"]),

    # ---- 编辑 ----
    "delete_back":    ("向后删除",    [k("delete_or_backspace")],                     ["{Backspace}"]),
    "delete_forward": ("向前删除",    [k("delete_forward")],                          ["{Delete}"]),
    "delete_word_left":  ("删前词 Opt+⌫", [k("delete_or_backspace", OPT)],            ["^{Backspace}"]),
    "delete_word_right": ("删后词 Opt+⌦", [k("delete_forward", OPT)],                 ["^{Delete}"]),
    "undo":           ("撤销 Cmd+Z",  [k("z", CMD)],                                  ["^z"]),
    "copy":           ("复制 Cmd+C",  [k("c", CMD)],                                  ["^c"]),
    "paste":          ("粘贴 Cmd+V",  [k("v", CMD)],                                  ["^v"]),
    "cut":            ("剪切 Cmd+X",  [k("x", CMD)],                                  ["^x"]),
    "find":           ("查找 Cmd+F",  [k("f", CMD)],                                  ["^f"]),
    "save":           ("保存 Cmd+S",  [k("s", CMD)],                                  ["^s"]),
    "new":            ("新建 Cmd+N",  [k("n", CMD)],                                  ["^n"]),
    "new_tab":        ("新标签 Cmd+T",[k("t", CMD)],                                  ["^t"]),
    "close_window":   ("关窗口 Cmd+W",[k("w", CMD)],                                  ["^w"]),
    "quit":           ("退出 Cmd+Q",  [k("q", CMD)],                                  ["!{F4}"]),
    "minimize":       ("最小化 Cmd+M",[k("m", CMD)],                                  ["!{Space}n"]),

    # ---- 输入 ----
    "submit":    ("Cmd+Enter", [k("return_or_enter", CMD)], ["^{Enter}"]),
    "shift_enter": ("Shift+Enter", [k("return_or_enter", SFT)], ["+{Enter}"]),
    "escape":    ("Esc",    [k("escape")],                 ["{Esc}"]),
    "enter":     ("回车",   [k("return_or_enter")],        ["{Enter}"]),
    "slash":     ("/",     [k("slash")],                   ["/"]),
    "backslash": ("\\",    [k("backslash")],               ["\\"]),

    # ---- 系统 ----
    "screenshot_region": ("区域截图到剪贴板", [k("4", CMD, SFT, CTL)], ["#+s"]),

    # ---- 鼠标 ----
    "mouse_left":  ("鼠标左键", [{"pointing_button": "button1"}],  ["{LButton}"]),
    "mouse_right": ("鼠标右键", [{"pointing_button": "button2"}],  ["{RButton}"]),
    "wheel_up":    ("滚轮上",   [{"mouse_key": {"vertical_wheel": -32}}], ["{WheelUp}"]),
    "wheel_down":  ("滚轮下",   [{"mouse_key": {"vertical_wheel": 32}}],  ["{WheelDown}"]),

    # ---- 窗口管理（需 Rectangle / Magnet，Windows 用 Win 键）----
    "window_left":  ("窗口左半", [k("left_arrow", CMD, CTL)],  ["#{Left}"]),
    "window_right": ("窗口右半", [k("right_arrow", CMD, CTL)], ["#{Right}"]),
    "window_up":    ("窗口上半", [k("up_arrow", CMD, CTL)],    ["#{Up}"]),
    "window_down":  ("窗口下半", [k("down_arrow", CMD, CTL)],  ["#{Down}"]),
}


def macos(action):
    if action not in ACTIONS:
        raise KeyError(f"未知动作: {action}（在 actions.py 的 ACTIONS 里补上）")
    return ACTIONS[action][1]


def desc(action):
    return ACTIONS.get(action, ("?",))[0]

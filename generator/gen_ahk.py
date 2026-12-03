#!/usr/bin/env python3
"""mapping.toml → Windows/capslock_enhance.ahk

单层 Caps 导航 + [taps] 修饰键单击（InputHook 近似 macOS to_if_alone）。
"""
from __future__ import annotations

import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import actions  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TOML = Path(__file__).parent / "mapping.toml"
OUT = ROOT / "Windows" / "capslock_enhance.ahk"

KEY_AHK = {
    "grave_accent_and_tilde": "SC029",
    "spacebar": "Space",
    "comma": ",",
    "period": ".",
    "open_bracket": "[",
    "close_bracket": "]",
}

TAP_MOD_AHK = {
    "left_command": "LWin",
    "right_command": "RWin",
    "left_control": "LControl",
    "right_control": "RControl",
    "left_option": "LAlt",
    "right_option": "RAlt",
    "left_shift": "LShift",
    "right_shift": "RShift",
}

HEADER = """\
; Caps Lock 分层（由 generator/gen_ahk.py 生成，勿手改）
; 单击 Caps = Esc；按住 Caps 进入导航层
; 按住 Caps 单击修饰键：Win 删右词 / Ctrl 删左词 / Alt 提交 / Shift 换行

#Requires AutoHotkey v2.0
SendMode "Input"

IsRemoteDesktop() {
    try
        return ProcessGetName(WinGetPID("A")) = "mstsc.exe"
    return false
}

CapsLayer() => GetKeyState("CapsLock", "P") && !IsRemoteDesktop()

; 按住 Caps 时单击修饰键：期间按了别的键则不触发
CapsModTap(mod, action) {
    ih := InputHook("L0 T1")
    ih.KeyOpt("{All}", "E")
    ih.Start()
    Send("{Blind}{" mod " down}")
    KeyWait(mod)
    alone := (ih.InProgress && ih.Input = "")
    ih.Stop()
    Send("{Blind}{" mod " up}")
    if alone
        action()
}

SetCapsLockState "AlwaysOff"
#HotIf !IsRemoteDesktop()
CapsLock::Send "{Escape}"

"""


def ahk_send_stmt(action: str) -> str:
    parts = actions.ACTIONS[action][2]
    if len(parts) != 1:
        raise ValueError(f"未支持的 windows 动作片段: {action} {parts}")
    p = parts[0]
    if p in ("/", "\\"):
        return f'SendText "{p}"'
    if p == "{LButton}":
        return "Click()"
    if p == "{RButton}":
        return 'Click("Right")'
    if p in ("{WheelUp}", "{WheelDown}"):
        return f'Send "{p}"'
    return f'Send "{p}"'


def hotkey_name(key: str) -> str:
    return KEY_AHK.get(key, key)


def tap_hotif_block(taps: dict[str, str]) -> list[str]:
    if not taps:
        return []
    lines = ["; --- Caps 层：修饰键单击 ---", "#HotIf CapsLayer()", ""]
    for key, action in sorted(taps.items()):
        mod = TAP_MOD_AHK.get(key)
        if not mod:
            raise KeyError(f"[taps] 键 {key} 无 Windows 修饰键映射")
        stmt = ahk_send_stmt(action)
        lines.append(f"; {key} → {actions.desc(action)}")
        lines.append(f"*{mod}:: CapsModTap(\"{mod}\", (*) => {stmt})")
        lines.append("")
    lines.extend(["#HotIf", ""])
    return lines


def layer_block(layer_title: str, mappings: dict[str, str], if_expr: str) -> list[str]:
    lines = [f"; --- {layer_title} ---", f"#HotIf {if_expr}", ""]
    for key, action in sorted(mappings.items()):
        if key in ("title", "tap"):
            continue
        hk = hotkey_name(key)
        stmt = ahk_send_stmt(action)
        lines.append(f"; {key} → {actions.desc(action)}")
        lines.append(f"{hk}::")
        lines.append(f"    {stmt}")
        lines.append("")
    lines.extend(["#HotIf", ""])
    return lines


def main() -> None:
    cfg = tomllib.loads(TOML.read_text(encoding="utf-8"))
    layers = cfg["layers"]
    caps_if = "CapsLayer()"

    body: list[str] = []
    body.extend(tap_hotif_block(cfg.get("taps", {})))

    if "caps" in layers:
        body.extend(layer_block(
            layers["caps"].get("title", "Caps 层"),
            layers["caps"],
            caps_if,
        ))

    for name in layers:
        if name != "caps" and "+" in name:
            print(f"跳过深层 {name}（当前 AHK 只生成单层 caps）", file=sys.stderr)

    text = HEADER + "\n".join(body) + "; --- end ---\n"
    OUT.write_text(text, encoding="utf-8")
    n_taps = len(cfg.get("taps", {}))
    n_keys = len([k for k in layers.get("caps", {}) if k not in ("title", "tap")])
    print(f"写入 {OUT}（caps {n_keys} 键 + taps {n_taps}）")


if __name__ == "__main__":
    main()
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

; --- Caps 层：修饰键单击 ---
#HotIf CapsLayer()

; left_command → 删后词 Opt+⌦
*LWin:: CapsModTap("LWin", (*) => Send "^{Delete}")

; left_control → 删前词 Opt+⌫
*LControl:: CapsModTap("LControl", (*) => Send "^{Backspace}")

; left_option → Cmd+Enter
*LAlt:: CapsModTap("LAlt", (*) => Send "^{Enter}")

; left_shift → Shift+Enter
*LShift:: CapsModTap("LShift", (*) => Send "+{Enter}")

; right_command → 删后词 Opt+⌦
*RWin:: CapsModTap("RWin", (*) => Send "^{Delete}")

; right_control → 删前词 Opt+⌫
*RControl:: CapsModTap("RControl", (*) => Send "^{Backspace}")

; right_option → Cmd+Enter
*RAlt:: CapsModTap("RAlt", (*) => Send "^{Enter}")

; right_shift → Shift+Enter
*RShift:: CapsModTap("RShift", (*) => Send "+{Enter}")

#HotIf

; --- Caps 第一层：导航 / 选中 / 鼠标 ---
#HotIf CapsLayer()

; 1 → /
1::
    SendText "/"

; 2 → \
2::
    SendText "\"

; a → 词级左 Opt+←
a::
    Send "^{Left}"

; b → 选中 ←
b::
    Send "+{Left}"

; c → 区域截图到剪贴板
c::
    Send "#+s"

; close_bracket → 下一级 Cmd+↓
]::
    Send "!{Down}"

; comma → 选中词 ←
,::
    Send "^+{Left}"

; d → 词级右 Opt+→
d::
    Send "^{Right}"

; e → 向前删除
e::
    Send "{Delete}"

; f → 鼠标左键
f::
    Click()

; g → 鼠标右键
g::
    Click("Right")

; grave_accent_and_tilde → 回车
SC029::
    Send "{Enter}"

; h → ←
h::
    Send "{Left}"

; i → 行尾 Cmd+→
i::
    Send "{End}"

; j → ↓
j::
    Send "{Down}"

; k → ↑
k::
    Send "{Up}"

; l → →
l::
    Send "{Right}"

; m → 选中 →
m::
    Send "+{Right}"

; n → 下翻页
n::
    Send "{PgDn}"

; open_bracket → 上一级 Cmd+↑
[::
    Send "!{Up}"

; period → 选中词 →
.::
    Send "^+{Right}"

; q → 向后删除
q::
    Send "{Backspace}"

; r → 滚轮上
r::
    Send "{WheelUp}"

; s → ↓
s::
    Send "{Down}"

; spacebar → 回车
Space::
    Send "{Enter}"

; u → 上翻页
u::
    Send "{PgUp}"

; v → 滚轮下
v::
    Send "{WheelDown}"

; w → ↑
w::
    Send "{Up}"

; x → →
x::
    Send "{Right}"

; y → 行首 Cmd+←
y::
    Send "{Home}"

; z → ←
z::
    Send "{Left}"

#HotIf
; --- end ---

; Caps Lock 增强
; 单击 CapsLock = Esc；按住 CapsLock + 以下键：
; HJKL/WS 方向, UN 翻页, YI 行首尾, [] 上一级下一级, AD 词跳, BM 字符选中, ,. 词选, ZX 左右, Space 回车, QE 删除, C 截图, FG 鼠标, RV 滚轮

#Requires AutoHotkey v2.0
SendMode "Input"

; 在远程桌面窗口中不启用本脚本
IsRemoteDesktop() {
    try
        return ProcessGetName(WinGetPID("A")) = "mstsc.exe"
    return false
}

SetCapsLockState "AlwaysOff"
#HotIf !IsRemoteDesktop()
CapsLock::Send "{Escape}"

; --- 第一大类 ---
#HotIf GetKeyState("CapsLock", "P") and !IsRemoteDesktop()

; --- 方向与跳跃 ---
w::Send "{Up}"
s::Send "{Down}"
h::Send "{Left}"
j::Send "{Down}"
k::Send "{Up}"
l::Send "{Right}"

; --- 翻页 / 行首尾（Mac 为 Cmd+左右，此处 Home/End） ---
u::Send "{PgUp}"
n::Send "{PgDn}"
y::Send "{Home}"
i::Send "{End}"

; --- 上一级 / 下一级（Alt + 上/下，对齐 Mac Cmd+Up/Down） ---
[::Send "!{Up}"
]::Send "!{Down}"

; --- 删除 ---
q::Send "{Backspace}"
e::Send "{Delete}"
1::Send "/"
2::Send "\"
SC029::Send "{Enter}"

; --- 词级跳跃 (Ctrl+Left/Right) ---
a::Send "^{Left}"
d::Send "^{Right}"

; --- 字符级选中 (Shift+Left/Right) ---
b::Send "+{Left}"
m::Send "+{Right}"

; --- 词级选中 (Ctrl+Shift+Left/Right) ---
,::Send "^+{Left}"
.::Send "^+{Right}"

; --- 回车 ---
Space::Send "{Enter}"

; --- 左 / 右 ---
z::Send "{Left}"
x::Send "{Right}"

; --- 区域截图至剪切板 (Win+Shift+S) ---
c::Send "#+s"

; --- 鼠标 ---
f::Send "{Click}"
g::Send "{Click right}"
r::Send "{WheelUp}"
v::Send "{WheelDown}"

#HotIf
; --- 第一大类结束 ---
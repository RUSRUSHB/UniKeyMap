#!/usr/bin/env python3
"""把 mapping.toml 生成到 ~/.config/karabiner/karabiner.json

用法：
    ./gen_karabiner.py            # 生成 + 校验
    ./gen_karabiner.py --dry-run  # 只打印，不落盘

设计要点：
  * 层用 Karabiner 的 variable（set_variable / variable_if）实现，
    不用 Hyper（四修饰键）——这样 Cmd 不被抢占，可以叠第二层，
    也不会因为 caps_lock 打开而失配。
  * 每个层的按键匹配都带 optional:["any"]，额外修饰键不会挡掉匹配。
  * GUI 里关掉的规则（enabled:false）在重新生成时会保留状态。
"""
import json
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import actions  # noqa: E402

HOME = Path.home()
TOML_PATH = Path(__file__).parent / "mapping.toml"
KARABINER = HOME / ".config/karabiner/karabiner.json"
CLI = "/Library/Application Support/org.pqrs/Karabiner-Elements/bin/karabiner_cli"


def layer_var(part):
    return f"{part}_layer"


def build_rules(cfg):
    base = cfg["base"]
    layers = cfg["layers"]
    rules = []

    # ---------- 1. 层主键 ----------
    base_rule = {
        "description": "Caps 基础：单击 Esc，按住进入 Caps 层",
        "manipulators": [{
            "type": "basic",
            "description": f"单击 {base['tap']}，按住进入 Caps 层",
            "from": {"key_code": base["key"], "modifiers": {"optional": ["any"]}},
            "to": [{"set_variable": {"name": layer_var("caps"), "value": 1}}],
            "to_after_key_up": [{"set_variable": {"name": layer_var("caps"), "value": 0}}],
            "to_if_alone": actions.macos(base["tap"]),
        }],
    }
    rules.append(base_rule)

    # ---------- 2. 更深一层的开关（按住 Cmd）----------
    needs_cmd = any("cmd" in name.split("+") for name in layers)
    if needs_cmd:
        # 层里声明了 tap = "..."，表示「按住上层键 + 单击本层修饰键」时的动作
        tap_output = None
        for name, layer in layers.items():
            if "cmd" in name.split("+") and layer.get("tap"):
                tap_output = actions.macos(layer["tap"])
        manipulators = []
        for key in ("left_command", "right_command"):
            m = {
                "type": "basic",
                "description": f"{key} → 进入第二层" + ("（单击则输出 tap 动作）" if tap_output else ""),
                "from": {"key_code": key, "modifiers": {"optional": ["any"]}},
                "to": [{"set_variable": {"name": layer_var("cmd"), "value": 1}}],
                "to_after_key_up": [{"set_variable": {"name": layer_var("cmd"), "value": 0}}],
                "conditions": [{"type": "variable_if", "name": layer_var("caps"), "value": 1}],
            }
            if tap_output:
                # 只有「按下后没有碰其他键」才触发，按下期间敲了字母则不触发
                m["to_if_alone"] = tap_output
            manipulators.append(m)
        rules.append({
            "description": "第二层开关：Caps 按住时再按住 Command",
            "manipulators": manipulators,
        })

    # ---------- 3. 修饰键单击（不动层的那些）----------
    taps = cfg.get("taps", {})
    if taps:
        manipulators = []
        for key, action in taps.items():
            if "command" in key and needs_cmd:
                sys.exit(f"[taps] 里不能放 {key}：Command 要负责开关第二层，"
                         f'请改用 [layers."caps+cmd"] 的 tap，或删掉 caps+cmd 层')
            manipulators.append({
                "type": "basic",
                "description": f"单击 {key} → {actions.desc(action)}（按住仍作修饰键）",
                "from": {"key_code": key, "modifiers": {"optional": ["any"]}},
                "to": [{"key_code": key}],
                "to_if_alone": actions.macos(action),
                "conditions": [{"type": "variable_if", "name": layer_var("caps"), "value": 1}],
            })
        rules.append({
            "description": "Caps 层：单击修饰键",
            "manipulators": manipulators,
        })

    # ---------- 4. 各层映射：越深的层越靠前 ----------
    depth = lambda name: len(name.split("+"))  # noqa: E731
    for name in sorted(layers, key=depth, reverse=True):
        layer = layers[name]
        title = layer.get("title", f"{name} 层")
        conditions = [{"type": "variable_if", "name": layer_var(p), "value": 1}
                      for p in name.split("+")]
        manipulators = []
        for key, action in layer.items():
            if key in ("title", "tap"):
                continue
            manipulators.append({
                "type": "basic",
                "description": f"{key} → {actions.desc(action)}",
                "from": {"key_code": key, "modifiers": {"optional": ["any"]}},
                "to": actions.macos(action),
                "conditions": conditions,
            })
        rules.append({"description": title, "manipulators": manipulators})

    # ---------- 5. 切换 Caps Lock ----------
    toggle = cfg.get("capslock_toggle", {})
    if toggle.get("enabled"):
        key = toggle["key"]
        mode = toggle.get("mode", "tap")
        if mode == "tap":
            # 单击 = 切 Caps Lock；按住再按别的键 = 仍是正常修饰键
            # Caps 层内右 Option 留给 [taps]（如 Cmd+Enter），此处仅在未进入 caps 层时生效
            manipulator = {
                "type": "basic",
                "description": f"单击 → 切换 Caps Lock（按住仍作修饰键）",
                "from": {"key_code": key, "modifiers": {"optional": ["any"]}},
                "to": [{"key_code": key}],
                "to_if_alone": [{"key_code": "caps_lock",
                                 "hold_down_milliseconds": cfg["capslock_toggle"].get("hold_ms", 200)}],
                "conditions": [{"type": "variable_if", "name": layer_var("caps"), "value": 0}],
            }
        else:
            manipulator = {
                "type": "basic",
                "description": "直接切换 Caps Lock（不再作为修饰键）",
                "from": {"key_code": key, "modifiers": {"optional": ["any"]}},
                "to": [{"key_code": "caps_lock"}],
            }
        rules.append({
            "description": f"{key} → 切换 Caps Lock",
            "manipulators": [manipulator],
        })

    return rules


def carry_over_enabled(rules, old_rules):
    """GUI 里被关掉的规则，重新生成后保持关闭。"""
    off = {r.get("description") for r in old_rules if r.get("enabled") is False}
    for rule in rules:
        if rule["description"] in off:
            rule["enabled"] = False


def main():
    dry = "--dry-run" in sys.argv

    cfg = tomllib.loads(TOML_PATH.read_text(encoding="utf-8"))
    data = json.loads(KARABINER.read_text(encoding="utf-8"))

    profile = next(p for p in data["profiles"] if p.get("selected"))
    if cfg["meta"]["profile"] != profile["name"]:
        sys.exit(f"profile 不匹配：{cfg['meta']['profile']} vs {profile['name']}")

    old_rules = profile["complex_modifications"]["rules"]
    rules = build_rules(cfg)
    carry_over_enabled(rules, old_rules)

    total = sum(len(r["manipulators"]) for r in rules)
    for r in rules:
        mark = "  (off)" if r.get("enabled") is False else ""
        print(f'{len(r["manipulators"]):2d}  {r["description"]}{mark}')
    print(f"合计 {total} 个 manipulator，{len(rules)} 条规则")

    if dry:
        print("\n--dry-run：未写入")
        return

    profile["complex_modifications"]["rules"] = rules
    tmp = KARABINER.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
    tmp.chmod(0o600)  # Karabiner 自己写的时候就是 600，保持一致
    tmp.replace(KARABINER)

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as f:
        json.dump({"title": "lint", "rules": rules}, f, ensure_ascii=False)
        lint_path = f.name
    res = subprocess.run([CLI, "--lint-complex-modifications", lint_path], capture_output=True, text=True)
    print(res.stdout.strip() or res.stderr.strip())
    sys.exit(res.returncode)


if __name__ == "__main__":
    main()

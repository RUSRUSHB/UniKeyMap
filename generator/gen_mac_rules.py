#!/usr/bin/env python3
"""mapping.toml → Mac/unikeymap.json（Karabiner 预置规则格式）"""
import json
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import gen_karabiner  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
TOML = Path(__file__).parent / "mapping.toml"
OUT = ROOT / "Mac" / "unikeymap.json"


def main() -> None:
    cfg = tomllib.loads(TOML.read_text(encoding="utf-8"))
    rules = gen_karabiner.build_rules(cfg)
    payload = {"title": "UniKeyMap macOS（变量层版）", "rules": rules}
    OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    total = sum(len(r["manipulators"]) for r in rules)
    print(f"写入 {OUT}：{len(rules)} 条 rule / {total} 个 manipulator")


if __name__ == "__main__":
    main()
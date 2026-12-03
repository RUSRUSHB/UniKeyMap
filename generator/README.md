# 键盘映射生成器

与 `~/Work/kbd-layers` 同源的 `mapping.toml` + `actions.py`；改语义后在本目录生成各平台产物。

```bash
./gen_mac_rules.py    # → ../Mac/unikeymap.json
./gen_ahk.py          # → ../Windows/capslock_enhance.ahk
```

日常编辑在 `~/Work/kbd-layers` 时，用那边的 `export.py` 刷新 `../wip/kbd-layers/`，再把 `mapping.toml`、`actions.py`、`gen_karabiner.py` 同步到此目录。

`wip/kbd-layers/BRIEF.md` 是架构说明与已知限制。
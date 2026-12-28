#!/usr/bin/env python3
"""Static checks for consistency among the pin map, layouts and VIA definition."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOARD = ROOT / "keyboards" / "kf8ejm_usb_key"
keyboard = json.loads((BOARD / "keyboard.json").read_text())
via = json.loads((ROOT / "via" / "kf8ejm_usb_key.json").read_text())
pins = keyboard["matrix_pins"]["direct"]
assert keyboard["processor"] == "atmega32u4"
assert keyboard["bootloader"] == "caterina"
assert pins == [["D1", "D0", "D4"]]
assert len(set(pins[0])) == 3
assert keyboard["usb"]["polling_interval"] == 1
assert keyboard["build"]["debounce_type"] == "sym_eager_pk"
assert keyboard["bootmagic"]["matrix"] == [0, 2]
positions = [key["matrix"] for key in keyboard["layouts"]["LAYOUT"]["layout"]]
assert positions == [[0, 0], [0, 1], [0, 2]]
assert via["matrix"] == {"rows": len(pins), "cols": len(pins[0])}
assert via["vendorId"] == keyboard["usb"]["vid"]
assert via["productId"] == keyboard["usb"]["pid"]
assert via["layouts"]["keymap"] == [[",".join(map(str, p)) for p in positions]]
expected = {
    "default": ("KC_LCTL", "KC_RCTL", "KC_Z"),
    "via": ("KC_LCTL", "KC_RCTL", "KC_Z"),
    "brackets": ("KC_LBRC", "KC_RBRC", "KC_Z"),
}
for name, keycodes in expected.items():
    source = (BOARD / "keymaps" / name / "keymap.c").read_text()
    match = re.search(r"LAYOUT\(([^)]*)\)", source)
    assert match and tuple(k.strip() for k in match.group(1).split(",")) == keycodes, name
assert "VIA_ENABLE = yes" in (BOARD / "keymaps/via/rules.mk").read_text()
assert "#define DYNAMIC_KEYMAP_LAYER_COUNT 1" in (BOARD / "keymaps/via/config.h").read_text()
print("All pin, layout, keymap and VIA consistency checks passed.")

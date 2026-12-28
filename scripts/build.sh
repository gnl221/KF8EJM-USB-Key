#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-2.0-or-later
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
qmk_dir="${QMK_FIRMWARE_DIR:-$root/../qmk_firmware}"
target=kf8ejm_usb_key
profile="${1:-all}"
expected="$(cat "$root/QMK_VERSION")"

case "$profile" in
    all) profiles=(default via brackets) ;;
    default|via|brackets) profiles=("$profile") ;;
    *) echo "Usage: bash scripts/build.sh [all|default|via|brackets]" >&2; exit 2 ;;
esac

if [[ ! -f "$qmk_dir/Makefile" || ! -d "$qmk_dir/keyboards" ]]; then
    echo "QMK checkout not found: $qmk_dir. See README.md." >&2
    exit 1
fi
qmk_dir="$(cd "$qmk_dir" && pwd)"
actual="$(git -C "$qmk_dir" describe --tags --exact-match HEAD 2>/dev/null || true)"
if [[ "$actual" != "$expected" ]]; then
    echo "Expected QMK tag $expected, got ${actual:-untagged HEAD}. See README.md." >&2
    exit 1
fi
# The named keyboard directory is a generated copy; the source of truth is this repo.
mkdir -p "$qmk_dir/keyboards/$target" "$root/dist"
cp -a "$root/keyboards/$target/." "$qmk_dir/keyboards/$target/"
for keymap in "${profiles[@]}"; do
    firmware="${target}_${keymap}.hex"
    rm -f "$root/dist/$firmware" "$qmk_dir/$firmware"
    (cd "$qmk_dir" && qmk compile -kb "$target" -km "$keymap")
    test -s "$qmk_dir/$firmware"
    cp "$qmk_dir/$firmware" "$root/dist/$firmware"
done
echo "Firmware in $root/dist/"

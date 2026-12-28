// SPDX-License-Identifier: GPL-2.0-or-later
#include QMK_KEYBOARD_H

// Optional bracket keys for compatible CW programs.
const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    [0] = LAYOUT(KC_LBRC, KC_RBRC, KC_Z)
};

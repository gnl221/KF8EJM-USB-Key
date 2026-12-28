# KF8EJM USB Key

Three independent switch inputs on an Arduino Micro (ATmega32U4, 16 MHz),
running QMK with the Caterina bootloader. Inputs are TRS tip (dit), TRS ring
(dah), and a passive Grove auxiliary switch.

* Keyboard maintainer: KF8EJM
* Hardware supported: Arduino Micro, 5 V / 16 MHz
* Hardware availability: handwired

Make example (from the QMK firmware root after installing this keyboard):

    make kf8ejm_usb_key:default

Flashing example:

    make kf8ejm_usb_key:default:avrdude

See the project README and docs for wiring, VIA, and safe testing.

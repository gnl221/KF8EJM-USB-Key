# Wiring and hardware

## Parts

- Arduino Micro (5 V / 16 MHz, ATmega32U4, USB cable).
- 3.5 mm female TRS stereo jack (panel-mount or PCB breakout).
- Grove 4-pin socket and cable.
- Optional normally-open dry-contact switch: straight key, footswitch, arcade
  switch, remote momentary button, etc.
- Optional enclosure, perfboard, strain relief, external reset button.
- Optional 3 × 1 kΩ series resistors and 3 × 10 kΩ pull-ups for cable/RF
  immunity. The firmware uses internal pull-ups, so neither is required for
  basic operation.

## Circuit

```text
  CW paddle / TRS female jack         Arduino Micro (USB to PC)
  ┌──────────────────────────┐       ┌───────────────────────┐
  │ TIP   ──────────────────────────│ D2  (PD1 / QMK D1)    │
  │ RING  ──────────────────────────│ D3  (PD0 / QMK D0)    │
  │ SLEEVE ─────────────────────────│ GND                   │
  └──────────────────────────┘       │                       │
                                     │                       │
  GROVE female / 4-pin port          │                       │
  ┌──────────────────────────┐       │                       │
  │ 1 SIG1 ─────────────────────────│ D4  (PD4 / QMK D4)    │
  │ 2 SIG2    NC             │       │                       │
  │ 3 VCC     NC             │       │                       │
  │ 4 GND  ─────────────────────────│ GND                   │
  └──────────────────────────┘       └───────────────────────┘

  Paddle contacts: TIP ────o/ o──── SLEEVE (dit)
                   RING ───o/ o──── SLEEVE (dah)
  Aux switch:     SIG1 ────o/ o──── GND
```

QMK sets each input as a pulled-up input; a closure pulls it low. There are
no scan-matrix diodes required because each contact has its own GPIO, including the
confirmed passive auxiliary switch. A diode is not necessary for a standalone
dry-contact GPIO input. Both
paddles can be held independently or simultaneously.

For longer cables or RFI, try a 10 kΩ resistor from the board side of each
signal to the Micro's regulated 5 V, and a 1 kΩ resistor in series between
each signal pin and its connector contact. The common remains directly
grounded. These are optional starting points, not a certified ESD/RF
protection design. A ferrite on the cable and enclosure/grounding adjustments
may help in an amateur-radio station. Do not add large capacitors without
testing the edge timing.

## Jack wiring

The tip/ring/sleeve arrangement is an assumption for this adapter, not a
guarantee about every CW paddle cable. With the paddle disconnected from all
equipment, use a continuity meter to determine the common and the two
normally-open contacts. Some jack sockets have extra switched terminals;
identify the actual contacts with a plugged-in TRS cable. If the paddles
are reversed, swap tip/ring wires or exchange the two keycodes using VIA.

## Grove auxiliary

The connection is physical Grove only: pin 1 SIG1, pin 4 GND. Pins 2 SIG2
and 3 VCC are deliberately unwired. Verify the connector's numbering rather
than relying on its viewing orientation or wire colors. The switch simply
shorts SIG1 to GND when pressed. Do not use a powered active-high Grove
Button module or attach a device that outputs voltage to this port; a
different circuit and firmware polarity would be needed.

## Assembly and checks

1. Disconnect USB before assembling. Check the Micro's silkscreen; its
   Arduino pin labels are different from the MCU port labels in QMK.
2. Wire the three inputs plus common ground(s).
3. Confirm no unintended shorts to USB 5 V/GND. With the paddle and aux
   connected but unpowered, verify only the intended contact closes.
4. Plug in USB; verify each input with the test plan. Leave inputs open
   at startup unless deliberately invoking Bootmagic from the auxiliary.
5. Mount the hardware, keep reset accessible, and label the connectors.

Only use passive, isolated mechanical contacts. Do not connect the adapter's
TRS jack to a radio's KEY/PTT or audio jack or an amplified output. Do not
parallel this adapter with a radio key input. TRS plug insertion/removal can
briefly short contacts and produce key events; connect before opening a game
or enabling radio keying.

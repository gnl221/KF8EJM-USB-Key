# Validation and application setup

## Current verification status

- Static pin map / layout / VIA consistency checks: passed.
- Bash build script syntax: passed.
- AVR compilation: passed for default, VIA and brackets in [GitHub Actions
  build #1](https://github.com/gnl221/KF8EJM-USB-Key/actions/runs/52306206566)
  (source commit `9ea5829`).
- Flash usage: default/brackets 13,216 of 28,672 bytes (46%); VIA
  16,360 of 28,672 bytes (57%).
- Firmware HEX artifact: uploaded successfully in the linked run.
- Physical USB and application tests: not yet run.

A successful GitHub Actions run verifies the three builds, not real switches,
VIA connectivity or app compatibility. Record hardware and software versions
when you test.

## USB input tests

On Linux, install and run `evtest`:

```bash
sudo apt install evtest
sudo evtest
```

Select the KF8EJM USB Key keyboard event device. On Windows, a keyboard-event
viewer that distinguishes left/right Ctrl and press/release is useful.

| Test | Expected |
|---|---|
| All contacts open | No unexpected key events |
| Tap tip | KEY_LEFTCTRL press (1) then release (0) |
| Tap ring | KEY_RIGHTCTRL press (1) then release (0) |
| Tap aux | KEY_Z press (1) then release (0) |
| Hold tip | Press once, remain held, then release; OS may show repeats (2) |
| Squeeze both paddles | Both keys down at the same time |
| Release only one | Only that input goes up; other remains held |
| Repeat rapid alternation | No phantom presses, missed normal-speed events, or stuck keys |
| Press aux while both paddles held | Third key independently works |
| Reconnect (all switches open) | Normal keyboard operation resumes |
| VIA remap and reconnect | Chosen mapping persists |
| Bootmagic restore | VIA profile resets to Left Ctrl, Right Ctrl and Z defaults |
| Brackets profile | KEY_LEFTBRACE and KEY_RIGHTBRACE instead of Ctrl |

Do a real-speed CW practice session before increasing/decreasing the
debounce. The firmware is meant to preserve switch edge timing, not synthesize
a character or wait for a tap/hold threshold.

## MORSE

Select the game's iambic/dual-paddle mode. MORSE supports the same Left Ctrl
and Right Ctrl mapping used by POTACAT, so the default and VIA profiles are
configured that way. Check the in-game input settings for your version;
application behavior has not been physically tested with this adapter yet. Test a squeeze as
well as individual dit/dah presses. Map aux to Z or another game action.

## POTACAT / VBand

POTACAT's documented keyboard paddle interface uses the VBand/Vail style
left/right Ctrl keys. Use the `default` or `via` profile with their factory
Left Ctrl and Right Ctrl mappings. Avoid pressing the Z auxiliary while Ctrl is held
unless the application specifically expects Ctrl+Z (it is an Undo shortcut
in many applications).

POTACAT's CW Keyer settings allow selection of paddle input, iambic mode,
speed and sidetone. Consult the [official CW keyer
documentation](https://docs.potacat.com/cw-keyer.html) for your installed
version. Test first without enabling transmission on a connected radio.
The USB adapter sends keyboard events, not native serial DTR or WinKeyer
messages, and does not itself implement a radio control protocol.

[VBand](https://cloud9.hamradio.solutions/vband/) documents bracket keys and
left/right Ctrl as alternatives; select paddle mode and test both contacts.

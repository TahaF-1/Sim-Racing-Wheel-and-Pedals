# Pedal firmware

CircuitPython code for a Raspberry Pi Pico H. It reads three pedals and shows up on the PC as a USB joystick.

| Pedal | Sensor | Joystick axis |
|---|---|---|
| Gas | Hall-effect | X |
| Clutch | Hall-effect | Z |
| Brake | Load cell through an HX711 amplifier | Rz |

Each axis is sent as a value from 0 to 255.

## Pins

| Signal | Pico pin |
|---|---|
| Gas sensor output | GP27 |
| Clutch sensor output | GP26 |
| HX711 DAT | GP5 |
| HX711 CLK | GP4 |

## Install

1. Install [CircuitPython](https://circuitpython.org/) on the Pico.
2. Copy `boot.py` and `code.py` to the top level of the `CIRCUITPY` drive. No extra libraries are needed.
3. Unplug the Pico and plug it back in. `boot.py` only runs on a restart, and it sets up the joystick.

## Startup

The pedals calibrate every time they power on.

1. Keep your foot off the brake while it zeroes the load cell.
2. For the next 10 seconds, push the gas and clutch through their full travel.

If the gas or clutch barely moves in that window, the code falls back to saved values.

## How it works

- **Brake:** the load cell measures how hard the pedal is pushed. The code subtracts the zero reading, ignores the first 100,000 counts, and reaches full brake at 1,400,000.
- **Gas and clutch:** each reading is the average of 16 samples. A 3% deadzone keeps a released pedal at zero.
- **Direction:** the gas sensor reads highest when released and the clutch reads lowest, so the gas range is flipped in code.

## Tuning

These are at the top of `code.py`.

| Setting | Change it when |
|---|---|
| `BRAKE_MAX` | Full brake needs too much or too little force |
| `BRAKE_DEADZONE` | Resting a foot on the brake registers as braking |
| `PEDAL_DEADZONE` | Gas or clutch does not return to zero |

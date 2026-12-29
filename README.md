# Direct Drive Sim Rig

A force feedback steering wheel and three-pedal set for sim racing, built around a hoverboard motor for about $400 CAD in parts. The wheel is direct drive, so the motor turns the steering wheel with no belt or gears between them.

![Back of the wheel showing the motor mount, encoder gears and ODESC controller](media/wheel-back.jpg)

**Status:** working, built May to August 2026
**Used with:** F1 24 and Assetto Corsa

## Features

- Direct drive force feedback from a hoverboard motor
- 12 front buttons and paddle shifters
- Load cell brake that responds to how hard the pedal is pushed
- Hall-effect gas and clutch
- 3D-printed wheel, mounts and pedals

## How it works

```mermaid
flowchart LR
    PC[Gaming PC] <-->|USB| ODESC[ODESC V4.2 running FFBeast]
    ODESC -->|drives| Motor[Hoverboard motor]
    Motor --- Wheel[Steering wheel]
    Motor -->|printed gears| Encoder[Encoder]
    Encoder --> ODESC
    Buttons[Wheel buttons] --> Pico1[Raspberry Pi Pico H]
    Pico1 -->|USB| PC
    Hall[Gas and clutch: Hall-effect sensors] --> Pico2[Raspberry Pi Pico H]
    Load[Brake: load cell and HX711] --> Pico2
    Pico2 -->|USB| PC
```

### Wheel

The game sends force feedback to the ODESC, which drives the motor. An encoder tells the controller where the wheel is pointing. A separate Pico handles the buttons.

For the paddle shifters I compared two micro switches, the Omron D2F-01F and the V-153-1C25, because I wanted a deeper click.

| Test build with the switches exposed | Finished front |
|---|---|
| ![Wheel during the build with switches exposed](media/wheel-in-progress.jpg) | ![Finished wheel front](media/wheel-front.jpg) |

### Pedals

One Pico reads all three pedals and appears on the PC as a USB joystick. The brake zeroes itself at startup, and the gas and clutch learn their travel range each time the pedals power on. The code is in [`firmware/pedals`](firmware/pedals).

| CAD | Built |
|---|---|
| ![Pedal CAD](media/pedals-cad.png) | ![Finished pedals](media/pedals.jpg) |

## Repository

| Folder | Contents |
|---|---|
| [`firmware/pedals`](firmware/pedals) | Pedal code, pin list and calibration steps |
| [`firmware/wheel`](firmware/wheel) | FFBeast setup notes |
| [`cad`](cad) | 3MF print file |
| [`docs/parts.md`](docs/parts.md) | Parts list with prices and links |

## Build your own

1. Order the parts in [docs/parts.md](docs/parts.md) and print the parts from the 3MF file in [`cad`](cad).
2. Wire the motor, encoder and ODESC using the [FFBeast documentation](https://ffbeast.github.io/docs/en/wheel.html).
3. Follow the [wheel setup](firmware/wheel) and [pedal setup](firmware/pedals).

**Safety:** a direct drive motor can turn the wheel hard and without warning. Use a low power limit for the first test and keep your hands clear of the spokes. Have a quick way to cut power.

## Next

Lap time analysis software that shows where a driver loses time on track. Not started yet.

## Credits and licence

The motor control firmware is [FFBeast](https://ffbeast.github.io/), made by its own developers, and it has its own terms. The rest of this repository is my work:

- **Code and documentation:** [MIT Licence](LICENSE)
- **CAD designs:** [CC BY-NC-SA 4.0](cad/LICENSE.md). You can print and modify them for personal use with credit, but you cannot sell them.

Taha Faisal, Mechatronics Engineering student, University of Alberta

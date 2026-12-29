# Wheel firmware

The ODESC V4.2 runs [FFBeast](https://ffbeast.github.io/docs/en/wheel.html), with settings left mostly at their defaults. The firmware is not copied here. Download it from the [FFBeast site](https://ffbeast.github.io/docs/en/downloads_wheel.html).

## Setup

1. Flash the HEX file from the `ffbeast-hex` folder of the download.
2. Reboot the controller and open `ffbeast-hardware-settings-ui.exe`.
3. Set the pole pairs and encoder CPR to match your motor and encoder. The FFBeast guide lists 15 pole pairs for a hoverboard motor.
4. Start with a low power limit, then check the steering direction with JoyTester and the force direction with ForceTest.

The [FFBeast software guide](https://ffbeast.github.io/docs/en/wheel_software.html) covers every setting.

## Braking resistor

Spinning the wheel fast makes the motor generate power, which raises the supply voltage and can shut the power supply off. The resistor on the controller burns off that energy. The guide suggests a braking limit of about 5 to 10 to start, raised slowly until the supply stays on.

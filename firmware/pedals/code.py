import board
import analogio
import digitalio
import usb_hid
import time

# ---------- Settings ----------
BRAKE_MAX      = 1400000   # raw counts for 100% brake
BRAKE_DEADZONE = 100000    # raw counts ignored (about 7%), raise if resting your foot registers
PEDAL_DEADZONE = 0.03      # 3% deadzone at rest for gas and clutch
SAMPLES        = 16

# ---------- Pins ----------
gas_in    = analogio.AnalogIn(board.GP27)
clutch_in = analogio.AnalogIn(board.GP26)

DAT = digitalio.DigitalInOut(board.GP5)
DAT.direction = digitalio.Direction.INPUT
DAT.pull = digitalio.Pull.UP

CLK = digitalio.DigitalInOut(board.GP4)
CLK.direction = digitalio.Direction.OUTPUT
CLK.value = False


def read_hx711():
    timeout = time.monotonic() + 1.0
    while DAT.value:
        if time.monotonic() > timeout:
            return None
    count = 0
    for _ in range(24):
        CLK.value = True
        count = count << 1
        CLK.value = False
        if DAT.value:
            count += 1
    CLK.value = True
    CLK.value = False
    if count & 0x800000:
        count -= 0x1000000
    return count


def map_value(val, in_min, in_max, out_min, out_max):
    if in_min == in_max:
        return out_min
    val = max(min(in_min, in_max), min(max(in_min, in_max), val))
    return int((val - in_min) * (out_max - out_min) / (in_max - in_min) + out_min)


def read_avg(pin, samples):
    total = 0
    for _ in range(samples):
        total += pin.value
    return total // samples


# ---------- Brake tare (keep foot OFF the brake) ----------
print("Taring brake... keep your foot off")
for _ in range(10):        # skip the first unstable readings
    read_hx711()

readings = []
while len(readings) < 16:  # waits here if the load cell is disconnected
    val = read_hx711()
    if val is not None:
        readings.append(val)
tare_offset = sum(readings) // len(readings)
print("Tare offset:", tare_offset)

# ---------- Gas and clutch calibration ----------
print("Auto-calibrating: move gas and clutch through full range...")
GAS_MIN    = 65535
GAS_MAX    = 0
CLUTCH_MIN = 65535
CLUTCH_MAX = 0

start = time.monotonic()
while time.monotonic() - start < 10:
    g = gas_in.value
    c = clutch_in.value
    if g < GAS_MIN:
        GAS_MIN = g
    if g > GAS_MAX:
        GAS_MAX = g
    if c < CLUTCH_MIN:
        CLUTCH_MIN = c
    if c > CLUTCH_MAX:
        CLUTCH_MAX = c
    time.sleep(0.01)

if GAS_MAX - GAS_MIN < 1000:
    print("Gas calibration failed, using defaults")
    GAS_MIN = 17556
    GAS_MAX = 28358

if CLUTCH_MAX - CLUTCH_MIN < 1000:
    print("Clutch calibration failed, using defaults")
    CLUTCH_MIN = 36392
    CLUTCH_MAX = 46619

print("Gas min:", GAS_MIN, "max:", GAS_MAX)
print("Clutch min:", CLUTCH_MIN, "max:", CLUTCH_MAX)

# Small deadzone at the released end (gas rests at MAX, clutch rests at MIN)
GAS_MAX    -= int((GAS_MAX - GAS_MIN) * PEDAL_DEADZONE)
CLUTCH_MIN += int((CLUTCH_MAX - CLUTCH_MIN) * PEDAL_DEADZONE)

# ---------- USB ----------
gamepad = usb_hid.devices[0]


def send_report(x, y, z):
    x = max(0, min(255, x))
    y = max(0, min(255, y))
    z = max(0, min(255, z))
    gamepad.send_report(bytes([x & 0xFF, y & 0xFF, z & 0xFF]))


brake_value = 0
print("Running.")

while True:
    gas    = map_value(read_avg(gas_in,    SAMPLES), GAS_MAX,    GAS_MIN,    0, 255)
    clutch = map_value(read_avg(clutch_in, SAMPLES), CLUTCH_MIN, CLUTCH_MAX, 0, 255)

    raw = read_hx711()
    if raw is not None:
        offset = -(raw - tare_offset)
        if offset < BRAKE_DEADZONE:
            brake_value = 0
        else:
            brake_value = map_value(offset, BRAKE_DEADZONE, BRAKE_MAX, 0, 255)

    send_report(gas, clutch, brake_value)
    time.sleep(0.01)

import usb_hid

GAMEPAD_REPORT_DESCRIPTOR = bytes([
    0x05, 0x01,        # Usage Page (Generic Desktop)
    0x09, 0x04,        # Usage (Joystick)
    0xA1, 0x01,        # Collection (Application)
    0x09, 0x30,        # X - Gas
    0x09, 0x32,        # Z - Clutch
    0x09, 0x35,        # Rz - Brake
    0x15, 0x00,        # Logical Minimum (0)
    0x26, 0xFF, 0x00,  # Logical Maximum (255)
    0x75, 0x08,        # Report Size (8 bits)
    0x95, 0x03,        # Report Count (3 axes)
    0x81, 0x02,        # Input (Data, Variable, Absolute)
    0xC0               # End Collection
])

gamepad = usb_hid.Device(
    report_descriptor=GAMEPAD_REPORT_DESCRIPTOR,
    usage_page=0x01,
    usage=0x04,
    report_ids=(0,),
    in_report_lengths=(3,),
    out_report_lengths=(0,),
)

usb_hid.enable((gamepad,))

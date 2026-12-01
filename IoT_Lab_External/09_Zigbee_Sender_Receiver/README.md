# Program 9 - Zigbee Sender and Receiver

**Aim:** Send a text message from one Raspberry Pi to another over Zigbee modules.

Run `zigbee_sender.py` on the Pi with the transmitting module and `zigbee_receiver.py` on the other Pi with the receiving module.

## Connections (on each Pi)
| Zigbee module pin | Raspberry Pi |
|---|---|
| VCC | 3.3V or 5V (check your module) |
| GND | GND |
| TX | Pi RXD (GPIO15, pin 10) |
| RX | Pi TXD (GPIO14, pin 8) |

TX and RX are crossed. Enable the hardware serial port first:
`sudo raspi-config` -> Interface Options -> Serial Port -> login shell: **No**, serial hardware: **Yes**.
Confirm `/dev/serial0` is the right port on your Pi.

## Run
Receiver first (on Pi 2): `python3 zigbee_receiver.py`
Then sender (on Pi 1): `python3 zigbee_sender.py`

# Program 13 - OLED Display (SSD1306, 128x64, I2C)

**Aim:** Display "Hello" and "OLED Display" on the OLED screen.

## Connections (I2C)
| OLED pin | Raspberry Pi |
|---|---|
| VCC | 3.3V (pin 1) |
| GND | GND (pin 6) |
| SDA | GPIO2 / SDA (pin 3) |
| SCL | GPIO3 / SCL (pin 5) |

Enable I2C: `sudo raspi-config` -> Interface Options -> I2C -> Enable.
Install libraries: `pip3 install adafruit-circuitpython-ssd1306 pillow`

## Run
```
python3 oled_display.py
```

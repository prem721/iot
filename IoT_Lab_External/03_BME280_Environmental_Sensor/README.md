# Program 3 - BME280 Environmental Sensor

**Aim:** Read temperature, pressure and humidity every second.

## Connections (I2C)
| BME280 pin | Raspberry Pi |
|---|---|
| VCC / VIN | 3.3V (pin 1) |
| GND | GND (pin 6) |
| SDA | GPIO2 / SDA (pin 3) |
| SCL | GPIO3 / SCL (pin 5) |

Enable I2C first: `sudo raspi-config` -> Interface Options -> I2C -> Enable.
Check it is detected with `i2cdetect -y 1` (usually address 0x76 or 0x77).

## Run
```
python3 bme280_read.py
```
Update the library path to where `BME280lib.py` is on your Pi.

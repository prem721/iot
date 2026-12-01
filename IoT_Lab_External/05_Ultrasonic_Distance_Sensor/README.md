# Program 5 - Ultrasonic Distance Sensor (HC-SR04)

**Aim:** Measure distance in cm. Uses BOARD (physical) pin numbering.

## Connections
| Sensor pin | Raspberry Pi |
|---|---|
| VCC | 5V (physical pin 2) |
| GND | GND (physical pin 6) |
| TRIG | Physical pin 16 |
| ECHO | Physical pin 18 (through a voltage divider) |

**Voltage divider for ECHO:** the ECHO output is 5V but Pi GPIO is 3.3V only.
Use ECHO -> 1k ohm -> Pi pin 18, and Pi pin 18 -> 2k ohm -> GND.

## Run
```
python3 ultrasonic.py
```

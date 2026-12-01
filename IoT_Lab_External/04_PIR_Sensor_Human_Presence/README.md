# Program 4 - PIR Sensor (Human Presence)

**Aim:** Detect whether a person is present using a PIR motion sensor.

## Connections
| Component | Connected to |
|---|---|
| MCP23017 | Raspberry Pi I2C bus 1 (SDA = pin 3, SCL = pin 5, 3.3V, GND) |
| PIR sensor OUT | MCP23017 pin 0 (GPA0) |
| PIR sensor VCC | 5V (check your module's rating) |
| PIR sensor GND | GND |

The PIR output reads 1 when motion is detected. Allow about a minute for the sensor to warm up.

## Run
```
python3 pir_sensor.py
```

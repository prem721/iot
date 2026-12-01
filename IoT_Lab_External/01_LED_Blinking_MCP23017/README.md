# Program 1 - LED Blinking using MCP23017

**Aim:** Blink 3 LEDs using the MCP23017 I/O expander (I2C address 0x20).

## Connections
| Component | Connected to |
|---|---|
| MCP23017 | Raspberry Pi I2C bus 1 (SDA = pin 3, SCL = pin 5, 3.3V, GND) |
| LED 1 | MCP23017 pin 0 (GPA0) |
| LED 2 | MCP23017 pin 4 (GPA4) |
| LED 3 | MCP23017 pin 8 (GPB0) |

If you use the ETS IoT kit board, these are already wired on the board - just confirm the pin numbers.

## Run
```
python3 led_blink.py
```
Check the library path at the top of the file matches your Pi.

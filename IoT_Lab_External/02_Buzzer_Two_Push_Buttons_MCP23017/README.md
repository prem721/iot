# Program 2 - Buzzer with Two Push Buttons (MCP23017)

**Aim:** Button 1 turns the buzzer ON, button 2 turns it OFF.

## Connections
| Component | Connected to |
|---|---|
| MCP23017 | Raspberry Pi I2C bus 1 (SDA = pin 3, SCL = pin 5, 3.3V, GND) |
| Push button 1 | MCP23017 pin 9 (GPB1), other leg to GND (internal pull-up enabled) |
| Push button 2 | MCP23017 pin 10 (GPB2), other leg to GND (internal pull-up enabled) |
| Buzzer | MCP23017 pin 4 (GPA4) |

Buttons read 0 when pressed (active low).

## Run
```
python3 buzzer_buttons.py
```

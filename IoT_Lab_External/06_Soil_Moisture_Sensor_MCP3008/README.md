# Program 6 - Soil Moisture Sensor (MCP3008 ADC)

**Aim:** Read soil moisture through the MCP3008 analog-to-digital converter over SPI.

## Connections
| Component | Connected to |
|---|---|
| Soil sensor analog output (AO) | MCP3008 CH0 |
| Soil sensor VCC / GND | 3.3V / GND |
| MCP3008 VDD, VREF | 3.3V |
| MCP3008 AGND, DGND | GND |
| MCP3008 CLK | SPI0 SCLK (pin 23) |
| MCP3008 DOUT | SPI0 MISO (pin 21) |
| MCP3008 DIN | SPI0 MOSI (pin 19) |
| MCP3008 CS | SPI0 CE0 (pin 24) |

Enable SPI first: `sudo raspi-config` -> Interface Options -> SPI -> Enable.

## Run
```
python3 soil_moisture.py
```

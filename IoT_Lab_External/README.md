# IoT Lab External - Raspberry Pi Python Programs

Programs 1-7 and 9-13 (Program 8 omitted). Each program has its own folder with the code and a README.

## Folder list
| Folder | Program | Extra hardware |
|---|---|---|
| 01_LED_Blinking_MCP23017 | LED blinking | MCP23017, 3 LEDs |
| 02_Buzzer_Two_Push_Buttons_MCP23017 | Buzzer + 2 buttons | MCP23017, buzzer, 2 push buttons |
| 03_BME280_Environmental_Sensor | Temp / pressure / humidity | BME280 |
| 04_PIR_Sensor_Human_Presence | Human presence | MCP23017, PIR sensor |
| 05_Ultrasonic_Distance_Sensor | Distance | HC-SR04 + 1k/2k resistors |
| 06_Soil_Moisture_Sensor_MCP3008 | Soil moisture | Soil sensor, MCP3008 |
| 07_Servo_Motor | Servo sweep | Servo motor |
| 09_Zigbee_Sender_Receiver | Zigbee messaging | 2 Zigbee modules, 2 Pis |
| 10_Bluetooth_Server_Client | Bluetooth messaging | 2 Bluetooth-capable devices |
| 11_MQTT_Publisher_Subscriber | MQTT | Internet only |
| 12_BME280_ThingSpeak_Upload | Cloud upload | BME280, internet |
| 13_OLED_Display_SSD1306 | OLED text | SSD1306 OLED |

## Before the exam - setup checklist
- Enable I2C, SPI and Serial: `sudo raspi-config` -> Interface Options
- Update library paths, Bluetooth MAC address, serial port and ThingSpeak Write API Key in the code
- Zigbee sender and receiver run on **separate** devices, each with its own Zigbee module

## Raspberry Pi pin reference (physical pin numbers)
| Pin | Function | Pin | Function |
|---|---|---|---|
| 1 | 3.3V | 2 | 5V |
| 3 | SDA (I2C) | 4 | 5V |
| 5 | SCL (I2C) | 6 | GND |
| 8 | TXD (UART) | 10 | RXD (UART) |
| 16 | Ultrasonic TRIG | 18 | Ultrasonic ECHO |
| 19 | MOSI (SPI) | 21 | MISO (SPI) |
| 22 | Servo signal | 23 | SCLK (SPI) |
| 24 | CE0 (SPI) | | |

## Connections summary

### I2C devices (share the same SDA / SCL lines)
| Device | VCC | GND | SDA | SCL |
|---|---|---|---|---|
| MCP23017 (address 0x20) | 3.3V | GND | Pin 3 | Pin 5 |
| BME280 | 3.3V | GND | Pin 3 | Pin 5 |
| SSD1306 OLED | 3.3V | GND | Pin 3 | Pin 5 |

MCP23017 pin numbers used (0-7 = GPA, 8-15 = GPB):
| Used for | MCP23017 pin |
|---|---|
| LED 1 / LED 2 / LED 3 (Program 1) | 0 / 4 / 8 |
| Push button 1 / 2 (Program 2) | 9 / 10 |
| Buzzer (Programs 1-2) | 4 |
| PIR output (Program 4) | 0 |

### Ultrasonic sensor (Program 5)
| HC-SR04 | Raspberry Pi |
|---|---|
| VCC | Pin 2 (5V) |
| GND | Pin 6 |
| TRIG | Pin 16 |
| ECHO | Pin 18 via voltage divider (1k in series, 2k to GND) |

### Soil moisture sensor + MCP3008 (Program 6)
| Connection | To |
|---|---|
| Soil sensor AO | MCP3008 CH0 |
| MCP3008 VDD / VREF | 3.3V |
| MCP3008 AGND / DGND | GND |
| MCP3008 CLK / DOUT / DIN / CS | Pin 23 / Pin 21 / Pin 19 / Pin 24 |

### Servo motor (Program 7)
Signal -> Pin 22, VCC -> 5V, GND -> GND.

### Zigbee module (Program 9, on both Pis)
Module TX -> Pi RXD (Pin 10), module RX -> Pi TXD (Pin 8), VCC and GND as per module rating.

## Notes
- These tables follow the pins and ports given in your PDF (Program 5 pins, MCP23017 pins, servo pin 22, MCP3008 CH0, `/dev/serial0`). Standard Raspberry Pi pins are used for I2C, SPI and UART. If you use the ETS IoT kit board, many sensors are already wired on the board, so verify against the kit manual.
- Always double-check VCC voltage (3.3V vs 5V) for each module before powering on.

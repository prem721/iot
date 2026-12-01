# IoT Lab External - Theory Questions and Answers

Detailed answers for 9 questions. Each answer starts with a **short answer** you can write in 2-3 lines, followed by the full explanation for higher marks.

---

## 1) Bluetooth vs BLE

**Short answer:** Classic Bluetooth is for continuous, higher-rate data streaming (audio, file transfer) and uses more power. Bluetooth Low Energy (BLE) is for short, occasional bursts of small data and uses very little power, so a coin cell can last months or years.

**Explanation:**
Both work in the 2.4 GHz ISM band and both belong to the Bluetooth standard, but BLE (introduced in Bluetooth 4.0) is a different radio and protocol design. A classic-only device and a BLE-only device cannot talk to each other. Dual-mode devices (most phones) support both.

| Feature | Classic Bluetooth (BR/EDR) | Bluetooth Low Energy (BLE) |
|---|---|---|
| Introduced | Bluetooth 1.x - 3.0 | Bluetooth 4.0 onwards |
| Power consumption | Higher | Very low |
| Data rate | Up to about 1-3 Mbps | About 1 Mbps (2 Mbps in Bluetooth 5) |
| Data pattern | Continuous streaming | Small, short bursts |
| Channels | 79 channels, 1 MHz wide | 40 channels, 2 MHz wide |
| Connection setup time | About 100 ms | A few ms |
| Range | About 10 m typical (up to 100 m for class 1) | About 10-50 m typical; Bluetooth 5 can reach much longer |
| Profiles | SPP, A2DP, HFP, OPP | GATT (services and characteristics) |
| Typical use | Headphones, speakers, file transfer, car hands-free | Fitness bands, smartwatches, beacons, health sensors, smart locks |
| Topology | Piconet (1 master, up to 7 active slaves) | Point-to-point, broadcast, and mesh |

**In your lab:** Program 10 uses classic Bluetooth (RFCOMM sockets through PyBluez) to send text between two Raspberry Pis.

---

## 2) Is Raspberry Pi a microcontroller or a single board computer?

**Short answer:** Raspberry Pi is a **Single Board Computer (SBC)**, not a microcontroller. It has a full processor, RAM, storage interface and runs a complete operating system (Linux).

**Explanation:**
- A **microcontroller** (Arduino Uno, ESP32, STM32) is a single chip that contains the CPU, a small RAM, flash memory and peripherals (ADC, timers, UART). It runs one program (firmware) directly, without an operating system, and is used for simple, real-time, very low-power tasks.
- A **single board computer** is a complete computer built on one circuit board. The Raspberry Pi has a Broadcom SoC with an ARM Cortex-A multi-core CPU, a GPU, 1-8 GB RAM, a microSD slot, USB ports, HDMI, Ethernet / Wi-Fi / Bluetooth, and a 40-pin GPIO header. It runs Raspberry Pi OS and can run many programs at the same time.

| Feature | Microcontroller (Arduino) | Raspberry Pi (SBC) |
|---|---|---|
| Processor | 8-bit / 32-bit, MHz range | 64-bit ARM, GHz range |
| RAM | KB | GB |
| Operating system | None (bare metal / RTOS) | Linux-based OS |
| Storage | Built-in flash (KB-MB) | microSD card (GB) |
| Built-in ADC | Yes | **No** (needs an ADC chip such as MCP3008) |
| Networking | Needs a shield or module | Built-in Wi-Fi, Ethernet, Bluetooth |
| Power use | Very low | Higher (about 2.5-5 W or more) |
| Real-time behaviour | Excellent | Not guaranteed (Linux is not real-time) |
| Best for | Simple control, sensors | Complex tasks: web servers, image processing, AI, IoT gateway |

**Link to your lab:** Because the Pi has no analog input, Program 6 uses the MCP3008 ADC. Because it has few GPIO pins, Programs 1, 2 and 4 use the MCP23017 I/O expander.

Note: the Raspberry Pi **Pico** is a microcontroller board (RP2040 chip), but the normal Raspberry Pi boards (3, 4, 5) are SBCs.

---

## 3) How are the wires in a servo motor?

**Short answer:** A standard hobby servo has **3 wires**: power (red, +5 V), ground (brown or black) and signal (orange, yellow or white) which receives the PWM control signal.

**Explanation:**

| Wire colour | Function | Connects to |
|---|---|---|
| Red | VCC / power, about 4.8 V to 6 V | 5 V pin of Raspberry Pi (pin 2 or 4) or an external 5 V supply |
| Brown / Black | Ground (GND) | GND (pin 6) |
| Orange / Yellow / White | Signal (PWM input) | GPIO pin (physical pin 22 in Program 7) |

**Inside a servo:** a small DC motor, a gear train, a potentiometer (position feedback) and a control circuit. The control circuit compares the commanded position with the potentiometer reading and drives the motor until they match.

**How the angle is controlled (PWM):**
- A standard servo expects a pulse about every 20 ms (50 Hz).
- Pulse width of about 1 ms gives 0 degrees, about 1.5 ms gives 90 degrees (centre), and about 2 ms gives 180 degrees.
- Changing the duty cycle changes the pulse width, and therefore the angle.

**In your lab code (Program 7):** `PWM = GPIO.PWM(22, 100)` creates PWM on pin 22, and `duty = angle / 10 + 2.5` converts an angle into a duty cycle. The servo moves to 10 degrees, waits 0.8 s, moves to 160 degrees, waits 0.8 s, and repeats 6 times. If you are asked about the formula, say it maps the angle to a duty cycle value that sets the pulse width for the servo.

**Tip:** Avoid powering a big servo directly from the Pi 5 V pin under load; an external supply (with common GND) is safer.

---

## 4) LoRa

**Short answer:** LoRa (Long Range) is a **low-power, long-range wireless modulation technique** for IoT. It sends small amounts of data over several kilometres using sub-GHz license-free bands. **LoRaWAN** is the network protocol built on top of it.

**Explanation:**
- **Developed by:** Semtech (LoRa Alliance maintains the LoRaWAN specification).
- **Modulation:** Chirp Spread Spectrum (CSS). Signals are spread across a wide bandwidth, which makes them resistant to interference and allows reception even below the noise floor.
- **Frequency bands (ISM, license-free):** 868 MHz (Europe), 915 MHz (North America), **865-867 MHz (India)**.
- **Range:** about 2-5 km in cities, 15 km or more in open rural areas.
- **Data rate:** low, about 0.3 kbps to 50 kbps. Payloads are small (tens to a couple of hundred bytes).
- **Spreading Factor (SF7-SF12):** higher SF gives longer range but lower data rate.
- **Battery life:** years, because devices send small packets and sleep most of the time.

**LoRaWAN architecture (star of stars):**
`End device (sensor node) -> Gateway -> Network server -> Application server`
- End nodes talk to one or more gateways using LoRa.
- Gateways forward packets to the network server over the internet (Ethernet / Wi-Fi / cellular).
- The network server handles security, deduplication and routing to the application server.

**Device classes:** Class A (lowest power, receive only after sending), Class B (scheduled receive windows), Class C (always listening, highest power).

**Advantages:** long range, very low power, low cost, license-free band, good penetration, secure (AES-128 encryption).
**Disadvantages:** low data rate, not suitable for streaming, duty-cycle limits, higher latency.
**Applications:** smart agriculture, smart metering, asset tracking, smart cities, environmental monitoring.

---

## 5) Zigbee

**Short answer:** Zigbee is a **low-power, low-data-rate, short-range wireless mesh network protocol** based on the **IEEE 802.15.4** standard, mainly for home automation and sensor networks.

**Explanation:**
- **Standard:** IEEE 802.15.4 defines the PHY and MAC layers; the Zigbee Alliance (now the Connectivity Standards Alliance) defines the network and application layers.
- **Frequency:** 2.4 GHz worldwide (250 kbps), also 868 MHz (Europe) and 915 MHz (USA).
- **Range:** about 10-100 m per hop; mesh networking extends the coverage.
- **Data rate:** up to 250 kbps.
- **Power:** very low, so battery nodes can run for years.
- **Security:** AES-128 encryption.
- **Network size:** can support thousands of nodes.

**Device types:**
| Device | Role |
|---|---|
| Coordinator (ZC) | Starts and manages the network, one per network, chooses the channel and PAN ID |
| Router (ZR) | Relays data between nodes, extends the network range |
| End device (ZED) | Sensor / actuator node, can sleep to save power |

**Topologies:** star, tree, and **mesh** (self-healing: if one node fails, data finds another path).

**Applications:** smart lighting, home automation, smart meters, industrial monitoring, healthcare monitoring.

**In your lab (Program 9):** the Zigbee module is connected to the Raspberry Pi UART (`/dev/serial0`, 9600 baud). The sender writes a text message to the serial port, and the receiver on the other Pi reads it with `readline()`. The modules behave like a wireless serial cable.

**Zigbee vs Bluetooth vs Wi-Fi (quick):** Zigbee is lower power and lower speed than Bluetooth and Wi-Fi, but supports large mesh networks.

---

## 6) Difference between MQTT and HTTP

**Short answer:** MQTT is a lightweight **publish/subscribe** protocol that runs through a **broker**, designed for constrained IoT devices. HTTP is a heavier **request/response** protocol between a client and a server, designed for the web.

| Feature | MQTT | HTTP |
|---|---|---|
| Full form | Message Queuing Telemetry Transport | HyperText Transfer Protocol |
| Communication model | Publish / Subscribe (through a broker) | Request / Response (client - server) |
| Transport | TCP (port 1883, secure 8883) | TCP (port 80, secure 443) |
| Header size | Very small (minimum 2 bytes) | Large text headers |
| Overhead / bandwidth | Low | High |
| Connection | Long-lived, persistent | Usually opened per request (stateless) |
| Communication type | One-to-many, many-to-many | One-to-one |
| Real-time push | Yes, the broker pushes messages instantly | No, the client must poll |
| Quality of Service | Yes: QoS 0, 1, 2 | No QoS levels |
| Extra features | Retained messages, Last Will and Testament | None built in |
| Power / battery use | Low | Higher |
| Best for | IoT sensors, telemetry, unreliable networks | Web pages, REST APIs, file downloads |

**MQTT terms:**
- **Broker:** the server that receives all messages and forwards them (example: Mosquitto, `test.mosquitto.org`).
- **Publisher:** sends a message to a **topic**.
- **Subscriber:** subscribes to a topic and receives the messages.
- **Topic:** a string like `iot/topic26` that works like a channel.

**QoS levels:** 0 = at most once, 1 = at least once, 2 = exactly once.

**In your lab (Program 11):** the publisher sends `Temperature: 28.5, Humidity: 60.0` to the topic `iot/topic26` on `test.mosquitto.org`, and the subscriber, subscribed to the same topic, prints it. In Program 12, ThingSpeak is updated using an **HTTP** request, so your lab uses both protocols.

---

## 7) Difference between analog and digital output for a soil moisture sensor

**Short answer:** The **analog output (AO)** gives a voltage that varies continuously with the moisture level, so you can measure the exact moisture percentage. The **digital output (DO)** gives only HIGH or LOW (dry / wet) based on a threshold set with the onboard potentiometer.

**How the module works:** the probe has two plates. Wet soil conducts better (lower resistance), dry soil conducts worse (higher resistance). The module converts this to a voltage. Many modules (YL-69 / FC-28 type) also have an **LM393 comparator** that compares the voltage with a reference set by a potentiometer to produce the digital output.

| Feature | Analog output (AO) | Digital output (DO) |
|---|---|---|
| Signal | Continuous voltage (for example 0 to 3.3 V) | Only 0 or 1 (LOW / HIGH) |
| Information | Actual moisture level (percentage) | Only whether moisture is above or below a threshold |
| Accuracy / resolution | High (10-bit ADC gives 0-1023) | Just 1 bit |
| Needs ADC? | **Yes**, the Raspberry Pi has no ADC, so an MCP3008 is needed | No, connects directly to a GPIO pin |
| Threshold | Set in software | Set by the potentiometer on the module |
| Use case | Monitoring, data logging, smart irrigation with precise control | Simple alarm, ON/OFF pump control |
| Complexity | More wiring and code | Simple |

**In your lab (Program 6):** the sensor's AO goes to **MCP3008 channel 0**. The Pi reads it over SPI with `mcp.read_adc(0)`, which returns a value from 0 to 1023. The program calculates `p = 100 - (value / 1023 * 100)`. Dry soil gives a higher reading, so the moisture percentage is lower, and the formula is inverted for that reason.

---

## 8) ThingSpeak theory

**Short answer:** ThingSpeak is an **open IoT analytics platform / cloud service** (by MathWorks, the makers of MATLAB) that lets you collect, store, visualize and analyze sensor data sent from devices over the internet using HTTP or MQTT.

**Key concepts:**
- **Channel:** the basic container for data. Each channel has up to **8 fields** (for example field1 = temperature), plus location and status fields.
- **Fields:** each field stores one data stream. Your Program 12 uses field1 = temperature, field2 = pressure, field3 = humidity.
- **API keys:**
  - **Write API Key:** used by the device to send (update) data to the channel.
  - **Read API Key:** used to read data from a private channel.
- **Update interval:** on a free account you can update a channel at most once every **15 seconds**. This is why Program 12 uses `time.sleep(16)`.
- **Visualization:** automatic charts, gauges, lamps and numeric displays on the channel page.
- **MATLAB analysis and visualization:** run MATLAB code on your data in the cloud.
- **Other apps:** ThingHTTP (call web services), React (trigger actions on conditions), TalkBack (queue commands for devices), TimeControl (schedule actions).
- **Protocols:** REST API over HTTP/HTTPS and MQTT.

**Steps to use ThingSpeak (practical):**
1. Create a ThingSpeak account (MathWorks account) and log in.
2. Create a **New Channel**, give it a name and enable Field 1, Field 2, Field 3 (temperature, pressure, humidity).
3. Open the **API Keys** tab and copy the **Write API Key**.
4. Put the key into the Python program (`api_key = "..."`).
5. Run the program on the Raspberry Pi; it sends an HTTP GET request:
   `https://api.thingspeak.com/update?api_key=KEY&field1=T&field2=P&field3=H`
6. ThingSpeak replies with the entry number (a non-zero number means success; `0` means the update failed).
7. Open the channel's **Private / Public View** to see live graphs.

**Advantages:** easy to use, free tier available, built-in graphs, MATLAB analytics, supports many boards (Raspberry Pi, Arduino, ESP8266).
**Applications:** weather stations, smart agriculture, home monitoring, remote data logging.

---

## 9) Which operating systems can be installed on a Raspberry Pi?

**Short answer:** The official and recommended OS is **Raspberry Pi OS** (earlier called Raspbian, based on Debian Linux). Many other operating systems are also supported, including Ubuntu, Kali Linux, LibreELEC, RetroPie and more.

**Explanation:** The OS is written to a **microSD card** (using Raspberry Pi Imager, which runs on Windows, macOS and Linux) and the Pi boots from it. Newer Pi models can also boot from USB or SSD.

| Category | Operating system | Notes |
|---|---|---|
| Official | **Raspberry Pi OS** (32-bit and 64-bit) | Debian-based, versions: Desktop, Desktop + recommended software, **Lite** (no GUI, command-line only) |
| General Linux | Ubuntu (Desktop / Server / Core) | Ubuntu Core is made for IoT devices |
| General Linux | Debian, Fedora, Manjaro ARM, openSUSE, DietPi | DietPi is very lightweight |
| Security | Kali Linux (ARM) | Penetration testing |
| Media centre | LibreELEC, OSMC | Run Kodi to play movies and music |
| Gaming | RetroPie, Batocera | Retro game emulation |
| Smart home | Home Assistant OS | Home automation hub |
| Audio | Volumio, moOde | Music streaming |
| Networking | OpenWrt | Router firmware |
| Others | RISC OS, FreeBSD, Android-based builds (unofficial) | Special-purpose |
| Older Microsoft option | Windows 10 IoT Core | Older option, now discontinued |

**Types of OS (general classification):** most Pi operating systems are Linux-based; some are real-time or special-purpose.

**Steps to install Raspberry Pi OS (short):**
1. Download **Raspberry Pi Imager**.
2. Insert the microSD card into your computer.
3. Choose the Pi model, the OS (Raspberry Pi OS) and the storage (SD card).
4. Optional: set hostname, username, Wi-Fi and enable SSH in the settings.
5. Click **Write** and wait for it to finish.
6. Insert the card into the Pi and power it on.

**Which one for IoT lab?** Raspberry Pi OS is used because it has built-in support for GPIO, I2C, SPI, serial and Python libraries (`RPi.GPIO`, `smbus`, `spidev`, `pyserial`).

---

## Last-minute revision cheat sheet

| Question | One-line answer |
|---|---|
| Bluetooth vs BLE | Classic: streaming, more power. BLE: small bursts, very low power |
| Pi type | Single board computer (runs full OS, no built-in ADC) |
| Servo wires | Red = +5 V, Brown/Black = GND, Orange/Yellow = PWM signal |
| LoRa | Long-range, low-power, chirp spread spectrum, sub-GHz, LoRaWAN network |
| Zigbee | IEEE 802.15.4, 2.4 GHz, 250 kbps, mesh, low power |
| MQTT vs HTTP | MQTT = pub/sub via broker, lightweight; HTTP = request/response, heavy |
| Soil AO vs DO | AO = exact value (needs ADC); DO = just dry/wet threshold |
| ThingSpeak | MathWorks IoT cloud; channels with 8 fields; Write API key; 15 s limit |
| Pi OS | Raspberry Pi OS (Debian-based); also Ubuntu, Kali, LibreELEC, RetroPie |

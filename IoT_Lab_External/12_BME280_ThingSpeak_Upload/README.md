# Program 12 - BME280 Data Upload to ThingSpeak

**Aim:** Upload temperature, pressure and humidity to a ThingSpeak channel every 16 seconds.

## Connections
Same as Program 3 (BME280 over I2C): VCC -> 3.3V (pin 1), GND -> pin 6, SDA -> pin 3, SCL -> pin 5.

## Before running
- Replace `YOUR_WRITE_API_KEY` with your channel's Write API Key.
- Replace the BME280 library path with the real folder on your Pi.
- The Pi needs internet access.

## ThingSpeak fields
field1 = temperature, field2 = pressure, field3 = humidity

## Run
```
python3 thingspeak_upload.py
```

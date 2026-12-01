import sys
import time
import urllib.request

# Add BME280 library path (replace with the actual folder path)
path = '/home/pi/ETS_IOT/.../Device code (BME280)'
sys.path.append(path)
import BME280lib as bme

# ThingSpeak Write API Key
api_key = "YOUR_WRITE_API_KEY"

while True:
    # Read BME280 sensor data
    t, p, h = bme.readBME280All()
    print("Reading:")
    print("Temp:", t)
    print("Pressure:", p)
    print("Humidity:", h)

    # Upload data to ThingSpeak
    url = (
        "https://api.thingspeak.com/update?"
        f"api_key={api_key}"
        f"&field1={t}"
        f"&field2={p}"
        f"&field3={h}"
    )
    response = urllib.request.urlopen(url)
    print("ThingSpeak Response:", response.read().decode())
    response.close()
    time.sleep(16)

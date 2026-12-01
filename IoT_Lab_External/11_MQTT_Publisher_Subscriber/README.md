# Program 11 - MQTT Publisher and Subscriber

**Aim:** Publish temperature and humidity to a topic and receive it with a subscriber.

No extra wiring - needs internet access (public broker `test.mosquitto.org`).

## Run
1. Terminal 1: `python3 mqtt_subscriber.py`
2. Terminal 2: `python3 mqtt_publisher.py`

Both use the topic `iot/topic26`. Run the subscriber first.
Install the library if needed: `pip3 install paho-mqtt` (the code uses the paho 1.x style `mqtt.Client()`; with paho 2.x install `paho-mqtt==1.6.1`).

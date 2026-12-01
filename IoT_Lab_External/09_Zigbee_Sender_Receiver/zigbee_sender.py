import serial
import time
zigbee = serial.Serial('/dev/serial0', 9600, timeout=1)
while True:
    message = "Hello from Raspberry Pi"
    zigbee.write((message + '\n').encode())
    print("Data Sent:", message)
    time.sleep(2)

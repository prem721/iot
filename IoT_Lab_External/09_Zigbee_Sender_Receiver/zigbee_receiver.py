import serial
zigbee = serial.Serial('/dev/serial0', 9600, timeout=1)
while True:
    if zigbee.in_waiting > 0:
        data = zigbee.readline().decode().strip()
        print("Received Data:", data)

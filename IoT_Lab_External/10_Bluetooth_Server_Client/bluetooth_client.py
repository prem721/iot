import bluetooth
# Replace with the server Raspberry Pi Bluetooth MAC address
bd_addr = 'B8:27:EB:87:EB:3E'
port = 1
sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
sock.connect((bd_addr, port))
try:
    for i in range(5):
        msg = input('Enter: ')
        sock.send(msg.encode())
finally:
    sock.close()

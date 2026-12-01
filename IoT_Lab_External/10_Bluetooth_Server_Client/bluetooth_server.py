import bluetooth
server_sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
port = 1
server_sock.bind(('', port))
server_sock.listen(1)
print('Waiting for client...')
client_sock, address = server_sock.accept()
print('Connected to', address)
try:
    for i in range(5):
        data = client_sock.recv(1024)
        if not data:
            break
        print('Received:', data.decode())
finally:
    client_sock.close()
    server_sock.close()

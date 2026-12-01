# Program 10 - Bluetooth Server and Client

**Aim:** Send 5 messages from the client Pi to the server Pi over Bluetooth (RFCOMM).

No extra wiring - uses the built-in Bluetooth of two Raspberry Pis (or a Pi plus another device with Bluetooth).

## Find the server's Bluetooth MAC address
On the **server** Pi:
```
bluetoothctl show
```
The address next to `Controller` is the MAC address. Alternative: `hciconfig -a` (look for `BD Address`).

If no address shows, turn Bluetooth on:
```
sudo systemctl start bluetooth
sudo bluetoothctl
power on
show
exit
```

## Use it
Put the **server's** MAC address in `bluetooth_client.py` (`bd_addr`), not the client's.

## Run
1. Server Pi: `python3 bluetooth_server.py`
2. Client Pi: `python3 bluetooth_client.py`

Both devices need Bluetooth enabled and must be within range. Start the server first.

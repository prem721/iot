import sys
import time
path = '/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit-MCP230xx/'
sys.path.append(path)
from Adafruit_MCP230xx import Adafruit_MCP230XX
mcp = Adafruit_MCP230XX(busnum=1, address=0x20, num_gpios=16)
mcp.config(0, mcp.INPUT)
mcp.pullup(0, 1)
while True:
    i = mcp.input(0)
    if i == 1:
        print('person Available')
    else:
        print('person is not Available')
    time.sleep(1)

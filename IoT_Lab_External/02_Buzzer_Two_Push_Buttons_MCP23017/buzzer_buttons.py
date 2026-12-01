import time
import sys
path = '/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit-MCP230xx/'
sys.path.append(path)
from Adafruit_MCP230xx import Adafruit_MCP230XX
mcp = Adafruit_MCP230XX(busnum=1, address=0x20, num_gpios=16)
mcp.config(9, mcp.INPUT)
mcp.pullup(9, 1)
mcp.config(10, mcp.INPUT)
mcp.pullup(10, 1)
mcp.config(4, mcp.OUTPUT)
mcp.config(8, mcp.OUTPUT)
print('Running')
while True:
    p1 = mcp.input(9)
    p2 = mcp.input(10)
    if p1 == 0:
        mcp.output(4, 1)
    if p2 == 0:
        mcp.output(4, 0)

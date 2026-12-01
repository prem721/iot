import time
import sys
path = '/home/pi/Adafruit-Raspberry-Pi-Python-Code-legacy/Adafruit-MCP230xx/'
sys.path.append(path)
from Adafruit_MCP230xx import Adafruit_MCP230XX
mcp = Adafruit_MCP230XX(busnum=1, address=0x20, num_gpios=16)
mcp.config(0, mcp.OUTPUT)
mcp.config(4, mcp.OUTPUT)
mcp.config(8, mcp.OUTPUT)
while True:
    mcp.output(0, 1)
    mcp.output(4, 1)
    mcp.output(8, 1)
    time.sleep(1)
    mcp.output(0, 0)
    mcp.output(4, 0)
    mcp.output(8, 0)
    time.sleep(1)

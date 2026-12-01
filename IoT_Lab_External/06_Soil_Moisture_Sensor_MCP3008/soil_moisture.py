import time
import Adafruit_GPIO.SPI as SPI
import Adafruit_MCP3008

SPI_PORT = 0
SPI_DEVICE = 0
mcp = Adafruit_MCP3008.MCP3008(
    spi=SPI.SpiDev(SPI_PORT, SPI_DEVICE)
)
while True:
    t = mcp.read_adc(0)
    p = 100 - ((t / 1023.0) * 100)
    print('moisture content is', p)
    time.sleep(3)

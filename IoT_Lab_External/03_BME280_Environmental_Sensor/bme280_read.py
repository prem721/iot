import time
import sys
path = '/home/pi/ETS-IoT-KIT demo/Democode/BME280'
sys.path.append(path)
import BME280lib as bme
while True:
    t, p, h = bme.readBME280All()
    print('Temperature', t)
    print('Pressure', p)
    print('Humidity', h)
    time.sleep(1)

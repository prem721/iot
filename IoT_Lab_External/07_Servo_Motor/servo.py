import RPi.GPIO as GPIO
import time
GPIO.setmode(GPIO.BOARD)
GPIO.setup(22, GPIO.OUT)
PWM = GPIO.PWM(22, 100)
PWM.start(5)
angle1 = 10
duty1 = float(angle1) / 10 + 2.5
angle2 = 160
duty2 = float(angle2) / 10 + 2.5
ck = 0
while ck <= 5:
    PWM.ChangeDutyCycle(duty1)
    time.sleep(0.8)
    PWM.ChangeDutyCycle(duty2)
    time.sleep(0.8)
    ck = ck + 1
PWM.stop()
GPIO.cleanup()

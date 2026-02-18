from gpiozero import LED
from time import sleep

led = LED("BOARD40")
led2 = LED("BOARD38")

while True:
	led.on()
	led2.off()
	sleep(0.2)
	led.off()
	led2.on()
	sleep(0.2)

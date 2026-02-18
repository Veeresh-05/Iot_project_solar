from gpiozero import DistanceSensor, LED
from time import sleep

sensor = DistanceSensor("BOARD40", "BOARD38")
led1 = LED("BOARD37")
led2 = LED("BOARD36")
led1.off()

while True:
	print('Distance to nearest object is', sensor.distance *100, 'cm')
	if sensor.distance *100 < 5:
		led1.on()
		led2.off()
	elif sensor.distance *100 > 20:
		led1.off()
		led2.on()
	else:
		led1.off()
		led2.off()
	sleep(1)

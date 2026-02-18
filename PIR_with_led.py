from gpiozero import LED, MotionSensor
from time import sleep
from signal import pause

pir = MotionSensor("BOARD40")
led1 = LED("BOARD38")
led2 = LED("BOARD36")

print("Waiting for PIR to settle.")
pir.wait_for_no_motion()

while True:
	led1.off()
	led2.off()
	print("Ready")
	pir.wait_for_motion()
	print("Motion detected!")
	led1.on()
	led2.on()
	sleep(1)

#pir.when_motion = led.on
#pir.when_no_motion = led.off

#pause()

from gpiozero import DistanceSensor, LED
from signal import pause

sensor = DistanceSensor("BOARD16", "BOARD18", max_distance=1, threshold_distance=0.5)
led = LED("BOARD40")

sensor.when_in_range = led.on
sensor.when_out_of_range = led.off

pause()

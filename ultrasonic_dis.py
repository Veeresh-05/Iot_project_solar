from gpiozero import DistanceSensor
from time import sleep

sensor = DistanceSensor("BOARD16", "BOARD18")

while True:
    print('Distance to nearest object is', sensor.distance, 'm')
    sleep(1)

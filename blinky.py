from gpiozero import LED
from time import sleep
from signal import pause

led = LED("BOARD40")
led.blink(0.5,0.5)

pause()

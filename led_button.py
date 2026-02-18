from gpiozero import LED, Button
from signal import pause

led = LED("BOARD40")
button = Button("BOARD36")

button.when_pressed = led.on
button.when_released = led.off

pause()

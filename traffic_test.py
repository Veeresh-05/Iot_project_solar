from gpiozero import LED
from time import sleep
from signal import pause

r1 = LED("BOARD36")
y1 = LED("BOARD38")
g1 = LED("BOARD40")

r2 = LED("BOARD33")
y2 = LED("BOARD35")
g2 = LED("BOARD37")

r3 = LED("BOARD11")
y3 = LED("BOARD13")
g3 = LED("BOARD15")

r4 = LED("BOARD16")
y4 = LED("BOARD18")
g4 = LED("BOARD22")
ped = LED("BOARD7")

r1.on()
r2.on()
r3.on()
r4.on()
y1.on()
y2.on()
y3.on()
y4.on()
g1.on()
g2.on()
g3.on()
g4.on()
ped.on()
pause()

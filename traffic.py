from gpiozero import LED
from time import sleep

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

r1.off()
r2.off()
r3.off()
r4.off()
y1.off()
y2.off()
y3.off()
y4.off()
g1.off()
g2.off()
g3.off()
g4.off()

while True:
	ped.off()
	r1.off()
	g1.on()
	r2.on()
	r3.on()
	r4.on()
	sleep(3)
	
	g1.off()
	y1.on()
	sleep(1)

	y1.off()
	g2.on()
	r2.off()
	r1.on()
	r3.on()
	r4.on()
	sleep(3)	
	
	g2.off()
	y2.on()
	sleep(1)
	
	y2.off()
	g3.on()
	r3.off()
	r1.on()
	r2.on()
	r4.on()
	sleep(3)
	
	g3.off()
	y3.on()
	sleep(1)
	
	y3.off()
	g4.on()
	r4.off()
	r1.on()
	r2.on()
	r3.on()
	sleep(3)
	
	g4.off()
	y4.on()
	sleep(1)
	
	y4.off()
	r4.on()
	r1.on()
	r2.on()
	r3.on()	
	ped.blink(0.5,0.5)
	sleep(3)
	
	
	

	
	
	
	
	
	

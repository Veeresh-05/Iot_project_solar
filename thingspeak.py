import requests
import dht11
import RPi.GPIO as GPIO
import time
from gpiozero import LED, MotionSensor

# GPIO setup
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
GPIO.cleanup()

# DHT11 Sensor Pin
#sensor = dht11.DHT11(pin=4)

pir = MotionSensor("BOARD40")
led1 = LED("BOARD38")

# ThingSpeak API Information
API_KEY = "7ORCHQFOEYMGTLR0"
URL = "https://api.thingspeak.com/update"

while True:
    led1.off()
    print("Ready")
    pir.wait_for_motion()
    print(pir.is_active)
    print("Motion detected!")
    payload = {"api_key": API_KEY, "field1": 1}
    response = requests.post(URL, params=payload)
    print(f"Pir: {pir.is_active}| Response: {response.status_code}")
    led1.on()
    time.sleep(1)

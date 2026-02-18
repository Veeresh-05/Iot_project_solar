import time
from pigpio_dht import DHT11

sensor = DHT11(26)  # GPIO21 (Pin 40)

while True:
    result = sensor.read()
    if result["valid"]:
        print("Temperature:", result["temp_c"])
        print("Humidity:", result["humidity"])
    else:
        print("Retrying...")
    time.sleep(2)

import time
import requests
from pigpio_dht import DHT11

sensor = DHT11(26)  # GPIO21 (Pin 40)
API_KEY = "OJDMYSY75IPNVELZ"
URL = "https://api.thingspeak.com/update"

while True:
	result = sensor.read()
	if result["valid"]:
		print("Temperature:",result["temp_c"])
		print("Humidity:", result["humidity"])
		payload = {"api_key": API_KEY, "field1":int(result["temp_c"]), "field2":int(result["humidity"])}
		response = requests.post(URL, params=payload)
		print(f"Response: {response.status_code}")
	else:
		print("Retrying...")
	time.sleep(2)

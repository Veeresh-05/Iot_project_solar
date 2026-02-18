import time
import requests
import spidev
import smtplib
from email.mime.text import MIMEText
from pigpio_dht import DHT11

# ---------------- THINGSPEAK ----------------
API_KEY = "FZ0WJQZQMBBPGDYM"
URL = "https://api.thingspeak.com/update"

# ---------------- EMAIL SETTINGS ----------------
EMAIL_SENDER = "sathishmalakappa.cs.nc@cambridge.edu.in"
EMAIL_PASSWORD = "wzccptvmjttpmfkh"
EMAIL_RECEIVER = "veereshilkal.cs.nc@cambridge.edu.in"

CURRENT_THRESHOLD = 0.2     # Amps
LDR_THRESHOLD = 300         # Light level

alert_sent = False          # Prevent spam emails

# ---------------- DHT11 ----------------
sensor = DHT11(21)

# ---------------- SPI (MCP3008) ----------------
spi = spidev.SpiDev()
spi.open(0, 0)
spi.max_speed_hz = 1350000

def read_adc(channel):
    adc = spi.xfer2([1, (8 + channel) << 4, 0])
    return ((adc[1] & 3) << 8) + adc[2]

# ---------------- CONSTANTS ----------------
VREF = 3.3
ADC_MAX = 1023.0
ZERO_VOLTAGE = 2.56
SENSITIVITY = 0.185

# ---------------- EMAIL FUNCTION ----------------
def send_email_alert(temp, current, ldr):
    subject = "⚠️ Solar Panel Performance Alert"
    body = f"""
Solar panel performance is LOW.

Current Output : {current:.2f} A
Light Intensity (LDR) : {ldr}
Temperature : {temp} °C

Please check the solar panel condition.
"""

    msg = MIMEText(body)
    msg["Subject"] = subject
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
        server.login(EMAIL_SENDER, EMAIL_PASSWORD)
        server.send_message(msg)

    print("⚠️ Alert email sent!")

print("Solar Monitoring with Email Alert Started")
time.sleep(2)

# ---------------- MAIN LOOP ----------------
while True:

    # ---- DHT11 ----
    result = sensor.read()
    if not result["valid"]:
        print("DHT11 read failed")
        time.sleep(2)
        continue

    temperature = result["temp_c"]
    humidity = result["humidity"]

    # ---- Current Sensor ----
    adc_val = read_adc(0)
    voltage = (adc_val * VREF) / ADC_MAX
    current = (voltage - ZERO_VOLTAGE) / SENSITIVITY

    # ---- LDR ----
    ldr_value = read_adc(1)

    # ---- Print ----
    print(f"Temp: {temperature}°C | Humidity: {humidity}%")
    print(f"Current: {current:.2f} A | LDR: {ldr_value}")

    # ---- ThingSpeak Upload ----
    payload = {
        "api_key": API_KEY,
        "field1": int(temperature),
        "field2": int(humidity),
        "field3": round(current, 2),
        "field4": ldr_value
    }

    requests.get(URL, params=payload)

    # ---- ALERT CHECK ----
    if current < CURRENT_THRESHOLD and ldr_value < LDR_THRESHOLD:
        if not alert_sent:
            send_email_alert(temperature, current, ldr_value)
            alert_sent = True
    else:
        alert_sent = False   # Reset when performance improves

    print("-" * 50)
    time.sleep(15)

from flask import Flask, render_template, request
import RPi.GPIO as GPIO

app = Flask(__name__)

# ---------------------------
# GPIO Setup
# ---------------------------
LED = 21               # choose GPIO pin for LED
GPIO.setmode(GPIO.BCM)
GPIO.setup(LED, GPIO.OUT)
GPIO.output(LED, False)

# ---------------------------
# Routes
# ---------------------------
@app.route('/')
def home():
    return render_template("index.html", title="Dashboard")

@app.route('/about')
def about():
    return render_template("about.html", title="About")

@app.route('/led_control', methods=['GET'])
def led_control_act():
    status = ''

    led = request.args.get("led")     # Get ?led=1 or ?led=0

    if led == '1':
        GPIO.output(LED, True)
        status = 'ON'
    elif led == '0':
        GPIO.output(LED, False)
        status = 'OFF'
    else:
        status = "Invalid Parameter"

    return render_template('led_control.html', ret=status)

# ---------------------------
# Run App
# ---------------------------
if __name__ == '__main__':
    try:
        app.run(debug=True, port=82, host='0.0.0.0')
    finally:
        GPIO.cleanup()

from flask import Flask
import RPi.GPIO as GPIO
from aht10 import read_aht10
from time import sleep

app = Flask(__name__)
GPIO.setmode(GPIO.BCM)
GPIO.setup(23, GPIO.OUT)
GPIO.output(23, GPIO.LOW)

@app.route("/temphum")
def get_temp_and_hum():
   temp_hum = read_aht10()
   return temp_hum


@app.route("/led/on")
def set_led_on():
   GPIO.output(23, GPIO.HIGH)
   return "LED is ON"

@app.route("/led/off")
def set_led_off():
   GPIO.output(23, GPIO.LOW)
   return "LED is OFF"


if __name__ == "__main__":
   app.run(host="0.0.0.0", port=8000, debug=True, use_reloader=False)


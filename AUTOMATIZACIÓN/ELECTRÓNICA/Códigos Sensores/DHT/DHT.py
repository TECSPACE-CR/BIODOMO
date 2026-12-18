#Código elaborado por Francini

import time
import adafruit_dht
from board import *

SENSOR_PIN = D17 # GPIO17

DHT_SENSOR = adafruit_dht.DHT22(SENSOR_PIN, use_pulseio=False)


while True:
    try:
        temperature = DHT_SENSOR.temperature
        humidity = DHT_SENSOR.humidity
        print("Temperatura: {:.1f} °C    Humedad: {}% ".format(temperature, humidity))
    except RuntimeError as error:
        print("Error de lectura del sensor: ", error.args)
    time.sleep(1)
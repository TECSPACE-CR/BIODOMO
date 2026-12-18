### Measure Temperature and Humidity very 30 secs and save it csv file
# code https://pimylifeup.com/raspberry-pi-humidity-sensor-dht22/

### Create a  Telegram Bot
# - create a bot by texting to BotFather `/newbot` and receive a token
# - go to `https://api.telegram.org/botYOUR_TOKEN/getUpdates`
# - send a text to your bot
# - the JSON on `https://api.telegram.org/botYOUR_TOKEN/getUpdates` will update and you get the `chat_id`
#  send a message to chat: `https://api.telegram.org/botYOUR_TOKEN/sendMessage?chat_id=CHAT_ID&text=I+can+talk+to+you`
# link: [Creating a Telegram bot for personal notifications](https://www.forsomedefinition.com/automation/creating-telegram-bot-notifications/)

### run on a remote Pi
# run forever in background: nohup python3 /home/pi/spielen/feuchtesensor/measure_send.py -i 300 >> nohup.out 2>&1 &
# kill process:
# kill $(ps aux | grep python | grep measure_send.py | awk '{print $2}')


### code:

import adafruit_dht
import os
import time
import requests
import argparse
from board import *

# define constants:
# which sensor? here: DHT11
DHT_SENSOR = adafruit_dht.DHT22(SENSOR_PIN, use_pulseio=False)
# which GPIO Pin?
DHT_PIN = D17
# path of csv file
FILE = "DHT_data.csv"
# telegram
TOKEN = "REEMPLAZAR_CON_TOKEN_DEL_BOT"  # token real retirado antes de publicar
CHAT_ID = "BiodomoTECSPACE"

# initiate argument parser
parser = argparse.ArgumentParser(description="This script measures humidity and temperature and sends a telegram message, when humidity is > 60%.")
# add long an short argument
parser.add_argument("-i", "--intervall", help="interval in which measurement is performed", type=int)
# read arguments from the command line
args = parser.parse_args()

# open csv file
# and if there is none (st_size == 0), then create one
try:
    f = open(FILE, 'a+')
    if os.stat(FILE).st_size == 0:
            f.write('Fecha,Hora,Temperatura,Humedad\r\n')
except:
    pass
print("Iniciar")

# measure humidity and temperature
# save results to csv file
# and if humidity is > 60%, send a message to telegram
while True:
    try:
        temperature = DHT_SENSOR.temperature
        humidity = DHT_SENSOR.humidity
        print("Temperatura: {:.1f} °C    Humedad: {}% ".format(temperature, humidity))
        if humidity > 60:
            # newline: %0D%0A
            message_title = "*Bitte+lüften!*%0D%0ADie+Luftfeuchtigkeit+beträgt+{0}%".format(humidity)
            send_text = 'https://api.telegram.org/bot' + TOKEN + '/sendMessage?chat_id=' + CHAT_ID + '&parse_mode=Markdown&text=' + message_title
            requests.get(send_text)
        else:
            print("humidity < 60%: {0}%".format(humidity))
    except RuntimeError as error:
        print("Error de lectura del sensor: ", error.args)
    time.sleep(args.intervall)

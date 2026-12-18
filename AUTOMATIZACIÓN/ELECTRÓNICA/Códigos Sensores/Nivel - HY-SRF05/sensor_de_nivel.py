#Sensor de nivel de agua utilizando sensor ultrasónico
#Proyecto Biodomo de TECSpace

#Importar librerias
import RPi.GPIO as GPIO
import time

### Constantes Modificables ###
Altura = 10         #Altura del sensor en *cm* desde el fondo
NivelAprop = 3      #Nivel de agua apropiado en *cm*
VarPerm = 0.2       #Variación del nivel permitido en *cm*
Salida = 4          #Terminal de salida de advertencia de nivel de agua inapropiado

### Terminales en la RPI para el sensor ###
TRIG = 2
ECHO = 3

#Constantes Fijas
VelSon = 34000  #Velocidad del sonido en *cm/s*

#Setup
GPIO.setmode(GPIO.BCM)
GPIO.setup(TRIG , GPIO.OUT)
GPIO.setup(ECHO , GPIO.IN)
GPIO.setup(Salida , GPIO.OUT)
GPIO.output(TRIG, False)
time.sleep(0.1)

#Sensor de Nivel
while True:
   #Medición
   GPIO.output(TRIG , True)
   time.sleep(0.00001)
   GPIO.output(TRIG , False)

   while GPIO.input(ECHO)==0:
      start = time.time()

   while GPIO.input(ECHO)==1:
      stop = time.time()

   #Cálculo
   tiempo = stop - start                  #Tiempo transcurrido por la señal
   distancia = tiempo * VelSon / 2.0      #La distancia en *cm* es igual a tiempo en *s* por velocidad en *cm/s*, se divide entre dos ya que sino realmente se estaría calculando ida y vuelta
   nivel = Altura - distancia             #El nivel de agua buscado es la diferencia entre la altura y la distancia calculada
   
   #Salida
   print("Nivel de agua: ", round(nivel, 3)," . ")
   time.sleep(1)
   
   #Advertencia
   if  VarPerm < abs(NivelAprop-nivel):
       print("Nivel agua inadecuado. ")
       for i in range(4):
            GPIO.output(Salida, True)
            time.sleep(0.1)
            GPIO.output(Salida, False)
            time.sleep(0.1)
   else:
       GPIO.output(Salida, False)

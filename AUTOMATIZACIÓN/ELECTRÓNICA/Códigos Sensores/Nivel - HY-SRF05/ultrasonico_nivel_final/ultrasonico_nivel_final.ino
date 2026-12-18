// Configuramos los pines del sensor Trigger y Echo
const int PinTrig = 7;
const int PinEcho = 6;
 
// Constante velocidad sonido en cm/s
const float VelSon = 34000.0;

// Constante altura del sensor en cm desde el fondo
const float altura = 9.65;

const float NivelAprop = 4.3;      //Nivel de agua apropiado en *cm*
const float VarPerm = 0.5;      //Variación del nivel permitido en *cm*
const float Salida = 13;         //Terminal de salida de advertencia de nivel de agua inapropiado
 
float distancia;
float nivel;
 
void setup()
{
  // Iniciamos el monitor serie para mostrar el resultado
  Serial.begin(9600);
  // Ponemos el pin Trig en modo salida
  pinMode(PinTrig, OUTPUT);
  // Ponemos el pin Echo en modo entrada
  pinMode(PinEcho, INPUT);
  pinMode(13, OUTPUT);//led
  pinMode(8, OUTPUT);//Acá uso 8 como alimentación para el arduino, por motivo de condiciones del arduino utilizado
}
void loop()
{
  digitalWrite(8, HIGH);
  iniciarTrigger();
  // La función pulseIn obtiene el tiempo que tarda en cambiar entre estados, en este caso a HIGH
  unsigned long tiempo = pulseIn(PinEcho, HIGH);
  
  // Obtenemos la distancia en cm, hay que convertir el tiempo en segudos ya que está en microsegundos
  // por eso se multiplica por 0.000001
  distancia = tiempo * 0.000001 * VelSon / 2.0;
  nivel = altura - distancia;

  
  Serial.print("Distancia: ");
  Serial.print(distancia);
  Serial.print("cm, ");
  Serial.print("Nivel: ");
  Serial.print(nivel);
  Serial.print("cm. ");
  Serial.println();

  if (VarPerm < abs(NivelAprop-nivel)){
    Serial.print("Nivel agua inadecuado");
    Serial.println();
       for (int i=0;i<4;i++){
            digitalWrite(Salida, HIGH);
            delay(100);
            digitalWrite(Salida, LOW);
            delay(100);
            }
       delay(2000);
  }
  delay(500);
}
 
// Método que inicia la secuencia del Trigger para comenzar a medir
void iniciarTrigger()
{
  // Ponemos el Trigger en estado bajo y esperamos 2 ms
  digitalWrite(PinTrig, LOW);
  delayMicroseconds(2);
  
  // Ponemos el pin Trigger a estado alto y esperamos 10 ms
  digitalWrite(PinTrig, HIGH);
  delayMicroseconds(10);
  
  // Comenzamos poniendo el pin Trigger en estado bajo
  digitalWrite(PinTrig, LOW);
}

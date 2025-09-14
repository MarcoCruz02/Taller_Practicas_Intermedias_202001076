//variables globales
int tiempo = 500;
int pin;

void setup()
{
  for ( pin = 7 ; pin <= 12 ; pin++)
  {
    pinMode(pin , OUTPUT);
  }
}

void loop()
{
  secuencia_der();
  secuencia_izq();
}

//subrutina 1
void secuencia_der()
{
  for ( pin = 7 ; pin <= 12 ; pin++)
  {
    digitalWrite(pin , HIGH);
    delay(tiempo);
    digitalWrite(pin, LOW);
    delay(tiempo);
  }
}

//subrutina 2
void secuencia_izq()
{
  for ( pin = 12 ; pin >= 7 ; pin--)
  {
    digitalWrite(pin, HIGH);
    delay(tiempo);
    digitalWrite(pin, LOW);
    delay(tiempo);
  }
}

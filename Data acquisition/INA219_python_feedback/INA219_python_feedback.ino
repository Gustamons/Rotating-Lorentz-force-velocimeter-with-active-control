#include <Wire.h>
#include <Adafruit_INA219.h>

Adafruit_INA219 ina219;

const int voltagePWMPin = 10;
const int IRPin = 4;
volatile int testPWM = 127; //Robezas lidz 255
int stateTime = 15000; //20 sek atrodas viena atruma

volatile int countComp = 0;
int lastStateComp = 0;
volatile int countIR = 0;
int lastStateIR = 0;
int state = 0; // state = 0 - lasit sensorus, state = 1 - gaidit atbildi no python

float currentSum = 0.0;
unsigned long currentSamples = 0;

unsigned long int lastTimeReport = 0;
unsigned long int lastTimeMinuteReport = 0;



void setup() {
  Serial.begin(115200);
  // Timer1 prescaler = 1 → ~31 kHz PWM
  TCCR1B = (TCCR1B & 0b11111000) | 0x01;
  
  if (!ina219.begin()) {
    Serial.println("INA219 init failed");
    while (1);
  }

  Serial.println("INA219 ready");
    Serial.begin(115200);
  digitalWrite(IRPin, INPUT);

  // PWM
  pinMode(10, OUTPUT);
  analogWrite(10, testPWM);
  // Komparatora lietas
  DIDR1 |= (1 << AIN1D) | (1 << AIN0D);
  ACSR = 0; 
}

void collectData() {
// Piefikse komparatora pāreju LOW -> HIGH
  int currentStateComp = (ACSR & (1 << ACO)) ? 1 : 0;
  if (currentStateComp == 1 && lastStateComp == 0) {
    countComp++;
  }
  // Piefikse IR pāreju LOW -> HIGH
  float IRValue = digitalRead(IRPin);
  if (IRValue == 1 && lastStateIR == 0) {
    countIR++;
  }

  float raw_current = ina219.getCurrent_mA();
  float calibrated_current = (raw_current - 0.517)/1.1966;

  currentSum += calibrated_current;
  currentSamples++;

  unsigned long now = millis();
  //Serial.println(now);
  
  if (now - lastTimeReport >= 1000) {
    lastTimeReport += 1000;

    float meanCurrent = 0;
    if (currentSamples > 0) {
      meanCurrent = currentSum / currentSamples;
    }

    Serial.print(now);
    Serial.print(";");
    Serial.print(lastTimeMinuteReport);
    Serial.print(";");
    Serial.print(countComp);
    Serial.print(";");
    Serial.print(countIR);
    Serial.print(";");
    Serial.print(testPWM);
    Serial.print(";");
    Serial.println(meanCurrent);
    
      // Reset for next second
    currentSum = 0;
    currentSamples = 0;
  }
  lastStateComp = currentStateComp;
  lastStateIR = IRValue;

  if (now - lastTimeMinuteReport >= stateTime) {
    state = 1; //Gaida PWM update no python
    return;
  }
}

void checkForCommand(){
  if (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    int newPWM = command.toInt(); // Python atsuta ciparu, kas atbilst jaunam PWM
    testPWM = newPWM;
    analogWrite(10, testPWM);

    Serial.println("ACK");
    lastTimeMinuteReport = millis();
    state = 0; //Atkal lasa datus
  }
}

void loop() {
  if (state == 0){
    collectData();
  }
  if (state == 1){
    checkForCommand();
  }
}

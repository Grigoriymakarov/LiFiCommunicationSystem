#define LED_OUT 8 // send
#define PIN_DIOD 9 // recieve





//time
long SIGNAL_PERIOD = 200; // period
long nextTimeUs;

//sendmesage deviding by bytes
String send = "01100101011010100010110011100101100010001011";


boolean f = true;

void setup() {
  Serial.begin(1000000);
  pinMode(LED_OUT, OUTPUT);
  pinMode(PIN_DIOD, INPUT);
}

void loop() {
  if (f == true) {
    digitalWrite(LED_OUT, HIGH);
    delay(2);

    sending();
  }
}






void sending() {
  nextTimeUs = micros();

  for (int j = 0 ; j < 44 ; j++) {
    while (nextTimeUs > micros());

    if (send[j] == '1') {digitalWrite(LED_OUT, HIGH);
    } else {digitalWrite(LED_OUT, LOW);}

    nextTimeUs += SIGNAL_PERIOD;
    
  }

  digitalWrite(LED_OUT, LOW);

  while (true) {
    recievedata();
  }

}





void recievedata() {
  if (digitalRead(PIN_DIOD) != 1) {
    
    octetreading(micros());
  }
}



void octetreading(uint32_t nextTimeUs) {


  for (int i = 0 ; i < 11 ; i++) {
    while (nextTimeUs > micros());
    Serial.write(digitalRead(PIN_DIOD));
    nextTimeUs += SIGNAL_PERIOD;
  }  
}
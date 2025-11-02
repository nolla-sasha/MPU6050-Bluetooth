#include <SoftwareSerial.h>

// HC-05 Bluetooth pins
#define BT_RX 10  // Arduino TX -> HC-05 RX
#define BT_TX 11  // Arduino RX <- HC-05 TX
SoftwareSerial BT(BT_RX, BT_TX);

// Joystick pins
#define JOY_X A0
#define JOY_Y A1
#define JOY_BTN 2

void setup() {
  Serial.begin(9600);  // For debugging
  BT.begin(9600);      // Bluetooth communication
  pinMode(JOY_BTN, INPUT_PULLUP);
}

void loop() {
  int xVal = analogRead(JOY_X);  // 0-1023
  int yVal = analogRead(JOY_Y);
  int btnVal = digitalRead(JOY_BTN);

  // Map to -100 to 100 for easier handling in Python
  int xMapped = map(xVal, 0, 1023, -100, 100);
  int yMapped = map(yVal, 0, 1023, -100, 100);

  // Send data as a string: "X,Y,Btn"
  String data = String(xMapped) + "," + String(yMapped) + "," + String(btnVal);
  BT.println(data);

  delay(50); // small delay
}

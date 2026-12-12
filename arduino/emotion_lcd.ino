#include <Wire.h>
#include <LiquidCrystal_I2C.h>

LiquidCrystal_I2C lcd(0x23, 16, 4);
String received = "";

void setup() {
  Serial.begin(9600);
  lcd.init();
  lcd.backlight();

  lcd.setCursor(0, 0);
  lcd.print("Emotion System");
  delay(1000);
  lcd.clear();
}

void loop() {
  while (Serial.available()) {
    char c = Serial.read();

    // End of message
    if (c == '\n') {
      lcd.clear();
      lcd.setCursor(0, 0);
      lcd.print("Emotion:");

      lcd.setCursor(0, 1);
      lcd.print(received);

      received = "";  // reset buffer
    } 
    else {
      received += c;  // build string
    }
  }
}

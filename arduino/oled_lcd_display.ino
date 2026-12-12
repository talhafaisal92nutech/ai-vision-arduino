#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <LiquidCrystal_I2C.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);
LiquidCrystal_I2C lcd(0x27,16,2);

// LED Pins
#define LED1 2
#define LED2 3
#define LED3 4
#define LED4 5

// Buzzer
#define BUZZER 8
void drawSmiley() {
  display.clearDisplay();

  // Face
  display.drawCircle(64, 32, 25, WHITE);

  // Eyes
  display.fillCircle(56, 25, 2, WHITE);
  display.fillCircle(72, 25, 2, WHITE);

  // Smile
  display.drawLine(55, 40, 73, 40, WHITE);
  display.drawPixel(54, 39, WHITE);
  display.drawPixel(74, 39, WHITE);

  display.display();
}

void drawHeart() {
  display.clearDisplay();

  display.fillCircle(55, 25, 8, WHITE);
  display.fillCircle(73, 25, 8, WHITE);

  display.fillTriangle(47, 30, 81, 30, 64, 52, WHITE);

  display.display();
}

void drawCake() {
  display.clearDisplay();

  // Cake base
  display.drawRect(40, 28, 48, 24, WHITE);

  // Top cream
  display.drawLine(40, 28, 88, 28, WHITE);

  // Candle
  display.drawLine(64, 18, 64, 28, WHITE);

  // Flame
  display.fillCircle(64, 15, 2, WHITE);

  display.display();
}

void drawGift() {
  display.clearDisplay();

  display.drawRect(40, 20, 48, 32, WHITE);

  display.drawLine(64, 20, 64, 52, WHITE);
  display.drawLine(40, 36, 88, 36, WHITE);

  display.drawCircle(58, 18, 3, WHITE);
  display.drawCircle(70, 18, 3, WHITE);

  display.display();
}

void drawBalloon() {
  display.clearDisplay();

  display.drawCircle(64, 24, 12, WHITE);
  display.drawLine(64, 36, 64, 55, WHITE);

  display.display();
}
void partyLights()
{
  for(int i=0;i<8;i++)
  {
    digitalWrite(LED1,HIGH);
    digitalWrite(LED2,LOW);
    digitalWrite(LED3,HIGH);
    digitalWrite(LED4,LOW);
    delay(100);

    digitalWrite(LED1,LOW);
    digitalWrite(LED2,HIGH);
    digitalWrite(LED3,LOW);
    digitalWrite(LED4,HIGH);
    delay(100);
  }

  digitalWrite(LED1,LOW);
  digitalWrite(LED2,LOW);
  digitalWrite(LED3,LOW);
  digitalWrite(LED4,LOW);
}
void happyBirthday()
{
  tone(BUZZER,264,250); delay(300);
  tone(BUZZER,264,250); delay(300);
  tone(BUZZER,297,500); delay(550);
  tone(BUZZER,264,500); delay(550);
  tone(BUZZER,352,500); delay(550);
  tone(BUZZER,330,900); delay(950);

  tone(BUZZER,264,250); delay(300);
  tone(BUZZER,264,250); delay(300);
  tone(BUZZER,297,500); delay(550);
  tone(BUZZER,264,500); delay(550);
  tone(BUZZER,396,500); delay(550);
  tone(BUZZER,352,900); delay(950);

  noTone(BUZZER);
}

void setup()
{
  pinMode(LED1,OUTPUT);
  pinMode(LED2,OUTPUT);
  pinMode(LED3,OUTPUT);
  pinMode(LED4,OUTPUT);

  pinMode(BUZZER,OUTPUT);

  lcd.init();
  lcd.backlight();

  if(!display.begin(SSD1306_SWITCHCAPVCC,0x3C))
  {
    while(1);
  }

  display.clearDisplay();

  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("Happy Birthday");

  lcd.setCursor(3,1);
  lcd.print("Talha");

  display.setTextSize(2);
  display.setTextColor(WHITE);
  display.setCursor(10,20);
  display.println("WELCOME");
  display.display();

  delay(3000);
}



void loop()
{

  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("Happy Birthday");
  lcd.setCursor(5,1);
  lcd.print("guryaaa");

  drawSmiley();

  partyLights();

  happyBirthday();

  lcd.clear();
  lcd.setCursor(2,0);
  lcd.print("Best Wishes");

  drawHeart();

  partyLights();

  delay(1500);

  lcd.clear();
  lcd.setCursor(0,0);
  lcd.print("May Allah");
  lcd.setCursor(0,1);
  lcd.print("Bless You");

  drawCake();

  partyLights();

  delay(1500);

  lcd.clear();
  lcd.setCursor(2,0);
  lcd.print("Enjoy Your");
  lcd.setCursor(4,1);
  lcd.print("Day");

  drawGift();

  partyLights();

  delay(1500);

  lcd.clear();
  lcd.setCursor(1,0);
  lcd.print("Stay Happy");
  lcd.setCursor(4,1);
  lcd.print(":)");

  drawBalloon();

  partyLights();

  delay(2000);
}

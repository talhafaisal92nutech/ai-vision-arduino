# AI Vision to Arduino

Two small experiments that connect computer vision on a PC to an Arduino display over serial:

- **Emotion detection** — `emotion_to_arduino.py` reads the webcam, detects the face emotion with DeepFace, and sends the result to the Arduino, which shows it on an I2C LCD (`arduino/emotion_lcd.ino`).
- **Object detection** — `object_to_arduino.py` runs YOLOv8 on the webcam feed and sends the detected object name to the Arduino. The YOLO weights download automatically on first run, so they are not kept in this repo.

`arduino/oled_lcd_display.ino` is the display side experiment: SSD1306 OLED plus I2C LCD, LEDs and a buzzer reacting to what the PC sends.

## Run it

```
pip install -r requirements.txt
python emotion_to_arduino.py
```

Set the serial port in the script to your Arduino's COM port first (it is `COM7` in the code). Upload the matching `.ino` sketch to the Arduino before starting.

## Author

Muhammad Talha — Computer Engineering, NUTECH Islamabad.

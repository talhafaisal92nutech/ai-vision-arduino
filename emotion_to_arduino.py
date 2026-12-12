"""
Emotion detection -> Arduino LCD.

Reads the webcam, detects the dominant emotion with DeepFace, and sends
it over serial to the Arduino sketch in arduino/emotion_lcd.ino, which
shows it on the LCD. Only changes are sent, so the display does not
flicker.

Usage:
    python emotion_to_arduino.py [PORT]

PORT is the Arduino serial port (default COM7, or set ARDUINO_PORT).
If the Arduino is not connected the script still runs and prints the
emotion, so you can test the vision side on its own. Press Q to quit.
"""

import os
import sys
import time

import cv2
import serial
from deepface import DeepFace

PORT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ARDUINO_PORT", "COM7")


def connect_arduino():
    try:
        arduino = serial.Serial(PORT, 9600, timeout=1)
        time.sleep(2)  # let the Arduino reset after connecting
        print(f"Arduino connected on {PORT}")
        return arduino
    except serial.SerialException:
        print(f"Arduino not found on {PORT} - running without it.")
        print("Pass the right port, e.g. python emotion_to_arduino.py COM5")
        return None


def main():
    arduino = connect_arduino()

    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # CAP_DSHOW: faster start on Windows
    if not cap.isOpened():
        cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Camera not detected")
        return

    print("Camera started... press Q to quit")
    last_emotion = ""

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        try:
            result = DeepFace.analyze(frame, actions=["emotion"],
                                      enforce_detection=False)
            detected = result[0]["dominant_emotion"]
            print("Detected:", detected)

            if detected != last_emotion:
                if arduino:
                    arduino.write((detected + "\n").encode())
                last_emotion = detected

            cv2.putText(frame, f"Emotion: {detected}", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        except Exception as e:
            print("Error:", e)

        cv2.imshow("Emotion Detector", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    if arduino:
        arduino.close()


if __name__ == "__main__":
    main()

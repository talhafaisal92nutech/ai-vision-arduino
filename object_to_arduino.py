"""
Object detection -> Arduino.

Runs YOLOv8 on the webcam feed and sends the detected object name over
serial to the Arduino, which shows it on the display. Only changes are
sent (the first version wrote every box of every frame, which flooded
the serial line). The YOLO weights download automatically on first run.

Usage:
    python object_to_arduino.py [PORT]

PORT is the Arduino serial port (default COM7, or set ARDUINO_PORT).
If the Arduino is not connected the script still runs on screen only.
Press Q to quit.
"""

import os
import sys
import time

import cv2
import serial
from ultralytics import YOLO

PORT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ARDUINO_PORT", "COM7")


def connect_arduino():
    try:
        arduino = serial.Serial(PORT, 9600, timeout=1)
        time.sleep(2)
        print(f"Arduino connected on {PORT}")
        return arduino
    except serial.SerialException:
        print(f"Arduino not found on {PORT} - running without it.")
        print("Pass the right port, e.g. python object_to_arduino.py COM5")
        return None


def main():
    arduino = connect_arduino()
    model = YOLO("yolov8s.pt")  # detects 80+ objects

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Camera not detected")
        return
    print("Camera started... press Q to quit")

    last_label = ""
    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        results = model(frame, stream=True, verbose=False)
        detected_label = "None"

        for r in results:
            for box in r.boxes:
                label = model.names[int(box.cls[0])]
                detected_label = label
                x1, y1, x2, y2 = [int(v) for v in box.xyxy[0]]
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, label, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        if detected_label != last_label:
            print("Detected:", detected_label)
            if arduino:
                arduino.write((detected_label + "\n").encode())
            last_label = detected_label

        cv2.imshow("Object Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    if arduino:
        arduino.close()


if __name__ == "__main__":
    main()

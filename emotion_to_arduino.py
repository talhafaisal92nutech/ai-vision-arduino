import cv2
from deepface import DeepFace
import serial
import time

# Connect to Arduino
arduino = serial.Serial('COM7', 9600, timeout=1)
time.sleep(2)

# Start camera
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("❌ Camera not detected")
    input("Press ENTER to exit...")
    exit()

print("Camera Started... Press Q to quit")

last_emotion = ""

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        detected = result[0]['dominant_emotion']

        print("Detected:", detected)

        if detected != last_emotion:
            arduino.write((detected + "\n").encode())
            last_emotion = detected

        cv2.putText(frame, f"Emotion: {detected}", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    except Exception as e:
        print("Error:", e)

    cv2.imshow("Emotion Detector", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()

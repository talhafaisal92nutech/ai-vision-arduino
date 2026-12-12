from ultralytics import YOLO
import cv2
import serial
import time

arduino = serial.Serial('COM7', 9600)  # change if needed
time.sleep(2)

model = YOLO("yolov8s.pt")  # detects 80+ objects

cap = cv2.VideoCapture(0)
print("Camera started... Q to exit.")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    results = model(frame, stream=True)

    detected_label = "None"

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            detected_label = label

            x1, y1, x2, y2 = box.xyxy[0]
            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0,255,0), 2)
            cv2.putText(frame, label, (int(x1), int(y1)-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

            arduino.write((label + "\n").encode())

    cv2.imshow("Object Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

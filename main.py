import serial
import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)

ser = serial.Serial('/dev/ttyUSB0', 9600)  # change port to match yours

FRAME_W, FRAME_H = 640, 480
PAN_MIN, PAN_MAX = 0, 180
TILT_MIN, TILT_MAX = 60, 120  


while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, verbose=False)
    annotated = results[0].plot()

    for box in results[0].boxes:
        cls = int(box.cls[0])
        label = model.names[cls]
        conf = float(box.conf[0])

        if label == "cat" and conf > 0.5:
            x1, y1, x2, y2 = box.xyxy[0]
            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)

            # map pixel position to servo angle
            pan = int((cx / FRAME_W) * (PAN_MAX - PAN_MIN) + PAN_MIN)
            tilt = int((cy / FRAME_H) * (TILT_MAX - TILT_MIN) + TILT_MIN)

            ser.write(f"{pan},{tilt}\n".encode())
            cv2.circle(annotated, (cx, cy), 5, (0, 0, 255), -1)

    cv2.imshow("Turret Cam", annotated)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
from ultralytics import YOLO
import cv2
import csv
from datetime import datetime
import winsound
import os

# Load model
model = YOLO("yolov8n.pt")             # auto-download if not present

cap = cv2.VideoCapture(0)

line_x = 320
margin = 15

last_state = "EMPTY"

prev_positions = {}
logged_ids = set()

log_file = "room_log.csv"

# Folder for images
image_folder = "captures"
os.makedirs(image_folder, exist_ok=True)

# CSV
file = open(log_file, "w", newline="")
writer = csv.writer(file)
writer.writerow(["Time", "Event", "Person_ID", "Image"])

alert_played = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))

    results = model.track(
        frame,
        classes=[0],
        persist=True,
        imgsz=320,
        verbose=False
    )

    annotated_frame = results[0].plot()

    cv2.line(annotated_frame, (line_x, 0), (line_x, 480), (0, 255, 255), 2)

    current_state = "EMPTY"

    if results[0].boxes.id is not None:
        boxes = results[0].boxes
        ids = boxes.id.cpu().numpy()

        for box, track_id in zip(boxes.xyxy, ids):
            x1, y1, x2, y2 = map(int, box)
            cx = int((x1 + x2) / 2)

            prev_cx = prev_positions.get(track_id, None)

            if cx > line_x:
                current_state = "OCCUPIED"

            if prev_cx is not None:

                # Crossing into Room
                if prev_cx < line_x - margin and cx >= line_x - margin:

                    if track_id not in logged_ids:

                        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

                        # Blocked entry (Only Case i Capture Image)
                        if len(logged_ids) >= 1:

                            print(f"⛔ BLOCKED ENTRY | ID {track_id}")
                            winsound.Beep(1000, 300)

                            # Capture image only here
                            crop = frame[max(0,y1):max(0,y2), max(0,x1):max(0,x2)]
                            img_name = f"blocked_{int(track_id)}_{timestamp}.jpg"
                            img_path = os.path.join(image_folder, img_name)

                            cv2.imwrite(img_path, crop)

                            writer.writerow([datetime.now(), "BLOCKED_ENTRY", track_id, img_name])
                            file.flush()
                            os.fsync(file.fileno())

                            alert_played = True

                        else:
                            # Normaly Enter (no image capture)
                            print(f"➕ ENTER | ID {track_id}")

                            writer.writerow([datetime.now(), "ENTER", track_id, ""])
                            file.flush()
                            os.fsync(file.fileno())

                            logged_ids.add(track_id)

                # Exit
                elif prev_cx > line_x + margin and cx <= line_x + margin:

                    if track_id in logged_ids:

                        print(f"➖ EXIT | ID {track_id}")

                        writer.writerow([datetime.now(), "EXIT", track_id, ""])
                        file.flush()
                        os.fsync(file.fileno())

                        logged_ids.remove(track_id)

            prev_positions[track_id] = cx

    if len(logged_ids) == 0:
        alert_played = False

    if current_state != last_state:
        print(f"ROOM: {current_state}")
        last_state = current_state

    color = (0, 0, 255) if current_state == "OCCUPIED" else (0, 255, 0)

    cv2.putText(
        annotated_frame,
        f"ROOM: {current_state}",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color,
        2
    )

    cv2.imshow("Smart Room (Final)", annotated_frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
file.close()
cv2.destroyAllWindows()
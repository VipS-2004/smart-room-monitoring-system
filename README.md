# 🚀 Smart Room Monitoring System (YOLOv8)

A real-time computer vision system that monitors room occupancy, detects entry/exit events, and prevents unauthorized access using YOLOv8.

---

## 🔍 Features

- 👁️ Real-time human detection using YOLOv8
- 🔄 Object tracking with unique IDs
- 🚪 Virtual line-based entry/exit detection
- 📊 Automatic CSV logging (ENTER / EXIT / BLOCKED_ENTRY)
- 🚨 Alert system with sound notification
- 📸 Captures image only during unauthorized entry attempts
- 🟢 Live room status display (EMPTY / OCCUPIED)

---

## 🧠 How It Works

- A virtual boundary line is defined
- When a person crosses the line:
  - If room is empty → ✅ ENTRY allowed
  - If room is occupied → ⛔ BLOCKED ENTRY + image captured
- All events are logged with timestamps

---

## 🛠️ Tech Stack

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- CSV Logging
- Winsound (Alert system)

---

## 📁 Output

### CSV Log Example

| Time | Event | Person_ID | Image |
|------|------|----------|--------|
| ... | ENTER | 1 | |
| ... | BLOCKED_ENTRY | 2 | blocked_2_103022.jpg |

---

## 📸 Demo

### 🖥️ Live Detection
![Detection](assets/demo.png)

### 🚨 Blocked Entry Capture
![Blocked Entry](assets/blocked_sample.jpg)

## ⚠️ Note

The YOLOv8 model weights (`yolov8n.pt`) are not included in this repository.

They will be automatically downloaded when you run the project for the first time.

---

## 🚀 Run the Project

```bash
pip install -r requirements.txt
python main.py
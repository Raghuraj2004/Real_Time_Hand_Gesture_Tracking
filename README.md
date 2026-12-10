# ✋ Real-Time Hand Gesture Tracking

A lightweight Computer Vision project built using Python, OpenCV, and MediaPipe to detect and track human hand gestures in real time using a webcam.

## 🚀 About the Project

This project detects human hands through a webcam and tracks their movements in real time. It uses MediaPipe for hand landmark detection and OpenCV for image processing.

The system identifies hand landmarks and counts fingers based on their positions.

## ✨ Features

- Real-time hand detection.
- 21 hand landmark tracking.
- Finger counting.
- Hand gesture recognition.
- Webcam-based tracking.
- Live visual output.

## 🛠️ Technologies Used

- Python
- OpenCV
- MediaPipe
- NumPy

## 📁 Project Structure

```text
Real_Time_Hand_Gesture_Tracking/
│
├── models/
│   └── hand_landmarker.task
│
├── main.py
├── hand_detector.py
├── gesture_recognition.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Raghuraj2004/Real_Time_Hand_Gesture_Tracking.git
```

### 2. Open project folder

```bash
cd Real_Time_Hand_Gesture_Tracking
```

### 3. Create virtual environment

```bash
python -m venv venv
```

### 4. Activate environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Project

```bash
python main.py
```

Make sure your webcam is connected and accessible.

## 🧠 How It Works

1. Captures video from the webcam.
2. Processes frames using OpenCV.
3. Detects hand landmarks using MediaPipe.
4. Tracks finger positions.
5. Counts fingers and identifies gestures.
6. Displays the result on the screen.

## 🔮 Future Improvements

- Gesture-based mouse control.
- Virtual keyboard.
- Volume control using hand gestures.
- Sign language recognition.

## 👨‍💻 Author

**Raghu Raj Pratap Singh**

GitHub: [Raghuraj2004](https://github.com/Raghuraj2004)

---

If you like this project, feel free to ⭐ the repository!
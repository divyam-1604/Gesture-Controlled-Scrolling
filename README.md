# 🖐️ Gesture Controlled Scrolling System

A Python-based Computer Vision project that allows users to control computer scrolling using hand gestures in real time.

This project uses **OpenCV, MediaPipe, and PyAutoGUI** to detect hand movements and perform scrolling operations without using a physical mouse.

## ✨ Features

- 👆 **Scroll Up:** Raise your index finger to scroll upward.
- ✊ **Scroll Down:** Make a fist to scroll downward.
- 📷 **Real-Time Hand Tracking:** Detects hand movements using your webcam.
- 🎯 **Gesture Recognition:** Identifies gestures using MediaPipe hand landmarks.
- ⚡ **Continuous Scrolling:** Provides smooth and repeated scrolling actions.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam access and image processing |
| MediaPipe | Hand landmark detection and tracking |
| PyAutoGUI | Mouse scrolling automation |
| Time | Controls scrolling intervals |

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
```

**2. Navigate to the project directory**

```bash
cd Gesture-Controlled-Scrolling
```

**3. Create a virtual environment**

```bash
python -m venv venv
```

**4. Activate the virtual environment**

Windows:

```bash
venv\Scripts\activate
```

**5. Install the required dependencies**

```bash
pip install -r requirements.txt
```

## ▶️ How to Run

Run the following command:

```bash
python app.py
```

Make sure your webcam is connected and accessible.

### 🎮 Gesture Controls

| Hand Gesture | Action |
|---|---|
| Index Finger Up | Scroll Up |
| Closed Fist | Scroll Down |
| Pinch Gesture | Stop Scrolling |
| Press Q | Exit Application |

## 🔍 How It Works

1. OpenCV captures real-time video through the webcam.
2. MediaPipe detects and tracks 21 hand landmarks.
3. Python processes the landmark coordinates to recognize hand gestures.
4. Gesture-based conditions determine the scrolling direction.
5. PyAutoGUI executes the corresponding scrolling action.

## 🚀 Future Improvements

- Add more hand gestures and controls.
- Integrate a Machine Learning model for gesture classification.
- Improve gesture recognition accuracy.
- Add customizable scrolling speed.
- Introduce additional computer control functionalities.


Learning new things this is the inital step many more are coming !!!!

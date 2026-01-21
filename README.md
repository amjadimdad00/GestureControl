# 🖐️ Gesture-Based Mouse Controller (Computer Vision)

A local-first, real-time hand gesture system that enables full mouse control using only hand movements captured via a webcam.
Built with MediaPipe Tasks, OpenCV, and custom mouse physics, this project focuses on precision, stability, and usability, not gimmicks.

---

## 🚀 Features

## Mouse Control (Hands Only)

- Smooth cursor movement using palm center tracking
- Left click (thumb + index pinch)
- Right click (thumb + ring pinch)
- Middle click (thumb + middle pinch)
- Scroll using two-finger gesture
- Intelligent gesture priority handling

## UX & Stability

- One Euro Filter for motion smoothing
- Acceleration-based mouse physics
- Dead-zone handling to prevent jitter
- Click cooldowns to avoid accidental input
- Visual HUD with motion trail & gesture state
- Local-only processing (no video stored or uploaded)

---

## 🧠 How It Works (High Level)

```bash
Webcam
↓
MediaPipe Hand Landmarker (21 landmarks)
↓
Gesture Classification (pinch, finger states)
↓
Motion Smoothing (One Euro Filter)
↓
Mouse Physics Engine
↓
OS Mouse Events
```

---

## 🛠️ Tech Stack

### Language :-

- Python

### Libraries :-

- OpenCV – webcam capture and visualization
- MediaPipe Tasks – high-accuracy hand landmark detection
- PyAutoGUI – OS-level mouse control
- NumPy – mathematical operations and utilities

### Core Concepts

- Real-time computer vision
- Signal smoothing using the One Euro Filter
- Gesture-based state machines
- Acceleration-based input physics
- Frame-safe timestamp handling

---

## 📁 Project Structure

```bash
gesturecontrol/
│
├── src/
│   ├── main.py                # Application entry point
│   ├── config.py              # All tunable parameters
│   ├── hand_tracker.py        # MediaPipe hand landmark detection
│   ├── gesture_classifier.py  # Gesture logic & state machine
│   ├── mouse_physics.py       # Cursor movement & acceleration
│   ├── smoothing.py           # One Euro Filter implementation
│   └── hud.py                 # On-screen visual feedback
│
├── hand_landmarker.task       # MediaPipe hand model
├── requirements.txt
└── README.md
```

---

## ✋ Gesture Map

| Gesture                   | Action       |
| ------------------------- | ------------ |
| All fingers up            | Move cursor  |
| Thumb + Index pinch       | Left click   |
| Thumb + Middle pinch      | Middle click |
| Thumb + Ring pinch        | Right click  |
| Index + Middle fingers up | Scroll       |
| No valid gesture          | Idle         |

> Gesture priority ensures clicks override movement and scrolling when detected.

---

## ⚙️ Configuration

All sensitivity, thresholds, and physics values are configurable in config.py:

- Cursor sensitivity & acceleration
- Pinch detection threshold
- Click cooldown timing
- Scroll speed
- Dead-zone handling
- FPS safety limits

This allows easy tuning per user or hardware setup.

---

## ▶️ How to Run

## 1. Create & Activate Virtual Environtment

```bash
python -m venv venv
venv\scripts\activate.bat
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Run the application

```bash
python main.py
```

---

## 🔒 Safety & Privacy

- Webcam input is processed locally only
- No frames are stored, recorded, or transmitted
- No cloud services involved
- PyAutoGUI failsafe disabled intentionally for uninterrupted control

Recommended usage:

- Short interaction sessions
- Adjustable sensitivity for comfort
- Keep keyboard/mouse as fallback

---

# 🧩 Why This Project Matters

This is not a demo toy.

It demonstrates:

- Practical computer vision usage
- Real-time system design
- Input device abstraction
- UX-aware gesture engineering
- Performance-conscious architecture

It’s suitable for:

- Accessibility research
- Human–computer interaction experiments
- Touchless interfaces
- Advanced portfolio showcasing CV + systems thinking

---

## 📜 License

This project is licensed under the [MIT LICENSE](LICENSE).
Feel free to use, modify, and share with attribution.

<p align="center"> Made with 💖 by <a href="https://amjadimdad00.vercel.app" target="_blank"><b>Amjad Imdad</b></a><br> ✨ Star this repo if you found it useful! ✨<br> <sub>Contributions, feedback & PRs are always welcome 🚀</sub> </p>

# 🎨 Air Drawing using Hand Gestures

Draw on a virtual canvas using only your hand movements. The project detects finger gestures with MediaPipe and lets users draw, erase, clear, change colors, and save drawings without touching the screen. :contentReference[oaicite:1]{index=1} :contentReference[oaicite:2]{index=2}

---

## ✨ Features

- ✍️ Draw using index finger
- 🎨 Multiple brush colors
- 🧽 Eraser
- 🗑️ Clear canvas
- 💾 Save drawing as PNG
- 📷 Live webcam drawing
- 👆 Finger gesture recognition

---

## 🛠️ Technologies

- Python
- OpenCV
- MediaPipe
- NumPy

---

## 📦 Installation

```bash
pip install opencv-python mediapipe numpy
```

---

## ▶️ Run

```bash
python air_drawing.py
```

---

## 🎮 Controls

### Selection Mode
Raise Index + Middle Finger

- Blue
- Green
- Red
- Yellow
- Eraser
- Clear Canvas
- Save Drawing

### Drawing Mode
Raise only Index Finger

Draw freely on the virtual canvas.

---

## 📁 Project Structure

```
air_drawing.py
drawings/
README.md
```

Saved drawings are automatically stored inside the **drawings/** folder.

---

## 🚀 Future Improvements

- Brush size adjustment
- Shape drawing
- Undo/Redo
- Text tool
- Color picker
- Multi-user mode

---

## 📷 Output

Interactive virtual drawing application controlled completely by hand gestures.

---

## 👨‍💻 Author

Built using Python and Computer Vision.

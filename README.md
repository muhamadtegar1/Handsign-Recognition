# Real-Time BISINDO Sign Language Recognition using YOLOv8

A deep learning system for real-time Indonesian Sign Language (BISINDO) alphabet recognition, built to bridge the communication gap between the deaf/hard-of-hearing community and the general public.

## Demo

| Gesture Detection | Evaluation Metrics |
|---|---|
| ![Detection Example](assets/demo.jpg) | ![Metrics](assets/metrik_evaluasi.png) |

**Confusion Matrix:**

![Confusion Matrix](assets/confusion_matrix.png)

---

## Results

| Metric | Value |
|---|---|
| **mAP@50** | 94.7% |
| **Precision** | 91.1% |
| **Recall** | 91.7% |
| **Inference Speed** | 2.1 ms/frame |
| **Model Size** | 6.0 MB |

Exceeds the 90% accuracy target while running at **real-time speed (>30 FPS)** on a standard consumer laptop without a dedicated GPU.

---

## How It Works

1. **Dataset:** 2,587 BISINDO images covering all 26 alphabet letters (A-Z) from Roboflow
2. **Model:** YOLOv8 Nano fine-tuned via Transfer Learning (trained on Google Colab with Tesla T4 GPU, 50 epochs)
3. **Inference:** Real-time webcam input processed at 2.1ms per frame
4. **Word Construction Logic:** Timer-based system — hold a gesture stable for 1.5 seconds to register a letter, with a 2-second cooldown to prevent false positives

---

## Features

- Real-time detection of 26 BISINDO alphabet gestures via webcam
- Timer-based word construction (hold gesture 1.5s to register)
- Visual feedback: bounding box, confidence score, loading bar, and status indicator
- Scrollable text display for long words
- Auto-screenshot on each successful letter detection
- Keyboard controls: `Space` (add space), `Backspace` (delete last char), `C`/`Del` (clear all), `Q` (quit)

---

## Tech Stack

- **Python 3.10**
- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- **OpenCV** — video capture and image processing
- **CVZone** — visualization helpers
- **NumPy** — matrix operations
- **Google Colab** — model training (NVIDIA Tesla T4 GPU)
- **Roboflow** — dataset management

---

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application (webcam required)
python main.py
```

> **Note:** Place `best.pt` in the same directory as `main.py` before running.

---

## Dataset

- **Source:** Roboflow BISINDO Dataset v3
- **Total:** 2,587 images, 26 classes (A–Z)
- **Split:** 70% train / 20% validation / 10% test
- **Input size:** 640×640 pixels

---

## About

This project was developed as part of the **Research and Innovation in Information Systems (RSIC)** course at **Universitas Hasanuddin** (Semester 5).

- **Author:** Muh. Tegar Adyaksa (H071231093)
- **Advisor:** Dr. Eng. Supri Bin Hj Amir, M.Eng
- **Program:** Sistem Informasi, FMIPA, Universitas Hasanuddin

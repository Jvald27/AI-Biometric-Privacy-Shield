# 🛡️ AI Biometric Privacy Shield
**A Real-Time Identity-Aware Redaction System**

## 📖 Overview
This system provides an advanced privacy layer for video feeds by moving beyond simple face detection. By utilizing **128-dimensional facial embeddings**, the application identifies an authorized "Master User" and automatically blurs any other individuals who enter the camera frame in real-time. 

This project solves the "Identity Persistence" challenge, ensuring the AI remains locked on a specific biometric profile even in dynamic or crowded environments.

## 🚀 Key Features
* **Biometric Enrollment:** A secure 5-second registration phase to generate and log unique user encodings.
* **Selective Redaction:** Real-time Gaussian blurring applied strictly to unauthorized "Intruder" faces while keeping the user clear.
* **High-Speed Optimization:** Implemented 0.25x frame downsampling and a "Process-Every-Other-Frame" logic to ensure high FPS on standard hardware.
* **Identity Persistence:** Utilizes Euclidean distance comparisons to maintain identity stability across video frames.

## 🛠️ Tech Stack
* **Python 3.12**
* **OpenCV:** High-performance image processing, frame manipulation, and redaction.
* **Face_Recognition (Dlib):** Deep learning models for HOG-based face detection and facial feature encoding.
* **NumPy:** Matrix operations for high-speed coordinate scaling and distance math.



## ⚡ Technical Optimizations
To achieve production-level performance on consumer CPUs, the following optimizations were implemented:
1.  **Downsampling Logic:** The AI performs detection and encoding on a 0.25x scaled image (reducing the pixel processing load by 93.75%) before mapping the coordinates back to the full-resolution display.
2.  **Computational Recovery:** A frame-skipping toggle allows the system to alternate between detection and display-only cycles, preventing thermal throttling and maintaining a smooth visual output.

## 📥 Installation & Usage
1. **Clone & Setup:**
   ```bash
   git clone [https://github.com/josev/AI_Privacy_Filter.git](https://github.com/josev/AI_Privacy_Filter.git)
   pip install -r requirements.txt
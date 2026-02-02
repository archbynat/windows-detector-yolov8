# 🪟 Windows Detection System (YOLOv8 + ROS2)

This repository contains a Computer Vision project developed for the **Hardware II** course at **IAAC** (Institute for Advanced Architecture of Catalonia).

The goal of the project is to detect architectural elements (specifically **windows**) in video streams of Barcelona facades using a custom-trained **YOLOv8** model running on a **ROS2** environment via WSL.

<img width="808" height="877" alt="Captura de pantalla 2026-02-02 220855" src="https://github.com/user-attachments/assets/ce376661-b04b-4b9b-80f2-c1688e259851" />

## 🚀 Project Overview

* **Model:** YOLOv8 (fine-tuned on a custom dataset via Roboflow).
* **Environment:** Ubuntu (WSL2) with ROS2 Humble.
* **Task:** Object Detection (Class: `window`).
* **Input:** MP4 Video (Barcelona Walking Tour).
* **Output:** Real-time inference with bounding boxes.

## 📂 Repository Structure

| File | Description |
| :--- | :--- |
| `best.pt` | The trained YOLOv8 weights (the "brain" of the project). |
| `probar_video.py` | Python script to run inference on video files using `ultralytics`. |
| `validator.py` | A debugging script to audit the dataset and verify label integrity. |
| `reporte_analisis.txt` | Automated log generated during the dataset debugging process. |

## 🛠️ Workflow

1.  **Dataset Preparation:** Collected and annotated images using **Roboflow**.
2.  **Training:** Fine-tuned the YOLOv8 model on the custom dataset.
3.  **Debugging:** Used `validator.py` to check for null images and path consistency.
4.  **Inference:** Deployed the model using `probar_video.py` to detect windows in street-view videos.

## 💻 How to Run (Local)

To test the model on your own machine:

```bash
# 1. Install dependencies
pip install ultralytics opencv-python

# 2. Run inference on a video
python3 probar_video.py

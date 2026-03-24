"""
Object Detection with WebCam using YOLO-World

Author: Uwe Sterr (with assistance from GitHub Copilot)
Date: January 8, 2026
Environment: data7_conda_env
Activate with: micromamba activate data7_conda_env

This script performs real-time object detection using your webcam and the YOLO-World model.
YOLO-World is a zero-shot object detector that can detect custom objects you define.

WHAT THIS SCRIPT DOES:
- Captures live video from your webcam
- Detects objects in real-time using YOLO-World
- Displays bounding boxes and labels around detected objects
- Prints performance statistics (speed) once per second

HOW TO ADD OBJECTS TO DETECT:
- Find the model.set_classes() section (around line 22)
- Add your object names as strings in the list
- Example: model.set_classes(["person", "laptop", "coffee cup", "your custom object"])
- You can add ANY object name - the model will try to detect it!

WHERE TO SET THE CONFIDENCE LEVEL:
- Find the line: results = model(frame, stream=True, conf=0.18, verbose=False)
- Change the conf= parameter (currently 0.18 = 18% confidence)
- Higher values (e.g., 0.88 for 88%) = fewer false positives, might miss some objects
- Lower values (e.g., 0.1 for 10%) = more detections, but more false positives
- Recommended range: 0.1 to 0.5 for general use

CONTROLS:
- Press 'q' to quit the application
"""

import cv2
import torch
import time
from ultralytics import YOLOWorld  # Note: Import YOLOWorld, not YOLO

def run_custom_detection():
    # Use M3 GPU
    device = 'mps' if torch.backends.mps.is_available() else 'cpu'

    # Load YOLO-World (v8 version is the current standard for this)
    # 'yolov8l-world.pt' is the Large version. 
    # It is smarter but might be slightly slower. If it lags, try 'yolov8s-world.pt'
    model = YOLOWorld('yolov8l-world.pt') 
    model.to(device)

    # ---------------------------------------------------------
    # DEFINE YOUR VOCABULARY HERE
    # You can list ANYTHING. The model will look for these specific things.
    # ---------------------------------------------------------
    model.set_classes([
        "person", "bicycle", "car", "motorcycle", "airplane", "bus", "train", "truck", "boat",
        "traffic light", "stop sign", "bench", "bird", "cat", "dog", "horse", "sheep", "cow",
        "backpack", "umbrella", "handbag", "tie", "suitcase", "bottle", "wine glass", "cup",
        "fork", "knife", "spoon", "bowl", "banana", "apple", "sandwich", "orange", "broccoli",
        "pizza", "donut", "cake", "chair", "couch", "bed", "table", "laptop", "mouse", "keyboard",
        "monitor", "cell phone", "book", "clock", "scissors", "teddy bear", "hair dryer", "toothbrush",
        "keys", "wallet", "credit card", "coffee mug", "iphone", "eyes"
    ])

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    while True:
        success, frame = cap.read()
        if not success: break

        # Run inference
        # conf=0.88 sets detection threshold to 88% confidence
        results = model(frame, stream=True, conf=0.18, verbose=False)

        for r in results:
            annotated_frame = r.plot()

        cv2.imshow('YOLO-World Custom Detector', annotated_frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == '__main__':
    run_custom_detection()
"""
# -*- coding: utf-8 -*-
Time    : 2024-05-23 0:09
file1    : ai_player
file    : read_image.py
                                    ——李龙先生
"""
import cv2
from ultralytics import YOLO

# Load a pretrained YOLOv8n model
model = YOLO("runs/detect/train/weights/best.pt")

# Read an image using OpenCV
source = cv2.imread("G:\\python_workspace\\ai_player\\video\image\\360.jpg")

# Run inference on the source
results = model(source)  # list of Results objects




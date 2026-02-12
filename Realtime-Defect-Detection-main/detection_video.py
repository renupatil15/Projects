import cv2 as cv
import cvzone
from ultralytics import YOLO
import math
from sort import *
import numpy as np

cap = cv.VideoCapture('conveyor_belt_1.mp4')

model = YOLO('best_2.pt')
classnames = model.names
print("Detected Classes:", classnames)
tracker = Sort(max_age=20, min_hits=3)
defect_counter = []

while True:
    ret, img = cap.read()
    if not ret:
        cap = cv.VideoCapture('conveyor_belt_2.mp4')
        continue

    detections = np.empty((0, 5))

    scale_percent = 125
    width = int(img.shape[1] * scale_percent / 100)
    height = int(img.shape[0] * scale_percent / 100)
    img = cv.resize(img, (width, height), interpolation=cv.INTER_LINEAR)

    results = model(img, imgsz=640, conf=0.4)
    for info in results:
        boxes = info.boxes
        for box in boxes:
            x1, y1, x2, y2 = box.xyxy[0]
            confidence = box.conf[0]
            class_detect = int(box.cls[0])
            class_name = classnames[class_detect]
            conf = math.ceil(confidence * 100)

            x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
            w, h = x2 - x1, y2 - y1

            if class_name == 'defect' and conf >= 20:  
                cvzone.cornerRect(img, [x1, y1, w, h], colorC=(0, 0, 255), rt=7)
                cvzone.putTextRect(img, f'{class_name} {conf}%', [x1, y1 - 12], scale=2, thickness=2)

            if class_name == 'ball_bearing' and conf >= 40:  
                cvzone.cornerRect(img, [x1, y1, w+160, h+160], colorC=(255, 0, 0), rt=7)
                cvzone.putTextRect(img, f'{class_name} {conf}%', [x1, y1 - 12], scale=2, thickness=2)

                for inner_box in boxes:
                    x1_def, y1_def, x2_def, y2_def = inner_box.xyxy[0]
                    conf_def = inner_box.conf[0]
                    class_def = int(inner_box.cls[0])  
                    class_name_def = classnames[class_def]

                    x1_def, y1_def, x2_def, y2_def = int(x1_def), int(y1_def), int(x2_def), int(y2_def)

                    if class_name_def == 'defect' and conf_def >= 40:
                        if x1 <= x1_def <= x2 and y1 <= y1_def <= y2:
                            cvzone.cornerRect(img, [x1_def, y1_def, x2_def - x1_def, y2_def - y1_def], 
                                              colorC=(0, 0, 255), rt=5)
                            cvzone.putTextRect(img, f'{class_name_def} {conf}%', [x1_def, y1_def - 12], scale=2, thickness=2)

    cv.imshow('Ball Bearing Defect Detection', img)
    cv.waitKey(1)
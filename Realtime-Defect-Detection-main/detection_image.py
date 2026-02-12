import cv2 as cv
import cvzone
from ultralytics import YOLO
import math
import numpy as np

model = YOLO('best_2.pt')
classnames = model.names

def detect_defects(image_path, output_path="output.jpg"):
    img = cv.imread(image_path)
    if img is None:
        print("Error: Unable to read image. Check the file path!")
        return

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

    cv.imshow('Defect Detection', img)
    cv.waitKey(0)
    cv.destroyAllWindows()

image_path = input("Image Path: ")
detect_defects(image_path)

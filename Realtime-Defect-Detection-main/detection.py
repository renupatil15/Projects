# import cv2 as cv
# import cvzone
# from ultralytics import YOLO
# import math
# from sort import *
# import numpy as np


# # Load Video
# cap = cv.VideoCapture('conveyor_belt_1.mp4')

# # Load Trained Model
# model = YOLO('best.pt')

# # Print Class Names
# classnames = model.names
# print("Detected Classes:", classnames)

# # Tracker Setup
# tracker = Sort(max_age=20, min_hits=3)

# # Line for Counting (x1, y1, x2, y2)
# # line = [1100, 0, 1100, 900]
# line = [500, 0, 500, 400]

# counterin = []

# while True:
#     ret, img = cap.read()

#     if not ret:
#         cap = cv.VideoCapture('conveyor_belt_1.mp4')  # Restart video if finished
#         continue

#     detections = np.empty((0, 5))

#     # YOLOv8 Detection
#     results = model(img, stream=True)
#     for info in results:
#         boxes = info.boxes
#         for box in boxes:
#             x1, y1, x2, y2 = box.xyxy[0]
#             confidence = box.conf[0]
#             class_detect = int(box.cls[0])  # Get class index
#             class_name = classnames[class_detect]
#             conf = math.ceil(confidence * 100)

#             if class_name == 'defective-part' and conf >= 80:
#                 x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)

#                 current_detections = np.array([x1, y1, x2, y2, conf])
#                 detections = np.vstack((detections, current_detections))

#                 # Draw Boxes
#                 w, h = x2 - x1, y2 - y1
#                 cvzone.cornerRect(img, [x1, y1, w, h], rt=5)
#                 cvzone.putTextRect(img, f'{class_name} {conf}%', [x1, y1 - 12], scale=2, thickness=2)

#     # Update Tracker
#     tracker_result = tracker.update(detections)

#     # Draw Line
#     cv.line(img, (line[0], line[1]), (line[2], line[3]), (0, 255, 255), 5)

#     for track in tracker_result:
#         x1, y1, x2, y2, track_id = track
#         x1, y1, x2, y2, track_id = int(x1), int(y1), int(x2), int(y2), int(track_id)
#         w, h = x2 - x1, y2 - y1
#         cx, cy = x1 + w // 2, y1 + h // 2

#         cvzone.putTextRect(img, f'ID: {track_id}', [x1, y1 - 50], scale=2, thickness=2)
#         cv.circle(img, (cx, cy), 8, (0, 255, 255), -1)

#         # Count Meat Pieces
#         if line[1] < cy < line[3] and line[2] - 10 < cx < line[2] + 10:
#             cv.line(img, (line[0], line[1]), (line[2], line[3]), (0, 0, 255), 10)
#             if counterin.count(track_id) == 0:
#                 counterin.append(track_id)

#     # Display Count
#     cvzone.putTextRect(img, f'Total Meat Pieces: {len(counterin)}', [250, 17], thickness=2, scale=1.65, border=1)

#     # Show Frame
#     cv.imshow('Meat Detection', img)
#     cv.waitKey(1)





# # import torch
# # print(torch.cuda.is_available())  # Should return True
# # print(torch.cuda.device_count())  # Should return the number of GPUs
# # print(torch.cuda.get_device_name(0))  # Should print your GPU name



# ====================================================



# import cv2 as cv
# import cvzone
# from ultralytics import YOLO
# import math
# from sort import *
# import numpy as np

# # Load Video
# cap = cv.VideoCapture('conveyor_belt_1.mp4')  # Update with your ball bearing video

# # Load Trained Model
# model = YOLO('best_2.pt')  # Use trained YOLOv8 model

# # Print Class Names
# classnames = model.names
# print("Detected Classes:", classnames)

# # Tracker Setup
# tracker = Sort(max_age=20, min_hits=3)

# defect_counter = []

# while True:
#     ret, img = cap.read()
#     if not ret:
#         cap = cv.VideoCapture('conveyor_belt_1.mp4')  # Restart video if finished
#         continue
    
#     detections = np.empty((0, 5))

#     # YOLOv8 Detection
#     results = model(img, stream=True)
#     for info in results:
#         boxes = info.boxes
#         for box in boxes:
#             x1, y1, x2, y2 = box.xyxy[0]
#             confidence = box.conf[0]
#             class_detect = int(box.cls[0])  # Get class index
#             class_name = classnames[class_detect]
#             conf = math.ceil(confidence * 100)

#             if class_name == 'defect' and conf >= 80:  # Change class name to match your dataset
#                 x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
#                 current_detections = np.array([x1, y1, x2, y2, conf])
#                 detections = np.vstack((detections, current_detections))

#                 # Draw Boxes
#                 w, h = x2 - x1, y2 - y1
#                 cvzone.cornerRect(img, [x1, y1, w, h], rt=5)
#                 cvzone.putTextRect(img, f'{class_name} {conf}%', [x1, y1 - 12], scale=2, thickness=2)

#             if class_name == 'ball_bearing' and conf >= 80:  # Change class name to match your dataset
#                 x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
#                 current_detections = np.array([x1, y1, x2, y2, conf])
#                 detections = np.vstack((detections, current_detections))

#                 # Draw Boxes
#                 w, h = x2 - x1, y2 - y1
#                 cvzone.cornerRect(img, [x1, y1, w, h], rt=5)
#                 cvzone.putTextRect(img, f'{class_name} {conf}%', [x1, y1 - 12], scale=2, thickness=2)

#     # Update Tracker
#     tracker_result = tracker.update(detections)

#     for track in tracker_result:
#         x1, y1, x2, y2, track_id = track
#         x1, y1, x2, y2, track_id = int(x1), int(y1), int(x2), int(y2), int(track_id)
#         w, h = x2 - x1, y2 - y1
#         cx, cy = x1 + w // 2, y1 + h // 2

#         cvzone.putTextRect(img, f'ID: {track_id}', [x1, y1 - 50], scale=2, thickness=2)
#         cv.circle(img, (cx, cy), 8, (0, 0, 255), -1)

#         # Count Defective Bearings
#         if defect_counter.count(track_id) == 0:
#             defect_counter.append(track_id)

#     # Display Defect Count
#     cvzone.putTextRect(img, f'Total Defective Bearings: {len(defect_counter)}', [50, 50], thickness=2, scale=1.65, border=1)

#     # Show Frame
#     cv.imshow('Ball Bearing Defect Detection', img)
#     cv.waitKey(1)
#






# ===================Detecting defects if results wali thing uncommented=================================






# import cv2 as cv
# import cvzone
# from ultralytics import YOLO
# import math
# from sort import *
# import numpy as np

# # Load Video
# cap = cv.VideoCapture('conveyor_belt_1.mp4')  # Update with your ball bearing video

# # Load Trained Model
# model = YOLO('best_2.pt')  # Use trained YOLOv8 model

# print(model.names)

# # Print Class Names
# classnames = model.names
# print("Detected Classes:", classnames)

# # Tracker Setup
# tracker = Sort(max_age=20, min_hits=3)

# defect_counter = []

# while True:
#     ret, img = cap.read()
#     if not ret:
#         cap = cv.VideoCapture('conveyor_belt_1.mp4')  # Restart video if finished
#         continue
    
#     detections = np.empty((0, 5))
#     ball_bearings = []  # Store detected ball bearing bounding boxes
    
#     # YOLOv8 Detection
#     results = model(img, stream=True)
#     # results = model(img, imgsz=1280)

#     for info in results:
#         boxes = info.boxes
#         for box in boxes:
#             x1, y1, x2, y2 = box.xyxy[0]
#             confidence = box.conf[0]
#             class_detect = int(box.cls[0])  # Get class index
#             class_name = classnames[class_detect]
#             conf = math.ceil(confidence * 100)

#             # Detect Ball Bearings First
#             if class_name == 'ball_bearing' and conf >= 80:
#                 x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
#                 ball_bearings.append((x1, y1, x2, y2))  # Store bounding box

#                 # Draw Ball Bearing Box
#                 w, h = x2 - x1, y2 - y1
#                 cvzone.cornerRect(img, [x1, y1, w, h], rt=5)
#                 cvzone.putTextRect(img, f'{class_name} {conf}%', [x1, y1 - 12], scale=2, thickness=2)
    
#     # Now Detect Defects within Ball Bearings
#     for info in results:
#         boxes = info.boxes
#         for box in boxes:
#             x1, y1, x2, y2 = box.xyxy[0]
#             confidence = box.conf[0]
#             class_detect = int(box.cls[0])  # Get class index
#             class_name = classnames[class_detect]
#             conf = math.ceil(confidence * 100)

#             if class_name == 'defect' and conf >= 40:
#                 x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                
#                 # Check if defect is inside any detected ball bearing
#                 for bx1, by1, bx2, by2 in ball_bearings:
#                     if bx1 <= x1 and by1 <= y1 and bx2 >= x2 and by2 >= y2:  # Defect inside ball bearing
#                         current_detections = np.array([x1, y1, x2, y2, conf])
#                         detections = np.vstack((detections, current_detections))

#                         # Draw Defect Box
#                         w, h = x2 - x1, y2 - y1
#                         cvzone.cornerRect(img, [x1, y1, w, h], rt=5, colorR=(0, 0, 255))
#                         cvzone.putTextRect(img, f'{class_name} {conf}%', [x1, y1 - 12], scale=2, thickness=2, colorR=(0, 0, 255))
#                         break  # No need to check more ball bearings
    
#     # Update Tracker
#     tracker_result = tracker.update(detections)

#     for track in tracker_result:
#         x1, y1, x2, y2, track_id = track
#         x1, y1, x2, y2, track_id = int(x1), int(y1), int(x2), int(y2), int(track_id)
#         w, h = x2 - x1, y2 - y1
#         cx, cy = x1 + w // 2, y1 + h // 2

#         cvzone.putTextRect(img, f'ID: {track_id}', [x1, y1 - 50], scale=2, thickness=2)
#         cv.circle(img, (cx, cy), 8, (0, 0, 255), -1)

#         # Count Defective Bearings
#         if defect_counter.count(track_id) == 0:
#             defect_counter.append(track_id)

#     # Display Defect Count
#     # cvzone.putTextRect(img, f'Total Defective Bearings: {len(defect_counter)}', [50, 50], thickness=2, scale=1.65, border=1)

#     # Show Frame
#     cv.imshow('Ball Bearing Defect Detection', img)
#     cv.waitKey(1)










# # ============================Fully Working Just commented for minute changes=======================================




import cv2 as cv
import cvzone
from ultralytics import YOLO
import math
from sort import *
import numpy as np

# Below Line for the Video
cap = cv.VideoCapture('conveyor_belt_1.mp4')

# Below Line for the Camera
# cap = cv.VideoCapture(0)

model = YOLO('best_2.pt')
classnames = model.names
print("Detected Classes:", classnames)
tracker = Sort(max_age=20, min_hits=3)
defect_counter = []

while True:
    ret, img = cap.read()
    if not ret:
        # Below Line for the Video
        cap = cv.VideoCapture('conveyor_belt_1.mp4')

        # Below Line for the Camera
        cap = cv.VideoCapture(0)
        continue

    detections = np.empty((0, 5))

    scale_percent = 125
    width = int(img.shape[1] * scale_percent / 100)
    height = int(img.shape[0] * scale_percent / 100)
    img = cv.resize(img, (width, height), interpolation=cv.INTER_LINEAR)

    results = model(img, imgsz=1280, conf=0.4)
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





# ============================ phone webcam working code =======================================



# import cv2 as cv
# import cvzone
# from ultralytics import YOLO
# import math
# import numpy as np
# from sort import *

# # 🔹 Replace this URL with your mobile IP Webcam URL
# mobile_camera_url = "http://192.168.65.6:8080//video"

# # Load YOLO model
# model = YOLO("best_2.pt")  
# classnames = model.names
# tracker = Sort(max_age=20, min_hits=3)

# # Start video capture from mobile camera
# cap = cv.VideoCapture(mobile_camera_url)

# while True:
#     ret, img = cap.read()
#     if not ret:
#         print("Failed to capture image. Check your mobile camera connection.")
#         continue

#     detections = np.empty((0, 5))

#     # Resize image for better performance
#     scale_percent = 125
#     width = int(img.shape[1] * scale_percent / 100)
#     height = int(img.shape[0] * scale_percent / 100)
#     img = cv.resize(img, (width, height), interpolation=cv.INTER_LINEAR)

#     # Run YOLO model
#     results = model(img, imgsz=1280, conf=0.4)
#     for info in results:
#         boxes = info.boxes
#         for box in boxes:
#             x1, y1, x2, y2 = box.xyxy[0]
#             confidence = box.conf[0]
#             class_detect = int(box.cls[0])
#             class_name = classnames[class_detect]
#             conf = math.ceil(confidence * 100)

#             x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
#             w, h = x2 - x1, y2 - y1

#             # If defect is detected
#             if class_name == 'defect' and conf >= 20:  
#                 cvzone.cornerRect(img, [x1, y1, w, h], colorC=(0, 0, 255), rt=7)
#                 cvzone.putTextRect(img, f'{class_name} {conf}%', [x1, y1 - 12], scale=2, thickness=2)

#             # If ball bearing is detected
#             if class_name == 'ball_bearing' and conf >= 40:  
#                 cvzone.cornerRect(img, [x1, y1, w+160, h+160], colorC=(255, 0, 0), rt=7)
#                 cvzone.putTextRect(img, f'{class_name} {conf}%', [x1, y1 - 12], scale=2, thickness=2)

#     cv.imshow('Mobile Camera - Ball Bearing Defect Detection', img)
#     if cv.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv.destroyAllWindows()

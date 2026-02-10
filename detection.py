from ultralytics import YOLO

import cv2

model=YOLO("yolov8n.pt")

def detect_and_count(frame):
    
    results=model(frame)

    vehicle_count=0

    for r in results:

        for box in r.boxes:

            cls=int(box.cls[0])

            label=model.names[cls]

            if label in ["car","truck","bus","bike"]:
                
                vehicle_count+=1

                x1,y1,x2,y2=map(int,box.xyxy[0])

                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

                cv2.putText(frame,label,(x1,y1-5),
                
                cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),2)


    return frame,vehicle_count



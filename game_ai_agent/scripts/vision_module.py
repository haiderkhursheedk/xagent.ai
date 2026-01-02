import torch
import cv2

class VisionModule:
    def __init__(self, model_path="models/game_object_detector.pt"):
        # Load YOLOv5 model
        self.model = torch.hub.load('ultralytics/yolov5', 'custom', path=model_path)

    def detect_objects(self, frame):
        # Detect objects in the frame
        results = self.model(frame)
        return results.pandas().xyxy[0]  # Return detected objects as a DataFrame

    def draw_boxes(self, frame, detections):
        # Draw bounding boxes on the frame
        for _, detection in detections.iterrows():
            x1, y1, x2, y2 = int(detection['xmin']), int(detection['ymin']), int(detection['xmax']), int(detection['ymax'])
            label = detection['name']
            confidence = detection['confidence']
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"{label} {confidence:.2f}", (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
        return frame
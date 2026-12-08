"""Train a YOLOv8 model on the PPE dataset."""
from ultralytics import YOLO

if __name__ == "__main__":
    model = YOLO("yolov8n.pt")
    model.train(data="data.yaml", epochs=100, imgsz=640)
    # Best weights: runs/detect/train/weights/best.pt

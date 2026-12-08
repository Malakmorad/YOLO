"""Run inference and save the annotated image."""
import sys
import cv2
from ultralytics import YOLO

WEIGHTS = "runs/detect/train/weights/best.pt"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Usage: python predict.py path/to/image.jpg [output.jpg]")
    source = sys.argv[1]
    output = sys.argv[2] if len(sys.argv) > 2 else "output.jpg"

    model = YOLO(WEIGHTS)
    results = model(source)
    annotated = results[0].plot()  # boxes + class labels + confidence scores
    cv2.imwrite(output, annotated)
    print(f"Saved: {output}")

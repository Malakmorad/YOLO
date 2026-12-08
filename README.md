# YOLOv8 Object Detection: Person and PPE Detection

Detect persons and personal protective equipment (PPE) such as hard hats, gloves, masks, and vests using a custom-trained [YOLOv8](https://github.com/ultralytics/ultralytics) model. This repository covers converting PascalVOC annotations to YOLO format, training, inference, and visualization.

## Classes

| ID | Class |
|----|-------|
| 0 | Person |
| 1 | Hard-hat |
| 2 | Gloves |
| 3 | Mask |
| 4 | Glasses |
| 5 | Boots |
| 6 | Vest |
| 7 | PPE-suit |
| 8 | Ear-protector |
| 9 | Safety-harness |

## Project Structure

```
.
├── convert_voc_to_yolo.py
├── train.py
├── predict.py
├── data.yaml
├── requirements.txt
├── dataset/
│   ├── images/{train,val}/
│   ├── XML_Labels/        # original PascalVOC annotations
│   └── labels/{train,val}/
└── README.md
```

## Installation

```bash
git clone https://github.com/Malakmorad/YOLO.git
cd YOLO
pip install -r requirements.txt
```

## Usage

1. Convert annotations (class names in the XML must match exactly):
   ```bash
   python convert_voc_to_yolo.py dataset/XML_Labels dataset/labels
   ```
   Then arrange the resulting `.txt` files into `dataset/labels/train` and `dataset/labels/val`, matching the image split.
2. Train:
   ```bash
   python train.py
   ```
3. Predict and visualize:
   ```bash
   python predict.py path/to/image.jpg output.jpg
   ```

## Results

<The project demonstrates the effectiveness of YOLOv8 for detecting persons and PPE items. Results include high-confidence detections for various safety equipment in real-world images.. -->

## License

MIT License. See [LICENSE](LICENSE).

## Acknowledgments

Thanks to [Ultralytics](https://github.com/ultralytics/ultralytics) for the YOLOv8 framework.


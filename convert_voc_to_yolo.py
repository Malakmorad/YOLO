"""Convert PascalVOC XML annotations to YOLO format."""
import os
import sys
import xml.etree.ElementTree as ET

CLASSES = ["Person", "Hard-hat", "Gloves", "Mask", "Glasses",
           "Boots", "Vest", "PPE-suit", "Ear-protector", "Safety-harness"]


def convert(xml_dir, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    count = 0
    for fname in os.listdir(xml_dir):
        if not fname.endswith(".xml"):
            continue
        root = ET.parse(os.path.join(xml_dir, fname)).getroot()
        w = int(root.find("size/width").text)
        h = int(root.find("size/height").text)
        lines = []
        for obj in root.iter("object"):
            name = obj.find("name").text.strip()
            if name not in CLASSES:
                print(f"Skipping unknown class '{name}' in {fname}")
                continue
            box = obj.find("bndbox")
            xmin, ymin = float(box.find("xmin").text), float(box.find("ymin").text)
            xmax, ymax = float(box.find("xmax").text), float(box.find("ymax").text)
            xc, yc = (xmin + xmax) / 2 / w, (ymin + ymax) / 2 / h
            bw, bh = (xmax - xmin) / w, (ymax - ymin) / h
            lines.append(f"{CLASSES.index(name)} {xc:.6f} {yc:.6f} {bw:.6f} {bh:.6f}")
        with open(os.path.join(out_dir, fname.replace(".xml", ".txt")), "w") as f:
            f.write("\n".join(lines))
        count += 1
    print(f"Converted {count} files -> {out_dir}")


if __name__ == "__main__":
    xml_dir = sys.argv[1] if len(sys.argv) > 1 else "dataset/XML_Labels"
    out_dir = sys.argv[2] if len(sys.argv) > 2 else "dataset/labels"
    convert(xml_dir, out_dir)

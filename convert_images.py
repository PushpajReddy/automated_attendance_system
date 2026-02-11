import os
from PIL import Image

DATASET_DIR = "dataset"

for root, dirs, files in os.walk(DATASET_DIR):
    for file in files:
        if file.lower().endswith((".jpg", ".jpeg", ".png")):
            path = os.path.join(root, file)
            try:
                img = Image.open(path).convert("RGB")
                img.save(path, "JPEG")
                print(f"Converted: {path}")
            except Exception as e:
                print(f"Failed: {path} -> {e}")

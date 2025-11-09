# ift/utils.py
from PIL import Image, ExifTags
import os

def open_image(path):
    try:
        return Image.open(path).convert("RGB")
    except Exception as e:
        raise IOError(f"Cannot open image {path}: {e}")

def ensure_dir(path):
    os.makedirs(path, exist_ok=True)

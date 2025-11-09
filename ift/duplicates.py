# ift/duplicates.py
from imagehash import phash
from PIL import Image

def compute_phash(path_or_pil):
    if isinstance(path_or_pil, str):
        img = Image.open(path_or_pil).convert("RGB")
    else:
        img = path_or_pil
    return phash(img)

def hamming_distance(hash1, hash2):
    # imagehash object supports - operator but simple:
    return (hash1 - hash2)

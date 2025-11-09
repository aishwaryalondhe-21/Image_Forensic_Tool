# ift/hashing.py
import hashlib
import imagehash
from PIL import Image

def md5_of_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def sha256_of_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()

def phash_pil(img: Image.Image):
    """Compute perceptual hash (phash) from a PIL Image"""
    return str(imagehash.phash(img))

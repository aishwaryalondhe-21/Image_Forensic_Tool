# ift/lsb_check.py
import numpy as np
from PIL import Image

def lsb_noise_ratio(img: Image.Image):
    """
    Compute proportion of LSB bits that are not purely random-looking:
    - Convert to grayscale, look at least significant bit plane, compute run-length/uniformity.
    This is heuristic, not proof.
    """
    arr = np.array(img.convert("L"))
    lsb = arr & 1  # 0/1
    ones = lsb.sum()
    total = lsb.size
    ratio = ones / total
    # For natural images ratio usually ~0.4-0.6. extreme values may indicate stego or heavy processing.
    return {"lsb_ones_ratio": float(ratio), "total_bits": int(total)}

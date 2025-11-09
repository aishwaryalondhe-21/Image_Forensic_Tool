# ift/metadata.py
import piexif
from PIL import Image
from datetime import datetime

def extract_exif(path):
    """Return a dict of EXIF tags (human-readable) if present."""
    try:
        exif_dict = piexif.load(path)
    except Exception:
        return {}
    out = {}
    # Combine 0th, Exif, GPS IFDs
    for ifd in ("0th", "Exif", "GPS", "1st"):
        for tag, val in exif_dict.get(ifd, {}).items():
            try:
                name = piexif.TAGS[ifd][tag]["name"]
            except KeyError:
                name = str(tag)
            out[f"{ifd}:{name}"] = val
    # try human readable DateTime
    dt = exif_dict.get("0th", {}).get(piexif.ImageIFD.DateTime)
    if dt:
        try:
            out["DateTime"] = dt.decode() if isinstance(dt, bytes) else dt
        except:
            out["DateTime"] = str(dt)
    return out

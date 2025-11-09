# ift/ela.py
from PIL import Image, ImageChops, ImageEnhance
import io

def ela_image(img, resave_quality=90, scale=10):
    """Return ELA image (PIL Image) and max difference"""
    # Save recompressed image to memory
    temp = io.BytesIO()
    img.save(temp, 'JPEG', quality=resave_quality)
    temp.seek(0)
    recompressed = Image.open(temp).convert("RGB")
    diff = ImageChops.difference(img, recompressed)
    # Amplify to make differences visible
    extrema = diff.getextrema()
    max_diff = max([band[1] for band in extrema])
    if max_diff == 0:
        max_diff = 1
    scale_factor = 255.0 / max_diff
    enhancer = ImageEnhance.Brightness(diff)
    ela = enhancer.enhance(scale_factor * scale)
    return ela, max_diff

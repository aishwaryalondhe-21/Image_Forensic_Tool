# ift/cli.py
import argparse
from .utils import open_image, ensure_dir
from .metadata import extract_exif
from .hashing import md5_of_file, sha256_of_file, phash_pil
from .ela import ela_image
from .lsb_check import lsb_noise_ratio
from .report import generate_html_report, pil_to_base64
import os

def analyze_image(path, outdir="reports"):
    ensure_dir(outdir)
    img = open_image(path)
    md5 = md5_of_file(path)
    sha = sha256_of_file(path)
    ph = phash_pil(img)
    exif = extract_exif(path)
    ela_img, max_diff = ela_image(img)
    lsb = lsb_noise_ratio(img)
    info = {
        "filename": os.path.basename(path),
        "md5": md5,
        "sha256": sha,
        "phash": ph,
        "exif": exif,
        "lsb": lsb,
        "ela_b64": pil_to_base64(ela_img)
    }
    out_html = os.path.join(outdir, os.path.basename(path) + ".report.html")
    generate_html_report(out_html, info)
    print(f"Report written: {out_html}")

def main():
    parser = argparse.ArgumentParser(description="IFT: Image Forensic Toolkit")
    parser.add_argument("image", help="Image path to analyze")
    parser.add_argument("--out", default="reports", help="Output directory")
    args = parser.parse_args()
    analyze_image(args.image, args.out)

if __name__ == "__main__":
    main()

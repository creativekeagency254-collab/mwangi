#!/usr/bin/env python3
"""
Run this once to generate the PayBoard extension icons.
Usage: python3 generate_icons.py
Requires: pip install pillow
"""
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("Install Pillow first: pip install pillow")
    exit(1)

import os

os.makedirs("icons", exist_ok=True)

def make_icon(size):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Background circle
    margin = size // 10
    draw.ellipse([margin, margin, size - margin, size - margin], fill=(0, 200, 83, 255))

    # Border
    draw.ellipse([margin, margin, size - margin, size - margin],
                 outline=(0, 0, 0, 255), width=max(1, size // 20))

    # P letter
    fs = int(size * 0.55)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", fs)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), "P", font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text(((size - tw) / 2 - bbox[0], (size - th) / 2 - bbox[1]), "P",
              fill=(0, 0, 0, 255), font=font)

    img.save(f"icons/icon{size}.png")
    print(f"✓ icons/icon{size}.png")

for s in [16, 48, 128]:
    make_icon(s)

print("Icons generated!")

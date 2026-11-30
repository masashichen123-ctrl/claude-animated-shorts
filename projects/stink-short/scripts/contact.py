#!/usr/bin/env python3
"""contact sheet: python3 scripts/contact.py out.jpg prefix f1,f2,... [cols=6] [width=300]"""
import sys
from PIL import Image, ImageDraw
out, prefix, frames = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
cols = int(sys.argv[4]) if len(sys.argv) > 4 else 6
w = int(sys.argv[5]) if len(sys.argv) > 5 else 300
ims = []
for f in frames:
    im = Image.open(f"{prefix}{f}.png").convert("RGB"); h = int(w * im.height / im.width); im = im.resize((w, h), Image.LANCZOS)
    ImageDraw.Draw(im).text((4, 2), f, fill=(255, 255, 0)); ims.append(im)
rows = (len(ims) + cols - 1) // cols; h = ims[0].height
sheet = Image.new("RGB", (cols * w, rows * h), (20, 20, 20))
for i, im in enumerate(ims): sheet.paste(im, ((i % cols) * w, (i // cols) * h))
sheet.save(out, quality=88)

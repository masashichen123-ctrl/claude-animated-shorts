"""Chroma-key a GPT Image 2 asset sheet (solid #00FF00 bg) and split it into
transparent PNGs by grid cell.  usage: python3 tools_key_sheet.py sheet.png cols rows name1,name2,... outdir"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage
src, cols, rows, names, outdir = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4].split(','), sys.argv[5]
im = np.asarray(Image.open(src).convert('RGB')).astype(np.float32) / 255
r, g, b = im[..., 0], im[..., 1], im[..., 2]
greenness = g - np.maximum(r, b)            # ~1 on pure green bg
alpha = np.clip(1 - (greenness - 0.18) / (0.55 - 0.18), 0, 1)
# despill: clamp green to max(r,b) where there is spill
spill = np.clip(g - np.maximum(r, b), 0, None)
g2 = g - spill * (1 - 0.0)
rgb = np.stack([r, np.minimum(g, np.maximum(r, b) + 0.02), b], -1)
H, W = alpha.shape
k = 0
for j in range(rows):
    for i in range(cols):
        if k >= len(names): break
        name = names[k]; k += 1
        if name == '-': continue
        y0, y1, x0, x1 = j*H//rows, (j+1)*H//rows, i*W//cols, (i+1)*W//cols
        a = alpha[y0:y1, x0:x1]
        lab, n = ndimage.label(a > 0.5)
        if n == 0: continue
        sizes = ndimage.sum(np.ones_like(a), lab, range(1, n+1))
        keep = np.isin(lab, [ix+1 for ix, s in enumerate(sizes) if s > 0.02 * sizes.max()])
        keep = ndimage.binary_dilation(keep, iterations=3)
        a = a * keep
        ys, xs = np.where(a > 0.02)
        pad = 6
        ya, yb = max(ys.min()-pad, 0), min(ys.max()+pad, a.shape[0])
        xa, xb = max(xs.min()-pad, 0), min(xs.max()+pad, a.shape[1])
        out = np.concatenate([rgb[y0:y1, x0:x1], a[..., None]], -1)[ya:yb, xa:xb]
        Image.fromarray((out * 255).astype(np.uint8), 'RGBA').save(f'{outdir}/{name}.png')
        print(name, out.shape[1], 'x', out.shape[0])

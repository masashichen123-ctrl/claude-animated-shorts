# Upscale Blender frames to 1080x1920, apply each shot's tint/saturation, overlay captions.
# python3 blender/compose.py [a-b]
import json, os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src, caps, dst = os.path.join(ROOT, 'out/bl'), os.path.join(ROOT, 'out/caps'), os.path.join(ROOT, 'out/bframes')
os.makedirs(dst, exist_ok=True)
rows = {}
with open(os.path.join(HERE, 'build/states.jsonl')) as fh:
    for line in fh:
        r = json.loads(line); rows[r['f']] = (r['tint'], r['sat'])
a, b = (map(int, sys.argv[1].split('-')) if len(sys.argv) > 1 else (0, max(rows)))
SAT_BASE = 1.06  # gentle pop on top of Filmic

for f in range(a, b + 1):
    p = os.path.join(src, 'f%05d.png' % f); o = os.path.join(dst, 'f%05d.png' % f)
    if not os.path.exists(p): continue
    if os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(p): continue
    im = Image.open(p).convert('RGB').resize((1080, 1920), Image.LANCZOS)
    x = np.asarray(im).astype(np.float32) / 255
    tint, sat = rows.get(f, (None, None))
    if tint and tint.lower() != '#ffffff':
        t = np.array([int(tint[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32); x = x * (0.35 + 0.65 * t)
    s = SAT_BASE * ((sat or 1.12) / 1.12)
    g = (x @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None]; x = np.clip(g + (x - g) * s, 0, 1)
    out = Image.fromarray((x * 255 + 0.5).astype(np.uint8))
    cp = os.path.join(caps, 'f%05d.png' % f)
    if os.path.exists(cp):
        c = Image.open(cp).convert('RGBA'); out = out.convert('RGBA'); out.alpha_composite(c); out = out.convert('RGB')
    out.save(o, compress_level=1)
print('composed', a, '-', b)

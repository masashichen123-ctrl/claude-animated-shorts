# Upscale Blender frames to 1080x1920, draw ink, grade (storybook look), apply each shot's tint/saturation, overlay captions.
# python3 blender/compose.py [a-b] [src=out/bl] [dst=out/bframes]
import json, os, sys
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = os.path.join(ROOT, sys.argv[2] if len(sys.argv) > 2 else 'out/bl')
dst = os.path.join(ROOT, sys.argv[3] if len(sys.argv) > 3 else 'out/bframes')
caps = os.path.join(ROOT, 'out/caps')
os.makedirs(dst, exist_ok=True)
rows = {}
with open(os.path.join(HERE, 'build/states.jsonl')) as fh:
    for line in fh:
        r = json.loads(line); rows[r['f']] = (r['tint'], r['sat'], r['set'], r.get('fog'))
a, b = (map(int, sys.argv[1].split('-')) if len(sys.argv) > 1 and sys.argv[1] != 'all' else (0, max(rows)))

W, H = 1080, 1920
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
rad = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 * 0.55 + ((yy - H * 0.48) / (H / 2)) ** 2)  # elliptical, tall frame
VIG = (1 - 0.42 * np.clip(rad - 0.3, 0, None) ** 1.5)[..., None]  # corners ~0.7
INK = np.array([28, 18, 34], np.float32) / 255; CINK = np.array([38, 22, 44], np.float32) / 255
BLACK = np.array([34, 18, 30], np.float32) / 255  # lifted plum blacks
LUM = np.array([0.2126, 0.7152, 0.0722], np.float32)
SAT_SET = {'town': 1.12, 'rail': 1.12, 'country': 1.12, 'room': 1.0}

def curve(x):  # gentle S around mid-grey, keeps whites
    return np.clip(x + 0.18 * x * (1 - x) * (2 * x - 1) * 2.2, 0, 1)

def grade(x, st):
    g = (x @ LUM)[..., None]
    x = np.clip(g + (x - g) * SAT_SET.get(st, 1.15), 0, 1)
    x = curve(x ** 1.12)
    # warm the highlights a touch, cool-violet the shadows
    g = (x @ LUM)[..., None]
    x = x + (np.array([0.03, 0.012, -0.02], np.float32) * np.clip(g - 0.55, 0, 1) * 2) + (np.array([0.01, -0.005, 0.03], np.float32) * np.clip(0.45 - g, 0, 1) * 2)
    x = x * VIG
    x = BLACK + x * (1 - BLACK)
    return np.clip(x, 0, 1)

for f in range(a, b + 1):
    p = os.path.join(src, 'f%05d.png' % f); o = os.path.join(dst, 'f%05d.png' % f)
    if not os.path.exists(p): continue
    ip = os.path.join(src, 'i%05d.png' % f)
    newest = max(os.path.getmtime(p), os.path.getmtime(ip) if os.path.exists(ip) else 0)
    if os.path.exists(o) and os.path.getmtime(o) > newest: continue
    x = np.asarray(Image.open(p).convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32) / 255
    tint, sat, st, fog = rows.get(f, (None, None, None, None))
    if os.path.exists(ip):
        ik = np.asarray(Image.open(ip).convert('RGB').resize((W, H), Image.BICUBIC)).astype(np.float32) / 255
        aw, ac = ik[..., 0:1], ik[..., 1:2]
        x = x * (1 - aw) + INK * aw; x = x * (1 - ac) + CINK * ac
        if fog and st in ('town', 'rail', 'country'):  # linear fog like three.js, from the depth pass (B channel)
            zz = (ik[..., 2] ** 2) * 400; fc = np.array([int(fog[0][i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
            k = np.clip((zz - fog[1]) / max(1e-3, fog[2] - fog[1]), 0, 1)
            if fog[2] >= 200: k[ik[..., 2] >= 0.995] = 0  # clear weather: the painted sky keeps its gradient
            k = gaussian_filter(k, 2.0)[..., None] * 0.92
            x = x * (1 - k) + fc * k
        x = grade(x, st)
    if tint and tint.lower() != '#ffffff':
        t = np.array([int(tint[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32); x = x * (0.35 + 0.65 * t)
    s = 1.06 * ((sat or 1.12) / 1.12)
    g = (x @ LUM)[..., None]; x = np.clip(g + (x - g) * s, 0, 1)
    out = Image.fromarray((x * 255 + 0.5).astype(np.uint8))
    cp = os.path.join(caps, 'f%05d.png' % f)
    if os.path.exists(cp):
        c = Image.open(cp).convert('RGBA'); out = out.convert('RGBA'); out.alpha_composite(c); out = out.convert('RGB')
    out.save(o, compress_level=1)
print('composed', a, '-', b)

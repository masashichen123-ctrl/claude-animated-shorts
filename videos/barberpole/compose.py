# overlay one-word captions (Nunito Black, white, black outline, centred at 70% height) onto rendered frames.
# python3 compose.py <src> <dst> [a-b]
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
caps = json.load(open(os.path.join(HERE, 'voice/captions.json')))
DUR = json.load(open(os.path.join(HERE, 'keys.json')))['DUR']
a, b = map(int, sys.argv[3].split('-')) if len(sys.argv) > 3 else (0, DUR)
FONT = os.path.join(HERE, 'assets/Nunito-Black.ttf'); FPS = 30
fonts = {}
def font(sz):
    if sz not in fonts: fonts[sz] = ImageFont.truetype(FONT, sz)
    return fonts[sz]
def word_at(t):
    for c in caps:
        if c['s'] <= t < c['e']: return c
    return None
for f in range(a, b + 1):
    p = os.path.join(src, 'f%05d.png' % f); o = os.path.join(dst, 'f%05d.png' % f)
    if not os.path.exists(p) or (os.path.exists(o) and os.path.getmtime(o) > os.path.getmtime(p)): continue
    im = Image.open(p).convert('RGB')
    if im.size != (1080, 1920): im = im.resize((1080, 1920), Image.LANCZOS)
    t = f / FPS; c = word_at(t) if f > 0 else caps[0]
    if c:
        w = c['w']; age = t - c['s'] if f > 0 else 1
        pop = 1.0 + 0.12 * max(0.0, 1 - age / 0.08) if age < 0.08 else 1.0
        sz = int(118 * pop)
        while font(sz).getlength(w) > 960: sz -= 4
        d = ImageDraw.Draw(im); fn = font(sz)
        d.text((540, int(1920 * 0.70)), w, font=fn, fill=(255, 255, 255), stroke_width=max(8, sz // 11), stroke_fill=(0, 0, 0), anchor='mm')
    im.save(o, compress_level=1)
print('composed', a, b)

# The artist's drawings (assets/sk1.png .. sk7.png): the closing picture of scene_forest.py, rendered with a smaller and smaller bear and turned into pen and ink with a thin wash.
# Needed once only; the results are in assets/.   /tmp/farm/env/bin/python make_sheets.py [numbers]
import os, sys, subprocess, tempfile, numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom
H = os.path.dirname(os.path.abspath(__file__)); K = [int(a) for a in sys.argv[1:]] or list(range(1, 8)); D = os.environ.get("SKDIR") or tempfile.mkdtemp()
def ink(im, seed):
    a = np.asarray(im.convert("RGB"), float) / 255; h, w = a.shape[:2]; L = a @ (.3, .59, .11); s = G(L, 2.2); mx, mn = a.max(2), a.min(2); R = np.random.default_rng(seed)
    n1, n2 = [zoom(R.standard_normal((h // 40 + 2, w // 40 + 2)), 40, order=1)[:h, :w] for _ in "ab"]; y, x = np.mgrid[:h, :w]; x = x + 5 * n1; y = y + 5 * n2
    hat = lambda ang, per: .5 + .5 * np.cos((x * np.cos(ang) + y * np.sin(ang)) * 2 * np.pi / per); sm = lambda t: np.clip(t, 0, 1)
    line = sm((.30 - L) / .10)                                               # the black lines of the picture
    edge = sm((np.abs(G(L, 1.) - G(L, 3.2)) - .035) / .05) * .45             # thin contours inside
    h1 = sm((hat(.8, 13) - .55) / .25) * sm((.60 - s) / .10) * .50; h2 = sm((hat(-.7, 13) - .55) / .25) * sm((.40 - s) / .10) * .40
    I = np.maximum.reduce([line, edge, h1, h2]); pap = np.array((255, 246, 222)) / 255; wash = pap * (1 - .42) + a * .42; wash = pap * (.55 + .45 * wash / wash.max()) * .5 + wash * .5; inkc = np.array((48, 33, 58)) / 255
    e = np.minimum.reduce([x, y, w - x, h - y]) / w; fade = sm((e - .012) / .05)[..., None]; wash = pap * (1 - fade) + wash * fade; I = I * fade[..., 0]
    return Image.fromarray((np.clip(wash * (1 - I[..., None]) + inkc * I[..., None], 0, 1) * 255).astype("uint8"))
def one(k): subprocess.run([sys.executable, os.path.join(H, "scene_forest.py"), os.path.join(D, str(k)), "585", "1.0"], env={**os.environ, "SKETCH": str(k), "PREVIEW": "1", "GRADE": "0"}, check=True, stdout=subprocess.DEVNULL)
from concurrent.futures import ThreadPoolExecutor
if not os.environ.get("SKDIR"): list(ThreadPoolExecutor(3).map(one, K))
os.makedirs(os.path.join(H, "assets"), exist_ok=True)
for k in K: d = os.path.join(D, str(k)); im = Image.open(os.path.join(d, next(q for q in os.listdir(d) if q.startswith("f") and q.endswith(".png")))); ink(im, k).save(os.path.join(H, "assets", f"sk{k}.png"))
print(D)

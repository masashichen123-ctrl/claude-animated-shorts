# Join the per-set frame folders (crossfades) and mux the mix.  Writes <out>.mp4 WITHOUT captions (the user's choice since 2026-12-24).
# CAPTIONS=1 also writes <out>_captions.mp4.
# python finish.py <frames_root> <captions.json> <mix.wav> <out_base> <total> set:a-b[,x] ...   (x = crossfade frames into this set)
import sys, json, os, subprocess
from PIL import Image, ImageDraw, ImageFont
from multiprocessing import Pool
root, capf, wav, out, total = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
SETS = []
for a in sys.argv[6:]:
    n, r = a.split(":"); r, *x = r.split(","); p, q = map(int, r.split("-")); SETS.append((n, p, q, int(x[0]) if x else 0))
caps = json.load(open(capf)); FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../barberpole/assets/Nunito-Black.ttf")
CAP = bool(os.environ.get("CAPTIONS"))
def load(n, f): return Image.open(f"{root}/{n}/f{f:05d}.png").convert("RGB")
def frame(f):
    i = [k for k, s in enumerate(SETS) if s[1] <= f][-1]; im = None
    for k in (i, i + 1):                       # blend window is centred on the cut
        if 0 < k < len(SETS):
            x, c = SETS[k][3], SETS[k][1]
            if x and c - x // 2 <= f < c + x // 2: w = (f - (c - x // 2) + 1) / (x + 1); im = Image.blend(load(SETS[k - 1][0], f), load(SETS[k][0], f), w * w * (3 - 2 * w))
    if im is None: im = load(SETS[i][0], f)
    if im.size != (1080, 1920): im = im.resize((1080, 1920), Image.LANCZOS)
    clean = im.tobytes(); t = f / 30
    if not CAP: return clean, None
    c = next((c for c in caps if c["s"] <= t + 1e-6 < c["e"]), None) if f else caps[0]
    if c:
        age = t - c["s"] if f else 1; sz = int(118 * (1 + 0.12 * max(0.0, 1 - age / 0.08))); fn = ImageFont.truetype(FONT, sz)
        while fn.getlength(c["w"]) > 960: sz -= 4; fn = ImageFont.truetype(FONT, sz)
        ImageDraw.Draw(im).text((540, 1344), c["w"], font=fn, fill=(255, 255, 255), stroke_width=max(8, sz // 11), stroke_fill=(0, 0, 0), anchor="mm")
    return clean, im.tobytes()
def enc(p): return subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a",
    "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-t", f"{total / 30:.4f}", "-movflags", "+faststart", p], stdin=subprocess.PIPE)
if __name__ == "__main__":
    V = [enc(out + ".mp4")] + ([enc(out + "_captions.mp4")] if CAP else [])
    with Pool(3) as P:
        for r in P.imap(frame, range(total), 4):
            for v, x in zip(V, r): v.stdin.write(x)
    for p in V: p.stdin.close(); print("ffmpeg", p.wait())

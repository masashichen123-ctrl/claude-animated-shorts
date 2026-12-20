# burn one-word captions (Nunito Black, white, black outline, centred at 70% height) onto a 1080x1920 video
# python3 caption.py in.mp4 out.mp4   (video only; mux audio afterwards)
import json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
BP = "/home/user/claude-animated-shorts/videos/barberpole"
caps = json.load(open(f"{BP}/voice/captions.json")); FONT = f"{BP}/assets/Nunito-Black.ttf"; FPS = 30; W, H = 1080, 1920
fonts = {}
def font(sz):
    if sz not in fonts: fonts[sz] = ImageFont.truetype(FONT, sz)
    return fonts[sz]
def word_at(t):
    for c in caps:
        if c['s'] <= t < c['e']: return c
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", sys.argv[2]], stdin=subprocess.PIPE)
f = 0
while True:
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3: break
    im = Image.frombuffer("RGB", (W, H), buf).copy()
    t = f / FPS; c = word_at(t) if f > 0 else caps[0]
    if c:
        w = c['w']; age = t - c['s'] if f > 0 else 1
        pop = 1.0 + 0.12 * max(0.0, 1 - age / 0.08) if age < 0.08 else 1.0
        sz = int(118 * pop)
        while font(sz).getlength(w) > 960: sz -= 4
        ImageDraw.Draw(im).text((540, int(H * 0.70)), w, font=font(sz), fill=(255, 255, 255), stroke_width=max(8, sz // 11), stroke_fill=(0, 0, 0), anchor='mm')
    enc.stdin.write(im.tobytes()); f += 1
enc.stdin.close(); enc.wait(); print("frames", f)

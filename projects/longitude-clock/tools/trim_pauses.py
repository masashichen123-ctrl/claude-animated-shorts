"""Shorten long pauses in the narration (keeps speech untouched).
usage: python3 scripts_trim_pauses.py in.mp3 out.wav"""
import sys, subprocess, numpy as np, re
inp, out = sys.argv[1], sys.argv[2]
SR = 48000
raw = subprocess.run(["ffmpeg","-v","error","-i",inp,"-ar",str(SR),"-ac","1","-f","f32le","-"],capture_output=True).stdout
x = np.frombuffer(raw, dtype=np.float32).copy()
log = subprocess.run(["ffmpeg","-hide_banner","-i",inp,"-af","silencedetect=n=-40dB:d=0.42","-f","null","-"],capture_output=True,text=True).stderr
st = [float(v) for v in re.findall(r"silence_start: ([0-9.]+)", log)]
en = [float(v) for v in re.findall(r"silence_end: ([0-9.]+)", log)]
KEEP = 0.34
pieces, cur = [], 0
for s, e in zip(st, en):
    if s < 0.2: continue
    d = e - s
    if d <= KEEP: continue
    cut_a = int((s + KEEP/2) * SR); cut_b = int((e - KEEP/2) * SR)
    pieces.append(x[cur:cut_a]); cur = cut_b
    # short crossfade
pieces.append(x[cur:])
fade = int(0.01*SR)
y = pieces[0]
for p in pieces[1:]:
    a = y[-fade:] * np.linspace(1,0,fade) + p[:fade]*np.linspace(0,1,fade)
    y = np.concatenate([y[:-fade], a, p[fade:]])
y.astype(np.float32).tofile(out + ".f32")
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i",out+".f32","-c:a","pcm_s24le",out])
import os; os.remove(out+".f32")
print("in", len(x)/SR, "out", len(y)/SR)

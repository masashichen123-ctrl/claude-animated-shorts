"""QA of the actual finished MP4: decode every frame through the end, flag black/blank, frozen
spans and sudden pops, measure loudness, and save contact sheets + transition close-ups.
usage: python3 tools/qa.py final.mp4 outdir"""
import sys, subprocess, json, os, numpy as np
src, outd = sys.argv[1], sys.argv[2]; os.makedirs(outd, exist_ok=True)
info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate,nb_frames", "-of", "json", src], capture_output=True, text=True).stdout)
print(json.dumps(info))
W, H = 108, 192
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True)
if raw.stderr: print("DECODE ERRORS:", raw.stderr[:500])
fr = np.frombuffer(raw.stdout, np.uint8).reshape(-1, H, W).astype(np.float32)
n = len(fr); print("decoded frames:", n, "=", n / 30, "s")
mean = fr.mean((1, 2)); diff = np.abs(np.diff(fr, axis=0)).mean((1, 2))
black = np.where(mean < 8)[0]; white = np.where(mean > 245)[0]
print("black frames:", len(black), (black.min(), black.max()) if len(black) else "")
print("white frames:", len(white))
frozen, run = [], 0
for i, d in enumerate(diff):
    run = run + 1 if d < 0.15 else 0
    if run == 12: frozen.append(i - 11)
print("frozen spans (>=12 f, start frame):", frozen)
pops = [int(i) + 1 for i in np.where(diff > 40)[0]]
print("big frame jumps (cuts/pops):", pops)
tl = json.load(open("scenes/timeline.json"))
print("expected cuts:", [round(s["t0"] * 30) for s in tl["shots"]][1:])
lo = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print("\n".join(l for l in lo.splitlines()[-12:] if any(k in l for k in ["I:", "LRA:", "Peak:"])))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "fps=1,scale=216:384,tile=10x2", f"{outd}/sheet_%02d.jpg"])
for x in tl["transitions"]:
    f0 = round((x["at"] - 0.4) * 30)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", f"select='between(n,{f0},{f0 + 24})*not(mod(n-{f0},4))',scale=216:384,tile=7x1", "-frames:v", "1", "-vsync", "0", f"{outd}/trans_{x['to']}.jpg"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-3", "-i", src, "-vf", "fps=4,scale=216:384,tile=12x1", "-frames:v", "1", f"{outd}/ending.jpg"])

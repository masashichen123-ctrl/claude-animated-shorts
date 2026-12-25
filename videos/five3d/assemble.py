# Join the rendered clips of one Short into the final video.   python3 assemble.py <folder> <clip folder> <frames> <out.mp4>
# clips are named <scene>_<first>_<last>.mkv; a clip named fix_<scene>_<first>_<last>.mkv replaces those frames
import glob, os, re, subprocess as sp, sys
D, C, N, OUT = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]; src = {}; SZ = 1080 * 1920 * 3
for p in sorted(glob.glob(C + "/*.mkv"), key=lambda p: os.path.basename(p).startswith("fix_")):
    a, b = map(int, re.search(r"_(\d+)_(\d+)\.mkv$", p).groups())
    for f in range(a, b + 1): src[f] = (p, f - a)
miss = [f for f in range(N) if f not in src]; assert not miss, f"missing {len(miss)}: {miss[:20]}"
enc = sp.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", D + "/full_mix.wav", "-map", "0:v", "-map", "1:a", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
    "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-t", f"{N / 30:.6f}", "-movflags", "+faststart", OUT], stdin=sp.PIPE)
f = 0
while f < N:
    p, k = src[f]; n = 1
    while f + n < N and src[f + n] == (p, k + n): n += 1
    d = sp.Popen(["ffmpeg", "-v", "error", "-i", p, "-vf", f"select=between(n\\,{k}\\,{k + n - 1})", "-fps_mode", "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=sp.PIPE)
    for _ in range(n): b = d.stdout.read(SZ); assert len(b) == SZ, (p, k); enc.stdin.write(b)
    d.stdout.close(); d.wait(); f += n
enc.stdin.close(); assert enc.wait() == 0; print("ok", OUT, os.path.getsize(OUT))

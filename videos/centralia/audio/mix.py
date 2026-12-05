# Centralia opening: quiet serious piano + low pad under the voiceover, soft paper slides on each new element.
import numpy as np, soundfile as sf
from dsp import SR, ns, rng, lp, hp, bp, colored, place, pan, fades, dbg, make_ir, convolve_st, integrated, curve, write_wav
import instruments as I
from limiter import master
r = rng(62); DUR = 1890 / 30; N = ns(DUR); T = lambda f: f / 30
# ---- piano: soft felt-like additive notes with long decay
def piano(f, vel=0.5, dur=3.5):
    n = ns(dur); t = np.arange(n) / SR; y = np.zeros(n)
    for k, a in enumerate([1.0, 0.45, 0.22, 0.12, 0.06, 0.03], start=1):
        fk = f * k * (1 + 0.0004 * k * k); y += a * np.exp(-t * (0.9 + 0.55 * k)) * np.sin(2 * np.pi * fk * t + r.uniform(0, 6))
    y += lp(r.standard_normal(n), 1800) * np.exp(-t / 0.01) * 0.02
    return fades(lp(y, 3500) * vel * (1 - np.exp(-t / 0.004)), 0.001, 0.4)
mus = np.zeros((2, N)); M = I.m2f
BAR = 4.0  # 60 bpm, one chord per bar
PROG = [([38, 50], [62, 65, 69]), ([34, 46], [62, 65, 70]), ([41, 53], [60, 65, 69]), ([33, 45], [61, 64, 69])]  # Dm  Bb  F  A
MEL = [[74, None, 72, None], [74, None, 77, None], [72, None, 69, None], [73, None, None, None]]
nb = int(DUR / BAR) + 1
for b in range(nb):
    t0 = b * BAR; bass, ch = PROG[b % 4]
    for m in bass: place(mus, pan(piano(M(m), 0.32, 5.0), -0.2), t0)
    for k, m in enumerate(ch): place(mus, pan(piano(M(m), 0.16, 4.0), 0.15 * (k - 1)), t0 + 0.9 + k * 0.08)
    if b >= 2:
        for k, m in enumerate(MEL[b % 4]):
            if m: place(mus, pan(piano(M(m), 0.22, 3.2), 0.25), t0 + k * 1.0 + 0.02)
    place(mus, I.pad([M(bass[1] - 12 + 12), M(ch[0] - 12)], BAR, vel=0.25, r=r, att=1.6, rel=1.8, warm=400), t0)
mus += 0.3 * convolve_st(mus.mean(0), make_ir(2.8, 4, hf=1.8))
mus *= curve(N, [(0, 0.0), (0.8, 1.0), (DUR - 3.5, 1.0), (DUR - 0.2, 0.6), (DUR, 0.0)])[None, :]
# ---- paper slides: soft rustle with a gentle downward sweep
sfx = np.zeros((2, N))
def paper(t0, g=0.25, d=0.35, p=0.0):
    n = ns(d); x = colored(n, r, 0.8); env = np.sin(np.pi * np.linspace(0, 1, n)) ** 1.6
    seg = 6; y = np.zeros(n)
    for i in range(seg): fc = 4200 - 2800 * i / seg; s = slice(i * n // seg, (i + 1) * n // seg); y[s] = bp(x, fc * 0.45, fc * 1.3)[s]
    place(sfx, pan(y * env * g, p), t0)
def marker(t0, d=0.5, g=0.12):  # felt marker swipe for highlighter and route lines
    n = ns(d); y = bp(colored(n, r, 0.3), 2000, 7000) * (0.6 + 0.4 * np.sin(np.linspace(0, 30, n)) ** 2) * np.sin(np.pi * np.linspace(0, 1, n)) ** 0.5; place(sfx, y * g, t0)
PHOTOS = [109, 297, 387, 499, 611, 650, 714, 816, 939, 1009, 1126, 1224, 1319, 1340, 1384, 1588, 1653]
NOTES = [6, 25, 180, 236, 242, 335, 387, 449, 551, 674, 714, 743, 777, 937, 1128, 1180, 1233, 1449, 1535, 1631, 1726, 1802, 1822]
for f in PHOTOS: paper(T(f), 0.3, 0.42, r.uniform(-0.4, 0.4))
for f in NOTES: paper(T(f), 0.16, 0.28, r.uniform(-0.3, 0.3))
for f, d in [(150, 0.5), (851, 0.5), (1013, 2.5), (1449, 0.4)]: marker(T(f), d)
# ---- voice + mix
v, sr = sf.read('../voice/voice.wav', dtype='float64')
voice = np.zeros((2, N)); place(voice, v[: N], 0)
voice *= dbg(-16 - integrated(voice)); mus *= dbg(-31 - integrated(mus)); sfx *= dbg(-36 - integrated(sfx))
mix = master(voice + mus + sfx, integrated); mix = fades(mix, 0.005, 0.4)
write_wav('final_mix.wav', mix); print('LUFS', round(integrated(mix), 2))

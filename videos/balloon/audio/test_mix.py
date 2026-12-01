# 5 s test: original harpsichord court tune + crowd + release SFX + pops on the animal words + voice. Output mix.wav 48 kHz.
import json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from dsp import SR, ns, rng, lp, hp, bp, colored, smooth_noise, place, pan, fades, dbg, make_ir, convolve_st, integrated, true_peak, write_wav, curve
import instruments as I
DUR = 5.0; N = ns(DUR); V0 = 0.1
W = {w['w'].strip(',.').lower(): w['s'] + V0 for w in json.load(open('../voice/hook_words.json'))}
r = rng(3)

# ---- music: D major, 132 bpm, plucked "harpsichord" + pizzicato bass
Q = 60 / 132
mel = [(0, 74, .5), (.5, 78, .5), (1, 81, .5), (1.5, 78, .5), (2, 79, .5), (2.5, 76, .5), (3, 78, .5), (3.5, 74, .5),
       (4, 76, .5), (4.5, 79, .5), (5, 83, .5), (5.5, 81, .5), (6, 79, .5), (6.5, 78, .5), (7, 76, .5), (7.5, 73, .5),
       (8, 74, 1), (9, 81, .5), (9.5, 85, .5), (10, 86, 1)]
bass = [(0, 50), (1, 45), (2, 43), (3, 45), (4, 50), (5, 54), (6, 43), (7, 45), (8, 50), (9, 45), (10, 38)]
mus = np.zeros((2, N))
for b, m, d in mel:
    t = b * Q
    if t >= DUR: continue
    x = I.pluck(I.m2f(m), 0.55, r, dur=1.0, bright=0.95, pos=0.09) + 0.35 * I.pluck(I.m2f(m - 12), 0.5, r, dur=1.0, bright=0.9, pos=0.11)
    place(mus, pan(x, 0.25), t)
for b, m in bass:
    t = b * Q
    if t < DUR: place(mus, pan(I.pluck(I.m2f(m), 0.8, r, dur=0.8, bright=0.4), -0.25), t)
# chords on the off-beats (harpsichord comping)
for b in np.arange(0.5, 10.5, 1.0):
    t = b * Q; root = [62, 59, 59, 57, 62, 66, 59, 57, 62, 57][int(b)]
    for k, iv in enumerate([0, 4, 7]):
        place(mus, pan(I.pluck(I.m2f(root + iv), 0.22, r, dur=0.5, bright=0.9, pos=0.1), 0.1), t + k * 0.012)
# sparkle on the release, and a rising glock line as the balloon climbs
rel = W['fly'] - 0.08
for k, m in enumerate([86, 90, 93, 98]):
    place(mus, pan(I.glock(I.m2f(m), 0.45, r, dur=1.4), 0.3), rel + k * 0.07)
mus *= curve(N, [(0, 0.55), (rel, 0.6), (rel + 0.3, 1.0), (DUR, 1.0)])[None, :]
mus += 0.18 * convolve_st(mus.mean(0), make_ir(1.2, 5, hf=1.4))

# ---- sfx
sfx = np.zeros((2, N))
crowdn = colored(N, r, 1.0)
crowd = bp(crowdn, 280, 2600) * (0.5 + 0.5 * smooth_noise(N, r, 3.0))
cheer = curve(N, [(0, 0.12), (rel, 0.15), (rel + 0.6, 0.9), (3.0, 0.7), (DUR, 0.25)])
sfx += np.stack([crowd, np.roll(crowd, 997)]) * cheer[None, :] * 0.5
# "hooray" bursts: short formant-ish voiced swells
for k in range(14):
    t0 = rel + 0.05 + r.uniform(0, 1.8); d = r.uniform(0.35, 0.7); n = ns(d); tt = np.arange(n) / SR
    f0 = r.uniform(170, 320) * (1 + 0.25 * tt / d)
    v = np.sin(2 * np.pi * np.cumsum(f0) / SR) + 0.5 * np.sin(4 * np.pi * np.cumsum(f0) / SR)
    v = bp(v, 400, 2200) * np.sin(np.pi * tt / d) ** 1.5
    place(sfx, pan(v * 0.08, r.uniform(-0.8, 0.8)), t0)
# rope snap + wood creak at release
snap = hp(colored(ns(0.06), r, 0), 1500) * np.exp(-np.arange(ns(0.06)) / ns(0.01))
place(sfx, pan(snap * 0.5, -0.3), rel); place(sfx, pan(snap * 0.4, 0.35), rel + 0.05)
thump = np.sin(2 * np.pi * 70 * np.arange(ns(0.3)) / SR) * np.exp(-np.arange(ns(0.3)) / ns(0.07))
place(sfx, thump * 0.6, rel)
# whoosh of the crane move
n = ns(1.5); wn = colored(n, r, 1.0); env = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
wh = np.zeros(n)
for i, fc in enumerate(np.linspace(400, 1400, 6)):
    seg = slice(i * n // 6, (i + 1) * n // 6); wh[seg] = bp(wn, fc * 0.6, fc * 1.6)[seg]
place(sfx, np.stack([wh, np.roll(wh, 400)]) * env[None, :] * 0.35, rel + 0.05)
# pops on each animal word
for w, f0 in [('sheep', 520), ('duck', 700), ('rooster', 600)]:
    n = ns(0.11); tt = np.arange(n) / SR; fr = f0 * (1 + 0.9 * tt / 0.11)
    p = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt / 0.035)
    place(sfx, pan(p * 0.45, 0.2), W[w] - 0.05)
# high-altitude wind at the end
wind = lp(colored(N, r, 2.0), 900) * curve(N, [(0, 0), (3.2, 0), (4.2, 0.6), (DUR, 0.7)])
sfx += np.stack([wind, np.roll(wind, 2000)]) * 0.35

# ---- voice
v, sr = sf.read('../voice/hook.wav', dtype='float64'); v = resample_poly(v, SR, sr)
voice = np.zeros((2, N)); place(voice, v, V0)

# ---- mix: voice reference, music under it, sfx accents; master to -14 LUFS, true peak <= -1 dBTP
def lufs(x): return integrated(x)
voice *= dbg(-16 - lufs(voice))
mus *= dbg(-27 + 3 - lufs(mus))      # bed ~11 dB under the voice, +3 dB house rule
sfx *= dbg(-27 - 6 + 6 - lufs(sfx))  # accents
mix = voice + mus + sfx
from limiter import master
mix = master(mix, lufs)
mix = fades(mix, 0.005, 0.25)
write_wav('test_mix.wav', mix)
print('LUFS', round(lufs(mix), 2), 'TP', round(true_peak(mix), 2))

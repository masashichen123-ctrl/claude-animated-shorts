# Golf-dimples short: trimmed voice (lead, full level) + quiet upbeat pluck/glock groove + SFX on cuts and actions, -14 LUFS.
import json, re, numpy as np
from dsp import SR, ns, rng, lp, hp, bp, colored, place, pan, fades, dbg, integrated, write_wav, read_wav, modal, curve
from instruments import pluck, glock, brush, m2f
from limiter import master
r = rng(31); FPS = 30; DUR = 1190 / FPS; N = ns(DUR)
W = [dict(w=re.sub(r'[^a-z0-9]', '', x['w'].lower()), s=x['s']) for x in json.load(open('../voice/words.json'))]
def w(word, after=0):
    for x in W:
        if x['w'] == word and round(x['s'] * FPS) >= after: return round(x['s'] * FPS)
    raise KeyError(word)
T = lambda f: f / FPS
env = lambda n, tau: np.exp(-np.arange(n) / SR / tau)
sfx = np.zeros((2, N)); mus = np.zeros((2, N))

# ---------- voice ----------
v, sr = read_wav('../voice/voice.wav'); assert sr == SR
voice = np.zeros((2, N)); vv = v[0][:N]; voice[:, :len(vv)] = vv
voice *= dbg(-1.0) / np.abs(voice).max()

# ---------- sound effects ----------
def whoosh(d=0.35, g=0.5, up=True):
    n = ns(d); k = np.linspace(0, 1, n); x = colored(n, r, 0.0); lo = 300 + 2500 * (k if up else 1 - k)
    y = bp(x, 400, 5000) * np.sin(np.pi * k) ** 1.5; y = lp(y, 3500) * 0.6 + hp(y, 2500) * 0.4 * k
    return np.stack([y * (1 - 0.5 * k), y * (0.5 + 0.5 * k)]) * g
def pop(g=0.4, f0=900, f1=260):
    d = 0.09; n = ns(d); t = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-t / 0.012); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.03)
    return y * g
def ding(m=84, g=0.3): return glock(m2f(m), 0.6, r, 1.4) * g
def boom(g=1.0):
    d = 1.4; n = ns(d); t = np.arange(n) / SR; y = np.sin(2 * np.pi * np.cumsum(60 * np.exp(-t / 0.4) + 35) / SR) * env(n, 0.35) * 1.4
    y += lp(r.standard_normal(n), 600) * env(n, 0.15) * 1.2 + bp(r.standard_normal(n), 1500, 9000) * env(n, 0.05) * 0.8
    for k in range(14): place1 = modal(0.25, [(3000 + r.random() * 5000, 1.0, 0.04), (7000 + r.random() * 4000, 0.6, 0.02)], r); i0 = ns(0.02 + r.random() * 0.4); y[i0:i0 + len(place1)] += place1[:max(0, n - i0)] * 0.25 * (1 - k / 16)
    return np.tanh(y) * g
def wind(d, g=0.4):
    n = ns(d); k = np.linspace(0, 1, n); x = lp(colored(n, r, 0.5), 1400) + bp(r.standard_normal(n), 500, 2500) * 0.4 * (0.6 + 0.4 * np.sin(2 * np.pi * 3.3 * np.arange(n) / SR))
    return np.stack([x, np.roll(x, 300)]) * (np.minimum(1, k * 8) * np.minimum(1, (1 - k) * 5))[None] * g
def drill(d, g=0.3):
    n = ns(d); t = np.arange(n) / SR; f = 170 + 40 * np.minimum(1, t / 0.15); ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.tanh(np.sin(ph) * 3) * 0.5 + np.sin(ph * 3.01) * 0.2 + bp(r.standard_normal(n), 2500, 8000) * 0.35 * (1 + np.sin(ph * 0.5))
    return y * np.minimum(1, t / 0.04) * np.minimum(1, (d - t) / 0.08) * g
def creak(d, g=0.25):
    n = ns(d); t = np.arange(n) / SR; f = 90 + 60 * t / d; y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t)); y += np.sin(2 * np.pi * np.cumsum(f * 2.02) / SR) * 0.3
    return lp(y, 900) * np.minimum(1, t / 0.2) * np.minimum(1, (d - t) / 0.1) * g
def blip(g=0.12):
    d = 0.06; n = ns(d); t = np.arange(n) / SR; f = 700 + 900 * t / d; return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.02) * g
def crack(g=0.7):
    d = 0.6; n = ns(d); y = np.zeros(n)
    for k in range(9): i0 = ns(k * 0.04 + r.random() * 0.03); m = ns(0.05); y[i0:i0 + m] += hp(r.standard_normal(m), 2500) * env(m, 0.006) * (1 - k / 11)
    y += modal(d, [(2400, 0.5, 0.08), (4100, 0.4, 0.05), (6600, 0.3, 0.03)], r) * 0.6; return y * g
def slide(g=0.25, up=True):
    d = 0.4; n = ns(d); k = np.linspace(0, 1, n); f = 500 + 900 * (k if up else 1 - k) ** 1.2; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * k) ** 0.5 * g

def bell(g=0.25):
    y = np.zeros(ns(1.2))
    for k in range(3): z = modal(1.0, [(2093, 1.0, 0.5), (2637 * 1.01, 0.5, 0.3), (5400, 0.3, 0.1)], r); i0 = ns(k * 0.09); y[i0:i0 + len(z)] += z[:len(y) - i0] * (1 - k * 0.25)
    return y * g
def steps(t0, t1, rate, g=0.12, p=0.0):
    t = t0
    while t < t1: n = ns(0.05); place(sfx, pan(lp(r.standard_normal(n), 1800) * env(n, 0.012) * g, p), t); t += rate
def flutter(d=0.8, g=0.12):
    n = ns(d); t = np.arange(n) / SR; return bp(r.standard_normal(n), 300, 2500) * (0.5 + 0.5 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.minimum(1, (d - t) / 0.2) * g
def rumble(d, g=0.3):
    n = ns(d); t = np.arange(n) / SR; y = lp(r.standard_normal(n), 220) * (0.7 + 0.3 * np.sin(2 * np.pi * 6 * t)) + bp(r.standard_normal(n), 1500, 4000) * 0.15 * (np.sin(2 * np.pi * 9 * t) > 0.6)
    return y * np.minimum(1, t / 0.1) * np.minimum(1, (d - t) / 0.15) * g
def clunk(g=0.5):
    return modal(0.3, [(220, 1.0, 0.08), (480, 0.6, 0.05), (1300, 0.3, 0.03)], r) * g + lp(r.standard_normal(ns(0.3)), 800) * env(ns(0.3), 0.02) * g
def kaching(g=0.5):
    y = np.zeros(ns(1.4)); z = bell(0.6); y[:len(z)] += z
    for k in range(10): c = modal(0.2, [(4200 + r.random() * 2500, 1.0, 0.05), (7800 + r.random() * 2000, 0.5, 0.03)], r); i0 = ns(0.15 + k * 0.05 + r.random() * 0.03); y[i0:i0 + len(c)] += c * 0.35
    return y * g
def thwack(g=0.8, wood=True):
    d = 0.5; n = ns(d); y = hp(r.standard_normal(n), 1200) * env(n, 0.004) * 1.5
    y += modal(d, [(900, 1.0, 0.05), (1700, 0.6, 0.03), (2900, 0.4, 0.02)] if wood else [(3100, 1.0, 0.25), (5200, 0.6, 0.15), (7400, 0.4, 0.08)], r) * 0.8
    y += np.sin(2 * np.pi * np.cumsum(140 * np.exp(-np.arange(n) / SR / 0.05) + 60) / SR) * env(n, 0.06) * 0.8
    return np.tanh(y * 1.3) * g
def swoosh(g=0.5): return whoosh(0.3, g)
def whistle(d, up_down=True, g=0.08):
    n = ns(d); k = np.linspace(0, 1, n); f = 900 + 900 * np.sin(np.pi * k) if up_down else 1500 - 400 * k
    return (bp(r.standard_normal(n), 2000, 7000) * 0.5 + np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.15) * np.sin(np.pi * k) * g
def thud(g=0.5):
    n = ns(0.3); t = np.arange(n) / SR; return (np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t / 0.05) + 50) / SR) * env(n, 0.07) + lp(r.standard_normal(n), 700) * env(n, 0.03)) * g
def tap(g=0.35): return modal(0.35, [(1900, 1.0, 0.08), (3300, 0.5, 0.05), (5100, 0.3, 0.03)], r) * g + hp(r.standard_normal(ns(0.35)), 2000) * env(ns(0.35), 0.003) * g
def tromb(g=0.18):
    d = 1.0; n = ns(d); t = np.arange(n) / SR; f = 330 * 2 ** (-np.minimum(1, t / 0.8) * 5 / 12) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    return lp(np.tanh((np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * 1.5), 1800) * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.2) * g
def baa(g=0.12):
    d = 0.6; n = ns(d); t = np.arange(n) / SR; f = 320 * (1 + 0.06 * np.sin(2 * np.pi * 9 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = bp(np.sign(np.sin(ph)) * 0.5 + np.sin(ph * 2) * 0.3, 500, 2500) * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.2); return y * g

cuts = [40, 90, 132, 170, 215, 266, 326, 366, 401, 449, 497, 568, 596, 621, 667, 726, 787, 845, 900, 955, 984, 1044, 1075, 1107]
whips = [132, 215, 266, 984]
for c in cuts:
    if c in whips: place(sfx, whoosh(0.42, 0.55), T(c) - 0.22)
    else: place(sfx, pan(pop(0.2, 700, 300), 0.1), T(c))
place(sfx, pan(pop(0.35), 0.1), 0.02); place(sfx, ding(88, 0.18), 0.06)
for i, f0 in enumerate([42, 49, 61, 67, 73, 78]): place(sfx, ding(84 + i * 2, 0.12), T(f0))
place(sfx, pop(0.35, 600, 200), T(110)); place(sfx, pop(0.2, 500, 200), T(116)); place(sfx, ding(79, 0.15), T(112))
place(sfx, wind(T(215 - 132), 0.25), T(132)); place(sfx, baa(0.14), T(150)); place(sfx, pan(baa(0.1), 0.4), T(185))
place(sfx, ding(91, 0.15), T(196))
place(sfx, slide(0.2, False), T(225)); place(sfx, tromb(0.2), T(228)); place(sfx, ding(88, 0.15), T(233)); place(sfx, ding(91, 0.15), T(242))
place(sfx, wind(T(667 - 266), 0.18), T(266)); place(sfx, ding(93, 0.13), T(301)); place(sfx, ding(96, 0.12), T(316))
place(sfx, swoosh(0.35), T(353)); place(sfx, thwack(0.75), T(360)); place(sfx, whistle(1.2, True, 0.1), T(361)); place(sfx, thud(0.5), T(396)); place(sfx, tromb(0.2), T(414))
place(sfx, pan(pop(0.35, 900, 400), -0.2), T(455)); place(sfx, ding(86, 0.18), T(477)); place(sfx, pop(0.3, 1100, 500), T(532)); place(sfx, pop(0.3, 1300, 600), T(550))
place(sfx, swoosh(0.5), T(581)); place(sfx, thwack(1.0), T(588)); place(sfx, boom(0.25), T(588)); place(sfx, whistle(2.2, True, 0.12), T(589))
for k, m in enumerate([72, 79, 84, 88]): place(sfx, ding(m, 0.2), T(640) + k * 0.06)
place(sfx, ding(91, 0.18), T(652))
place(sfx, wind(T(845 - 667), 0.45), T(667)); place(sfx, ding(84, 0.15), T(673)); place(sfx, flutter(1.2, 0.1), T(702))
place(sfx, pop(0.3, 800, 300), T(808)); place(sfx, whoosh(0.3, 0.4, False), T(830)); place(sfx, ding(88, 0.2), T(833))
for f0 in range(845, 900, 7): place(sfx, pan(tap(0.12), -0.4), T(f0))
for f0 in [904, 912, 925, 933, 947]: place(sfx, tap(0.45), T(f0)); place(sfx, ding(88, 0.08), T(f0) + 0.02)
place(sfx, kaching(0.45), T(959))
place(sfx, swoosh(0.4), T(1011)); place(sfx, thwack(0.8, False), T(1018)); place(sfx, whistle(1.3, True, 0.1), T(1019)); place(sfx, thud(0.4), T(1058))
place(sfx, ding(79, 0.18), T(1046)); place(sfx, ding(91, 0.2), T(1068))
place(sfx, ding(93, 0.13), T(1086)); place(sfx, ding(96, 0.11), T(1098))
for k, m in enumerate([72, 76, 79, 84, 88, 91]): place(sfx, ding(m, 0.2), T(1123) + k * 0.07)
place(sfx, ding(96, 0.18), T(1159)); place(sfx, wind(T(1190 - 1107), 0.15), T(1107))

# ---------- quiet upbeat groove: G - Em - C - D, 118 bpm, swung plucks + glock + brushes + soft kick ----------
BPM = 118; beat = 60 / BPM; bar = 4 * beat
PROG = [(43, [62, 67, 71]), (40, [64, 67, 71]), (36, [64, 67, 72]), (38, [62, 66, 69])]
MEL = [79, 78, 76, 74, 76, None, 79, 83, 81, 79, 78, 76, 74, None, 79, None]
def kick(g=0.5):
    n = ns(0.25); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-t / 0.03)) / SR) * env(n, 0.09) * g
for b in range(int(DUR / bar) + 1):
    t0 = b * bar; bass, ch = PROG[b % 4]
    for k in (0, 2): place(mus, kick(0.5), t0 + k * beat)
    for k in range(4): place(mus, pluck(m2f(bass + (12 if k % 2 else 0)), 0.55, r, 0.5, 0.4), t0 + k * beat)
    for k in range(8):
        sw = 0.08 * beat if k % 2 else 0
        for j, m in enumerate(ch): place(mus, pan(pluck(m2f(m + 12), 0.16, r, 0.35, 0.6), -0.3 + j * 0.3), t0 + k * beat / 2 + sw + j * 0.004)
        place(mus, pan(brush(0.16 if k % 2 else 0.1, r, 0.15), 0.35), t0 + k * beat / 2 + sw)
    if b % 2 == 1:
        for k, m in enumerate(MEL[(b // 2 % 2) * 8:(b // 2 % 2) * 8 + 8]):
            if m: place(mus, pan(glock(m2f(m), 0.35, r, 0.9), -0.2), t0 + k * beat / 2)
mus *= curve(N, [(0, 0.6), (0.3, 1.0), (DUR - 1.2, 1.0), (DUR, 0.0)])[None, :]

# ---------- balance: voice leads, SFX under it, music quiet ----------
lv = integrated(voice); sfx *= dbg(lv - 7 - integrated(sfx)); mus *= dbg(lv - 17 - integrated(mus))
# light ducking of the music under speech
vs = np.abs(voice[0]); from scipy.ndimage import uniform_filter1d; e = uniform_filter1d(vs, ns(0.15)); duck = 1 - 0.35 * np.clip(e / (e.max() * 0.25), 0, 1)
mix = voice + sfx + mus * duck[None, :]
mix = master(mix, integrated); mix = fades(mix, 0.003, 0.25)
write_wav('final_mix.wav', mix); print('LUFS', round(integrated(mix), 2), 'peak', round(float(np.abs(mix).max()), 3), 'voice-rel music', round(integrated(mus) - lv, 1))

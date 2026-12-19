# Barber pole short: voice + quiet groove + short SFX. run from videos/barberpole/audio
import json, sys, numpy as np
sys.path.insert(0, '../../taxi/audio')
from dsp import SR, ns, rng, lp, hp, bp, colored, place, pan, fades, dbg, integrated, write_wav, read_wav, modal, curve
from instruments import pluck, glock, m2f
from limiter import master
KS = json.load(open('../keys.json')); K, S = KS['K'], KS['S']; FPS = 30; DUR = KS['DUR'] / FPS; N = ns(DUR)
r = rng(71); T = lambda f: f / FPS
env = lambda n, tau: np.exp(-np.arange(n) / SR / tau)
sfx = np.zeros((2, N)); mus = np.zeros((2, N))
v, sr = read_wav('../voice/voice.wav'); assert sr == SR
voice = np.zeros((2, N)); vv = v[0][:N]; voice[:, :len(vv)] = vv; voice *= dbg(-1.0) / np.abs(voice).max()

def whoosh(d=0.35, g=0.5):
    n = ns(d); k = np.linspace(0, 1, n); y = bp(colored(n, r, 0.0), 400, 5000) * np.sin(np.pi * k) ** 1.5; y = lp(y, 3500) * 0.6 + hp(y, 2500) * 0.4 * k
    return np.stack([y * (1 - 0.5 * k), y * (0.5 + 0.5 * k)]) * g
def pop(g=0.4, f0=900, f1=260):
    n = ns(0.09); t = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-t / 0.012); return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.03) * g
def ding(m=84, g=0.3): return glock(m2f(m), 0.6, r, 1.4) * g
def snip(g=0.2):
    n = ns(0.07); y = hp(r.standard_normal(n), 3500) * env(n, 0.008) + modal(0.07, [(5200, 0.6, 0.01), (7400, 0.4, 0.008)], r)[:n] * 0.5; return y * g
def gust(d=1.4, g=0.3):
    n = ns(d); k = np.linspace(0, 1, n); x = lp(colored(n, r, 0.5), 1200) + bp(r.standard_normal(n), 500, 2200) * 0.4
    e = np.sin(np.pi * k) ** 1.2; return np.stack([x * e, np.roll(x, 400) * e]) * g
def puff(g=0.3):
    n = ns(0.45); k = np.linspace(0, 1, n); y = lp(r.standard_normal(n), 900) * env(n, 0.12) + pop(1.0, 500, 160)[:n].tolist() + np.zeros(n) if False else lp(r.standard_normal(n), 900) * env(n, 0.12)
    return y * g
def slide(g=0.25, up=True):
    n = ns(0.4); k = np.linspace(0, 1, n); f = 500 + 900 * (k if up else 1 - k) ** 1.2; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * k) ** 0.5 * g
def tromb(g=0.18):
    d = 1.0; n = ns(d); t = np.arange(n) / SR; f = 330 * 2 ** (-np.minimum(1, t / 0.8) * 5 / 12) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    return lp(np.tanh((np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * 1.5), 1800) * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.2) * g
def thud(g=0.5):
    n = ns(0.3); t = np.arange(n) / SR; return (np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t / 0.05) + 50) / SR) * env(n, 0.07) + lp(r.standard_normal(n), 700) * env(n, 0.03)) * g
def steps(t0, t1, rate, g=0.1, p=0.0, hard=False):
    t = t0
    while t < t1: n = ns(0.05); place(sfx, pan(lp(r.standard_normal(n), 2600 if hard else 1600) * env(n, 0.012) * g, p), t); t += rate
def creak(d=0.5, g=0.12):
    n = ns(d); t = np.arange(n) / SR; f = 110 + 50 * t / d; y = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t))
    return lp(y, 900) * np.minimum(1, t / 0.1) * np.minimum(1, (d - t) / 0.1) * g

# shot cuts: soft whooshes
for k in ('B', 'C', 'D', 'E', 'F'): place(sfx, whoosh(0.32, 0.18), T(S[k]) - 0.16)
# A: footsteps, '?' pop
steps(0.0, T(34), 0.33, 0.08, 0.2); place(sfx, pan(pop(0.28, 1100, 500), 0.1), T(46))
# B: barber walks in, snips, tooth pops out (+ding), bloodletting slide
steps(T(S['B'] - 4), T(S['B'] + 34), 0.33, 0.08, 0.3, True)
for i in range(6): place(sfx, pan(snip(0.22), -0.1), T(K['snip'] - 6) + i * 0.21)
place(sfx, pan(pop(0.35, 1400, 300), 0.0), T(K['teeth'] + 2)); place(sfx, ding(91, 0.12), T(K['teeth'] + 4)); place(sfx, ding(96, 0.08), T(K['teeth'] + 7))
place(sfx, slide(0.08, True), T(K['blood'] - 6))
# C: squeeze creaks + bulge boing
for i in range(3): place(sfx, creak(0.35, 0.1), T(K['squeezed']) + i * 0.55)
place(sfx, slide(0.12, True), T(K['bulge'] - 10)); place(sfx, pop(0.2, 700, 300), T(K['bulge'] + 2))
# D: steps out, cloth flaps on 'hung', a gust on 'wind', puff + sparkle on 'spinning', sign creak
steps(T(S['D'] - 6), T(K['hung'] - 6), 0.33, 0.08, 0.3, True)
place(sfx, gust(1.6, 0.22), T(K['wind']) - 0.2)
place(sfx, puff(0.4), T(K['spinning'] - 10)); place(sfx, pan(pop(0.22, 600, 250), 0), T(K['spinning'] - 9))
for i, m in enumerate([79, 84, 88]): place(sfx, ding(m, 0.09), T(K['spinning']) + i * 0.08)
place(sfx, creak(0.6, 0.12), T(K['sign']))
# E: 1745 ding, footsteps apart, a hug 'thud'
place(sfx, ding(76, 0.1), T(S['E']) + 0.1)
steps(T(K['split']), T(K['split'] + 70), 0.34, 0.08, -0.4, True); steps(T(K['split'] + 4), T(K['kept'] - 4), 0.31, 0.07, 0.4, True)
place(sfx, thud(0.18), T(K['kept'] - 2))
# F: puff + ding for blue, footsteps, sad trombone on 'bandage'
place(sfx, puff(0.35), T(K['blue'] - 9)); for_ = [place(sfx, ding(m, 0.09), T(K['blue']) + i * 0.08) for i, m in enumerate([84, 88, 91])]
steps(T(K['so'] - 30), T(K['spin2'] - 6), 0.33, 0.08, -0.1)
place(sfx, tromb(0.09), T(K['bandage']) + 0.05)

# quiet groove (C - Am - F - G), 112 bpm
BPM = 112; beat = 60 / BPM; bar = 4 * beat
PROG = [(36, [64, 67, 72]), (33, [64, 69, 72]), (41, [65, 69, 72]), (43, [62, 67, 71])]
MEL = [76, None, 79, 84, 83, None, 79, None, 76, 74, 76, None, 79, None, 77, None]
def kick(g=0.5):
    n = ns(0.25); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-t / 0.03)) / SR) * env(n, 0.09) * g
for b in range(int(DUR / bar) + 1):
    t0 = b * bar; bass, ch = PROG[b % 4]
    for k in (0, 2): place(mus, kick(0.5), t0 + k * beat)
    for k in range(4): place(mus, pluck(m2f(bass + (12 if k % 2 else 0)), 0.55, r, 0.5, 0.4), t0 + k * beat)
    for k in range(8):
        sw = 0.08 * beat if k % 2 else 0
        for j, m in enumerate(ch): place(mus, pan(pluck(m2f(m + 12), 0.16, r, 0.35, 0.6), -0.3 + j * 0.3), t0 + k * beat / 2 + sw + j * 0.004)
    if b % 2 == 1:
        for k, m in enumerate(MEL[(b // 2 % 2) * 8:(b // 2 % 2) * 8 + 8]):
            if m: place(mus, pan(glock(m2f(m), 0.35, r, 0.9), -0.2), t0 + k * beat / 2)
mus *= curve(N, [(0, 0.6), (0.3, 1.0), (DUR - 1.2, 1.0), (DUR, 0.0)])[None, :]

lv = integrated(voice); sfx *= dbg(-6.0); mus *= dbg(lv - 17 - integrated(mus))
vs = np.abs(voice[0]); from scipy.ndimage import uniform_filter1d; e = uniform_filter1d(vs, ns(0.15)); duck = 1 - 0.35 * np.clip(e / (e.max() * 0.25), 0, 1)
mix = voice + sfx + mus * duck[None, :]
mix = master(mix, integrated); mix = fades(mix, 0.003, 0.25)
write_wav('final_mix.wav', mix); print('LUFS', round(integrated(mix), 2), 'peak', round(float(np.abs(mix).max()), 3), 'dur', DUR)

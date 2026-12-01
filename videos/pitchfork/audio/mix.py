# Full soundtrack: chilled score (soft keys, warm pad, music box) ducked under the voice, synthesized SFX on the
# picture's events, voice. Event frames use the same word/sentence timing as src/shots.js. Output: final_mix.wav 48 kHz.
import json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from dsp import SR, ns, rng, lp, hp, bp, colored, smooth_noise, place, pan, fades, dbg, make_ir, convolve_st, integrated, curve, write_wav
import instruments as I
from limiter import master

V0 = 0.1
WORDS = [dict(w=''.join(ch for ch in x['w'].lower() if ch.isalpha()), s=x['s'], e=x['e']) for x in json.load(open('../voice/words.json'))]
SENT = [float(l.split('\t')[0]) for l in open('../voice/sentences.txt').read().strip().split('\n')]
F = lambda s: round((s + V0) * 30)
S = lambda i: F(SENT[i])
def w(word, after=0):
    for x in WORDS:
        if x['w'] == word and F(x['s']) >= after: return F(x['s'])
    raise KeyError(word)
T = lambda f: f / 30.0
DUR_F = F(WORDS[-1]['e']) + 16; DUR = DUR_F / 30; N = ns(DUR)
r = rng(11)
print('duration', DUR)

# ------------------------------------------------------------------ chilled score (80 bpm, D major, soft)
Q = 60 / 80; BAR = 4 * Q
CH = [[62, 66, 69, 73], [59, 62, 66, 69], [55, 59, 62, 66], [57, 61, 64, 67]]  # Dmaj7 Bm7 Gmaj7 A7sus-ish
BASS = [38, 35, 31, 33]
mus = np.zeros((2, N))
nbars = int(DUR / BAR) + 1
study = (T(S(10)) - 0.2, T(S(11)))  # explanation: thinner, pad only + music box
for b in range(nbars):
    t0 = b * BAR; ch = CH[b % 4]
    inside = study[0] <= t0 < study[1]
    # pad
    place(mus, I.pad([I.m2f(m) for m in ch[:3]], BAR * 0.98, vel=0.32, r=r, att=0.9, rel=1.2, warm=700), t0)
    if not inside:
        # soft keys: broken chord, low brightness
        for k, m in enumerate(ch):
            place(mus, pan(I.pluck(I.m2f(m), 0.20, r, dur=1.6, bright=0.15, pos=0.3), (k - 1.5) * 0.25), t0 + k * Q * 0.5 + Q * 2 * (k // 2) * 0)
        place(mus, pan(I.pluck(I.m2f(BASS[b % 4]), 0.45, r, dur=2.0, bright=0.1), -0.1), t0)
        place(mus, pan(I.pluck(I.m2f(BASS[b % 4] + 7), 0.25, r, dur=1.4, bright=0.1), -0.1), t0 + 2 * Q)
    # music box line, sparse: 2 notes per bar
    mel = [[81, 78], [78, 74], [79, 74], [76, 73]][b % 4]
    for k, m in enumerate(mel):
        if (b % 2 == 1 and k == 1): continue
        place(mus, pan(I.musicbox(I.m2f(m + 12 * (1 if inside else 0)), 0.16, r, dur=1.6), 0.35), t0 + Q * (0.5 + 2 * k))
mus += 0.22 * convolve_st(mus.mean(0), make_ir(2.2, 7, hf=1.6))
mus = lp(mus, 6500)
# end: let it ring, short fade
mus *= curve(N, [(0, 0.0), (0.4, 1.0), (DUR - 1.2, 1.0), (DUR, 0.0)])[None, :]

# ------------------------------------------------------------------ sfx kit
def env_exp(n, tau): return np.exp(-np.arange(n) / (tau * SR))
def popfx(f0=560, d=0.11, g=0.4):
    n = ns(d); tt = np.arange(n) / SR; fr = f0 * (1 + 0.9 * tt / d); return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt / 0.035) * g
def whoosh(d=0.6, lo=300, hi=1500, g=0.3):
    n = ns(d); x = colored(n, r, 1.0); y = np.zeros(n); seg = 8
    for i in range(seg):
        fc = lo + (hi - lo) * np.sin(np.pi * (i + 0.5) / seg); s = slice(i * n // seg, (i + 1) * n // seg); y[s] = bp(x, fc * 0.6, fc * 1.6)[s]
    return np.stack([y, np.roll(y, 300)]) * (np.sin(np.pi * np.linspace(0, 1, n)) ** 2)[None, :] * g
def thump(f0=70, d=0.35, g=0.6): n = ns(d); return np.sin(2 * np.pi * f0 * np.arange(n) / SR) * env_exp(n, 0.07) * g
def snap(g=0.5): n = ns(0.06); return hp(colored(n, r, 0), 1500) * env_exp(n, 0.01) * g
def ding(f0=1800, g=0.2): return I.glock(f0, 0.5, r, dur=0.8) * g
def flutter(d, rate=11, g=0.25):
    n = ns(d); x = bp(colored(n, r, 0.5), 500, 3000); m = (0.5 + 0.5 * np.sin(2 * np.pi * rate * np.arange(n) / SR)) ** 3; return x * m * g
def crackle(d, g=0.25):
    n = ns(d); y = lp(colored(n, r, 1.5), 500) * 0.4
    for _ in range(int(d * 18)):
        k = r.integers(0, n - 800); c = hp(r.standard_normal(600), 2000) * env_exp(600, 0.002); y[k:k + 600] += c * r.uniform(0.3, 1)
    return y * g
def steps(d, rate, g=0.3, soft=False):
    n = ns(d); y = np.zeros(n)
    for k in np.arange(0, d, 1 / rate):
        i = ns(k); t = thump(110 if soft else 160, 0.08, 1) + (0 if soft else 0.3 * snap(1)[:ns(0.08)] if False else 0)
        y[i:i + len(t)] += t[: max(0, min(len(t), n - i))]
    return lp(y, 1200 if soft else 3000) * g
def crowd_bed(d, g):
    n = ns(d); x = bp(colored(n, r, 1.0), 280, 2600) * (0.5 + 0.5 * smooth_noise(n, r, 3.0)); return np.stack([x, np.roll(x, 997)]) * g
def hooray(t0, n=12, spread=1.6, g=0.07):
    for k in range(n):
        tt0 = t0 + r.uniform(0, spread); d = r.uniform(0.35, 0.7); m = ns(d); tt = np.arange(m) / SR; f0 = r.uniform(170, 320) * (1 + 0.25 * tt / d)
        v = np.sin(2 * np.pi * np.cumsum(f0) / SR) + 0.5 * np.sin(4 * np.pi * np.cumsum(f0) / SR)
        place(sfx, pan(bp(v, 400, 2200) * np.sin(np.pi * tt / d) ** 1.5 * g, r.uniform(-0.8, 0.8)), tt0)
def cough(g=0.35):
    out = np.zeros(ns(0.5))
    for k, a in [(0, 1.0), (0.17, 0.7)]:
        n = ns(0.12); c = bp(colored(n, r, 0.5), 300, 2500) * env_exp(n, 0.03); out[ns(k):ns(k) + n] += c * a
    return out * g
def wind(d, g=0.3): n = ns(d); x = lp(colored(n, r, 2.0), 900) * (0.6 + 0.4 * smooth_noise(n, r, 0.5)); return np.stack([x, np.roll(x, 2000)]) * g
def bubbles(d, g=0.15):
    n = ns(d); y = np.zeros(n)
    for _ in range(int(d * 7)):
        k = r.integers(0, n - ns(0.06)); m = ns(0.05); tt = np.arange(m) / SR; f0 = r.uniform(300, 700)
        y[k:k + m] += np.sin(2 * np.pi * f0 * (1 + 3 * tt) * tt) * np.exp(-tt / 0.015)
    return y * g

sfx = np.zeros((2, N))
def stab(t0, g=0.5, p=0.0):
    n = ns(0.18); s = bp(colored(n, r, 0.3), 400, 3000) * env_exp(n, 0.04); place(sfx, pan(s * g, p), t0); place(sfx, pan(thump(140, 0.12, g * 0.6), p), t0)
def hissfx(d, g=0.2): n = ns(d); return hp(colored(n, r, 0.2), 3500) * (0.7 + 0.3 * smooth_noise(n, r, 4.0)) * g
def groan(t0, d=1.6, g=0.35):
    n = ns(d); tt = np.arange(n) / SR; f0 = 140 * (1 - 0.45 * tt / d) * (1 + 0.04 * np.sin(2 * np.pi * 5 * tt))
    x = np.sin(2 * np.pi * np.cumsum(f0) / SR) + 0.5 * np.sin(4 * np.pi * np.cumsum(f0) / SR) + 0.3 * lp(colored(n, r, 1.0), 600)
    place(sfx, bp(x, 80, 1500) * np.sin(np.pi * tt / d) ** 0.7 * g, t0)
# hook: stabs, hiss, birds
for t0, p in [(8, -0.3), (14, 0.3), (20, -0.1), (27, 0.2), (34, -0.3), (40, 0.3), (46, -0.1), (53, 0.2), (60, -0.3), (66, 0.3), (72, 0.0), (79, 0.2), (86, -0.2)]: stab(T(t0), 0.45, p)
place(sfx, hissfx(T(S(1)), 0.12), 0)
place(sfx, pan(ding(2400, 0.15), 0.3), T(S(1)) - 0.05)
# Paris: crowd, release
pe = T(S(3)); cb = crowd_bed(pe - T(S(1)) + 0.4, 1.0) * curve(ns(pe - T(S(1)) + 0.4), [(0, 0.3), (T(w('go', S(2))) - T(S(1)), 0.35), (T(w('go', S(2))) - T(S(1)) + 0.5, 0.9), (pe - T(S(1)), 0.4), (pe - T(S(1)) + 0.4, 0)])[None, :]
place(sfx, cb * 0.45, T(S(1))); hooray(T(w('go', S(2))) + 0.1, 14)
place(sfx, whoosh(1.4, 300, 900, 0.25), T(S(1)) + 0.2)
place(sfx, pan(popfx(500, g=0.3), 0.3), T(w('scientist', S(1))) - 0.05); place(sfx, hissfx(0.7, 0.15), T(w('gas', S(1))) - 0.1)
place(sfx, pan(popfx(700, g=0.3), 0), T(w('lighter', S(1))))
place(sfx, pan(snap(0.4), 0.2), T(w('go', S(2)))); place(sfx, whoosh(2.2, 500, 2200, 0.35), T(w('go', S(2))) + 0.05)
place(sfx, pan(ding(3000, 0.1), 0), T(w('vanishes', S(2))))
# village: birds, wind, falling whistle
place(sfx, wind(T(DUR_F - S(3)), 0.12), T(S(3)))
for k in range(9): place(sfx, pan(ding(3200 + r.uniform(-400, 400), 0.035), r.uniform(-0.9, 0.9)), T(S(3)) + 0.6 + k * 0.7)
n = ns(2.4); tt = np.arange(n) / SR; fall = np.sin(2 * np.pi * np.cumsum(1400 * (1 - 0.55 * tt / 2.4)) / SR) * np.sin(np.pi * tt / 2.4) * 0.08
place(sfx, fall, T(w('something', S(3))) - 0.3); place(sfx, thump(60, 0.5, 0.8), T(S(4)) - 0.1)
# round, hissing, stinks
place(sfx, pan(popfx(300, 0.15, 0.4), 0), T(w('round', S(4))) - 0.05); place(sfx, hissfx(1.2, 0.3), T(w('hissing', S(4))) - 0.05)
n = ns(0.8); stinkfx = lp(colored(n, r, 1.5), 300) * np.sin(np.pi * np.linspace(0, 1, n)) * 0.3; place(sfx, stinkfx, T(w('stinks', S(4))))
# grab pitchforks
for i in range(4): place(sfx, pan(snap(0.25), (i - 1.5) * 0.4), T(w('grab', S(5)) + i * 2))
place(sfx, pan(ding(1400, 0.15), 0), T(w('pitchforks', S(5))) - 0.05)
# creep, stab, groan
place(sfx, steps(T(w('stabs', S(6)) - w('creeps', S(6))), 2.6, 0.2, soft=True), T(w('creeps', S(6))))
stab(T(w('stabs', S(6))), 0.8); groan(T(w('stabs', S(6))) + 0.15, 2.4, 0.4); place(sfx, hissfx(2.4, 0.25), T(w('stabs', S(6))) + 0.1)
# stab again and again
st, a1 = w('stab', S(7)), w('again', S(7)); a2 = w('again', a1 + 2)
for t0 in [st, st + 4, a1, a1 + 3, a1 + 5, a2, a2 + 2, a2 + 6]: stab(T(t0), 0.6, r.uniform(-0.5, 0.5))
place(sfx, hissfx(T(w('stops', S(7)) - st) + 0.4, 0.25) * curve(ns(T(w('stops', S(7)) - st) + 0.4), [(0, 1), (T(w('stops', S(7)) - st), 0.6), (T(w('stops', S(7)) - st) + 0.4, 0)]), T(st))
groan(T(w('stops', S(7))) - 0.4, 1.0, 0.25)
# horse drag
dr = w('drag', S(8)); place(sfx, steps(T(S(9) - dr) + 0.3, 6.0, 0.3, soft=True), T(dr))
n = ns(T(S(9) - dr)); scrape = bp(colored(n, r, 1.0), 300, 2500) * 0.12; place(sfx, scrape, T(dr))
n = ns(0.7); tt = np.arange(n) / SR; neigh = bp(np.sin(2 * np.pi * np.cumsum(600 + 300 * np.sin(2 * np.pi * 9 * tt) * (1 - tt / 0.7)) / SR), 300, 3000) * np.sin(np.pi * tt / 0.7) * 0.1
place(sfx, pan(neigh, 0.3), T(w('horse', S(8))))
# question: little hiss + riser
place(sfx, hissfx(0.5, 0.2), T(S(9) + 8)); n = ns(1.4); rs_ = bp(colored(n, r, 1.0), 800, 4000) * np.linspace(0, 1, n) ** 2 * 0.1; place(sfx, rs_, T(S(9)))
# studio: rising whoosh, stretch creak, split
place(sfx, whoosh(T(w('split', S(10)) - S(10)), 300, 1300, 0.2), T(S(10)))
n = ns(1.2); creak = bp(np.sin(2 * np.pi * np.cumsum(90 + 60 * np.linspace(0, 1, n)) / SR) * (1 + 0.3 * colored(n, r, 0)), 100, 1500) * np.linspace(0, 1, n) * 0.15; place(sfx, creak, T(w('swelled', S(10))))
sp = w('split', S(10)); place(sfx, pan(snap(0.7), 0), T(sp)); place(sfx, thump(120, 0.3, 0.7), T(sp)); place(sfx, hissfx(1.5, 0.3), T(sp))
# escaping gas, acid bubbling
place(sfx, hissfx(T(S(12) - S(11)), 0.15), T(S(11)))
n = ns(T(S(12) - S(11)) - 1.6); bb = np.zeros(n)
for _ in range(int(n / SR * 9)):
    k = r.integers(0, max(1, n - ns(0.06))); m = ns(0.05); tt = np.arange(m) / SR; bb[k:k + m] += np.sin(2 * np.pi * r.uniform(250, 600) * (1 + 3 * tt) * tt) * np.exp(-tt / 0.015)
place(sfx, bb * 0.15, T(w('acid', S(11))) - 0.6)
# notice: paper, gulp, sheepish chime
n = ns(0.5); paper = bp(colored(n, r, 0.5), 1500, 7000) * env_exp(n, 0.12) * 0.2; place(sfx, paper, T(w('notice', S(12))) - 0.1)
n = ns(0.3); tt = np.arange(n) / SR; gulp = np.sin(2 * np.pi * np.cumsum(300 * (1 - 0.5 * tt / 0.3)) / SR) * np.exp(-tt / 0.08) * 0.2; place(sfx, gulp, T(w('sky', S(12))))
for i in range(4): place(sfx, whoosh(0.25, 900, 2000, 0.1), T(w("please", S(12))) + i * 0.05)
place(sfx, pan(ding(1800, 0.15), 0), T(w('attack', S(12))))

# ------------------------------------------------------------------ voice + ducking + master
v, sr = sf.read('../voice/voice.wav', dtype='float64'); v = resample_poly(v, SR, sr)
voice = np.zeros((2, N)); place(voice, v, V0)
venv = lp(np.abs(voice[0]), 8); venv = np.clip(venv / (np.percentile(venv, 95) + 1e-9), 0, 1)
duck = 1 - 0.45 * lp(venv, 3)  # about -5 dB under speech
voice *= dbg(-16 - integrated(voice))
mus *= dbg(-32 + 3 - integrated(mus))  # quiet chilled bed (+3 dB house rule on top of -32)
mus *= duck[None, :]
sfx *= dbg(-28 - 6 + 4 - integrated(sfx))
mix = master(voice + mus + sfx, integrated)
mix = fades(mix, 0.005, 0.3)
write_wav('final_mix.wav', mix)
print('LUFS', round(integrated(mix), 2), 'music LUFS', round(integrated(mus), 1), 'voice LUFS', round(integrated(voice), 1))

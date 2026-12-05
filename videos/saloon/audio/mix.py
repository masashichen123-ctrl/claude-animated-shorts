# Full soundtrack: chilled score (soft keys, warm pad, music box) ducked under the voice, synthesized SFX on the
# picture's events, voice. Event frames use the same word/sentence timing as src/shots.js. Output: final_mix.wav 48 kHz.
import json, numpy as np, soundfile as sf
from scipy.signal import resample_poly
from dsp import SR, ns, rng, lp, hp, bp, colored, smooth_noise, place, pan, fades, dbg, make_ir, convolve_st, integrated, curve, write_wav
import instruments as I
from limiter import master

V0 = 0.0
WORDS = [dict(w=''.join(ch for ch in x['w'].lower() if ch.isalpha()), s=x['s'], e=x['e']) for x in json.load(open('../voice/words.json'))]
SENT = [0.0]
F = lambda s: round((s + V0) * 30)
S = lambda i: F(SENT[i])
def w(word, after=0):
    for x in WORDS:
        if x['w'] == word and F(x['s']) >= after: return F(x['s'])
    raise KeyError(word)
T = lambda f: f / 30.0
DUR_F = 1417; DUR = DUR_F / 30; N = ns(DUR)
r = rng(11)
print('duration', DUR)

# ------------------------------------------------------------------ chilled score (80 bpm, D major, soft)
Q = 60 / 80; BAR = 4 * Q
CH = [[62, 66, 69, 73], [59, 62, 66, 69], [55, 59, 62, 66], [57, 61, 64, 67]]  # Dmaj7 Bm7 Gmaj7 A7sus-ish
BASS = [38, 35, 31, 33]
mus = np.zeros((2, N))
nbars = int(DUR / BAR) + 1
study = (T(1183), T(1335))  # explanation: thinner, pad only + music box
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
def shk(t0, g=0.25): n = ns(0.09); x = hp(colored(n, r, 0.2), 4000) * env_exp(n, 0.02); place(sfx, x * g, t0)
def clink(t0, g=0.3, f0=2600): n = ns(0.25); tt = np.arange(n) / SR; x = (np.sin(2*np.pi*f0*tt) + 0.5*np.sin(2*np.pi*f0*2.7*tt)) * np.exp(-tt/0.05); place(sfx, pan(x * g, 0.2), t0)
def kaching(t0, g=0.5): place(sfx, pan(thump(200, 0.08, g * 0.5), 0), t0); clink(t0 + 0.05, g * 0.6, 3200); clink(t0 + 0.12, g * 0.6, 4100); place(sfx, ding(2093, g * 0.6), t0 + 0.08); place(sfx, ding(2637, g * 0.5), t0 + 0.16)
def slide(t0, d=0.45, g=0.25): n = ns(d); x = bp(colored(n, r, 1.0), 300, 1800) * np.sin(np.pi * np.linspace(0, 1, n)) ** 0.6; place(sfx, x * g, t0); clink(t0 + d, 0.2, 1900)
def gulp(t0, g=0.25): n = ns(0.3); tt = np.arange(n) / SR; x = np.sin(2*np.pi*np.cumsum(260*(1-0.4*tt/0.3))/SR) * np.exp(-tt/0.08); place(sfx, x * g, t0)
def crunch(t0, g=0.3): n = ns(0.18); x = bp(colored(n, r, 0.3), 1200, 6000) * (0.5 + 0.5 * (r.random(n) > 0.6)) * env_exp(n, 0.06); place(sfx, x * g, t0)
# saloon room tone + murmur (busier as the story goes), street ambience, chamber murmur
place(sfx, crowd_bed(T(122), 1.0) * 0.12, 0)
n = ns(T(178 - 122)); street = bp(colored(n, r, 1.0), 200, 3000) * 0.18; place(sfx, np.stack([street, np.roll(street, 900)]), T(122))
for k in range(int((178 - 122) / 30 * 2.2)): place(sfx, pan(thump(150, 0.06, 0.25), r.uniform(-0.6, 0.6)), T(122) + k * 0.45)  # hooves
cb = crowd_bed(T(981 - 178), 1.0) * curve(ns(T(981 - 178)), [(0, 0.08), (T(700 - 178), 0.25), (T(950 - 178), 0.7), (T(981 - 178), 0.6)])[None, :]
place(sfx, cb * 0.5, T(178)); hooray(T(950), 10)
place(sfx, crowd_bed(T(1183 - 981), 1.0) * 0.12, T(981))
place(sfx, crowd_bed(T(1417 - 1335), 1.0) * 0.18, T(1335))
# hook salt + bite
for k in range(14): shk(T(4 + k * 3.6), 0.2)
crunch(T(70)); gulp(T(w('salty')))
# whips
for t0 in [116, 172, 975, 1177]: place(sfx, whoosh(0.35, 600, 2600, 0.35), T(t0))
# problem: little sad sting
n = ns(0.6); tt = np.arange(n) / SR; sad = np.sin(2 * np.pi * np.cumsum(420 * (1 - 0.3 * tt / 0.6)) / SR) * np.exp(-tt / 0.3) * 0.12; place(sfx, sad, T(w('problem')))
# nickel drop + register
clink(T(w('nickel')) + 0.1, 0.35, 3000); clink(T(w('nickel')) + 0.22, 0.2, 3400); place(sfx, thump(240, 0.06, 0.25), T(w('living')) - 0.1)
# tick-tock of the clock while one beer lasts
for k in range(6): place(sfx, pan(snap(0.06), 0.4 if k % 2 else -0.4), T(w('one', 280)) + k * 0.55)
# free lunch sign pop + platter
place(sfx, pan(popfx(600, g=0.3), 0.3), T(w('free', 380)) - 0.08); place(sfx, ding(1760, 0.12), T(w('lunch', 390)))
for wd in ['herring', 'ham', 'cheese', 'crackers', 'pretzels']: place(sfx, pan(popfx(520 + 60 * len(wd), g=0.28), 0), T(w(wd)) - 0.06); shk(T(w(wd)) + 0.05, 0.18)
crunch(T(w('every')) + 0.2); gulp(T(w('thirsty')))
crunch(T(w('eat', 650))); gulp(T(w('drink')) + 0.05); crunch(T(w('eat', 690)))
place(sfx, ding(1568, 0.1), T(w('order')))
for i in range(3): slide(T(750 + i * 16) / 1.0, 0.4, 0.25)
# bouncer: doors creak + heavy steps
n = ns(0.7); creak = bp(np.sin(2 * np.pi * np.cumsum(180 + 120 * np.sin(np.linspace(0, 9, n))) / SR), 150, 2500) * np.sin(np.pi * np.linspace(0, 1, n)) * 0.15; place(sfx, creak, T(w('then')))
for k in range(4): place(sfx, thump(70, 0.25, 0.6), T(w('then')) + 0.35 + k * 0.38)
n = ns(0.5); hic = bp(colored(n, r, 0.5), 400, 2000) * env_exp(n, 0.06) * 0.12; place(sfx, hic, T(w('drunks')) + 0.1)
place(sfx, whoosh(0.4, 400, 1500, 0.3), T(w('much')) - 0.1); place(sfx, thump(120, 0.15, 0.5), T(w('much')) - 0.1)
kaching(T(w('worked')) + 0.15, 0.5)
for k in range(10): clink(T(w('worked')) + 0.2 + k * 0.06, 0.12, 2800 + k * 90)
# gavel
place(sfx, thump(180, 0.12, 0.9), T(w('banette')) - 0.07); place(sfx, pan(snap(0.5), 0), T(w('banette')) - 0.07)
# twist: low drone, bow pop, giant shaker, coins
n = ns(T(1335 - 1183)); drone = lp(colored(n, r, 2.0), 160) * 0.3; place(sfx, drone, T(1183))
place(sfx, pan(popfx(700, 0.12, 0.35), 0), T(w('gift'))); place(sfx, ding(2349, 0.12), T(w('gift')) + 0.05)
for k in range(6): shk(T(w('salt', 1270)) + k * 0.12, 0.35)
kaching(T(w('sale')), 0.6)
for k in range(10): clink(T(w('sale')) + 0.1 + k * 0.07, 0.12, 2600 + k * 120)
# seasoning: salt shakes on the man
for k in range(8): shk(T(w('seasoning')) - 0.15 + k * 0.1, 0.3)
place(sfx, pan(ding(2093, 0.12), 0), T(w('you', 1395)))

# ------------------------------------------------------------------ voice + ducking + master
v, sr = sf.read('../voice/voice.wav', dtype='float64'); v = resample_poly(v, SR, sr) if sr != SR else v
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

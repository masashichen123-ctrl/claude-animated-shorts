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
study = (T(S(16)) - 0.3, T(S(19)))  # explanation: thinner, pad only + music box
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
fly = w('fly'); rel = fly - 3
# courtyard murmur + cheers
court_end = T(S(10))
cb = crowd_bed(court_end + 0.5, 1.0) * curve(ns(court_end + 0.5), [(0, 0.15), (T(rel), 0.18), (T(rel) + 0.6, 0.8), (T(S(1)), 0.25), (T(S(2)), 0.12), (T(S(7)), 0.15),
                                                                     (T(w('crowd', S(7))), 0.7), (T(S(8)), 0.25), (T(S(9)), 0.2), (T(w('go', S(9))) + 0.3, 0.8), (court_end, 0.2), (court_end + 0.5, 0)])[None, :]
place(sfx, cb * 0.5, 0)
hooray(T(rel) + 0.05); hooray(T(w('crowd', S(7))), 10); hooray(T(w('go', S(9))) + 0.2, 12)
# hook
place(sfx, pan(snap(0.5), -0.3), T(rel)); place(sfx, thump(70, 0.3, 0.6), T(rel)); place(sfx, whoosh(1.5, 400, 1400, 0.35), T(rel) + 0.05)
for wd, f0 in [('sheep', 520), ('duck', 700), ('rooster', 600)]: place(sfx, pan(popfx(f0), 0.2), T(w(wd)) - 0.05)
place(sfx, wind(1.2, 0.2) * curve(ns(1.2), [(0, 0), (0.6, 1), (1.2, 0)])[None, :], T(S(1)) - 1.0)
# whiteflash shimmer into the story
place(sfx, pan(ding(2400, 0.15), 0.3), T(S(1)) - 0.05)
# fire crackle under the stage scenes
for a, b in [(S(1), S(3)), (S(8), S(9) + 10)]: place(sfx, pan(crackle(T(b - a), 0.3), 0.15), T(a))
place(sfx, pan(popfx(480, g=0.3), -0.3), T(w('brothers', S(1))) - 0.05); place(sfx, pan(popfx(520, g=0.3), 0.3), T(w('brothers', S(1))) + 0.05)
place(sfx, whoosh(1.2, 300, 900, 0.25), T(w('taller', S(1))) - 0.1)
# breathe: long inhale
n = ns(0.9); inh = bp(colored(n, r, 0.5), 600, 3500) * np.sin(np.pi * np.linspace(0, 1, n) * 0.5) ** 2 * 0.25; place(sfx, inh, T(w('breathe', S(2))) - 0.1)
# crew walk
place(sfx, steps(T(S(4) - S(3)), 3.2, 0.35), T(S(3)))
# line-up
place(sfx, pan(popfx(520), -0.4), T(w('sheep', S(4))) - 0.05)
place(sfx, pan(ding(1500, 0.12), -0.4), T(w('us', S(4))) - 0.03)
place(sfx, pan(popfx(700), 0.0), T(w('duck', S(5))) - 0.05)
place(sfx, flutter(T(S(6) - w('flies', S(5))) + 0.2, 12, 0.3), T(w('flies', S(5))) - 0.05)
place(sfx, pan(popfx(600), 0.4), T(w('rooster', S(6))) - 0.05)
dn = w('doesnt', S(6)); place(sfx, flutter(0.45, 14, 0.35), T(dn - 4)); place(sfx, thump(90, 0.25, 0.7), T(dn + 8)); place(sfx, pan(ding(2000, 0.18), 0.4), T(dn + 8))
# royals
place(sfx, pan(popfx(450, g=0.3), -0.2), T(w('king', S(7))) - 0.05); place(sfx, whoosh(0.4, 600, 1800, 0.2), T(w('queen', S(7))) - 0.2)
place(sfx, pan(popfx(620, g=0.3), 0.2), T(w('queen', S(7))) - 0.03); place(sfx, whoosh(1.4, 300, 1100, 0.3), T(w('crowd', S(7))) - 0.1)
# fire feeding
st, wl = w('straw', S(8)), w('wool', S(8))
for f0 in [st, wl, wl + 12, st + 22]:
    place(sfx, whoosh(0.35, 800, 2000, 0.18), T(f0 - 10)); place(sfx, pan(crackle(0.6, 0.6) * env_exp(ns(0.6), 0.25), 0), T(f0 + 4)); place(sfx, thump(55, 0.4, 0.35), T(f0 + 4))
place(sfx, pan(ding(1300, 0.1), 0), T(w('convinced', S(8))))
cs = w('convinced', S(8)) + 12
for k in range(cs, S(9), 40): place(sfx, pan(cough(0.35), -0.3), T(k) + 0.05)
# release
go = w('go', S(9)); place(sfx, pan(snap(0.6), -0.4), T(go)); place(sfx, pan(snap(0.5), 0.4), T(go) + 0.04); place(sfx, thump(60, 0.4, 0.6), T(go))
place(sfx, whoosh(2.0, 300, 1200, 0.3), T(go) + 0.1)
place(sfx, wind(T(S(10) - w('farmyard', S(9))) + 0.4, 0.35), T(w('farmyard', S(9))) - 0.1)
# landing
land = w('away', S(10)) - 2
place(sfx, whoosh(1.8, 900, 300, 0.25), T(S(10)))
place(sfx, thump(65, 0.5, 0.9), T(land)); place(sfx, pan(bp(colored(ns(0.8), r, 0.8), 1500, 6000) * env_exp(ns(0.8), 0.2) * 0.25, 0.2), T(land))  # leaves
n = ns(0.7); flump = lp(colored(n, r, 1.0), 400) * env_exp(n, 0.2) * 0.5; place(sfx, flump, T(land) + 0.2)
# sprint on grass + birds
place(sfx, steps(T(S(12) - S(11)) + 0.2, 5.5, 0.35, soft=True), T(S(11)))
for k in range(5): place(sfx, pan(I.whistle([(0, 0.12, 84 + r.integers(-2, 3))], r) * 0.05 if False else ding(3200 + r.uniform(-300, 300), 0.04), r.uniform(-0.9, 0.9)), T(S(10)) + 1.0 + k * 0.9)
# check
place(sfx, pan(popfx(520, g=0.3), -0.2), T(S(12) + 3)); place(sfx, pan(popfx(700, g=0.3), -0.3), T(S(13) + 3))
n = ns(0.6); tt = np.arange(n) / SR; sad = np.sin(2 * np.pi * np.cumsum(420 * (1 - 0.35 * tt / 0.6)) / SR) * np.exp(-tt / 0.3) * 0.15
place(sfx, pan(sad, 0.3), T(w('hurt', S(14))))
# question: soft riser
n = ns(1.6); rs_ = bp(colored(n, r, 1.0), 800, 4000) * np.linspace(0, 1, n) ** 2 * 0.12; place(sfx, rs_, T(S(15)))
# studio
place(sfx, whoosh(0.5, 400, 1500, 0.25), T(S(16)) - 0.2)
place(sfx, pan(popfx(380, 0.15, 0.4), 0), T(w('never', S(16)) + 6))
ht = w('heat', S(17)); place(sfx, whoosh(0.4, 200, 900, 0.3), T(ht - 4)); place(sfx, lp(colored(ns(T(S(19) - ht)), r, 1.5), 300) * 0.12, T(ht))
lk = w('like', S(18)) - 3; place(sfx, whoosh(0.35, 700, 2500, 0.35), T(lk))
place(sfx, bubbles(T(S(19) - lk), 0.2), T(lk) + 0.2); place(sfx, pan(popfx(900, 0.08, 0.35), 0.1), T(w('soup', S(18)) + 2))
# sky + yawn-ish
place(sfx, wind(T(S(20) - S(19)) + 0.3, 0.25), T(S(19)) - 0.1)
n = ns(0.6); tt = np.arange(n) / SR; yawn = bp(np.sin(2 * np.pi * np.cumsum(300 + 120 * np.sin(np.pi * tt / 0.6)) / SR), 300, 2000) * np.sin(np.pi * tt / 0.6) * 0.12
place(sfx, pan(yawn, 0.3), T(w('nothing', S(19))))
# kick
place(sfx, pan(ding(2600, 0.15), 0), T(S(21)) - 0.03); place(sfx, wind(T(DUR_F - S(21)), 0.2), T(S(21)))
kk = w('kicked', S(21)); place(sfx, thump(120, 0.2, 0.9), T(kk)); place(sfx, pan(snap(0.5), 0.2), T(kk)); place(sfx, pan(ding(1900, 0.2), 0.3), T(kk) + 0.02)
place(sfx, pan(flutter(0.5, 16, 0.3), 0.3), T(kk) + 0.05)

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

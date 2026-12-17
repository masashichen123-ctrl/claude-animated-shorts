# Taxi short: voice + quiet groove + SFX, -14 LUFS.
import json, re, numpy as np
from dsp import SR, ns, rng, lp, hp, bp, colored, place, pan, fades, dbg, integrated, write_wav, read_wav, modal, curve
from instruments import pluck, glock, brush, m2f
from limiter import master
kj = open('../src/k.js').read(); K = json.loads(re.search(r'K = (\{.*?\});', kj).group(1)); DURF = int(re.search(r'DUR = (\d+)', kj).group(1))
r = rng(59); FPS = 30; DUR = DURF / FPS; N = ns(DUR)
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
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25) * np.sin(np.pi * k) * g
def thud(g=0.5):
    n = ns(0.3); t = np.arange(n) / SR; return (np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t / 0.05) + 50) / SR) * env(n, 0.07) + lp(r.standard_normal(n), 700) * env(n, 0.03)) * g
def tap(g=0.35): return modal(0.35, [(1900, 1.0, 0.08), (3300, 0.5, 0.05), (5100, 0.3, 0.03)], r) * g + hp(r.standard_normal(ns(0.35)), 2000) * env(ns(0.35), 0.003) * g
def tromb(g=0.18):
    d = 1.0; n = ns(d); t = np.arange(n) / SR; f = 330 * 2 ** (-np.minimum(1, t / 0.8) * 5 / 12) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    return lp(np.tanh((np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * 1.5), 1800) * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.2) * g
def baa(g=0.12):
    d = 0.6; n = ns(d); t = np.arange(n) / SR; f = 320 * (1 + 0.06 * np.sin(2 * np.pi * 9 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = bp(np.sign(np.sin(ph)) * 0.5 + np.sin(ph * 2) * 0.3, 500, 2500) * np.minimum(1, t / 0.05) * np.minimum(1, (d - t) / 0.2); return y * g

def clop(g=0.12, p=0.0): return pan(modal(0.12, [(900 + r.random() * 200, 1.0, 0.025), (2100, 0.4, 0.015)], r) * g, p)
def gallop(t0, t1, g=0.12, rate=0.36):
    t = t0
    while t < t1:
        for k, dt in enumerate((0, 0.07, 0.14)): place(sfx, clop(g * (1 - k * 0.15), -0.2 + k * 0.2), t + dt)
        t += rate
def siren(d, g=0.12, lo=650, hi=1250, rate=1.1):
    n = ns(d); t = np.arange(n) / SR; f = lo + (hi - lo) * (0.5 - 0.5 * np.cos(2 * np.pi * t / rate)); ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.sin(ph) * 0.7 + np.sin(2 * ph) * 0.2; return y * np.minimum(1, t / 0.15) * np.minimum(1, (d - t) / 0.3) * g
def klaxon(g=0.14):
    d = 0.55; n = ns(d); t = np.arange(n) / SR; f = 260 + 200 * np.minimum(1, t / 0.2) - 120 * np.maximum(0, (t - 0.3) / 0.25); ph = 2 * np.pi * np.cumsum(f) / SR
    return lp(np.tanh(np.sin(ph) * 2.5 + np.sin(ph * 2.01)), 2500) * np.minimum(1, t / 0.02) * np.minimum(1, (d - t) / 0.06) * g
def buzz(g=0.14): d = 0.3; n = ns(d); t = np.arange(n) / SR; return lp(np.sign(np.sin(2 * np.pi * 140 * t)), 1500) * np.minimum(1, (d - t) / 0.05) * g
def beep(g=0.08, f=1400): n = ns(0.08); return np.sin(2 * np.pi * f * np.arange(n) / SR) * env(n, 0.04) * g
def handbell(t0, t1, g=0.1):
    t = t0
    while t < t1: place(sfx, pan(modal(0.5, [(1760, 1.0, 0.25), (3520 * 1.01, 0.4, 0.12), (4400, 0.25, 0.08)], r) * g, 0.2), t); t += 0.22
def tock(g=0.12): return modal(0.15, [(600 + r.random() * 120, 1.0, 0.03), (1500, 0.3, 0.02)], r) * g
def tromb(g=0.18):
    d = 1.0; n = ns(d); t = np.arange(n) / SR; f = 330 * 2 ** (-np.minimum(1, t / 0.8) * 5 / 12) * (1 + 0.012 * np.sin(2 * np.pi * 6 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    return lp(np.tanh((np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * 1.5), 1800) * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.2) * g

def chime(g=0.14):  # two-tone cabin chime
    y = np.zeros(ns(1.6)); a = modal(1.2, [(1318, 1.0, 0.5), (2637, 0.25, 0.25)], r); b = modal(1.0, [(1046, 1.0, 0.5), (2093, 0.25, 0.25)], r); y[:len(a)] += a; i = ns(0.45); y[i:i + len(b)] += b[:len(y) - i]; return y * g
def beat(g=0.3):  # soft heartbeat lub-dub (tonal)
    def th(f, d): n = ns(d); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(f * (1 + 0.6 * np.exp(-t / 0.02))) / SR) * env(n, 0.06)
    y = np.zeros(ns(0.45)); a = th(55, 0.25); y[:len(a)] += a; b = th(48, 0.25) * 0.7; i = ns(0.16); y[i:i + len(b)] += b[:len(y) - i]; return lp(y, 300) * g
def engine(d=2.0, g=0.12, f0=70, f1=110):  # smooth tonal jet swell, no hiss
    n = ns(d); t = np.arange(n) / SR; k = t / d; f = f0 + (f1 - f0) * k; ph = 2 * np.pi * np.cumsum(f) / SR
    y = lp(np.sin(ph) + 0.5 * np.sin(2 * ph + 0.3) + 0.25 * np.sin(3.01 * ph) + 0.12 * np.sin(7.02 * ph), 900); return y * np.sin(np.pi * k) ** 1.2 * g
def drip(g=0.12): return pop(g, 1400 + r.random() * 600, 500)
def rattle(t0, n=6, g=0.12):
    for i in range(n): place(sfx, pan(modal(0.12, [(700 + r.random() * 500, 1.0, 0.03), (1900 + r.random() * 600, 0.5, 0.02)], r) * g, (-1) ** i * 0.3), t0 + i * 0.13 + r.random() * 0.04)

# ---------- cuts: read shot starts from shots.js (few cuts: a soft whoosh into each) ----------
_ss = open('../src/shots.js').read(); CUTS = [K[x] for x in re.findall(r'\{ a: K\.(\w+)', _ss)]
for i, fr in enumerate(CUTS): place(sfx, whoosh(0.32, 0.32), T(fr) - 0.24)
place(sfx, pan(pop(0.22), 0.1), 0.02)
def putt(t0, d, g=0.06, rate=0.11):  # old motor putt-putt, short soft knocks
    t = t0
    while t < t0 + d: place(sfx, pan(modal(0.08, [(140 + r.random() * 30, 1.0, 0.03), (420, 0.3, 0.015)], r) * g, -0.2 + 0.4 * r.random()), t); t += rate * (0.9 + 0.2 * r.random())
# 1 hook: a soft engine pass + one short horn, ding on "yellow"
place(sfx, engine(1.8, 0.07, 60, 80), 0.1); place(sfx, klaxon(0.07), T(K['taxis']) + 0.1); place(sfx, ding(84, 0.12), T(K['yellow']))
# 2 1907: putt-putt traffic, dings on red/green, a little trombone on "blended"
place(sfx, ding(76, 0.11), T(K['n1907'])); putt(T(K['in']) + 0.1, 1.6); putt(T(K['red']) - 0.6, 1.4, 0.05)
place(sfx, ding(79, 0.1), T(K['red'])); place(sfx, ding(83, 0.1), T(K['green'])); place(sfx, tromb(0.09), T(K['blended']))
# 3 1915 lot: ding, pop on Hertz, pops as the drivers hop in, a sad slide on "pop"
place(sfx, ding(76, 0.11), T(K['n1915'])); place(sfx, pop(0.16, 900, 400), T(K['hertz']))
for i in range(6): place(sfx, pan(pop(0.12, 650 + i * 90, 320), (-1) ** i * 0.25), T(K['cabs']) - 0.2 + i * 0.067)
place(sfx, slide(0.08, False), T(K['pop']))
# 4 campus: chime on university, blip on "eye", a long whoosh down the path, glock arpeggio + ka-ching on yellow
place(sfx, chime(0.1), T(K['university'])); place(sfx, blip(0.1), T(K['eye'])); place(sfx, whoosh(1.2, 0.3), T(K['fastest']) - 0.2)
for i, m in enumerate([72, 76, 79, 84]): place(sfx, ding(m, 0.1), T(K['yellow2']) - 0.1 + i * 0.07)
place(sfx, kaching(0.18), T(K['yellow2']) + 0.25)
# 5 paint shop: soft roller swishes, pop + ka-ching as the board flips
for i in range(7): place(sfx, pan(slide(0.05, True), 0.4 - i * 0.12), T(K['so2']) + 0.3 + i * (T(K['called']) - T(K['so2'])) / 7)
place(sfx, pop(0.2, 1100, 500), T(K['yellow4']) - 0.1); place(sfx, kaching(0.2), T(K['company']))
# 6 street: ding on "spot", putt of the cab, roller swish + pop on the rival's repaint
place(sfx, ding(88, 0.11), T(K['spot'])); putt(T(K['riders']), 1.8, 0.05); place(sfx, slide(0.07, True), T(K['rivals'])); place(sfx, pop(0.16, 900, 450), T(K['color2']))
# 7 1967: ding, a stamp thud on "law", a short whistle + trombone on "fake"
place(sfx, ding(76, 0.11), T(K['n1967'])); place(sfx, thwack(0.25, True), T(K['law'])); place(sfx, whistle(0.35, False, 0.12), T(K['fake']) - 0.05); place(sfx, tromb(0.08), T(K['stood']))
# 8 ending: horn, rising arpeggio on "miss"
place(sfx, klaxon(0.06), T(K['so5']) + 0.6)
for i, m in enumerate([72, 76, 79, 84, 88]): place(sfx, ding(m, 0.11), T(K['miss']) + i * 0.08)
# ---------- quiet airy groove: F - G - Am - Dm, 108 bpm, plucks + glock + soft kick (no noise) ----------
BPM = 110; beat = 60 / BPM; bar = 4 * beat
PROG = [(38, [62, 65, 69]), (34, [62, 65, 70]), (36, [64, 67, 72]), (41, [65, 69, 72])]
MEL = [74, None, 77, 81, 79, None, 77, None, 74, 72, 74, None, 77, None, 76, None]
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

# ---------- balance: voice leads, SFX under it, music quiet ----------
lv = integrated(voice); sfx *= dbg(-6.0); mus *= dbg(lv - 17 - integrated(mus))  # SFX gain fixed so the sparse bus stays quieter than before
# light ducking of the music under speech
vs = np.abs(voice[0]); from scipy.ndimage import uniform_filter1d; e = uniform_filter1d(vs, ns(0.15)); duck = 1 - 0.35 * np.clip(e / (e.max() * 0.25), 0, 1)
mix = voice + sfx + mus * duck[None, :]
mix = master(mix, integrated); mix = fades(mix, 0.003, 0.25)
write_wav('final_mix.wav', mix); print('LUFS', round(integrated(mix), 2), 'peak', round(float(np.abs(mix).max()), 3), 'voice-rel music', round(integrated(mus) - lv, 1))

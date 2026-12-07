# Airplane-window short: trimmed voice (lead, full level) + quiet upbeat pluck/glock groove + SFX on cuts and actions, -14 LUFS.
import json, re, numpy as np
from dsp import SR, ns, rng, lp, hp, bp, colored, place, pan, fades, dbg, integrated, write_wav, read_wav, modal, curve
from instruments import pluck, glock, brush, m2f
from limiter import master
r = rng(31); FPS = 30; DUR = 1172 / FPS; N = ns(DUR)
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

K = dict(tiny=w('tiny'), hole=w('hole'), meet=w('meet'), tom=w('tom'), y1950=w('1950s'), first=w('first'), jets=w('jets'), back=w('back'), blowing=w('blowing'), massive=w('massive'),
         tom2=w('tom', 380), outer=w('outer'), stress=w('stress'), feet=w('feet'), so=w('so'), drilled=w('drilled'), bleed=w('bleed'), hole2=w('hole', 600), middle=w('middle'), now=w('now'),
         between=w('between'), carry=w('carry'), inner=w('inner'), safe=w('safe'), even=w('even'), cracks=w('cracks'), that=w('that', 930), holds=w('holds'), together=w('together'),
         that2=w('that', 1000), defect=w('defect'), its=w('its', 1050), sucked=w('sucked'), cruising=w('cruising'))
cuts = [K['tiny'] - 14, K['meet'], K['y1950'] + 24, K['first'] + 6, K['back'], K['massive'] - 8, K['tom2'], K['stress'] - 14, K['so'], K['bleed'] - 4, K['now'], K['between'], K['carry'] - 4, K['even'], K['that'], K['that2'], K['its'], K['cruising'] - 10]
whips = [K['meet'], K['back'], K['tom2'], K['now'], K['even'], K['cruising'] - 10, K['massive'] - 8, K['so'] + 60 * 0]
for c in cuts:
    if c in whips: place(sfx, whoosh(0.42, 0.55), T(c) - 0.22)
    else: place(sfx, pan(pop(0.22, 700, 300), 0.1), T(c))
place(sfx, pan(pop(0.35), 0.2), 0.02); place(sfx, ding(88, 0.18), 0.05)                       # hook: ring pops on
place(sfx, pan(ding(91, 0.25), 0.3), T(K['hole']))                                              # star on the hole
place(sfx, pan(pop(0.3, 1100, 500), -0.2), T(K['tom'] + 2))                                      # Tom's wave
place(sfx, ding(84, 0.22), T(K['jets'])); place(sfx, ding(91, 0.15), T(K['jets']) + 0.08)
place(sfx, boom(0.9), T(K['blowing']))                                                            # window blows out
place(sfx, wind(T(K['tom2'] - K['massive'] + 8) + 0.3, 0.45), T(K['massive'] - 8))               # cabin decompression wind
place(sfx, creak(T(K['feet'] - K['stress']) + 0.3, 0.35), T(K['stress']))                        # the rig under load
place(sfx, pan(ding(76, 0.2), 0.3), T(K['feet']))
place(sfx, pan(drill(T(K['hole2'] + 6 - K['drilled'] + 6), 0.32), 0.15), T(K['drilled'] - 6))
place(sfx, ding(93, 0.3), T(K['hole2'] + 2)); place(sfx, pop(0.25, 900, 400), T(K['hole2'] + 8))
for i in range(int((K['carry'] + 60 - K['now']) / 7)):                                           # air bubbles
    place(sfx, pan(blip(0.06 + 0.04 * r.random()), r.uniform(-0.4, 0.6)), T(K['now'] + 8 + i * 7 + r.integers(0, 4)))
place(sfx, creak(1.2, 0.18), T(K['carry'] - 4))
for k, m in enumerate([79, 84, 88]): place(sfx, ding(m, 0.2), T(K['safe']) + k * 0.07)             # inner pane safe
place(sfx, crack(0.75), T(K['cracks']))
for k, m in enumerate([76, 81, 84]): place(sfx, ding(m, 0.16), T(K['together']) + k * 0.07)
place(sfx, pan(pop(0.3), 0.2), T(K['defect'] - 2)); place(sfx, ding(91, 0.2), T(K['defect'] + 4))
place(sfx, slide(0.22, True), T(K['sucked'] - 2)); place(sfx, slide(0.18, False), T(K['sucked'] + 8))
for k, m in enumerate([72, 76, 79, 84]): place(sfx, ding(m, 0.14), T(K['cruising'] - 10) + 0.3 + k * 0.09)

# ---------- quiet upbeat groove: C - G - Am - F, 112 bpm, swung plucks + glock + brushes + soft kick ----------
BPM = 112; beat = 60 / BPM; bar = 4 * beat
PROG = [(36, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]
MEL = [76, 74, 72, 74, 76, 79, 76, None, 74, 72, 71, 72, 74, None, 72, None]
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

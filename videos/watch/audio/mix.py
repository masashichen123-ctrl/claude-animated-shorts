# Watch short: punchy mechanical SFX locked to the escapement + a quiet chiptune loop, mastered to -14 LUFS.
import json, numpy as np
from dsp import SR, ns, rng, lp, hp, bp, colored, place, pan, fades, dbg, integrated, write_wav, modal, curve
from limiter import master
r = rng(88); TL = json.load(open('../out/timeline.json')); FPS = 30; DUR = TL['NF'] / FPS; N = ns(DUR)
T = lambda f: f / FPS
sfx = np.zeros((2, N)); mus = np.zeros((2, N))
env = lambda n, tau: np.exp(-np.arange(n) / SR / tau)

# ---------- escapement sounds ----------
def tick(g=1.0, p=0.0):  # real speed: crisp steel click
    d = 0.06; n = ns(d); y = modal(d, [(3150, 1.0, 0.012), (5200, 0.7, 0.008), (7900, 0.45, 0.005), (1850, 0.4, 0.015)], r)
    y += hp(r.standard_normal(n), 2500) * env(n, 0.002) * 1.2; return pan(y * g, p)
def clunk(g=1.0, p=0.0):  # slow motion: heavy, punchy metal hit
    d = 0.6; n = ns(d); y = modal(d, [(520, 1.0, 0.12), (830, 0.8, 0.09), (1310, 0.6, 0.07), (2050, 0.45, 0.05), (3400, 0.3, 0.03)], r, glide=-0.06, glide_tau=0.05)
    y += lp(r.standard_normal(n), 900) * env(n, 0.01) * 1.6 + np.sin(2 * np.pi * 85 * np.arange(n) / SR) * env(n, 0.07) * 1.4
    y += hp(r.standard_normal(n), 3000) * env(n, 0.003) * 1.4
    return pan(np.tanh(y * 1.4) * g, p)
def unlock(g=0.5):  # stone slipping off the tooth
    d = 0.12; n = ns(d); y = modal(d, [(1900, 1.0, 0.02), (2900, 0.6, 0.015)], r) + bp(r.standard_normal(n), 2000, 6000) * env(n, 0.01) * 0.8; return y * g
def sizzle(g=0.25):  # impact glints
    d = 0.25; n = ns(d); x = bp(r.standard_normal(n), 6000, 12000) * env(n, 0.07); x *= (r.random(n) < 0.08) * 3 + 0.3; return x * g
for b in TL['beats']:
    t, sp, side = T(b['f']), b['sp'], (0.25 if b['h'] % 2 else -0.25)
    if sp > 2.0: place(sfx, tick(0.18, side), t)                      # time-lapse: ticks blur into a buzz
    elif sp > 0.6: place(sfx, tick(0.85, side), t)
    else:
        place(sfx, clunk(1.0, side * 1.6), t); place(sfx, pan(sizzle(0.3), side), t + 0.01)
        if b['un'] >= 0: place(sfx, pan(unlock(0.55), side), T(b['un']))
# ---------- balance swish (slow motion): air noise following the rim speed on screen ----------
vel = np.abs(np.array(TL['vel'])); spd = np.array(TL['speed'])
fr = np.arange(N) / SR * FPS; v = np.interp(fr, np.arange(len(vel)), vel); s = np.interp(fr, np.arange(len(spd)), spd)
amt = np.clip(v / 12.0, 0, 1) ** 1.3 * (s < 0.5)
air = bp(colored(N, r, 0.5), 500, 3500) * amt * 0.5; sfx += np.stack([air * 0.9, air * 1.1])
# ---------- time-lapse whirr + low gear rumble ----------
wh = (s > 1.5) * np.clip((s - 1.5) / 10, 0, 1); rum = lp(r.standard_normal(N), 180) * wh * 0.6 + bp(r.standard_normal(N), 900, 2400) * wh * 0.12
sfx += np.stack([rum, rum])
# ---------- speed ramps: tape-stop down / spin-up sweeps ----------
SK = TL['SK']
def sweep(t0, d, up, g=0.5):
    n = ns(d); k = np.linspace(0, 1, n); f = (120 + 900 * k ** 1.5) if up else (1000 - 880 * k ** 0.7); ph = 2 * np.pi * np.cumsum(f) / SR
    y = (np.sin(ph) + 0.5 * np.sign(np.sin(ph * 2))) * np.sin(np.pi * k) ** 0.7 * 0.5 + bp(r.standard_normal(n), 400, 5000) * np.sin(np.pi * k) * 0.5
    place(sfx, y * g, t0)
for (a, sa), (b2, sb) in zip(SK[:-1], SK[1:]):
    if abs(np.log(sb / sa)) > 0.5: sweep(T(a), T(b2 - a) + 0.15, sb > sa, 0.45)
# ---------- UI: pixel blips on captions/steps, title stinger, end fanfare ----------
def sq(f, d, g=0.3, duty=0.5):
    n = ns(d); t = np.arange(n) / SR; y = np.where((t * f) % 1 < duty, 1.0, -1.0) * env(n, d / 3) * np.minimum(1, np.arange(n) / 80); return y * g
for a in TL['caps']: place(sfx, sq(1320, 0.05, 0.22), T(a)); place(sfx, sq(1760, 0.07, 0.22), T(a) + 0.05)
for a in TL['steps']: place(sfx, sq(660, 0.06, 0.2, 0.25), T(a)); place(sfx, sq(990, 0.08, 0.2, 0.25), T(a) + 0.06)
for k, m in enumerate([57, 64, 69, 72, 76]): place(sfx, sq(440 * 2 ** ((m - 69) / 12), 0.12, 0.2, 0.25), T(TL['title']) + k * 0.07)
for k, m in enumerate([60, 64, 67, 72, 76, 79, 84]): place(sfx, sq(440 * 2 ** ((m - 69) / 12), 0.16, 0.22, 0.25), T(TL['end']) + k * 0.06)
place(sfx, clunk(1.0), T(TL['end']))
# ---------- quiet chiptune loop (A minor, 120 bpm) ----------
BPM = 120; beat = 60 / BPM; bar = 4 * beat
PROG = [(45, [57, 60, 64]), (41, [57, 60, 65]), (43, [55, 59, 62]), (40, [56, 59, 64])]
def tri(f, d, g):
    n = ns(d); t = np.arange(n) / SR; y = 2 * np.abs(2 * ((t * f) % 1) - 1) - 1; return y * np.minimum(1, np.arange(n) / 100) * np.exp(-t / (d * 0.8)) * g
for b in range(int(DUR / bar) + 1):
    t0 = b * bar; bass, ch = PROG[b % 4]
    for k in range(8): place(mus, tri(440 * 2 ** ((bass - 69) / 12), beat * 0.45, 0.5), t0 + k * beat / 2)
    for k in range(16): m = ch[k % 3] + (12 if (k // 3) % 2 else 0); place(mus, pan(sq(440 * 2 ** ((m - 69) / 12), beat / 4 * 0.9, 0.12, 0.125), 0.2), t0 + k * beat / 4)
    for k in range(8): n = ns(0.04); place(mus, hp(r.standard_normal(n), 7000) * env(n, 0.012) * (0.25 if k % 2 else 0.12), t0 + k * beat / 2)
mus *= curve(N, [(0, 0.0), (0.4, 1.0), (DUR - 1.5, 1.0), (DUR, 0.0)])[None, :]
sfx *= dbg(-15 - integrated(sfx)); mus *= dbg(-27 - integrated(mus))
mix = master(sfx + mus, integrated); mix = fades(mix, 0.005, 0.3)
write_wav('final_mix.wav', mix); print('LUFS', round(integrated(mix), 2), 'peak', round(float(np.abs(mix).max()), 3))

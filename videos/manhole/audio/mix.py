# Manhole short: voice (one constant gain, never ducked or limited) + quiet original groove + short effects.
# Needs numpy + scipy. Run:  python3 videos/manhole/audio/mix.py   -> final_mix.wav (48 kHz stereo, 1282 frames) + a self-check.
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../taxi/audio'))
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from scipy.signal import resample_poly
from dsp import (SR, TAU, ns, tt, dbg, rng, lp, hp, bp, reson, colored, modal, phase, ramp, fades, pan, st, place, curve,
                 make_ir, convolve_st, kfilt, integrated, true_peak, read_wav, write_wav)
from instruments import pluck, m2f

# ------------------------------------------------------------------ CUES: nudge timings here, nothing else needs touching
# frame = when the sound's HIT happens (30 fps, whole video). gain = dB against the voice's loud syllables (0 = as loud as the voice).
# pan: -1 left .. 1 right.
CUES = [
    # frame, sound,           gain, pan
    (40,   'question_pop',   -9.0,  0.10),   # "?" pops out
    (183,  'turn_square',    -7.0,  0.00),   # lid turns square
    (225,  'strip',         -11.0, -0.10),   # measuring strip, corner to corner
    (283,  'strip_short',   -11.0,  0.10),   # measuring strip, along the side
    (320,  'scrape',        -11.0,  0.10),   # lid turned on the road
    (338,  'scrape',        -10.0,  0.05),   # ... dragged
    (352,  'tip',            -9.0,  0.00),   # tipped up on its edge
    (384,  'fall_whistle',  -15.0,  0.00),   # starts falling (lasts 23 frames: keep it 23-24 before the clang)
    (407,  'clang',          -3.0,  0.00),   # square lid slams down
    (407,  'heavy_thud',     -2.5,  0.00),
    (422,  'landing',        -8.0, -0.10),   # keels over flat
    (535,  'strip',         -15.0,  0.00),   # strip across the round lid
    (608,  'iron_tap',      -11.0, -0.20),   # round lid catches on the ring
    (622,  'iron_tap',      -12.0,  0.20),
    (636,  'iron_tap',      -15.0, -0.10),
    (645,  'iron_tap',       -9.0,  0.10),
    (651,  'hop',           -13.0,  0.00),   # hero jumps
    (660,  'landing',        -6.0,  0.00),
    (675,  'landing',       -10.0,  0.00),   # stamps once more
      # lands on the lid
    (726,  'scrape',        -13.0, -0.10),   # lid heaved up on its edge
    (756,  'roll_tick',     -12.0, -0.05),
    (768,  'roll_tick',     -13.0,  0.10),
    (780,  'roll_tick',     -14.0,  0.25),
    (792,  'roll_tick',     -15.0,  0.40),
    (804,  'roll_tick',     -17.0,  0.50),
    (856,  'surprise',      -11.0,  0.00),   # triangle!
    (966,  'trickle',       -12.0, -0.30),   # water runs the way it points
    (984,  'trickle',       -13.0,  0.00),
    (1001, 'trickle',       -14.0,  0.30),
    (1033, 'squeak_up',     -15.0,  0.05),   # stuck in the small hole
    (1051, 'squeak_down',   -13.0, -0.05),
    (1070, 'squeak_up',     -13.0,  0.05),
    (1128, 'set_down',       -9.0,  0.00),   # round lid goes in
    (1213, 'wobble',        -12.0,  0.00),   # lid wobbles 37 frames and settles
    (1271, 'bonk',          -11.0,  0.10),   # pebble on the helmet
]
MUSIC_BELOW_VOICE = 17.0   # LU, before ducking
MUSIC_DUCK_DB = 4.0        # extra dip of the music while words are spoken
FX_DUCK_DB = 3.0           # effects dip a little under words too
VOICE_GAIN_DB = -0.1       # constant; only there because the raw voice peaks at -0.996 dBTP
CEILING_DB = -1.07         # true peak; only music and effects ever give way to respect it

FPS, FRAMES = 30, 1282
N = FRAMES * SR // FPS
T = lambda f: f / FPS

# ------------------------------------------------------------------ effects (all synthesized, all short, all start and end at zero)
def ex(n, tau): return np.exp(-np.arange(n) / SR / tau)
def iron(d, f, r, ring=1.0, hard=0.5):
    """struck iron plate: inharmonic, dull (well damped highs)"""
    m = [(f * a, g, ring * tau) for a, g, tau in
         [(1, 1, .30), (1.52, .8, .24), (2.03, .55, .2), (2.71, .6, .15), (3.46, .42, .11), (4.6, .35, .07), (6.1, .25, .045), (8.3, .16, .03)]]
    y = modal(d, m, r); n = len(y)
    return y + bp(r.standard_normal(n), 900, 5000) * ex(n, 0.004) * 2 * hard
def body(d, f0, f1, tau, r, dirt=0.4):
    n = ns(d); t = np.arange(n) / SR
    return np.sin(phase(f1 + (f0 - f1) * np.exp(-t / 0.03))) * ex(n, tau) + lp(r.standard_normal(n), 600) * ex(n, tau * .5) * dirt
def add(*parts):
    """(offset seconds, gain, mono) -> one mono sound"""
    y = np.zeros(max(ns(o) + len(x) for o, g, x in parts))
    for o, g, x in parts: y[ns(o):ns(o) + len(x)] += g * x
    return y

def question_pop(r):
    n = ns(.13); t = np.arange(n) / SR
    return np.sin(phase(420 + 620 * (1 - np.exp(-t / .025)))) * ex(n, .035) + bp(r.standard_normal(n), 800, 3000) * ex(n, .004) * .6
def turn_square(r):   # stony quarter turn that locks with a clunk
    n = ns(.12); k = np.linspace(0, 1, n)
    return add((0, .35, bp(colored(n, r, .5), 250, 1500) * k ** 1.5 * (1 - k) ** .3), (.11, 1, iron(.3, 235, r, .4, .5)), (.11, 1.3, body(.25, 170, 80, .06, r)))
def _strip(d, clicks, r):   # tape sliding out: soft ratchet, then a small stop
    parts = [(i * d / clicks, .9 + .5 * i / clicks, bp(r.standard_normal(ns(.02)), 1300 + 60 * i, 4200) * ex(ns(.02), .0035)) for i in range(clicks)]
    return add(*parts, (d, .3, modal(.09, [(900, 1, .014), (1730, .5, .009)], r)))
def strip(r): return _strip(.42, 14, r)
def strip_short(r): return _strip(.28, 9, r)
def scrape(r):
    n = ns(.27); k = np.linspace(0, 1, n); g = colored(n, r, .4)
    y = bp(g, 280, 1700) + .6 * reson(g, 640, 9) + .4 * reson(g, 1130, 11)
    grit = .55 + .45 * lp(r.standard_normal(n), 60) / .05 * .5
    return y * np.clip(grit, .15, 1.3) * np.sin(np.pi * k ** .7) ** 1.3
def tip(r): return add((0, 1, iron(.32, 262, r, .45, .4)), (0, .8, body(.2, 150, 85, .05, r)))
def fall_whistle(r):
    d = 23 / FPS; n = ns(d); k = np.linspace(0, 1, n)
    f = 1500 * (520 / 1500) ** (k ** 1.25)
    y = np.sin(phase(f * (1 + .006 * np.sin(TAU * 6 * k * d)))) + reson(r.standard_normal(n), 1000, 2) * .12
    return y * np.minimum(1, k / .12) * np.minimum(1, (1 - k) / .08) * (.6 + .4 * k)
def clang(r): return add((0, 1, iron(.8, 176, r, .62, 1.0)), (.004, .5, iron(.6, 247, r, .5, .3)), (.17, .22, iron(.4, 205, r, .5, .3)), (.27, .1, iron(.3, 215, r, .4, .2)))
def heavy_thud(r): return add((0, 1, body(.4, 125, 48, .085, r, .8)), (0, .5, body(.3, 220, 95, .05, r, .5)))
def iron_tap(r): return iron(.2, 330 * r.uniform(.95, 1.06), r, .3, .25)
def hop(r):
    n = ns(.2); k = np.linspace(0, 1, n); return np.sin(phase(230 + 330 * k ** 1.3)) * np.sin(np.pi * k ** .6) ** 1.2
def landing(r): return add((0, 1.2, body(.3, 170, 75, .07, r, .7)), (0, .5, iron(.35, 285, r, .45, .3)))
def roll_tick(r): return add((0, .8, iron(.14, 300 * r.uniform(.97, 1.03), r, .22, .4)), (0, .6, body(.12, 160, 110, .03, r)), (.085, .3, iron(.1, 345, r, .16, .3)))
def surprise(r):   # two plucked notes hopping up, "oh!"
    return add((0, .75, pluck(m2f(67), .8, r, .22, .5)), (.085, 1, pluck(m2f(74), .9, r, .35, .55)))
def trickle(r):
    parts = []
    for i in range(9):
        n = ns(.05); t = np.arange(n) / SR; f = r.uniform(480, 1250)
        parts.append((i * .036 + r.uniform(0, .014), r.uniform(.4, 1) * np.sin(np.pi * (i + 1) / 10), np.sin(phase(f * (1 + 7 * t))) * np.minimum(1, t / .003) * ex(n, .011)))
    return add(*parts)
def _squeak(f0, f1, r):   # rubbery stick-slip rub
    n = ns(.24); k = np.linspace(0, 1, n); ph = phase(f0 * (f1 / f0) ** k * (1 + .03 * np.sin(TAU * 21 * k * .24)))
    y = np.tanh(1.6 * (np.sin(ph) + .45 * np.sin(2 * ph) + .2 * np.sin(3 * ph)))
    return lp(y, 2200) * (.65 + .35 * np.sin(TAU * 34 * k * .24)) * np.sin(np.pi * k ** .8) ** .9
def squeak_up(r): return _squeak(430, 760, r)
def squeak_down(r): return _squeak(700, 420, r)
def set_down(r): return add((0, .8, iron(.45, 225, r, .6, .4)), (0, 1.2, body(.3, 140, 65, .07, r)), (.1, .22, iron(.25, 245, r, .35, .2)))
def wobble(r):   # rocking plate: knocks get closer and weaker, last one seats it
    parts, t, gap, i = [], 0., .25, 0
    while t < 1.15:
        parts.append((t, 1 - .5 * t / 1.15, iron(.16, (250, 282)[i % 2], r, .28, .25))); t += gap; gap = max(.05, gap * .85); i += 1
    return add(*parts, (1.23, .75, iron(.3, 215, r, .4, .3)), (1.23, .8, body(.2, 130, 70, .05, r)))
def bonk(r):   # hollow helmet "tok", tiny second bounce
    tok = lambda f: modal(.12, [(f, 1, .024), (f * 1.51, .5, .015), (f * 2.6, .25, .007)], r)
    return add((0, 1, tok(640)), (.12, .3, tok(760)))

# ------------------------------------------------------------------ original groove: bouncy plucks, soft kick / rim, marimba tune
def marimba(m, v, r):
    f = m2f(m); y = modal(.45, [(f, 1, .16), (f * 3.93, .22, .04), (f * 9.2, .05, .012)], r); return y * np.minimum(1, np.arange(len(y)) / 60) * v
def kick(v):
    n = ns(.2); t = np.arange(n) / SR; return np.sin(phase(52 + 80 * np.exp(-t / .025))) * ex(n, .07) * v
def rim(v, r): return modal(.05, [(820, 1, .009), (1450, .6, .006)], r) * v
def shaker(v, r):
    n = ns(.045); k = np.linspace(0, 1, n); return hp(r.standard_normal(n), 5000) * np.sin(np.pi * k ** .6) ** 2 * v
G, EM, C, D, AM, BM = (43, [62, 67, 71]), (40, [64, 67, 71]), (36, [64, 67, 72]), (38, [62, 66, 69]), (45, [64, 69, 72]), (47, [62, 66, 71])
BARS = [G, EM, C, D,  G, EM, 'drop', G,  C, D, G, EM,  C, D,  EM, BM, C, D,  G, G]      # 20 bars of 4 = exactly the film
TUNE = {0: [71, 0, 74, 71, 0, 67, 69, 0], 1: [71, 0, 67, 0, 64, 0, 67, 0], 2: [72, 0, 76, 72, 0, 67, 72, 0], 3: [74, 0, 69, 0, 66, 69, 0, 0],
        4: [71, 74, 0, 79, 0, 74, 71, 0], 5: [67, 0, 71, 0, 67, 64, 0, 0], 7: [74, 0, 0, 71, 74, 0, 79, 0], 8: [76, 0, 72, 76, 0, 79, 0, 76],
        9: [74, 0, 78, 74, 0, 69, 0, 0], 10: [71, 0, 74, 0, 79, 0, 74, 71], 11: [67, 0, 71, 67, 0, 64, 0, 0], 12: [72, 0, 76, 0, 79, 76, 0, 72],
        13: [74, 0, 69, 74, 0, 78, 0, 0], 14: [79, 0, 76, 0, 71, 0, 76, 0], 15: [78, 0, 74, 0, 71, 0, 0, 0], 16: [76, 0, 72, 0, 67, 0, 72, 0],
        17: [69, 0, 74, 0, 78, 0, 81, 0], 18: [79, 0, 74, 71, 0, 74, 79, 0]}
def music():
    r = rng(904); m = np.zeros((2, N)); bar = N / SR / len(BARS); q = bar / 4
    for b, ch in enumerate(BARS):
        t0 = b * bar
        if b == len(BARS) - 1:   # button ending: three steps and a last chord
            for i, nn in enumerate((43, 47, 50)): place(m, pluck(m2f(nn), .6, r, .3, .4), t0 + i * q / 2)
            for j, nn in enumerate((43, 62, 67, 71, 79)): place(m, pan(pluck(m2f(nn), .4 if j else .7, r, .95, .5), -.3 + .15 * j), t0 + 2 * q + .006 * j)
            place(m, kick(.5), t0 + 2 * q); break
        if ch == 'drop':         # nearly empty bar while the square lid falls and lands
            for i, nn in enumerate((48, 47, 45)): place(m, pluck(m2f(nn), .45, r, .3, .4), t0 + i * q / 2)
            continue
        root, tri = ch; walk = (root, root + 7, root + 12, root + 7)
        for k in range(4):
            place(m, pluck(m2f(walk[k]), .62 if k % 2 == 0 else .5, r, .42, .35), t0 + k * q)
            if k % 2 == 0: place(m, kick(.42), t0 + k * q)
            else: place(m, pan(rim(.12, r), .25), t0 + k * q)
            for j, nn in enumerate(tri): place(m, pan(pluck(m2f(nn), .2, r, .2, .5), -.35 + .1 * j), t0 + (k + .54) * q + .004 * j)
            for s, v in ((0, .02), (.54, .035)): place(m, pan(shaker(v, r), .4), t0 + (k + s) * q)
        for k, nn in enumerate(TUNE.get(b, [])):
            if nn: place(m, pan(marimba(nn, .27, r), .2), t0 + (k // 2 + (.54 if k % 2 else 0)) * q)
    return m

# ------------------------------------------------------------------ assembly
def loud(x, w=.05):
    """K-weighted running level (dB, 50 ms) of a stereo signal"""
    return 10 * np.log10(uniform_filter1d((kfilt(x) ** 2).sum(0), ns(w), mode='constant') + 1e-12)

def build():
    v, sr = read_wav(os.path.join(HERE, '../voice/voice.wav')); assert sr == SR
    voice = np.zeros((2, N)); n = min(N, v.shape[1]); voice[:, :n] = st(v)[:, :n] * dbg(VOICE_GAIN_DB)
    voice = fades(voice, 0, .006)
    vl = loud(voice); ref = np.percentile(vl[::480], 90)
    speak = uniform_filter1d(np.clip((vl - (ref - 24)) / 14, 0, 1), ns(.06))           # 0 silent .. 1 talking, 30 ms ahead

    fx = np.zeros((2, N)); ir = make_ir(.55, 5, pre=.006, hf=1.4)
    for i, (frame, name, gain, p) in enumerate(CUES):
        y = fades(hp(globals()[name](rng(300 + i)), 35), .0012, .02)
        y = np.concatenate([y, np.zeros(ns(.6))]); s = pan(y, p)
        s = s + convolve_st(y, ir) * dbg(-10 if name in ('clang', 'heavy_thud') else -17); s = fades(s, 0, .15)
        place(fx, s * dbg(ref + gain - loud(np.pad(s, ((0, 0), (ns(.1), ns(.1))))).max()), T(frame))
    fx *= dbg(-FX_DUCK_DB * speak)[None]

    mus = music(); mus = lp(hp(mus, 45), 9000)
    slow = uniform_filter1d(speak, ns(.25))
    mus *= dbg(integrated(voice) - MUSIC_BELOW_VOICE - integrated(mus)) * dbg(-MUSIC_DUCK_DB * slow)[None]
    hit = curve(N, [(0, 1), (T(401), 1), (T(406), .5), (T(423), .5), (T(443), 1), (N / SR, 1)]); mus *= hit[None]
    bed = fades(fx + mus, .003, .12)

    # peak safety that never touches the voice: where voice + bed would pass the ceiling, only the bed dips (3 ms ramps)
    up = lambda x: resample_poly(x, 4, 1, axis=-1)
    V, B = up(voice), up(bed); c = dbg(CEILING_DB); g = np.ones(N)
    over = np.abs(V + B) > c
    need = np.where(over, np.clip((c - np.abs(V)) / np.maximum(np.abs(B), 1e-9), 0, 1), 1).min(0).reshape(N, 4).min(1)
    w = ns(.003); g = uniform_filter1d(minimum_filter1d(need, 2 * w + 1), w)
    return voice, fx * g, mus * g, voice + bed * g, g

def check(voice, fx, mus, mix, g):
    print(f'LUFS {integrated(mix):.2f} (voice alone {integrated(voice):.2f}), true peak {true_peak(mix):.2f} dB, samples {mix.shape[1]} = {mix.shape[1] / SR:.4f} s, '
          f'music {integrated(mus) - integrated(voice):+.1f} LU vs voice, deepest bed dip {20 * np.log10(g.min() + 1e-9):.1f} dB')
    words = json.load(open(os.path.join(HERE, '../voice/captions.json'))); bands = [(250, 700), (700, 1800), (1800, 5000)]
    e = lambda x, lo, hi: (bp(x, lo, hi) ** 2).sum(0)
    talk = np.repeat(loud(voice, .03)[::240], 240)[:N]; talk = talk > np.percentile(talk, 90) - 20      # only where the word is really sounding
    V, F, M = ([e(x, *b) for b in bands] for x in (voice, fx, mus)); rows = []
    for w in words:
        a, b = ns(w['s']), min(N, ns(w['e']))
        sv = [x[a:b][talk[a:b]].sum() for x in V]; sf = [x[a:b][talk[a:b]].sum() for x in F]; sm = [x[a:b][talk[a:b]].sum() for x in M]
        db = lambda p, q: 10 * np.log10((p + 1e-9) / (q + 1e-9))
        rows.append((db(sum(sv), sum(sf)), w['w'], round(w['s'] * FPS), [round(float(db(p, q))) for p, q in zip(sv, sf)], db(sum(sv), sum(sm))))
    print('words least clear of the effects (voice minus effects, dB; then low/mid/high band):')
    for x in sorted(rows, key=lambda x: x[0])[:10]: print(f'  {x[0]:5.1f}  {x[1]:10s} frame {x[2]:4d}  {x[3]}')
    print(f'lowest voice-over-music in any word: {min(x[4] for x in rows):.1f} dB')
    print(f'first/last sample {np.abs(mix[:, 0]).max():.5f} {np.abs(mix[:, -1]).max():.5f}')

if __name__ == '__main__':
    parts = build(); out = os.path.join(HERE, 'final_mix.wav'); write_wav(out, parts[3]); check(*parts)

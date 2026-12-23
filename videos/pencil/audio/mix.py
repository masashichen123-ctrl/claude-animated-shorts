# Pencil short: voice (one constant gain, never ducked or limited) + quiet original groove + short effects.
# Needs numpy + scipy. Run:  python3 videos/pencil/audio/mix.py   -> final_mix.wav (48 kHz stereo, 1251 frames) + a self-check.
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../taxi/audio'))
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from scipy.signal import resample_poly
from dsp import (SR, TAU, ns, tt, dbg, rng, lp, hp, bp, reson, colored, modal, phase, ramp, fades, pan, st, place, curve,
                 make_ir, convolve_st, kfilt, integrated, true_peak, read_wav, write_wav)
from instruments import pluck, vibes, brass, brush, m2f

# ------------------------------------------------------------------ CUES: nudge timings here, nothing else needs touching
# frame = when the sound's HIT happens (30 fps, whole video; for swishes and scrapes: when it starts).
# gain = dB against the voice's loud syllables (0 = as loud as the voice). pan: -1 left .. 1 right.
CUES = [
    # frame, sound,           gain, pan
    (36,   'question_pop',   -9.0,  0.10),   # "?" pops out above the kid
    (148,  'brush_slap',    -10.0, -0.15),   # red paint slapped on
    (160,  'brush_slap',    -10.0,  0.15),
    (176,  'wood_scrape',   -12.0,  0.10),   # customer scrapes the paint off (two strokes)
    (185,  'wood_scrape',   -12.0,  0.00),
    (196,  'small_crack',   -10.0,  0.05),   # ugly wood splits
    (285,  'cloth_whoosh',  -11.0,  0.00),   # cloth whipped off the stand
    (299,  'crowd_ooh',     -17.0,  0.00),   # crowd gasps (0.6 s)
    (333,  'dip_bloop',      -9.0,  0.00),   # end goes into the gold
    (367,  'gold_shimmer',  -15.0,  0.10),   # comes out gold
    (425,  'sparkle',       -14.0, -0.10),   # diamond glints
    (451,  'brush_swish',   -13.0,  0.00),   # yellow stroke, lasts 18 frames
    (535,  'soft_gong',     -12.0,  0.00),   # throne room
    (595,  'pick_chink',    -12.0,  0.15),   # graphite lump heaved up
    (636,  'grumpy_thud',   -16.0,  0.15),   # lump lands on the cart
    (701,  'ta_da',         -15.0,  0.00),   # the good stuff (second chord 5 frames later)
    (770,  'paint_stroke',  -12.0, -0.30),   # three rivals painting in rhythm
    (795,  'paint_stroke',  -12.0,  0.00),
    (820,  'paint_stroke',  -12.0,  0.30),
    (900,  'clatter',       -13.0, -0.20),   # pencils handed out
    (915,  'clatter',       -13.0,  0.20),
    (996,  'clatter',       -13.0,  0.25),   # green ones thrown back
    (1012, 'clatter',       -13.0, -0.10),
    (1030, 'clatter',       -14.0,  0.10),
    (1055, 'grumpy_thud',    -9.0,  0.00),   # "junk"
    (1084, 'clean_slice',   -12.0,  0.00),   # both pencils cut through
    (1105, 'surprise',      -14.0,  0.00),   # jaw drops
    (1235, 'pencil_snap',   -15.0, -0.10),   # tip breaks
    (1245, 'pencil_snap',    -9.0, -0.10),   # tip lands on the desk
]
# music steps back further here: (from frame, to frame, dB)
MUSIC_DIPS = [(1084, 1094, -5.0), (1240, 1251, -5.0)]
PLACE_DB = {'groove': 0.0, 'waltz': 4.0, 'china': 2.5, 'office': 0.0}      # evens out the four music colours
MUSIC_BELOW_VOICE = 17.0   # LU, before ducking
MUSIC_DUCK_DB = 4.0        # extra dip of the music while words are spoken
FX_DUCK_DB = 3.0           # effects dip a little under words too
VOICE_GAIN_DB = -0.1       # constant; only there because the raw voice peaks at -0.96 dBTP
CEILING_DB = -1.02         # true peak; only music and effects ever give way to respect it

FPS, FRAMES = 30, 1251
N = FRAMES * SR // FPS
T = lambda f: f / FPS

# ------------------------------------------------------------------ effects (all synthesized, all short, all start and end at zero)
def ex(n, tau): return np.exp(-np.arange(n) / SR / tau)
def soft(y, a=.002): return y * np.minimum(1, np.arange(len(y)) / SR / a)      # rounds off the very first samples
def body(d, f0, f1, tau, r, dirt=0.4):
    n = ns(d); t = np.arange(n) / SR
    return np.sin(phase(f1 + (f0 - f1) * np.exp(-t / 0.03))) * ex(n, tau) + lp(r.standard_normal(n), 600) * ex(n, tau * .5) * dirt
def add(*parts):
    """(offset seconds, gain, mono) -> one mono sound"""
    y = np.zeros(max(ns(o) + len(x) for o, g, x in parts))
    for o, g, x in parts: y[ns(o):ns(o) + len(x)] += g * x
    return y
def wood(f, r, d=.09):   # small dry stick
    return modal(d, [(f, 1, .013), (f * 2.62, .55, .008), (f * 4.9, .25, .004)], r) + bp(r.standard_normal(ns(d)), 1500, 6000) * ex(ns(d), .002) * .5
def sweep(d, f0, f1, r, q=1.1, peak=.45):
    """breath of air whose colour glides from f0 to f1 (crossfaded bands, so no zipper noise)"""
    n = ns(d); k = np.linspace(0, 1, n); g = colored(n, r, .3); y = np.zeros(n); M = 7
    for i in range(M): y += reson(g, f0 * (f1 / f0) ** (i / (M - 1)), q) * np.clip(1 - np.abs(k * (M - 1) - i), 0, 1)
    return y * np.where(k < peak, np.sin(np.pi / 2 * k / peak) ** 2, np.cos(np.pi / 2 * (k - peak) / (1 - peak)) ** 2)

def question_pop(r):
    n = ns(.13); t = np.arange(n) / SR
    return np.sin(phase(420 + 620 * (1 - np.exp(-t / .025)))) * ex(n, .035) + bp(r.standard_normal(n), 800, 3000) * ex(n, .004) * .6
def brush_slap(r):   # wet smack, then bristles dragging a little
    n = ns(.07); return add((0, 1, soft(bp(r.standard_normal(n), 500, 2600) * ex(n, .012))), (0, .9, body(.12, 260, 130, .025, r)), (.03, .8, sweep(.15, 2400, 1300, r, peak=.25)))
def wood_scrape(r):
    n = ns(.21); k = np.linspace(0, 1, n); g = colored(n, r, .3)
    y = bp(g, 700, 3200) + .7 * reson(g, 1250, 8); y *= .7 + .3 * np.sin(TAU * 70 * k * .21) * np.sin(TAU * 11 * k * .21)
    return y * np.sin(np.pi * k ** .7) ** 1.3
def small_crack(r): return add(*[(o, g, wood(f, r)) for o, g, f in ((0, .5, 900), (.018, 1, 620), (.031, .6, 1150), (.055, .35, 780))], (.018, .5, body(.1, 220, 140, .02, r)))
def cloth_whoosh(r): return add((0, 1, sweep(.34, 450, 2100, r, .9, .55)), (.2, .5, sweep(.12, 1500, 700, r, .8, .2)))
def crowd_ooh(r):   # nine synthetic voices singing "ooh", up and down again
    d = .62; n = ns(d); k = np.linspace(0, 1, n); t = k * d; y = np.zeros(n)
    for i, m in enumerate((50, 53, 57, 60, 62, 65, 67, 69, 74)):
        lag = r.uniform(0, .05); u = np.clip((t - lag) / (d - .06), 0, 1)
        f = m2f(m + r.uniform(-.25, .25)) * 2 ** ((2.6 * np.sin(np.pi * u ** .8) - 1) / 12) * (1 + .006 * np.sin(TAU * r.uniform(4.5, 6) * t + r.uniform(0, TAU)))
        ph = phase(f); v = np.zeros(n)
        for h in range(1, 13):
            fh = h * m2f(m); a = np.exp(-((fh - 330) / 170) ** 2) + .55 * np.exp(-((fh - 820) / 220) ** 2) + .05 * np.exp(-((fh - 2300) / 400) ** 2)
            v += a * np.sin(h * ph + r.uniform(0, TAU))
        y += v * np.sin(np.pi * u ** .65) ** 1.4
    return y
def dip_bloop(r):   # thick liquid: a low bubble, then two small ones
    def bub(f, d, up):
        n = ns(d); t = np.arange(n) / SR; return soft(np.sin(phase(f * (1 + up * t / d))) * ex(n, d / 4), .006)
    return add((0, 1, bub(210, .2, 1.3)), (.12, .5, bub(420, .1, .8)), (.2, .35, bub(560, .08, .8)))
def _glints(notes, step, r, tau=.16):
    out = []
    for i, m in enumerate(notes):
        f = m2f(m); out.append((i * step, .55 + .45 * np.sin(np.pi * (i + 1) / (len(notes) + 1)), soft(modal(.5, [(f, 1, tau), (f * 2.01, .25, tau * .5)], r), .003)))
    return add(*out)
def gold_shimmer(r): return _glints((79, 83, 86, 88, 91, 95), .042, r)
def sparkle(r): return _glints((96, 91, 98, 103), .055, r, .11)
def brush_swish(r): return add((0, 1, sweep(18 / FPS, 900, 3000, r, .8, .6)), (.05, .35, sweep(.45, 2200, 3800, r, .8, .5)))
def soft_gong(r):   # felt mallet on a small gong, damped after about a second
    y = modal(1.1, [(147, 1, .5), (221, .6, .42), (297, .7, .36), (396, .4, .28), (523, .3, .2), (689, .16, .13)], r, glide=-.02, glide_tau=.09)
    return soft(y, .012) + np.pad(lp(r.standard_normal(ns(.08)), 350) * ex(ns(.08), .02) * 1.2, (0, len(y) - ns(.08)))
def pick_chink(r): return add((0, .8, soft(modal(.18, [(1980, 1, .035), (3110, .6, .025), (4720, .3, .015)], r), .0008)), (0, .8, body(.12, 300, 170, .02, r, .8)), (.075, .3, wood(1400, r)), (.12, .18, wood(1800, r)))
def ta_da(r):   # two bright brass chords, short - long
    ch = lambda ms, d, v: sum(brass(m2f(m), d, v, r, 'stab', rel=.09) for m in ms)
    return add((0, .7, ch((62, 66, 69), .09, .6)), (5 / FPS, 1, ch((62, 67, 71, 74, 79), .38, .7)), (5 / FPS, 1.2, _glints((91, 95, 98), .05, r)))
def paint_stroke(r): return add((0, 1, sweep(.13, 1000, 2600, r, .9, .4)), (.17, .75, sweep(.12, 2400, 1100, r, .9, .4)))
def clatter(r):   # handful of pencils: quick dry ticks that thin out
    t, parts = 0., []
    for i in range(9):
        parts.append((t, r.uniform(.45, 1) * (1 - i * .08), wood(r.uniform(850, 1900), r))); t += r.uniform(.014, .032) * (1 + i * .12)
    return add(*parts)
def grumpy_thud(r):   # box slammed, plus a low "hmpf"
    return add((0, 1.2, body(.3, 150, 62, .07, r, .8)), (0, .4, wood(420, r)), (.05, .16, brass(m2f(41), .13, .6, r, 'tuba', fall=-3)))
def clean_slice(r):   # knife: thin swish into one neat tock
    n = ns(.16); k = np.linspace(0, 1, n)
    return add((0, .8, sweep(.11, 2600, 6000, r, 1.2, .8)), (.095, .8, wood(980, r)), (.095, .5, body(.09, 240, 150, .018, r)), (.09, .10, modal(.16, [(3300, 1, .04), (5150, .5, .025)], r) * np.minimum(1, k / .03)))
def surprise(r): return add((0, .75, pluck(m2f(67), .8, r, .22, .5)), (.085, 1, pluck(m2f(74), .9, r, .35, .55)))
def pencil_snap(r): return add((0, 1, wood(1250, r)), (.006, .7, wood(1900, r)), (.075, .22, wood(2300, r, .05)), (.12, .12, wood(2500, r, .05)))      # tiny; tip bounces twice

# ------------------------------------------------------------------ original music: one tune idea, a new colour for each place
def marimba(m, v, r):
    f = m2f(m); y = modal(.45, [(f, 1, .16), (f * 3.93, .22, .04), (f * 9.2, .05, .012)], r); return y * np.minimum(1, np.arange(len(y)) / 60) * v
def kick(v):
    n = ns(.2); t = np.arange(n) / SR; return np.sin(phase(52 + 80 * np.exp(-t / .025))) * ex(n, .07) * v
def rim(v, r): return modal(.05, [(820, 1, .009), (1450, .6, .006)], r) * v
def shaker(v, r):
    n = ns(.045); k = np.linspace(0, 1, n); return hp(r.standard_normal(n), 5000) * np.sin(np.pi * k ** .6) ** 2 * v
def reed(m, d, v, r):   # musette accordion: two reeds a hair apart
    n = ns(d + .06); t = np.arange(n) / SR; y = np.zeros(n)
    for c in (-7, 7):
        ph = phase(np.full(n, m2f(m + c / 100))); y += sum(np.sin(h * ph + r.uniform(0, TAU)) / h ** 1.25 for h in range(1, 9))
    return y * np.minimum(1, t / .02) * np.minimum(1, (d + .06 - t) / .06) * v * .5
def zither(m, v, r, bend=0.):   # long plucked string, optional little slide up into the note
    n = ns(.8); t = np.arange(n) / SR; ph = phase(m2f(m) * 2 ** (-bend * np.exp(-t / .05) / 12))
    return soft(sum(np.sin(h * ph + r.uniform(0, TAU)) / h ** 1.3 * np.exp(-t * (2.6 + 1.5 * h)) for h in range(1, 10)) * v, .002) * np.minimum(1, (.8 - t) / .08)

G, EM, C, D, AM = (43, [62, 67, 71]), (40, [64, 67, 71]), (36, [64, 67, 72]), (38, [62, 66, 69]), (45, [64, 69, 72])
# (first frame, last frame, beats, style, chords, tune). Beats fill the section exactly, so every place starts on a downbeat.
# tunes: groove / office = eighths, waltz / china = beats and halves; 0 = rest
SECTIONS = [
    (0,    212,  16, 'groove', [G, EM, C, D],
     [71, 0, 74, 71, 0, 67, 69, 0,  71, 0, 67, 0, 64, 0, 67, 0,  72, 0, 76, 72, 0, 67, 72, 0,  74, 0, 69, 0, 66, 69, 74, 0]),
    (212,  489,  21, 'waltz',  [G, G, C, C, D, D, G],
     [74, 0, 79, 0, 78, 79,  83, 0, 0, 0, 79, 0,  84, 0, 83, 0, 79, 0,  76, 0, 0, 0, 79, 0,  78, 0, 81, 0, 79, 78,  74, 0, 0, 0, 78, 0,  79, 0, 83, 0, 0, 0]),
    (489,  720,  16, 'china',  [G, EM, G, D],
     [0, 0, 74, 76, 79, 0, 0, 0,  83, 0, 81, 79, 76, 0, 74, 0,  71, 0, 74, 0, 76, 79, 0, 0,  81, 0, 79, 0, 0, 0, 0, 0]),
    (720,  846,  10, 'groove', [C, D, G],
     [76, 76, 0, 79, 76, 0, 72, 0,  74, 74, 0, 78, 74, 0, 69, 0,  71, 0, 67, 0]),
    (846,  1122, 20, 'office', [C, AM, D, G, EM],
     [0, 76, 0, 79, 0, 0, 74, 76,  72, 0, 0, 76, 0, 72, 69, 0,  0, 74, 0, 78, 0, 81, 0, 78,  79, 0, 74, 0, 71, 0, 0, 0,  0, 67, 0, 71, 0, 0, 0, 0]),
    (1122, 1239,  8, 'groove', [EM, D],
     [71, 0, 67, 0, 64, 0, 67, 0,  69, 0, 74, 0, 78, 0, 0, 0]),
]
def music():
    r = rng(1889); m = np.zeros((2, N)); lev = 1.
    P = lambda y, t, p=0.: place(m, pan(y, p) * lev, t)
    for f0, f1, beats, style, chords, tune in SECTIONS:
        lev = dbg(PLACE_DB[style]); t0 = T(f0); q = T(f1 - f0) / beats; per = 3 if style == 'waltz' else 4; swing = {'groove': .54, 'office': .64}.get(style, .5)
        for k in range(beats):
            t = t0 + k * q; (root, tri), b = chords[k // per], k % per
            if style == 'groove':
                P(pluck(m2f((root, root + 7, root + 12, root + 7)[b]), .5 if b % 2 else .62, r, .42, .35), t)
                if b % 2 == 0: P(kick(.42), t)
                else: P(rim(.12, r), t, .25)
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .2, r, .2, .5), t + swing * q + .004 * j, -.35 + .1 * j)
                for s, v in ((0, .02), (swing, .035)): P(shaker(v, r), t + s * q, .4)
            elif style == 'waltz':      # oom-pah-pah
                if b == 0: P(pluck(m2f(root + (7 if (k // 3) % 2 else 0)), .62, r, .5, .35), t); P(kick(.32), t)
                else:
                    for j, nn in enumerate(tri): P(reed(nn, .13, .035, r), t, -.3 + .1 * j)
                    P(brush(.09, r, .12), t, .3)
            elif style == 'china':      # airy: open fifths, wood blocks
                if b in (0, 2): P(zither(root + (12 if b else 0) + (12 if root < 40 else 0), .3, r), t, -.15); P(zither(root + 19 if b else root + 7, .12, r), t + .5 * q, -.3)
                if b == 0: P(kick(.26), t)
                P(modal(.06, [((980, 1240)[b % 2], 1, .011), ((2450, 3100)[b % 2], .3, .006)], r) * (.05, .09)[b % 2], t, .35)
            else:                       # office: walking bass, brushes, vibraphone comps
                third = 4 if chords[k // per] not in (EM, AM) else 3
                P(pluck(m2f(root + (0, third, 7, 9 if third == 4 else 10)[b]), .58, r, .4, .25), t)
                P(brush(.10 if b % 2 else .05, r, .14), t, .3); P(brush(.05, r, .07), t + swing * q, .3)
                if b in (1, 3):
                    for j, nn in enumerate(tri): P(vibes(m2f(nn), .10, r, .5, damp=.16), t + (swing * q if b == 3 else 0), -.3 + .1 * j)
        for i, nn in enumerate(tune):
            if not nn: continue
            t = t0 + (i // 2 + (swing if i % 2 else 0)) * q
            if style == 'waltz':
                d = next((j for j in range(1, 4) if i + j >= len(tune) or tune[i + j]), 4) * q / 2
                P(reed(nn, d * .85, .10, r), t, .15)
            elif style == 'china': P(zither(nn, .34, r, 1.0 if i % 8 == 0 else 0.), t, .2)
            elif style == 'office': P(vibes(m2f(nn), .30, r, .7, damp=.34), t, .2)
            else: P(marimba(nn, .27, r), t, .2)
    lev = 1.
    for j, nn in enumerate((43, 62, 67, 71)): P(pluck(m2f(nn), .36 if j else .55, r, .42, .45), T(1239) + .006 * j, -.3 + .2 * j)      # last chord on "is"
    P(kick(.4), T(1239))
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

    fx = np.zeros((2, N)); ir = make_ir(.5, 5, pre=.006, hf=1.4)
    for i, (frame, name, gain, p) in enumerate(CUES):
        y = fades(hp(globals()[name](rng(300 + i)), 35), .0012, .02)
        y = np.concatenate([y, np.zeros(ns(.6))]); s = pan(y, p)
        s = s + convolve_st(y, ir) * dbg(-11 if name in ('soft_gong', 'ta_da', 'crowd_ooh') else -18); s = fades(s, 0, .15)
        place(fx, s * dbg(ref + gain - loud(np.pad(s, ((0, 0), (ns(.1), ns(.1))))).max()), T(frame))
    fx *= dbg(-FX_DUCK_DB * speak)[None]

    mus = music(); mus = lp(hp(mus, 45), 9000)
    slow = uniform_filter1d(speak, ns(.25))
    mus *= dbg(integrated(voice) - MUSIC_BELOW_VOICE - integrated(mus)) * dbg(-MUSIC_DUCK_DB * slow)[None]
    for a, b, g in MUSIC_DIPS: mus *= curve(N, [(T(a) - .12, 1), (T(a), dbg(g)), (T(b), dbg(g)), (T(b) + .35, 1)])[None]
    bed = fades(fx + mus, .003, .05)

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
    jump = lambda x: np.abs(np.diff(hp(x, 9000), axis=1)).max(0)
    for nm, x in (('music', mus), ('effects', fx)):      # a click = a sudden jump far above its own surroundings
        j = jump(x); k = int(j.argmax()); print(f'biggest high-frequency step in {nm}: {j[k]:.4f} at frame {k / SR * FPS:.1f}')
    print(f'first/last sample {np.abs(mix[:, 0]).max():.5f} {np.abs(mix[:, -1]).max():.5f}')

if __name__ == '__main__':
    parts = build(); out = os.path.join(HERE, 'final_mix.wav'); write_wav(out, parts[3]); check(*parts)

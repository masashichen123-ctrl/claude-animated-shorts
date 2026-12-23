# Donut short: voice (one constant gain, always on top) + quiet original sea-shanty bounce + short effects.
# Needs numpy + scipy. Run:  python3 videos/donut/audio/mix.py   -> final_mix.wav (48 kHz stereo, 1209 frames) + a self-check.
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../taxi/audio'))
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from scipy.signal import resample_poly
from dsp import (SR, TAU, ns, dbg, rng, lp, hp, bp, reson, colored, modal, phase, fades, pan, st, place, curve,
                 make_ir, convolve_st, kfilt, integrated, true_peak, read_wav, write_wav)
from instruments import pluck, vibes, brush, m2f

# ------------------------------------------------------------------ CUES: nudge timings here, nothing else needs touching
# frame = when the sound STARTS (30 fps, whole video); hits sound at once, swishes and waves swell for a few frames.
# gain = dB against the voice's loud syllables (0 = as loud as the voice). pan: -1 left .. 1 right.
CUES = [
    # frame, sound,          gain, pan
    (7,    'question_pop', -13.0,  0.10),   # "?" above the kid
    (85,   'plop',         -13.0,  0.10),   # first ball lands on the plate
    (104,  'ladle_clink',  -13.0, -0.10),   # ladle smacks the fat, a ball hops out
    (115,  'plop',         -11.0, -0.10),   # ball splashes back, sailor ducks
    (166,  'bubble_pops',  -11.0, -0.10),   # hot fat (pause before "fried")
    (179,  'bubble_pops',  -13.0,  0.10),   # boils over on "hot fat"
    (226,  'crust_tap',    -11.0,  0.00),   # crispy outside
    (243,  'wet_split',    -10.0,  0.00),   # cut half turned to camera, raw middle
    (317,  'bite',         -10.0,  0.05),   # sailor bites
    (347,  'gulp',          -7.0,  0.05),   # swallows
    (386,  'belly_clank',   -8.0,  0.05),   # clanks like he swallowed a rock
    (500,  'table_slam',    -8.0,  0.00),   # "enough"
    (533,  'lid_pop',      -10.0,  0.10),   # lid off the pepper box
    (590,  'punch',         -8.0,  0.00),   # lid punched through the dough
    (612,  'plug_pop',     -10.0,  0.05),   # lid lifts out with the plug
    (687,  'plop',         -10.0,  0.00),   # ring donut in the fat
    (716,  'bubble_pops',  -11.0, -0.15),   # bubbles around the outside ...
    (749,  'bubble_pops',  -11.0,  0.15),   # ... and through the hole
    (843,  'wave_splash',  -13.0, -0.30),   # storm set, first wave
    (876,  'deck_skid',    -13.0,  0.00),   # Hanson skids
    (899,  'thunder_thud', -10.0,  0.15),   # lightning flash
    (908,  'thunder_thud', -14.0, -0.20),   # answer, further away
    (922,  'wheel_thunk',   -8.0,  0.05),   # donut jammed onto the spoke
    (1014, 'wood_grab',    -10.0,  0.00),   # both hands on the wheel
    (1044, 'set_whisk',    -11.0,  0.00),   # storm set pulled apart
    (1099, 'tin_tap',      -15.0,  0.10),   # old Gregory holds up the lid
    (1142, 'finger_pop',   -11.0,  0.00),   # finger through the hole
    (1190, 'teeth_clack',  -11.0,  0.00),   # bites thin air
    (1205, 'button',        -9.0,  0.00),   # small comic button (must end by frame 1209)
]
# music steps back further here: (from frame, to frame, dB)
MUSIC_DIPS = [(385, 391, -5.0), (1189, 1192, -4.0), (1204, 1209, -6.0)]
MUSIC_BELOW_VOICE = 17.0   # LU, before ducking
MUSIC_DUCK_DB = 4.0        # extra dip of the music while words are spoken
FX_DUCK_DB = 3.0           # effects dip a little under words too
VOICE_GAIN_DB = 0.8        # constant for the whole voice; the raw voice is 0.8 dB quieter than the pencil one
VOICE_CEILING_DB = -1.1    # only its few highest peaks (milliseconds, under 1 dB) are rounded off to make room for that
CEILING_DB = -1.02         # true peak of the mix; here only music and effects give way

FPS, FRAMES = 30, 1209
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
def tin(f, r, tau=.022, d=.14):   # thin sheet metal, damped by the hand holding it
    return soft(modal(d, [(f, 1, tau), (f * 1.58, .7, tau * .8), (f * 2.41, .5, tau * .6), (f * 3.77, .25, tau * .4)], r), .0008)
def sweep(d, f0, f1, r, q=1.1, peak=.45):
    """breath of air whose colour glides from f0 to f1 (crossfaded bands, so no zipper noise)"""
    n = ns(d); k = np.linspace(0, 1, n); g = colored(n, r, .3); y = np.zeros(n); M = 7
    for i in range(M): y += reson(g, f0 * (f1 / f0) ** (i / (M - 1)), q) * np.clip(1 - np.abs(k * (M - 1) - i), 0, 1)
    return y * np.where(k < peak, np.sin(np.pi / 2 * k / peak) ** 2, np.cos(np.pi / 2 * (k - peak) / (1 - peak)) ** 2)
def bub(f, d, up):   # one bubble: a short rising blip
    n = ns(d); t = np.arange(n) / SR; return soft(np.sin(phase(f * (1 + up * t / d))) * ex(n, d / 4), .005)
def snap(lo, hi, tau, r, d=.08): return soft(bp(r.standard_normal(ns(d)), lo, hi) * ex(ns(d), tau))

def question_pop(r):
    n = ns(.13); t = np.arange(n) / SR
    return np.sin(phase(420 + 620 * (1 - np.exp(-t / .025)))) * ex(n, .035) + bp(r.standard_normal(n), 800, 3000) * ex(n, .004) * .6
def ladle_clink(r): return add((0, 1, tin(1240, r, .035, .2)), (.07, .4, tin(1420, r, .025)))
def bubble_pops(r):   # five fat bubbles, uneven like boiling oil
    t, parts = 0., []
    for i in range(5):
        parts.append((t, r.uniform(.6, 1), bub(r.uniform(330, 760), r.uniform(.05, .085), r.uniform(.7, 1.3)))); t += r.uniform(.035, .075)
    return add(*parts)
def crust_tap(r): return add(*[(o, g, snap(1200, 5200, .004, r, .03)) for o, g in ((0, 1), (.014, .6), (.031, .8), (.05, .4))], (0, .5, wood(720, r)))
def wet_split(r): return add((0, 1, sweep(.11, 1900, 600, r, 1.2, .25)), (.05, .8, bub(260, .1, .8)), (.10, .4, bub(420, .07, .7)))
def bite(r): return add((0, .8, body(.1, 230, 130, .02, r)), *[(o, g, snap(900, 4500, .006, r, .04)) for o, g in ((0, 1), (.02, .7), (.045, .8), (.075, .4))])
def gulp(r):   # throat: pitch drops, then hops up
    n = ns(.1); t = np.arange(n) / SR
    return add((0, .8, soft(np.sin(phase(330 - 1700 * t)) * np.sin(np.pi * t / .1) ** .8, .006)), (.095, 1, bub(190, .13, 1.6)))
def belly_clank(r): return add((0, .8, tin(560, r, .05, .28)), (0, .8, body(.2, 190, 95, .045, r)), (.0, .4, wood(880, r)), (.115, .3, tin(610, r, .03)))
def table_slam(r): return add((0, 1.2, body(.26, 170, 70, .055, r, .9)), (0, .6, wood(410, r)), (.05, .2, wood(1150, r)), (.085, .14, tin(1700, r, .015)))      # cup jumps
def lid_pop(r): return add((0, .5, tin(1500, r, .014)), (.012, 1, bub(480, .08, 1.1)), (.09, .25, tin(1720, r, .016)))
def punch(r): return add((0, 1.2, body(.2, 210, 80, .04, r, .8)), (0, .4, snap(500, 2400, .012, r)), (.03, .3, tin(1150, r, .015)), (.075, .4, bub(300, .07, .8)))
def plug_pop(r): return add((0, 1, bub(360, .1, 1.7)), (.0, .3, snap(700, 2600, .005, r)), (.075, .2, tin(1500, r, .015)))
def plop(r): return add((0, 1, bub(220, .17, 1.3)), (0, .3, snap(500, 2200, .012, r)), (.11, .45, bub(430, .09, .8)), (.18, .3, bub(590, .07, .8)))
def wave_splash(r): return add((0, 1, sweep(.42, 420, 1500, r, .7, .45)), (.17, .5, sweep(.34, 2200, 900, r, .7, .2)), *[(.3 + .06 * i, .12, bub(700 + 130 * i, .05, .6)) for i in range(3)])
def thunder_thud(r):   # one soft low thud with a short tumble, no long rumble
    n = ns(.6); g = lp(colored(n, r, 1.2), 260); e = ex(n, .11) + .45 * np.exp(-((np.arange(n) / SR - .2) / .06) ** 2)
    return soft(g * e, .012) + np.pad(body(.3, 110, 52, .08, r, .6), (0, n - ns(.3))) * .9
def deck_skid(r):
    n = ns(.2); k = np.linspace(0, 1, n); g = colored(n, r, .3)
    y = bp(g, 500, 2400) + .6 * reson(g, 900, 6); y *= .7 + .3 * np.sin(TAU * 55 * k * .2)
    return y * np.sin(np.pi * k ** .6) ** 1.3
def wheel_thunk(r): return add((0, .5, snap(500, 1800, .012, r)), (.02, 1.1, body(.18, 230, 105, .04, r, .6)), (.02, .8, wood(520, r)), (.12, .2, wood(640, r)))
def wood_grab(r): return add((0, .9, wood(560, r)), (0, .6, body(.1, 220, 140, .022, r)), (.055, .8, wood(660, r)))
def set_whisk(r): return add((0, 1, sweep(.24, 600, 2300, r, .9, .6)), (.2, .9, wood(480, r)), (.25, .5, wood(700, r)), (.31, .3, wood(590, r)))
def tin_tap(r): return add((0, 1, tin(1350, r, .02)), (.09, .6, tin(1350, r, .02)))
def finger_pop(r): return bub(520, .09, 1.2)
def teeth_clack(r): return add((0, 1, wood(1350, r)), (0, .3, wood(2100, r, .05)))
def button(r):   # "b-dmp": woodblock, then a rubbery low pluck, all over in 0.12 s
    n = ns(.085); t = np.arange(n) / SR
    return add((0, .5, wood(900, r, .04)), (.033, 1, soft((np.sin(phase(150 + 130 * np.exp(-t / .02))) + .35 * np.sin(phase(300 + 260 * np.exp(-t / .02)))) * ex(n, .026))))

# ------------------------------------------------------------------ original music: a 6/8 shanty bounce, a new colour for each place
def marimba(m, v, r):
    f = m2f(m); y = modal(.45, [(f, 1, .16), (f * 3.93, .22, .04), (f * 9.2, .05, .012)], r); return y * np.minimum(1, np.arange(len(y)) / 60) * v
def kick(v):
    n = ns(.2); t = np.arange(n) / SR; return np.sin(phase(52 + 80 * np.exp(-t / .025))) * ex(n, .07) * v
def reed(m, d, v, r):   # concertina: two reeds a hair apart
    n = ns(d + .06); t = np.arange(n) / SR; y = np.zeros(n)
    for c in (-5, 5):
        ph = phase(np.full(n, m2f(m + c / 100))); y += sum(np.sin(h * ph + r.uniform(0, TAU)) / h ** 1.3 for h in range(1, 9))
    return y * np.minimum(1, t / .018) * np.minimum(1, (d + .06 - t) / .06) * v * .5

G, EM, C, D, AM = (43, [59, 62, 67]), (40, [59, 64, 67]), (36, [60, 64, 67]), (38, [57, 62, 66]), (45, [60, 64, 69])
# (first frame, last frame, style, one chord per beat, tune). The beats fill the section exactly, so every place starts on a beat.
# tune: three eighths per beat, 0 = let the note before ring on
SECTIONS = [
    (0,    50,   'shop',   [G, G, D], [67, 71, 74, 79, 0, 74, 78, 0, 74]),
    (50,   400,  'shanty', [G, G, C, G, D, D, G, G, EM, EM, C, C, G, D, G, G, AM, AM, D, D, G],
     [71, 0, 74, 74, 0, 71, 72, 0, 76, 74, 0, 0,  69, 0, 72, 74, 72, 69, 71, 0, 67, 67, 0, 0,
      71, 0, 76, 79, 0, 76, 76, 0, 72, 72, 74, 76,  74, 0, 71, 69, 0, 66, 67, 0, 0, 0, 0, 62,
      64, 0, 69, 72, 0, 71, 69, 0, 66, 62, 0, 0,  67, 0, 0]),
    (400,  690,  'plucky', [G, G, G, G, C, C, D, D, EM, EM, C, C, AM, AM, D, D, G, D],
     [67, 0, 71, 74, 0, 71, 67, 0, 71, 74, 0, 0,  76, 0, 72, 67, 0, 72, 74, 0, 69, 66, 0, 0,
      71, 0, 67, 64, 0, 67, 72, 0, 76, 79, 0, 0,  76, 0, 72, 69, 0, 72, 74, 0, 78, 81, 0, 78,  79, 0, 0, 78, 0, 74]),
    (690,  835,  'shanty', [C, C, G, G, AM, D, G, G, D],
     [76, 0, 79, 84, 0, 79, 83, 0, 79, 74, 0, 0,  76, 0, 72, 74, 0, 78, 79, 0, 83, 79, 0, 0,  78, 0, 74]),
    (835,  1047, 'storm',  [EM, EM, EM, EM, C, C, D, D, EM, EM, C, D, EM],
     [64, 0, 67, 71, 0, 67, 64, 0, 67, 71, 0, 0,  72, 0, 71, 67, 0, 64, 66, 0, 69, 74, 0, 0,
      76, 0, 71, 79, 0, 76, 72, 0, 76, 74, 0, 78,  76, 0, 0]),
    (1047, 1123, 'fireside', [G, C, AM, D], [74, 0, 71, 72, 0, 67, 69, 0, 72, 66, 0, 0]),
    (1123, 1199, 'shop',   [G, EM, C, D], [71, 0, 74, 79, 0, 76, 76, 0, 72, 74, 0, 78]),
]
def music():
    r = rng(1847); m = np.zeros((2, N))
    P = lambda y, t, p=0.: place(m, pan(y, p), t)
    for f0, f1, style, chords, tune in SECTIONS:
        q = T(f1 - f0) / len(chords); e = q / 3; assert len(tune) == 3 * len(chords)
        for k, (root, tri) in enumerate(chords):
            t = T(f0) + k * q; odd = k % 2
            bass = root + (7 if odd and chords[k - 1][0] == root else 0)
            P(pluck(m2f(bass if bass > 38 else bass + 12), .6 if not odd else .5, r, .42, .35), t)
            if style == 'fireside':
                for j, nn in enumerate(tri): P(vibes(m2f(nn), .10, r, .6, damp=.3), t + 2 * e, -.3 + .1 * j)
                continue
            P(kick(.42 if not odd else .3), t)                                   # foot stomp ...
            if odd: P(brush(.10, r, .12), t, .3)                                  # ... and clap
            if style == 'storm': P(kick(.2), t + 2 * e)
            for j, nn in enumerate(tri):                                          # the "-ty" of the bounce
                if style in ('shanty', 'storm'): P(reed(nn, .09, .032, r), t + 2 * e, -.3 + .1 * j)
                else: P(pluck(m2f(nn), .2, r, .2, .5), t + 2 * e + .004 * j, -.35 + .1 * j)
        for i, nn in enumerate(tune):
            if not nn: continue
            t = T(f0) + i * e; d = next((j for j in range(1, 4) if i + j >= len(tune) or tune[i + j]), 4) * e
            if style in ('shanty', 'storm'): P(reed(nn, d * .8, .10, r), t, .15)
            if style in ('shop', 'plucky'): P(marimba(nn, .28, r), t, .2)
            if style == 'fireside': P(vibes(m2f(nn), .28, r, .8, damp=.45), t, .2)
    for j, nn in enumerate((43, 62, 67, 71)): P(pluck(m2f(nn), .36 if j else .55, r, .3, .45), T(1199) + .006 * j, -.3 + .2 * j)      # last chord on "there"
    P(kick(.4), T(1199))
    return m

# ------------------------------------------------------------------ assembly
def loud(x, w=.05):
    """K-weighted running level (dB, 50 ms) of a stereo signal"""
    return 10 * np.log10(uniform_filter1d((kfilt(x) ** 2).sum(0), ns(w), mode='constant') + 1e-12)
up4 = lambda x: resample_poly(x, 4, 1, axis=-1)
def smooth_min(need, sec):
    """gain curve that reaches every requested dip in time, with ramps instead of steps"""
    w = ns(sec); return uniform_filter1d(minimum_filter1d(need, 2 * w + 1), w)

def build():
    v, sr = read_wav(os.path.join(HERE, '../voice/voice.wav')); assert sr == SR
    voice = np.zeros((2, N)); n = min(N, v.shape[1]); voice[:, :n] = st(v)[:, :n] * dbg(VOICE_GAIN_DB)
    pk = np.abs(up4(voice)).max(0).reshape(N, 4).max(1)
    vg = smooth_min(np.minimum(1, dbg(VOICE_CEILING_DB) / np.maximum(pk, 1e-9)), .004)
    voice = fades(voice * vg, 0, .006)
    vl = loud(voice); ref = np.percentile(vl[::480], 90)
    speak = uniform_filter1d(np.clip((vl - (ref - 24)) / 14, 0, 1), ns(.06))           # 0 silent .. 1 talking, 30 ms ahead

    fx = np.zeros((2, N)); ir = make_ir(.5, 5, pre=.006, hf=1.4)
    for i, (frame, name, gain, p) in enumerate(CUES):
        y = fades(hp(globals()[name](rng(300 + i)), 35), .0012, .02)
        y = np.concatenate([y, np.zeros(ns(.6))]); s = pan(y, p)
        s = fades(s + convolve_st(y, ir) * dbg(-18), 0, .15)
        place(fx, s * dbg(ref + gain - loud(np.pad(s, ((0, 0), (ns(.1), ns(.1))))).max()), T(frame))
    fx *= dbg(-FX_DUCK_DB * speak)[None]

    mus = lp(hp(music(), 45), 9000)
    slow = uniform_filter1d(speak, ns(.25))
    mus *= dbg(integrated(voice) - MUSIC_BELOW_VOICE - integrated(mus)) * dbg(-MUSIC_DUCK_DB * slow)[None]
    for a, b, g in MUSIC_DIPS: mus *= curve(N, [(T(a) - .12, 1), (T(a), dbg(g)), (T(b), dbg(g)), (T(b) + .35, 1)])[None]
    bed = fades(np.stack([fx, mus]), .003, .03); fx, mus = bed; bed = fx + mus

    # peak safety: where voice + bed would pass the ceiling, only the bed dips (3 ms ramps)
    V, B = up4(voice), up4(bed); c = dbg(CEILING_DB)
    need = np.where(np.abs(V + B) > c, np.clip((c - np.abs(V)) / np.maximum(np.abs(B), 1e-9), 0, 1), 1).min(0).reshape(N, 4).min(1)
    g = smooth_min(need, .003)
    return voice, fx * g, mus * g, voice + bed * g, g, vg

def check(path, voice, fx, mus, mix, g, vg):
    out, sr = read_wav(path); tp = true_peak(out)      # measured on the written file
    print(f'LUFS {integrated(out):.2f} (voice alone {integrated(voice):.2f}), true peak {tp:.2f} dB, clipped samples {int((np.abs(out) >= .999).sum())}, '
          f'samples {out.shape[1]} = {out.shape[1] / sr:.4f} s = {out.shape[1] / sr * FPS:g} frames, {sr} Hz x{out.shape[0]}')
    print(f'music {integrated(mus) - integrated(voice):+.1f} LU vs voice, deepest bed dip {20 * np.log10(g.min() + 1e-9):.1f} dB; '
          f'voice peaks rounded by at most {-20 * np.log10(vg.min()):.2f} dB, touched {100 * (vg < .999).mean():.1f} % of the time')
    words = json.load(open(os.path.join(HERE, '../voice/words.json'))); bands = [(250, 700), (700, 1800), (1800, 5000)]
    e = lambda x, lo, hi: (bp(x, lo, hi) ** 2).sum(0)
    lv = loud(voice, .03); talk = lv > np.percentile(lv[::240], 90) - 20               # only where the word is really sounding
    V, F, M = ([e(x, *b) for b in bands] for x in (voice, fx, mus)); rows = []
    db = lambda p, q: 10 * np.log10((p + 1e-9) / (q + 1e-9))
    for w in words:
        a, b = ns(w['s']), min(N, ns(w['e'])); k = talk[a:b]
        sv, sf, sm = ([x[a:b][k].sum() for x in X] for X in (V, F, M))
        rows.append((db(sum(sv), sum(sf)), w['w'], round(w['s'] * FPS), [round(float(db(p, q))) for p, q in zip(sv, sf)], db(sum(sv), sum(sm))))
    print(f'voice over effects, all {len(rows)} words: lowest {min(x[0] for x in rows):.1f} dB; least clear (total; low/mid/high band):')
    for x in sorted(rows, key=lambda x: x[0])[:10]: print(f'  {x[0]:5.1f}  {x[1]:10s} frame {x[2]:4d}  {x[3]}')
    print('voice over music, lowest words:', ', '.join(f'{x[1]}@{x[2]} {x[4]:.1f} dB' for x in sorted(rows, key=lambda x: x[4])[:4]))
    lf, lm, ref = loud(fx), loud(mus), np.percentile(loud(voice)[::480], 90)
    print('each effect: frame, name, peak vs voice / vs music / vs voice at that moment (dB), length above -30 dB (s)')
    for f, name, *_ in CUES:
        a = ns(T(f)); s = slice(a, min(N, a + ns(.35))); k = a + int(lf[s].argmax()); y = globals()[name](rng(1)); lo = np.abs(y) > np.abs(y).max() * dbg(-30)
        print(f'  {f:4d} {name:13s} {lf[k] - ref:6.1f} {lf[k] - lm[k]:6.1f} {lf[k] - loud_at(voice, k):6.1f}  {np.nonzero(lo)[0][-1] / SR:.2f}')
    jump = lambda x: np.abs(np.diff(hp(x, 9000), axis=1)).max(0)
    for nm, x in (('music', mus), ('effects', fx)):      # a click = a sudden jump far above its own surroundings
        j = jump(x); k = int(j.argmax()); print(f'biggest high-frequency step in {nm}: {j[k]:.4f} at frame {k / SR * FPS:.1f}')
    print(f'first/last sample {np.abs(out[:, 0]).max():.5f} {np.abs(out[:, -1]).max():.5f}')
_vl = {}
def loud_at(x, k):
    if id(x) not in _vl: _vl[id(x)] = loud(x)
    return _vl[id(x)][k]

if __name__ == '__main__':
    parts = build(); out = os.path.join(HERE, 'final_mix.wav'); write_wav(out, parts[3]); check(out, *parts)

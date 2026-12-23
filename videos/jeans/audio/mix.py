# Jeans short: voice (one constant gain, always on top) + quiet original western trot + short effects.
# Needs numpy + scipy. Run:  python3 videos/jeans/audio/mix.py   -> final_mix.wav (48 kHz stereo, 1284 frames) + a self-check.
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
    # frame, sound,          gain, pan      (frames as reported from the finished pictures)
    (6,    'question_pop', -13.0,  0.10),   # "?" beside the teen
    (70,   'coin_drop',    -11.0,  0.10),   # coin goes into the tiny pocket
    (87,   'coin_bonk',     -9.0, -0.05),   # lands on the head
    (159,  'chain_clink',  -13.0,  0.10),   # gold watch shown
    (200,  'chain_clink',  -13.0, -0.10),   # on a chain
    (244,  'pocket_slide', -13.0, -0.05),   # watch into the big pocket
    (269,  'swing',        -13.0, -0.10),
    (275,  'pick_hit',     -12.0,  0.10),
    (325,  'crunch',        -7.0,  0.00),   # watch smashed
    (335,  'spring_boing', -10.0,  0.10),   # broken watch
    (407,  'pocket_slide', -10.0,  0.00),   # watch slides into the little pocket
    (425,  'snug_tap',     -11.0,  0.00),   # "snug"
    (451,  'pick_hit',     -13.0,  0.10),   # swings again, watch safe
    (469,  'pick_hit',     -12.0,  0.10),
    (518,  'cloth_rip',     -9.0,  0.00),   # pocket tears
    (588,  'rivet_rattle', -11.0, -0.10),   # bowl of rivets
    (650,  'rivet_tick',   -13.0,  0.00),   # rivet on the horse blanket
    (684,  'hammer_hit',    -9.0,  0.00),
    (697,  'hammer_hit',   -10.0,  0.05),
    (710,  'hammer_hit',    -9.0,  0.00),
    (722,  'hammer_hit',   -10.0,  0.00),
    (775,  'hand_clap',    -11.0,  0.00),   # handshake on the patent
    (842,  'rivet_tick',   -12.0,  0.10),   # the odd rivet
    (972,  'sizzle',       -13.0,  0.00),   # copper starts to heat
    (985,  'sizzle',       -11.0,  0.00),
    (1002, 'hop',           -9.0,  0.00),   # they leap, plates fly
    (1021, 'steam_puff',    -9.0,  0.15),   # into the bucket
    (1056, 'rivet_pop',    -10.0, -0.10),   # rivet pulled off
    (1101, 'swing',        -12.0,  0.05),   # bandana whipped away
    (1182, 'chain_clink',  -13.0, -0.05),   # old watch out of the box
    (1207, 'rivet_pop',    -11.0,  0.10),   # coin shoots out of the pocket
    (1217, 'pocket_slide', -10.0,  0.10),   # perfect fit
    (1230, 'snug_tap',     -11.0,  0.10),   # clicks in
    (1256, 'coin_bonk',     -9.0, -0.05),   # coin lands on the head
    (1276, 'button',        -9.0,  0.00),   # small comic button (must end by frame 1284)
]
# music steps back further here: (from frame, to frame, dB)
MUSIC_DIPS = [(324, 332, -5.0), (1275, 1284, -6.0)]
MUSIC_BELOW_VOICE = 17.0   # LU, before ducking
MUSIC_DUCK_DB = 4.0        # extra dip of the music while words are spoken
FX_DUCK_DB = 3.0           # effects dip a little under words too
VOICE_GAIN_DB = 0.8        # constant for the whole voice; the raw voice is 0.8 dB quieter than the pencil one
VOICE_CEILING_DB = -1.1    # only its few highest peaks (milliseconds, under 1 dB) are rounded off to make room for that
CEILING_DB = -1.02         # true peak of the mix; here only music and effects give way

FPS, FRAMES = 30, 1284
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
def coin(f, r, tau=.05, d=.24): return soft(modal(d, [(f, 1, tau), (f * 1.52, .6, tau * .8), (f * 2.71, .35, tau * .5)], r), .0008)
def coin_drop(r): return add((0, .5, sweep(.06, 900, 2400, r, 1.0, .5)), (.05, 1, coin(2150, r, .03)), (.12, .4, coin(2300, r, .02)))
def coin_bonk(r): return add((0, .9, wood(520, r)), (0, .8, body(.12, 260, 150, .025, r, .5)), (.02, .5, coin(1980, r, .06, .3)))
def chain_clink(r): return add(*[(o, g, coin(f, r, .018, .1)) for o, g, f in ((0, .7, 2500), (.045, 1, 2850), (.085, .5, 2650), (.14, .35, 3000))])
def swing(r): return sweep(.22, 380, 1500, r, .9, .65)
def pick_hit(r): return add((0, 1, tin(980, r, .03, .2)), (0, .9, body(.14, 220, 110, .03, r, .8)), (.03, .4, snap(900, 3800, .012, r)), (.075, .25, snap(700, 2600, .008, r)))
def crunch(r): return add((0, .9, body(.16, 200, 95, .035, r, .7)), *[(o, g, snap(1100, 5600, .006, r, .05)) for o, g in ((0, 1), (.022, .8), (.041, .9), (.07, .6), (.105, .4))], (.03, .4, coin(2700, r, .02)))
def spring_boing(r):   # small coil spring: wobbling pitch, gone in a third of a second
    n = ns(.32); t = np.arange(n) / SR; f = 420 * (1 + .28 * np.sin(TAU * 17 * t) * np.exp(-t / .12))
    return soft((np.sin(phase(f)) + .4 * np.sin(phase(f * 2.01))) * ex(n, .075), .003)
def pocket_slide(r): return add((0, .8, bp(sweep(.17, 700, 1700, r, .8, .7), 400, 3500)), (.155, .9, body(.09, 190, 120, .02, r, .5)))
def snug_tap(r): return add((0, 1, body(.1, 210, 130, .022, r, .7)), (.0, .25, snap(700, 2600, .006, r)), (.1, .6, body(.09, 230, 140, .02, r, .6)))
def cloth_rip(r):   # many tiny thread snaps, speeding up
    n = ns(.26); k = np.linspace(0, 1, n); g = bp(r.standard_normal(n), 900, 5200); p = phase(70 + 130 * k)
    return soft(g * (.25 + .75 * (np.sin(p) > .2)) * np.sin(np.pi * k ** 1.3) ** .8, .003) * .8
def rivet_rattle(r): return add(*[(i * .032 + r.uniform(0, .012), r.uniform(.4, 1), coin(r.uniform(1700, 2700), r, .014, .08)) for i in range(7)])
def hammer_hit(r): return add((0, 1, tin(1480, r, .035, .2)), (0, .8, body(.12, 240, 130, .025, r, .6)), (0, .4, wood(620, r)))
def hand_clap(r): return add((0, .9, snap(700, 2800, .010, r)), (0, .8, body(.1, 230, 150, .02, r, .6)), (.13, .4, body(.08, 210, 150, .018, r, .5)))
def rivet_tick(r): return coin(1850, r, .03, .16)
def sizzle(r):
    n = ns(.26); k = np.linspace(0, 1, n); g = bp(r.standard_normal(n), 2500, 7000); m = lp(r.standard_normal(n), 60); m = .55 + .45 * m / np.abs(m).max()
    return soft(g * m * np.sin(np.pi * k ** .7) ** 1.2, .01)
def hop(r): n = ns(.2); t = np.arange(n) / SR; return add((0, 1, soft(np.sin(phase(260 + 1900 * t)) * np.sin(np.pi * t / .2) ** .7, .006)), (0, .3, sweep(.16, 600, 1800, r, .9, .4)))
def steam_puff(r): return add((0, .9, bub(210, .16, 1.2)), (.02, .6, snap(500, 2200, .02, r)), (.06, 1, bp(sweep(.32, 3200, 1500, r, .7, .15), 900, 6500)))
def rivet_pop(r): return add((0, .8, bub(430, .08, 1.5)), (.0, .4, snap(900, 3200, .005, r)), (.07, .6, coin(2000, r, .03)), (.17, .3, coin(2060, r, .02)))
def button(r):   # "b-dmp": woodblock, then a rubbery low pluck, all over in 0.12 s
    n = ns(.085); t = np.arange(n) / SR
    return add((0, .5, wood(900, r, .04)), (.033, 1, soft((np.sin(phase(150 + 130 * np.exp(-t / .02))) + .35 * np.sin(phase(300 + 260 * np.exp(-t / .02)))) * ex(n, .026))))

# ------------------------------------------------------------------ original music: a loping 6/8 trot, a new colour for each place
def marimba(m, v, r):
    f = m2f(m); y = modal(.45, [(f, 1, .16), (f * 3.93, .22, .04), (f * 9.2, .05, .012)], r); return y * np.minimum(1, np.arange(len(y)) / 60) * v
def kick(v):
    n = ns(.2); t = np.arange(n) / SR; return np.sin(phase(52 + 80 * np.exp(-t / .025))) * ex(n, .07) * v
def reed(m, d, v, r):   # concertina: two reeds a hair apart
    n = ns(d + .06); t = np.arange(n) / SR; y = np.zeros(n)
    for c in (-5, 5):
        ph = phase(np.full(n, m2f(m + c / 100))); y += sum(np.sin(h * ph + r.uniform(0, TAU)) / h ** 1.3 for h in range(1, 9))
    return y * np.minimum(1, t / .018) * np.minimum(1, (d + .06 - t) / .06) * v * .5

D, G, A, BM, EM = (38, [57, 62, 66]), (43, [59, 62, 67]), (45, [57, 61, 64]), (47, [59, 62, 66]), (40, [59, 64, 67])
# (first frame, last frame, style, one chord per beat, tune). The beats fill the section exactly, so every place starts on a beat.
# tune: three eighths per beat, 0 = let the note before ring on
SECTIONS = [
    (0,    94,   'shop',   [D, D, G, G, A, A], [74, 0, 78, 81, 0, 78, 79, 0, 76, 74, 0, 71, 73, 0, 76, 81, 0, 0]),
    (94,   484,  'shanty', [D, D, G, D, D, D, A, A, D, D, G, D, G, A, D, D, BM, BM, G, G, EM, EM, A, A],
     [66, 0, 69, 74, 0, 69, 71, 0, 74, 69, 0, 0,  66, 0, 69, 74, 0, 78, 76, 0, 73, 69, 0, 0,
      74, 0, 78, 81, 0, 78, 79, 0, 76, 78, 0, 74,  71, 0, 74, 73, 0, 76, 74, 0, 0, 0, 0, 0,
      71, 0, 74, 78, 0, 74, 79, 0, 78, 74, 0, 71,  76, 0, 74, 71, 0, 67, 69, 0, 73, 76, 0, 0]),
    (484,  813,  'plucky', [D, D, A, A, D, D, G, G, EM, EM, A, A, D, D, BM, BM, G, A, D, A],
     [74, 0, 69, 66, 0, 69, 73, 0, 69, 64, 0, 0,  74, 76, 78, 81, 0, 78, 79, 0, 74, 71, 0, 0,
      71, 0, 76, 79, 0, 76, 73, 0, 76, 81, 0, 0,  78, 0, 74, 69, 0, 74, 71, 0, 74, 78, 0, 0,
      79, 0, 83, 81, 0, 76, 78, 0, 74, 76, 0, 73]),
    (813,  1072, 'storm',  [BM, BM, EM, EM, G, G, A, A, BM, BM, EM, A, D, D, A, A],
     [71, 0, 0, 66, 0, 71, 67, 0, 71, 76, 0, 0,  74, 0, 71, 67, 0, 71, 73, 0, 69, 64, 0, 0,
      71, 0, 74, 78, 0, 74, 79, 0, 76, 73, 0, 76,  74, 0, 0, 69, 0, 66, 69, 0, 73, 76, 0, 0]),
    (1072, 1262, 'shop',   [BM, BM, G, G, D, D, EM, EM, A, A, G, A],
     [71, 0, 74, 78, 0, 0, 79, 0, 74, 71, 0, 0,  78, 0, 74, 69, 0, 0, 76, 0, 79, 83, 0, 79,  81, 0, 76, 73, 0, 76, 79, 0, 83, 81, 0, 0]),
]
def music():
    r = rng(1873); m = np.zeros((2, N))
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
    for j, nn in enumerate((38, 62, 66, 74)): P(pluck(m2f(nn), .36 if j else .55, r, .3, .45), T(1262) + .006 * j, -.3 + .2 * j)      # last chord on "most"
    P(kick(.4), T(1262))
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

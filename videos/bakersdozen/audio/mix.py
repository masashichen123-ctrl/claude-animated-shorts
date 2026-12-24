# Baker's dozen short: voice (one constant gain, always on top) + quiet original lute-and-pipe tune + short effects.
# Needs numpy + scipy. Run:  python3 videos/bakersdozen/audio/mix.py   -> final_mix.wav (48 kHz stereo, 1176 frames) + a self-check.
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../taxi/audio'))
from scipy.ndimage import minimum_filter1d, uniform_filter1d
from scipy.signal import resample_poly
from dsp import (SR, TAU, ns, dbg, rng, lp, hp, bp, reson, colored, modal, phase, fades, pan, st, place, curve,
                 make_ir, convolve_st, kfilt, integrated, true_peak, read_wav, write_wav)
from instruments import pluck, brush, m2f

# ------------------------------------------------------------------ CUES: nudge timings here, nothing else needs touching
# frame = when the sound STARTS (30 fps, whole video); hits sound at once, puffs and slides swell for a frame or two.
# gain = dB against the voice's loud syllables (0 = as loud as the voice). pan: -1 left .. 1 right.
CUES = [
    # frame, sound,          gain, pan      (from the finished pictures)
    (33,   'donut_plop',    -10.0,  0.05),   # thirteenth donut lands on the pile
    (111,  'uh_oh',         -13.0, -0.20),   # he sees the shadow
    (172,  'scale_thump',   -10.0, -0.10),   # scales on the counter
    (193,  'tick_',         -16.0, -0.10),   # bailiff taps the pan
    (201,  'tick_',         -16.0, -0.10),
    (236,  'bread_pat',     -10.0,  0.10),   # honest loaf in the pan
    (260,  'soft_ding',     -14.0,  0.00),   # level
    (290,  'tick_',         -14.0,  0.10),   # tiny loaf
    (298,  'boing',         -11.0,  0.10),   # pan shoots up
    (315,  'tick_',         -13.0,  0.10),   # it drops back
    (337,  'gotcha',        -10.0,  0.00),   # everybody points
    (357,  'rope_yank',     -11.0,  0.00),   # rope pulled tight
    (400,  'whoosh_in',     -14.0,  0.05),   # necklace swings over
    (444,  'bread_pat',     -11.0,  0.00),   # necklace lands on his chest
    (472,  'sled_jerk',     -11.0,  0.00),   # off they go
    (503,  'cobble_bump',   -11.0,  0.00),
    (521,  'cobble_bump',   -11.0,  0.00),
    (538,  'cobble_bump',   -12.0, -0.10),
    (557,  'cobble_bump',   -12.0,  0.10),
    (596,  'board_slam',     -8.0,  0.00),   # pillory shuts
    (601,  'flutter',       -14.0,  0.10),   # pigeon sits down
    (610,  'egg_splat',      -9.0, -0.25),
    (643,  'whoosh_in',     -14.0,  0.15),   # dough slides into the oven
    (660,  'shrink',        -12.0,  0.00),   # it gets smaller
    (700,  'board_slam',    -14.0,  0.00),   # tray on the table
    (731,  'bread_pat',     -14.0,  0.00),   # picks up the big and the tiny loaf
    (755,  'bread_pat',     -14.0,  0.00),   # puts them back
    (822,  'idea_ding',     -12.0,  0.00),   # the trick
    (846,  'bread_pat',     -13.0,  0.00),   # number twelve
    (868,  'whoosh_in',     -14.0,  0.00),   # number thirteen flies
    (878,  'bread_pat',      -9.0,  0.05),   # and lands
    (903,  'pat_pat',       -14.0, -0.15),   # dusts his hands
    (942,  'scale_thump',    -9.0, -0.10),   # basket goes down
    (954,  'tick_',         -12.0,  0.15),   # weight drops back on its pan
    (982,  'flick',         -15.0,  0.15),   # sweat
    (1064, 'pop_in',        -11.0,  0.05),   # the old baker is there
    (1106, 'knees',         -12.0,  0.05),   # lands on his knees
    (1138, 'uh_oh',         -13.0, -0.20),   # red cap in the window
    (1147, 'whoosh_in',     -14.0,  0.10),   # dives
    (1155, 'cobble_bump',   -12.0,  0.10),   # lands behind the counter
    (1161, 'button',         -9.0,  0.00),   # must end before frame 1176
]
# music steps back further here: (from frame, to frame, dB)
MUSIC_DIPS = [(598, 612, -6.0), (1162, 1176, -6.0)]
MUSIC_BELOW_VOICE = 17.0   # LU, before ducking
MUSIC_DUCK_DB = 4.0        # extra dip of the music while words are spoken
FX_DUCK_DB = 3.0           # effects dip a little under words too
VOICE_GAIN_DB = -0.7       # constant for the whole voice; the raw voice is -14.4 LUFS, the mix should land near -15
VOICE_CEILING_DB = -1.1    # safety only: at this gain the voice never reaches it
CEILING_DB = -1.1          # true peak of the mix; here only music and effects give way

FPS, FRAMES = 30, 1176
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

def swell(d, a=.25): k = np.linspace(0, 1, ns(d)); return np.where(k < a, np.sin(np.pi / 2 * k / a) ** 2, np.cos(np.pi / 2 * (k - a) / (1 - a)) ** 2)
def glass(f, r, tau=.03, d=.16): return soft(modal(d, [(f, 1, tau), (f * 2.32, .4, tau * .6), (f * 4.25, .15, tau * .35)], r), .001)
def coil(f0, d, tau, wob=17):   # small coil spring: wobbling pitch
    n = ns(d); t = np.arange(n) / SR; f = f0 * (1 + .25 * np.sin(TAU * wob * t) * np.exp(-t / .12))
    return soft((np.sin(phase(f)) + .35 * np.sin(phase(f * 2.01))) * ex(n, tau), .004)
def lamp_click(r): return add((0, .5, wood(1050, r, .05)), (.028, 1, wood(720, r, .07)), (.028, .5, body(.07, 240, 170, .015, r, .4)))
def donut_plop(r): return add((0, 1, soft(body(.16, 230, 120, .035, r, .2), .003)), (.05, .45, bub(420, .09, 1.1)))
def uh_oh(r): return add((0, 1, marimba(58, 1, r)), (.16, 1, marimba(52, 1, r)))
def scale_thump(r): return add((0, 1, body(.14, 200, 110, .03, r, .5)), (0, .4, wood(520, r)), (.03, .35, tin(1180, r, .035, .22)), (.12, .2, tin(1420, r, .03, .2)))
def bread_pat(r): return add((0, 1, soft(body(.12, 260, 150, .022, r, .7), .002)), (0, .35, snap(400, 1500, .012, r)))
def soft_ding(r): return soft(modal(.45, [(1046.5, 1, .10), (1046.5 * 2.76, .2, .04)], r), .002)
def tick_(r): return add((0, 1, wood(1250, r, .05)), (.004, .3, tin(1900, r, .02, .1)))
def boing(r): return add((0, .8, coil(300, .34, .09)), (0, .5, bp(sweep(.2, 600, 2200, r, 1.0, .5), 400, 3000)), (.05, .5, body(.12, 180, 110, .03, r, .4)))
def gotcha(r): return add((0, .8, body(.2, 170, 90, .05, r, .5)), *[(.004 * i, .4, pluck(m2f(n), .8, r, .22, .5)) for i, n in enumerate((50, 57, 62, 65))])
def rope_yank(r): return add((0, .5, bp(sweep(.14, 500, 1500, r, 1.6, .8), 350, 2400)), (.12, 1, body(.14, 190, 110, .03, r, .5)))
def sled_jerk(r): return add((0, .9, body(.14, 180, 100, .03, r, .6)), (.04, .6, bp(r.standard_normal(ns(.30)), 300, 1300) * swell(.30, .3)), (.02, .4, wood(380, r)))
def cobble_bump(r): return add((0, 1, body(.12, 200, 120, .025, r, .6)), (.01, .6, wood(430, r)), (.07, .4, wood(520, r)))
def board_slam(r): return add((0, 1, body(.24, 180, 80, .05, r, .7)), (0, .8, wood(330, r)), (.015, .5, wood(470, r)), (.06, .25, tin(900, r, .03, .16)))
def flutter(r): return add(*[(.045 * i, .9 ** i, bp(r.standard_normal(ns(.05)), 500, 2200) * swell(.05, .3)) for i in range(6)])
def egg_splat(r): return add((0, .8, snap(900, 3500, .006, r)), (.004, 1, body(.12, 260, 130, .022, r, .9)), (.05, .35, bub(300, .08, -.4)), (.12, .2, bub(360, .07, -.4)))
def whoosh_in(r): return bp(sweep(.30, 400, 1500, r, .9, .6), 250, 2600)
def shrink(r):   # small slide down, like air leaving a dough ball
    n = ns(.42); t = np.arange(n) / SR; return lp(np.sin(phase(620 * (1 - .55 * ss_(t / .42)) * (1 + .02 * np.sin(TAU * 11 * t)))), 2200) * swell(.42, .15)
def ss_(u): u = np.clip(u, 0, 1); return u * u * (3 - 2 * u)
def idea_ding(r): return add((0, .7, marimba(77, 1, r)), (.09, 1, marimba(84, 1, r)))
def pat_pat(r): return add(*[(o, g, snap(600, 2200, .008, r)) for o, g in ((0, 1), (.23, .8), (.47, .6))])
def flick(r): return add((0, 1, bub(700, .05, .8)), (.05, .7, bub(860, .05, .8)))
def pop_in(r): return add((0, 1, bub(300, .10, 1.7)), (.07, .5, marimba(74, 1, r)), (.13, .5, marimba(79, 1, r)))
def knees(r): return add((0, 1, body(.12, 190, 110, .025, r, .5)), (.09, .8, body(.12, 175, 100, .025, r, .5)))
def button(r):   # "b-dmp": woodblock, then a rubbery low pluck, all over in 0.12 s
    n = ns(.085); t = np.arange(n) / SR
    return add((0, .5, wood(900, r, .04)), (.033, 1, soft((np.sin(phase(150 + 130 * np.exp(-t / .02))) + .35 * np.sin(phase(300 + 260 * np.exp(-t / .02)))) * ex(n, .026))))

# ------------------------------------------------------------------ original music: a merry market dance in D minor (lute, wooden pipe, hand drum), F major in the shop
def marimba(m, v, r):
    f = m2f(m); y = modal(.45, [(f, 1, .13), (f * 3.93, .2, .035), (f * 9.2, .04, .01)], r); return y * np.minimum(1, np.arange(len(y)) / 90) * v
def clarinet(m, d, v, r):   # small hollow reed: odd harmonics, soft tongue
    n = ns(d + .05); t = np.arange(n) / SR; p = phase(m2f(m) * (1 + .003 * np.clip((t - .15) / .1, 0, 1) * np.sin(TAU * 5.3 * t)))
    y = np.sin(p) + .05 * np.sin(2 * p) + .28 * np.sin(3 * p) + .12 * np.sin(5 * p) + .05 * np.sin(7 * p)
    return y * np.minimum(1, t / .022) * np.clip((d + .05 - t) / .05, 0, 1) * v
def tap(v, r, d=.05): return snap(1500, 5200, .011, r, d) * v      # brush tip on the snare: a dot, never a hiss

F, BB, C, DM, GM, A7 = (41, [60, 65, 69]), (46, [58, 62, 65]), (36, [60, 64, 67]), (38, [57, 62, 65]), (43, [58, 62, 67]), (45, [57, 61, 67])
SWING = .66    # where the second half of a beat falls
END = 1140     # last chord, on "police"
# (first frame, last frame, lead, one chord per beat, tune). The beats fill the section exactly, so every place starts on a beat.
# tune: two swung halves per beat, 0 = let the note before ring on
SECTIONS = [
    (0,    84,   'pluck', [F, F, BB, C, F, C], [69, 72, 77, 0, 74, 0, 72, 70, 69, 0, 67, 0]),
    (84,   349,  'reed',  [DM, DM, C, C, DM, DM, A7, A7, DM, DM, C, C, F, F, GM, A7, DM, A7],
     [74, 0, 69, 74, 72, 0, 67, 0,  74, 76, 77, 74, 73, 0, 69, 0,  77, 0, 76, 74, 72, 0, 76, 0,  77, 0, 72, 0, 70, 74, 73, 0,  74, 0, 73, 0]),
    (349,  622,  'reed',  [DM, DM, GM, GM, DM, DM, A7, A7, DM, DM, C, C, F, C, DM, A7, DM, DM, GM, A7],
     [62, 65, 69, 0, 70, 0, 67, 0,  69, 65, 62, 0, 64, 0, 61, 0,  74, 77, 74, 69, 72, 76, 72, 67,  77, 0, 76, 0, 74, 0, 73, 0,  74, 69, 65, 0, 67, 0, 69, 0]),
    (622,  986,  'pluck', [DM, DM, A7, A7, DM, DM, GM, GM, A7, A7, DM, C, F, F, C, C, BB, BB, F, F, GM, C, F, BB, C, C],
     [74, 0, 69, 0, 73, 0, 69, 0,  74, 0, 77, 0, 74, 0, 70, 0,  73, 0, 76, 0, 74, 0, 72, 0,  69, 72, 77, 0, 76, 0, 72, 0,  74, 0, 77, 74, 72, 0, 69, 0,
      70, 74, 72, 0, 69, 0, 74, 0,  72, 0, 0, 0]),
    (986,  END,  'pluck', [F, F, BB, BB, C, F, DM, DM, GM, A7, BB, C], [69, 72, 77, 0, 74, 0, 70, 0, 72, 0, 69, 0,  74, 0, 69, 0, 70, 0, 73, 0, 74, 0, 72, 0]),
]
def music():
    r = rng(1266); m = np.zeros((2, N))
    P = lambda y, t, p=0.: place(m, pan(y, p), t)
    for f0, f1, lead, chords, tune in SECTIONS:
        q = T(f1 - f0) / len(chords); assert len(tune) == 2 * len(chords)
        at = lambda i: T(f0) + (i // 2 + SWING * (i % 2)) * q
        for k, (root, tri) in enumerate(chords):
            t = at(2 * k); odd = k % 2
            bass = root + (7 if odd and chords[k - 1][0] == root else 0)
            P(pluck(m2f(bass if bass > 40 else bass + 12), .5 if not odd else .42, r, .36, .3), t)
            for o, v in ((0, .10), (.31, .05), (SWING, .20), (.84, .07)): P(tap(v, r), t + o * q, .3)      # "CHUG-a-chug-a"
            P(body(.12, 150, 95, .03, r, .25) * (.16 if not odd else .09), t, -.2)                         # hand drum
            if odd: P(brush(.08, r, .09), t, .25)
            for j, nn in enumerate(tri): P(pluck(m2f(nn), .16, r, .16, .45), t + SWING * q + .004 * j, -.3 + .1 * j)
        for i, nn in enumerate(tune):
            if not nn: continue
            j = next((j for j in range(i + 1, min(i + 4, len(tune))) if tune[j]), min(i + 4, len(tune))); d = at(j) - at(i)
            if lead == 'reed': P(clarinet(nn, min(d * .85, .55), .085, r), at(i), .15)
            else: P(pluck(m2f(nn), .36, r, .4, .5), at(i), .2); P(marimba(nn, .10, r), at(i), .2)
    for j, nn in enumerate((41, 60, 65, 69)): P(pluck(m2f(nn), .34 if j else .5, r, .3, .45), T(END) + .006 * j, -.3 + .2 * j)
    P(tap(.2, r), T(END), .3)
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
    assert out.shape == (2, N) and tp < -1 and np.abs(out).max() < .999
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
    print(f'level of the last 3 frames {20 * np.log10(np.abs(out[:, -ns(.1):]).max() + 1e-9):.1f} dB peak')
    print(f'first/last sample {np.abs(out[:, 0]).max():.5f} {np.abs(out[:, -1]).max():.5f}')
_vl = {}
def loud_at(x, k):
    if id(x) not in _vl: _vl[id(x)] = loud(x)
    return _vl[id(x)][k]

if __name__ == '__main__':
    parts = build(); out = os.path.join(HERE, 'final_mix.wav'); write_wav(out, parts[3]); check(out, *parts)

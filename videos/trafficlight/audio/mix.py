# Traffic light short: voice (one constant gain, always on top) + quiet original train shuffle + short effects.
# Needs numpy + scipy. Run:  python3 videos/trafficlight/audio/mix.py   -> final_mix.wav (48 kHz stereo, 1224 frames) + a self-check.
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
    (30,   'lamp_click',    -11.0,  0.15),   # red
    (46,   'lamp_click',    -11.0,  0.15),   # yellow
    (65,   'lamp_click',    -11.0,  0.15),   # green
    (80,   'toot',          -12.0, -0.25),   # train behind the crossing
    (90,   'chuffs',        -13.0, -0.10),   # 
    (122,  'chuffs',        -14.0,  0.20),   # train rolls in
    (164,  'lamp_click',    -12.0,  0.10),   # red
    (178,  'chuffs',        -15.0,  0.20),   # steam as it stops
    (200,  'lamp_click',    -12.0,  0.10),   # green
    (237,  'lamp_click',    -12.0,  0.10),   # white
    (246,  'chuffs',        -13.0,  0.10),   # full steam
    (266,  'bad_idea_wah',  -12.0,  0.00),   # 
    (330,  'glass_wobble',  -11.5,  0.10),   # lens loose
    (344,  'glass_pop',     -10.0,  0.10),   # drops
    (356,  'glass_bounce',  -11.0,  0.05),   # 
    (370,  'glass_bounce',  -14.0,  0.05),   # 
    (384,  'glass_bounce',  -17.0,  0.10),   # 
    (458,  'toot',          -11.0, -0.15),   # driver pulls the cord
    (473,  'boom',           -5.0,  0.00),   # nose to nose
    (488,  'button',        -13.0,  0.00),   # hats land
    (496,  'lamp_click',    -12.0, -0.10),   # green hung
    (530,  'lamp_click',    -12.0, -0.10),   # yellow hung
    (566,  'hoof_clops',    -15.0, -0.20),   # cab
    (604,  'hoof_clops',    -12.0,  0.25),   # omnibus passes close
    (620,  'hoof_clops',    -13.0, -0.20),   # omnibus leaves, the signal is there
    (677,  'lamp_click',    -11.0,  0.10),   # gas lamp lights
    (725,  'lever_clunk',   -10.0,  0.00),   # arms drop, green
    (740,  'hoof_clops',    -15.0,  0.10),   # cab goes
    (757,  'lever_clunk',   -11.0,  0.00),   # stop
    (766,  'applause',      -12.0,  0.10),   # crowd
    (784,  'lever_clunk',   -14.0,  0.00),   # months pass
    (800,  'lever_clunk',   -15.0,  0.00),   # 
    (820,  'gas_hiss',      -12.0,  0.05),   # 
    (832,  'sniff',         -11.0,  0.00),   # 
    (856,  'puff_boom',      -5.0,  0.00),   # "blew"
    (876,  'button',         -9.0,  0.00),   # helmet lands
    (895,  'tyre_squeak',   -15.0, -0.15),   # both cars
    (925,  'lamp_click',    -13.0,  0.00),   # red again
    (951,  'idea_ding',     -12.0,  0.00),   # idea
    (997,  'lamp_click',    -10.0, -0.10),   # yellow lamp clicks in
    (1056, 'lamp_click',    -12.0,  0.15),   # yellow
    (1066, 'lamp_click',    -12.0,  0.15),   # red
    (1097, 'lamp_click',    -12.0,  0.10),   # yellow
    (1109, 'tyre_squeak',   -17.0,  0.00),   # gentle stop
    (1136, 'lamp_click',    -11.0,  0.10),   # red
    (1183, 'toot',          -12.0,  0.00),   # cord
    (1206, 'lamp_click',    -12.0,  0.15),   # green
    (1210, 'button',         -9.0,  0.00),   # must end before frame 1224
]
# music steps back further here: (from frame, to frame, dB)
MUSIC_DIPS = [(474, 488, -8.0), (857, 872, -8.0), (1211, 1224, -6.0)]
MUSIC_BELOW_VOICE = 17.0   # LU, before ducking
MUSIC_DUCK_DB = 4.0        # extra dip of the music while words are spoken
FX_DUCK_DB = 3.0           # effects dip a little under words too
VOICE_GAIN_DB = -0.7       # constant for the whole voice; the raw voice is -14.4 LUFS, the mix should land near -15
VOICE_CEILING_DB = -1.1    # safety only: at this gain the voice never reaches it
CEILING_DB = -1.1          # true peak of the mix; here only music and effects give way

FPS, FRAMES = 30, 1224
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
def toot(r):   # one soft blow, two notes together (A4 + C5), 0.40 s in all
    n = ns(.40); t = np.arange(n) / SR; k = 1 - .05 * np.exp(-t / .03) - .03 * np.clip((t - .3) / .1, 0, 1); y = np.zeros(n)
    for f, a in ((440, 1), (523.25, .8)): p = phase(f * k); y += a * (np.sin(p) + .16 * np.sin(2 * p + .5) + .05 * np.sin(3 * p))
    y += bp(r.standard_normal(n), 500, 1800) * .12
    return lp(y, 2200) * np.minimum(1, t / .045) ** 1.5 * np.clip((.40 - t) / .13, 0, 1) ** 1.5
def chuff(r): return add((0, 1, bp(r.standard_normal(ns(.10)), 350, 1900) * swell(.10, .15)), (0, .5, body(.08, 170, 110, .02, r, .3)))
def chuffs(r): return add(*[(o, g, chuff(r)) for o, g in ((0, 1), (.14, .8), (.27, .65))])
def bad_idea_wah(r):   # muted horn, two falling notes, the mute opening on each
    out = []
    for o, m, d in ((0, 58, .15), (.17, 53, .27)):
        n = ns(d); t = np.arange(n) / SR; p = phase(m2f(m) * (1 - .05 * np.clip((t - d * .5) / d, 0, 1)))
        y = sum(np.sin(h * p) / h ** .8 for h in range(1, 13)); w = np.sin(np.pi * t / d) ** 1.2
        out.append((o, 1, (lp(y, 600) * (1 - w) * .6 + bp(y, 500, 1500) * w) * np.minimum(1, t / .02) * np.clip((d - t) / .06, 0, 1)))
    return add(*out)
def glass_wobble(r): return add(*[(o, g, glass(f, r, .014, .07)) for o, g, f in ((0, .5, 1500), (.07, .7, 1620), (.13, .85, 1500), (.18, 1, 1620), (.222, .8, 1500))])
def glass_pop(r): return add((0, 1, bub(380, .09, 1.6)), (0, .4, snap(800, 2800, .005, r)), (.03, .5, glass(1720, r, .04, .2)))
def glass_bounce(r): return add((0, .8, glass(1560, r, .035, .2)), (0, .7, wood(480, r)))
def boom(r):   # soft low thump + round puff + spring + a few small ticks
    ticks = [(.20 + .055 * i + r.uniform(0, .02), .20 * .85 ** i, wood(r.uniform(650, 1300), r, .06)) for i in range(6)]
    return add((0, 1.1, soft(body(.40, 150, 62, .10, r, .4), .004)), (0, .5, soft(body(.2, 300, 150, .04, r, .3), .004)),
               (.01, .5, bp(r.standard_normal(ns(.34)), 220, 1300) * swell(.34, .12)), (.13, .30, coil(360, .36, .09)), *ticks)
def lever_clunk(r): return add((0, .4, wood(640, r)), (.05, 1, body(.12, 210, 115, .028, r, .6)), (.05, .45, tin(760, r, .02, .12)), (.05, .4, wood(420, r)))
def hoof_clops(r): return add(*[(o, g, wood(f, r)) for o, g, f in ((0, 1, 560), (.13, .75, 470), (.30, .9, 560), (.43, .65, 470))])
def applause(r):   # a handful of gloved hands, 0.4 s
    return add(*[(o, r.uniform(.4, 1) * np.sin(np.pi * (o + .05) / .47) ** .7, snap(r.uniform(500, 800), r.uniform(1900, 2900), .007, r, .04)) for o in np.sort(r.uniform(0, .355, 26))])
def gas_hiss(r): return bp(r.standard_normal(ns(.35)), 2000, 5200) * swell(.35, .35)
def sniff(r): return add(*[(o, g, bp(sweep(.10, 900, 2300, r, 1.2, .7), 700, 3800)) for o, g in ((0, .8), (.14, 1))])
def puff_boom(r):   # rounder and airier than the train bump, ends in a little smoke-ring pop
    return add((0, 1.1, soft(body(.42, 170, 70, .11, r, .35), .005)), (0, .5, soft(body(.2, 330, 170, .04, r, .3), .004)),
               (.01, .75, bp(sweep(.45, 1500, 420, r, .7, .12), 200, 2200)), (.40, .35, bub(330, .09, 1.2)))
def idea_ding(r): return add((0, .7, marimba(77, 1, r)), (.09, 1, marimba(84, 1, r)))
def tyre_squeak(r):
    n = ns(.12); t = np.arange(n) / SR; p = phase(900 + 160 * np.sin(np.pi * t / .12) + 25 * lp(r.standard_normal(n), 90) * 8)
    return lp(np.sin(p) + .3 * np.sin(2 * p), 2600) * swell(.12, .3) + bp(r.standard_normal(n), 700, 2000) * swell(.12, .3) * .25
def button(r):   # "b-dmp": woodblock, then a rubbery low pluck, all over in 0.12 s
    n = ns(.085); t = np.arange(n) / SR
    return add((0, .5, wood(900, r, .04)), (.033, 1, soft((np.sin(phase(150 + 130 * np.exp(-t / .02))) + .35 * np.sin(phase(300 + 260 * np.exp(-t / .02)))) * ex(n, .026))))

# ------------------------------------------------------------------ original music: a light train shuffle in F, one section per place
def marimba(m, v, r):
    f = m2f(m); y = modal(.45, [(f, 1, .13), (f * 3.93, .2, .035), (f * 9.2, .04, .01)], r); return y * np.minimum(1, np.arange(len(y)) / 90) * v
def clarinet(m, d, v, r):   # small hollow reed: odd harmonics, soft tongue
    n = ns(d + .05); t = np.arange(n) / SR; p = phase(m2f(m) * (1 + .003 * np.clip((t - .15) / .1, 0, 1) * np.sin(TAU * 5.3 * t)))
    y = np.sin(p) + .05 * np.sin(2 * p) + .28 * np.sin(3 * p) + .12 * np.sin(5 * p) + .05 * np.sin(7 * p)
    return y * np.minimum(1, t / .022) * np.clip((d + .05 - t) / .05, 0, 1) * v
def tap(v, r, d=.05): return snap(1500, 5200, .011, r, d) * v      # brush tip on the snare: a dot, never a hiss

F, BB, C, DM, GM, A7 = (41, [60, 65, 69]), (46, [58, 62, 65]), (36, [60, 64, 67]), (38, [57, 62, 65]), (43, [58, 62, 67]), (45, [57, 61, 67])
SWING = .62    # where the second half of a beat falls
END = 1199     # last chord, on "train"
# (first frame, last frame, lead, one chord per beat, tune). The beats fill the section exactly, so every place starts on a beat.
# tune: two swung halves per beat, 0 = let the note before ring on
SECTIONS = [
    (0,    113,  'pluck', [F, F, BB, BB, F, DM, C, C], [69, 72, 0, 74, 77, 0, 74, 0, 72, 69, 0, 65, 67, 0, 0, 0]),
    (113,  566,  'reed',  [F, F, F, F, BB, BB, F, F, GM, GM, C, C, F, DM, C, C, DM, DM, A7, A7, DM, DM, BB, BB, F, F, GM, C, F, BB, C, C],
     [65, 0, 69, 72, 0, 69, 67, 65,  70, 0, 74, 0, 72, 69, 0, 0,  70, 67, 0, 70, 72, 0, 76, 0,  74, 72, 69, 0, 67, 0, 0, 0,
      74, 0, 77, 74, 73, 0, 69, 0,   74, 77, 0, 74, 70, 0, 0, 0,  69, 72, 0, 77, 74, 0, 72, 0,  69, 0, 70, 74, 72, 0, 0, 0]),
    (566,  884,  'pluck', [BB, BB, F, F, C, C, F, F, BB, BB, GM, GM, C, C, F, DM, GM, C, DM, DM, C, C],
     [74, 0, 70, 74, 72, 0, 69, 0,  67, 72, 0, 76, 77, 0, 72, 0,  74, 77, 0, 74, 70, 0, 67, 0,  72, 0, 70, 67, 69, 0, 74, 0,
      70, 0, 67, 0, 69, 0, 65, 0,  67, 0, 0, 0]),
    (884,  1089, 'reed',  [DM, DM, BB, BB, F, F, C, C, GM, GM, C, C, F, C],
     [74, 0, 69, 74, 77, 0, 74, 70,  72, 0, 69, 0, 67, 0, 64, 0,  70, 0, 74, 70, 72, 0, 76, 0,  77, 0, 76, 72]),
    (1089, END,  'pluck', [F, F, BB, BB, GM, GM, C, C], [69, 72, 0, 74, 77, 0, 74, 0, 70, 74, 0, 79, 76, 0, 72, 76]),
]
def music():
    r = rng(1868); m = np.zeros((2, N))
    P = lambda y, t, p=0.: place(m, pan(y, p), t)
    for f0, f1, lead, chords, tune in SECTIONS:
        q = T(f1 - f0) / len(chords); assert len(tune) == 2 * len(chords)
        at = lambda i: T(f0) + (i // 2 + SWING * (i % 2)) * q
        for k, (root, tri) in enumerate(chords):
            t = at(2 * k); odd = k % 2
            bass = root + (7 if odd and chords[k - 1][0] == root else 0)
            P(pluck(m2f(bass if bass > 40 else bass + 12), .5 if not odd else .42, r, .36, .3), t)
            for o, v in ((0, .10), (.31, .05), (SWING, .20), (.84, .07)): P(tap(v, r), t + o * q, .3)      # "CHUG-a-chug-a"
            P(wood(760 if not odd else 620, r) * .11, t + SWING * q, -.35)                                # rail joints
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

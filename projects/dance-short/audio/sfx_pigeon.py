# Procedural sound effects for "Project Pigeon" (own numpy synthesis, no samples): pigeon coos + wing flaps + feathers,
# a metal hatch creak, chalk taps / scribbles, training-box pecks + pellet pings + gobbling, CRT hums, harness clicks,
# a pecking 'ding', servo whirrs, a calendar / paper / folder / drawer / stamp set, ballot slips + green blip, cash slide
# + register 'cha-ching', radar pings + sweep, a salute, tubes warming + a beep, a sigh, a teasing 'ooh', a chest puff and
# the wink 'ting'; plus the room beds (lab, office, radar room, Navy office, electronics lab, modern office, window
# ledge). Every generator returns mono (n,) or stereo (2, n) float arrays. Helpers come from sfx_gen / sfx_emu / sfx_bat /
# sfx_whale (the shared kit).
import numpy as np
from dsp import (SR, TAU, ns, tt, rng, lp, hp, bp, reson, resbank, colored, smooth_noise, fades, phase, modal, pan, st,
                 widen, place, shape)
import sfx_gen as G
import sfx_emu as E
import sfx_bat as B
import sfx_whale as W


def _env(n, att, tau):
    t = np.arange(n) / SR
    return (1 - np.exp(-t / max(att, 1e-4))) * np.exp(-t / tau)


def _pm(buf, x, t):
    G._place_mono(buf, x, t)


# ================================================================ pigeons
def coo(r, f0=430.0, dur=0.5, size=1.0):
    """a pigeon's coo: a short 'oo' then a longer, throaty, rolling 'rooo' (low formants, warble), dark"""
    n = ns(dur)
    u = np.linspace(0, 1, n)
    t = u * dur
    h1 = np.sin(np.pi * np.clip(u / 0.3, 0, 1)) ** 2 * (u < 0.3)
    h2 = np.sin(np.pi * np.clip((u - 0.28) / 0.72, 0, 1)) ** 1.4 * (u >= 0.28)
    env = 0.55 * h1 + h2
    f = f0 * size * np.where(u < 0.3, 1.0 + 0.1 * u / 0.3, 1.18 - 0.28 * (u - 0.3) / 0.7)
    f = f * (1 + 0.012 * np.sin(TAU * 6 * t))
    y = np.sin(phase(f)) + 0.45 * np.sin(2 * phase(f) + 0.7) + 0.18 * np.sin(3 * phase(f) + 1.9)
    y *= env * (1 - 0.3 * (u > 0.28) * (0.5 + 0.5 * np.sin(TAU * 26 * t)))        # the throaty roll
    y += bp(r.standard_normal(n), 250, 1200, 1) * env * 0.05
    return fades(lp(y, 1100, 2) * 0.8, 0.01, 0.06)


def coos(r, k=2, gap=0.5, f0=430.0):
    y = np.zeros(ns(k * gap + 0.6))
    for i in range(k):
        _pm(y, coo(r, f0 * r.uniform(0.92, 1.08), r.uniform(0.42, 0.55)) * r.uniform(0.7, 1.0), i * gap * r.uniform(0.9, 1.15))
    return y


def flap(dur, r, rate=9.0, size=1.0):
    """a pigeon's wingbeats (soft 'fwp-fwp-fwp', a little clap at the top), dark"""
    y = B.flaps(dur, r, rate, size)
    return lp(y, 1500, 2)


def feather_rustle(r, dur=0.45):
    return lp(E.feathers(r, dur), 2200, 2) * 0.8


def sigh(r, dur=0.8):
    """a pigeon's tiny sigh: a breathy falling 'hhaaah' (dark)"""
    n = ns(dur)
    u = np.linspace(0, 1, n)
    nz = colored(n, r, 0.4)
    y = bp(nz, 350, 1400, 1) * np.sin(np.pi * u) ** 1.5 * (1 - 0.4 * u)
    y += np.sin(phase(300 * (1 - 0.35 * u))) * np.sin(np.pi * u) ** 2 * 0.08
    return fades(lp(y, 1300, 2) * 0.7, 0.05, 0.12)


def chest_puff(r, dur=0.9):
    """the pigeon puffs out its chest: air + feathers swelling up and settling (dark)"""
    n = ns(dur)
    u = np.linspace(0, 1, n)
    y = bp(colored(n, r, 0.7), 300, 1600, 1) * np.sin(np.pi * np.clip(u * 1.1, 0, 1)) ** 1.6 * (0.6 + 0.4 * smooth_noise(n, r, 9))
    y[: ns(0.2)] += lp(E.feathers(r, 0.2), 1400, 1)[: ns(0.2)] * 0.5
    return fades(y * 0.9, 0.02, 0.15)


# ================================================================ lab: hatch, chalk, box, screens
HATCH_MODES = [(380.0, 28, 1.0), (770.0, 34, 0.7), (1210.0, 40, 0.45), (1900.0, 40, 0.2)]


def hatch_creak(r, dur=0.75):
    """the nose-cone hatch swings open: a metallic hinge creak (stick-slip into metal modes) + a soft latch clunk"""
    y = G.creak(dur, r, 55, 110, HATCH_MODES, [(0, 0), (0.12, 1), (0.7, 0.7), (1.0, 0)], 0.2, 0.01, 1.0)
    _pm(y, modal(0.2, [(r.uniform(140, 170), 0.8, 0.05), (r.uniform(330, 380), 0.4, 0.03)], r) * 0.8, 0.0)
    return fades(lp(y, 1500, 2), 0.004, 0.08)


def chalk_tap(r, size=1.0):
    """a stick of chalk tapping a slate: a dry little 'tk' (dark)"""
    d = 0.1
    t = tt(d)
    y = modal(d, [(r.uniform(900, 1100), 1.0, 0.008), (r.uniform(2100, 2500), 0.35, 0.004)], r)
    y += bp(r.standard_normal(len(t)), 600, 3500, 1) * np.exp(-t / 0.004) * 0.7
    return fades(lp(y * size, 3000, 2), 0.0, 0.03)


def chalk_scribble(dur, r, strokes=5):
    """chalk drawing a pictogram: short gritty strokes"""
    n = ns(dur)
    y = np.zeros(n)
    for i in range(strokes):
        L = r.uniform(0.07, 0.14)
        m = ns(L)
        u = np.linspace(0, 1, m)
        x = bp(colored(m, r, 0.3), 1200, 5500, 1) * np.sin(np.pi * u) ** 0.8 * (0.5 + 0.5 * smooth_noise(m, r, 60))
        _pm(y, x, (i + r.uniform(0, 0.3)) * dur / strokes * 0.95)
    return fades(y * 0.7, 0.01, 0.04)


def peck_tap(r, size=1.0):
    """a pigeon pecking a lit screen: a tiny glassy 'tk' + a beak tap"""
    d = 0.1
    t = tt(d)
    y = modal(d, [(r.uniform(1500, 1900), 1.0, 0.007), (r.uniform(3200, 3800), 0.3, 0.003)], r)
    y += bp(r.standard_normal(len(t)), 500, 3000, 1) * np.exp(-t / 0.006) * 0.5
    return fades(y * size, 0.0, 0.03)


def pellet_ping(r):
    """a food pellet dropping into the steel tray: a small 'tink' (2.3 kHz) + a tiny roll"""
    d = 0.5
    t = tt(d)
    f = r.uniform(2250, 2400)
    y = modal(d, [(f, 1.0, 0.11), (f * 2.6, 0.3, 0.05), (f * 4.3, 0.1, 0.02)], r)
    y += hp(r.standard_normal(len(t)), 3000) * np.exp(-t / 0.0008) * 0.2
    for tm in (0.07, 0.13, 0.18, 0.22):
        _pm(y, modal(0.05, [(f * r.uniform(0.95, 1.1), 0.25 * (1 - tm * 2), 0.01)], r), tm)
    return fades(y * 0.7, 0.0004, 0.1)


def gobble(r, k=7):
    """the pigeon gobbling the pellet: a quick run of small pecks, slowing"""
    y = np.zeros(ns(0.2 + k * 0.1))
    tm = 0.0
    for i in range(k):
        _pm(y, peck_tap(r, r.uniform(0.5, 0.9)), tm)
        tm += 0.075 + 0.015 * i + r.uniform(0, 0.015)
    return lp(y, 3500, 1)


def crt_hum(dur, r, level=1.0):
    """a soft CRT hum: 60 / 120 Hz mains buzz with a faint 'electron' hiss, swelling in"""
    n = ns(dur)
    t = np.arange(n) / SR
    h = np.sin(TAU * 60 * t) * 0.5 + np.sin(TAU * 120 * t) * 0.35 + np.sin(TAU * 180 * t) * 0.1
    h *= 0.85 + 0.15 * smooth_noise(n, r, 0.5)
    h += bp(colored(n, r, 0.3), 2500, 7000, 1) * 0.012
    return fades(h * level * 0.5, 0.25, 0.25)


def crt_on(r):
    """a CRT screen switching on: a low soft degauss 'thunk' + a rising electrical swell + a tiny tick"""
    d = 0.9
    t = tt(d)
    thunk = np.exp(-t / 0.07) * np.sin(phase(90 * (1 + 0.5 * np.exp(-t / 0.02)))) * 0.9
    sw = np.sin(TAU * 120 * t) * (1 - np.exp(-t / 0.15)) * np.exp(-np.maximum(t - 0.35, 0) / 0.4) * 0.4
    sw += np.sin(TAU * 240 * t) * (1 - np.exp(-t / 0.2)) * np.exp(-np.maximum(t - 0.35, 0) / 0.35) * 0.18
    tick = modal(0.05, [(1800, 0.2, 0.004)], r)
    y = thunk + sw
    _pm(y, tick, 0.01)
    return fades(lp(y, 700, 2), 0.0, 0.25)


def hop_in(r):
    """a pigeon hops into its tiny seat: a feathery flutter + a harness 'click-click' (dark)"""
    y = np.zeros(ns(0.7))
    _pm(y, flap(0.3, r, 12.0, 1.1) * 1.1, 0.0)
    _pm(y, lp(E.feathers(r, 0.3), 2200, 1) * 0.6, 0.12)
    _pm(y, modal(0.05, [(r.uniform(1500, 1700), 0.5, 0.004), (3200, 0.2, 0.003)], r) * 0.6, 0.34)
    _pm(y, modal(0.05, [(r.uniform(1900, 2100), 0.4, 0.004), (3900, 0.15, 0.003)], r) * 0.5, 0.40)
    return fades(y, 0.004, 0.08)


# ================================================================ steering, ding, mistakes, aye, vote
def ding(r):
    """a pecking 'ding': a small bright bell tap (G6) with a soft body"""
    d = 0.9
    t = tt(d)
    f = 1568.0
    y = modal(d, [(f, 1.0, 0.22), (f * 2.4, 0.35, 0.1), (f * 4.2, 0.1, 0.04), (f * 0.5, 0.2, 0.2)], r)
    y += hp(r.standard_normal(len(t)), 3500) * np.exp(-t / 0.001) * 0.12
    return fades(y * 0.7, 0.0004, 0.15)


def servo(dur, r, pts, whine=0.18, depth=1.0):
    """a small servo motor: a harmonic buzz whose pitch follows pts = [(t, Hz)] (+ gear whine + a hint of grit), soft"""
    n = ns(dur)
    t = np.arange(n) / SR
    f = np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
    ph = phase(f)
    y = np.zeros(n)
    for k in range(1, 8):
        y += np.sin(k * ph + k) / k ** 1.2
    y += whine * np.sin(phase(f * 3.7)) + 0.05 * np.sin(phase(f * 5.3))
    y *= 1 + 0.08 * np.sin(TAU * 31 * t)
    y += bp(colored(n, r, 0.3), 600, 3000, 1) * 0.05
    a = np.interp(t, [p[0] for p in pts], np.clip((np.array([p[1] for p in pts]) - 60) / 200, 0.1, 1))
    return fades(lp(y * a * depth * 0.4, 1800, 2), 0.04, 0.12)


def sky_whoosh(dur, r):
    return G.whoosh(dur, r, dur * 0.45, 200, 900, 1.0, dur * 0.35, 0.02)


def cloud_peck(r):
    """a pigeon pecks a cloud (a soft puff) - wrong: a silly little 'pff-tk'"""
    y = np.zeros(ns(0.5))
    _pm(y, lp(B.poof(r, 0.5), 1100, 2)[: ns(0.4)] * 0.9, 0.0)
    _pm(y, peck_tap(r, 0.8), 0.05)
    return fades(y, 0.002, 0.08)


def worm_peck(r):
    """a pigeon pecks a worm: a quick double 'tk-tk' and a small squeaky slurp (dark)"""
    y = np.zeros(ns(0.45))
    _pm(y, peck_tap(r, 0.9), 0.0)
    _pm(y, peck_tap(r, 0.7), 0.09)
    d = 0.14
    u = np.linspace(0, 1, ns(d))
    _pm(y, np.sin(phase(700 * (1 + 0.7 * u))) * np.sin(np.pi * u) ** 2 * 0.25, 0.2)
    return fades(lp(y, 2500, 1), 0.002, 0.06)


def wing_aye(r):
    """a pigeon raises one wing, 'aye': a quick two-beat flap + a feather rustle (dark)"""
    y = np.zeros(ns(0.5))
    _pm(y, flap(0.28, r, 13.0, 1.2) * 1.4, 0.0)
    _pm(y, lp(E.feathers(r, 0.25), 1800, 1) * 0.5, 0.1)
    return fades(y, 0.004, 0.08)


def ballot_drop(r, tk=0.2):
    """a slip of paper fluttering into the ballot box slot + a tiny wooden 'tk' (dark)"""
    d = 0.4
    n = ns(d)
    u = np.linspace(0, 1, n)
    sl = bp(colored(n, r, 0.5), 700, 4000, 1) * np.sin(np.pi * np.clip(u / 0.5, 0, 1)) ** 2 * (u < 0.5) * (0.5 + 0.5 * smooth_noise(n, r, 30)) * 0.5
    y = sl
    _pm(y, modal(0.08, [(r.uniform(700, 800), 0.8, 0.012), (r.uniform(1600, 1800), 0.3, 0.006)], r) * 0.8, tk)
    return fades(lp(y, 2600, 2), 0.01, 0.06)


def blip(r, f=1320.0):
    """the green light blip: a soft round 'bip' (two quick notes up)"""
    y = np.zeros(ns(0.3))
    for k, (ff, tm) in enumerate(((f, 0.0), (f * 1.5, 0.08))):
        d = 0.09
        u = np.linspace(0, 1, ns(d))
        _pm(y, np.sin(phase(np.full(len(u), ff))) * np.sin(np.pi * u) ** 1.5 * (1 - 0.2 * k), tm)
    return fades(y * 0.7, 0.002, 0.05)


# ================================================================ cash, loft, cancel, calendar
def cash_slide(r, dur=0.6):
    """a wad of cash and a cheque slid across a desk: a long soft paper hiss + a little cloth bump (dark)"""
    n = ns(dur)
    u = np.linspace(0, 1, n)
    y = bp(colored(n, r, 0.5), 800, 5000, 1) * np.sin(np.pi * u) ** 1.2 * (0.55 + 0.45 * smooth_noise(n, r, 20))
    y += lp(colored(n, r, 1.0), 400, 1) * np.sin(np.pi * u) * 0.3
    _pm(y, modal(0.12, [(110, 0.6, 0.04), (260, 0.3, 0.02)], r), dur - 0.15)
    return fades(y * 0.6, 0.02, 0.08)


def coin_sparkle(r, dur=0.8):
    """gold coin sparkle: little bright chinks high up (above the speech band mostly)"""
    n = ns(dur)
    y = np.zeros(n)
    for tm in np.sort(r.uniform(0, dur * 0.7, 9)):
        _pm(y, G.clink(r, np.exp(r.uniform(np.log(5200), np.log(8500))), 0.1, 0.4) * np.exp(-tm / (dur * 0.5)) * r.uniform(0.3, 1.0), tm)
    return fades(y, 0.001, 0.2)


def cha_ching(r):
    """the cash-register 'cha-ching': a drawer 'ka-thunk' (low) then a double bell (very high)"""
    d = 1.4
    t = tt(d)
    y = np.zeros(ns(d))
    _pm(y, modal(0.3, [(r.uniform(130, 150), 1.0, 0.05), (r.uniform(300, 340), 0.5, 0.03)], r) + bp(r.standard_normal(ns(0.3)), 400, 2500, 1) * np.exp(-tt(0.3) / 0.01) * 0.3, 0.0)
    for tm, f, a in ((0.11, 5400.0, 1.0), (0.2, 5400.0 * 1.26, 0.9)):
        _pm(y, modal(1.2, [(f, a, 0.4), (f * 1.5, 0.2 * a, 0.12), (f / 2, 0.15 * a, 0.5)], r) + hp(r.standard_normal(ns(1.2)), 4500) * np.exp(-tt(1.2) / 0.0008) * 0.1 * a, tm)
    return fades(y * 0.5, 0.001, 0.2)


def loft_flutter(r, dur=1.1):
    """three happy pigeons fluttering in circles: overlapping soft wingbeats, panning, + a coo"""
    out = np.zeros((2, ns(dur)))
    for i in range(3):
        d = r.uniform(0.5, 0.9)
        x = flap(d, r, r.uniform(8, 12), r.uniform(0.9, 1.2)) * np.sin(np.pi * np.linspace(0, 1, ns(d))) ** 0.7
        pp = np.linspace(r.uniform(-0.8, 0.8), r.uniform(-0.8, 0.8), len(x))
        th = (pp + 1) * np.pi / 4
        place(out, np.stack([x * np.cos(th), x * np.sin(th)]) * np.sqrt(2), r.uniform(0, dur - d))
    place(out, pan(coo(r, 450, 0.45) * 0.5, 0.3), 0.35)
    return out


def cancel_stamp(r):
    """a big red CANCEL stamp slammed on a blueprint: a dark desk thud + a papery slap, short"""
    d = 0.6
    t = tt(d)
    y = np.exp(-t / 0.07) * np.sin(phase(70 * (1 + 0.5 * np.exp(-t / 0.01)))) * 1.0
    y += modal(d, [(r.uniform(105, 120), 0.8, 0.07), (r.uniform(230, 260), 0.45, 0.04)], r, glide=0.03)
    y += bp(r.standard_normal(len(t)), 300, 1800, 1) * np.exp(-t / 0.008) * 0.5
    return fades(y, 0.0, 0.08)


def page_flip(r, k=1):
    """a calendar page flipping over: a papery 'fwip' (dark)"""
    out = np.zeros(ns(0.2 + 0.12 * k))
    for i in range(k):
        n = ns(0.16)
        u = np.linspace(0, 1, n)
        x = bp(colored(n, r, 0.4), 1200, 6000, 1) * np.sin(np.pi * u) ** 2 * (1 - 0.5 * u)
        _pm(out, x * 0.7, i * 0.12)
    return fades(out, 0.003, 0.05)


# ================================================================ radar room, Navy office, drawer
def radar_ping(r, f=1040.0):
    """a radar console ping: a soft sonar 'pooo-ng' with a long decay and an echo"""
    d = 1.5
    t = tt(d)
    y = np.sin(TAU * f * t + 0.3 * np.sin(TAU * 4 * t) * np.exp(-t / 0.2)) * np.exp(-t / 0.35) * (1 - np.exp(-t / 0.004))
    y += 0.25 * np.sin(TAU * f * 2 * t) * np.exp(-t / 0.12)
    e = np.zeros(len(t))
    e[ns(0.28):] = y[: len(t) - ns(0.28)] * 0.3
    return fades((y + e) * 0.6, 0.001, 0.2)


def radar_sweep(dur, r):
    """a radar line sweeping round: a soft rotating airy swish + a low motor hum (dark, stereo, panning)"""
    n = ns(dur)
    t = np.arange(n) / SR
    out = np.zeros((2, n))
    sw = bp(colored(n, r, 0.8), 150, 900, 1)
    rot = 0.5 + 0.5 * np.sin(TAU * 0.8 * t)
    p = np.sin(TAU * 0.8 * t)
    out[0] = sw * (0.4 + 0.6 * rot) * (0.5 + 0.5 * (1 - p) / 2)
    out[1] = sw * (0.4 + 0.6 * rot) * (0.5 + 0.5 * (1 + p) / 2)
    hum = lp(np.sin(TAU * 96 * t) + 0.4 * np.sin(TAU * 192 * t), 260, 1)
    out += hum[None, :] * 0.5
    return fades(out, 0.2, 0.3)


def folder_open(r):
    """a thick folder with an eagle crest opened on the desk: a soft leathery flap + paper settling (dark)"""
    d = 0.7
    t = tt(d)
    th = np.exp(-t / 0.06) * np.sin(phase(120 * (1 + 0.3 * np.exp(-t / 0.015)))) * 0.9
    th += bp(colored(len(t), r, 0.5), 250, 1800, 1) * np.exp(-t / 0.04) * 0.5
    n = ns(0.35)
    pap = bp(colored(n, r, 0.4), 1000, 5000, 1) * np.sin(np.pi * np.linspace(0, 1, n)) * 0.25
    _pm(th, pap, 0.08)
    return fades(th, 0.0, 0.1)


def ink_stamp(r):
    """a solemn emblem stamp: ink-pad press (soft squish) then a firm, low thud"""
    d = 0.8
    t = tt(d)
    y = np.zeros(len(t))
    n = ns(0.12)
    _pm(y, bp(colored(n, r, 0.5), 300, 1500, 1) * np.sin(np.pi * np.linspace(0, 1, n)) * 0.3, 0.0)
    th = np.exp(-t / 0.08) * np.sin(phase(62 * (1 + 0.5 * np.exp(-t / 0.012)))) * 1.0
    th += modal(d, [(r.uniform(100, 115), 0.7, 0.08), (r.uniform(215, 240), 0.4, 0.04)], r, glide=0.03)
    th += bp(r.standard_normal(len(t)), 300, 1500, 1) * np.exp(-t / 0.007) * 0.4
    _pm(y, th, 0.1)
    return fades(y, 0.0, 0.12)


def drawer_close(r):
    """a heavy filing drawer pushed shut: a wooden roller rumble, then a dull thump (dark)"""
    d = 0.9
    n = ns(d)
    t = np.arange(n) / SR
    roll = bp(colored(n, r, 0.8), 120, 700, 1) * np.clip(t / 0.15, 0, 1) * (t < 0.42) * (0.6 + 0.4 * smooth_noise(n, r, 25))
    y = roll * 0.5
    th = np.exp(-tt(0.5) / 0.07) * np.sin(phase(r.uniform(85, 100) * (1 + 0.3 * np.exp(-tt(0.5) / 0.012)))) * 1.0
    th += modal(0.5, [(r.uniform(210, 240), 0.45, 0.05), (r.uniform(440, 480), 0.2, 0.03)], r)
    _pm(y, th, 0.4)
    return fades(y, 0.02, 0.15)


def year_ticks(r, t0=0.0):
    """a calendar flipping through the years: a run of papery clacks speeding up then settling (dark)"""
    y = np.zeros(ns(0.9))
    tm = 0.0
    for i, gap in enumerate([0.11, 0.1, 0.09, 0.085, 0.08, 0.085, 0.1]):
        _pm(y, modal(0.06, [(r.uniform(1600, 2000), 0.7, 0.006), (r.uniform(3300, 3900), 0.3, 0.004)], r) * 0.7
            + bp(r.standard_normal(ns(0.06)), 900, 4000, 1) * np.exp(-tt(0.06) / 0.005) * 0.5, tm)
        tm += gap
    return fades(y, 0.0, 0.1)


# ================================================================ electronics lab
def tubes_warm(dur, r, level=1.0):
    """valves warming up: a low transformer hum swelling, faint glassy 'tink' ticks and a crackle"""
    n = ns(dur)
    t = np.arange(n) / SR
    h = (np.sin(TAU * 100 * t) * 0.6 + np.sin(TAU * 200 * t) * 0.3 + np.sin(TAU * 300 * t) * 0.08) * (1 - np.exp(-t / (dur * 0.35)))
    y = h * 0.5 + bp(colored(n, r, 0.3), 3000, 8000, 1) * 0.01 * (1 - np.exp(-t / (dur * 0.3)))
    y += B.crackle(dur, r, 6, 0.1, 0.5) * 0.15
    for tm in r.uniform(0.1, dur * 0.8, 3):
        _pm(y, modal(0.1, [(r.uniform(2400, 3200), 0.15, 0.02)], r), tm)
    return fades(y * level, 0.1, 0.25)


def beep(r, f=880.0, k=2):
    """the little box beeps: k soft sine beeps"""
    y = np.zeros(ns(0.12 * k + 0.1))
    for i in range(k):
        d = 0.08
        u = np.linspace(0, 1, ns(d))
        _pm(y, (np.sin(phase(np.full(len(u), f))) + 0.2 * np.sin(2 * phase(np.full(len(u), f)))) * np.sin(np.pi * u) ** 0.7, i * 0.12)
    return fades(y * 0.6, 0.003, 0.05)


def hook_clink(r):
    """a tiny harness clipped onto a hook: a soft 'tink' of metal + a little swing"""
    y = np.zeros(ns(0.5))
    _pm(y, G.clink(r, 3300, 0.2, 0.4) * 0.7, 0.0)
    _pm(y, G.clink(r, 2700, 0.15, 0.3) * 0.35, 0.09)
    return fades(lp(y, 6000, 1), 0.001, 0.1)


# ================================================================ modern office, the ooh, the wink
def ooh(r, base=185.0, dur=0.85):
    """a smug coworker's teasing 'ooooh': a rising-then-falling vowel [u] (formants ~320 / 800 Hz), soft vibrato"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    f = base * (1 + 0.35 * np.sin(np.pi * np.clip(u * 1.1, 0, 1)) ** 1.5 - 0.08 * u) * (1 + 0.012 * np.sin(TAU * 5.5 * t) * np.clip(u * 3, 0, 1))
    ph = phase(f)
    src = np.zeros(n)
    for k in range(1, 40):
        src += np.sin(k * ph) / k
    y = resbank(src, [(330, 7, 1.0), (830, 9, 0.5), (2300, 12, 0.07)])
    y += bp(r.standard_normal(n), 300, 3000, 1) * 0.01
    env = np.sin(np.pi * np.clip(u, 0, 1)) ** 0.9
    return fades(lp(y * env, 3500, 1) * 0.12, 0.06, 0.15)


def pigeon_ting_coo(r):
    return coo(r, 470, 0.5) * 0.7


def modern_hum(dur, r, level=1.0):
    """a modern office: air-handling hiss + a low 60 / 120 Hz fluorescent hum"""
    n = ns(dur)
    t = np.arange(n) / SR
    h = np.sin(TAU * 60 * t) * 0.4 + np.sin(TAU * 120 * t) * 0.25
    h *= 0.85 + 0.15 * smooth_noise(n, r, 0.3)
    air = lp(colored(n, r, 0.6), 1200, 2) * 0.12
    return pan(h * 0.8 + air, 0.0) * level


def keyboard(dur, r, rate=3.0, level=1.0):
    """far-off keyboard clatter and the odd mouse click (dark, quiet)"""
    n = ns(dur)
    y = np.zeros(n)
    tm = r.uniform(0.2, 1.0)
    while tm < dur - 0.2:
        for j in range(r.integers(3, 9)):
            _pm(y, modal(0.03, [(r.uniform(1500, 2400), 0.5, 0.004)], r) * r.uniform(0.4, 1.0), tm + j * r.uniform(0.07, 0.14))
        tm += r.exponential(1 / rate) + 0.8
    return lp(y, 2500, 1) * level


def lab_room(dur, r, level=1.0):
    """a warm 1940s lab: quiet room tone, a low mains hum, a faint wall-clock tick"""
    out = B.room(dur, r, 600, 0.9) * level
    n = ns(dur)
    t = np.arange(n) / SR
    out += pan(lp(np.sin(TAU * 60 * t) + 0.5 * np.sin(TAU * 120 * t), 200, 1) * 0.01, -0.3) * level
    out += B.wall_clock(dur, r, 1.0, 0.04, 0.55) * level
    return out


def loft_air(dur, r, level=1.0):
    """a cosy pigeon loft at golden hour: warm room tone, a soft breeze, far gentle coos"""
    out = B.room(dur, r, 500, 0.7) * level
    out += G.breeze(dur, r, 0.25, 0.15, 500) * level
    for tm in np.arange(r.uniform(0.2, 0.5), dur - 0.5, r.uniform(0.7, 1.1)):
        place(out, pan(coo(r, r.uniform(380, 500), r.uniform(0.35, 0.5)) * r.uniform(0.15, 0.4), r.uniform(-0.8, 0.8)), tm)
    return out


def window_air(dur, r, level=1.0):
    """a window ledge high above the street: a breeze, far soft traffic, a tiny far bird"""
    out = G.breeze(dur, r, 1.0, 0.18, 700) * level
    n = ns(dur)
    out += pan(lp(colored(n, r, 1.4), 300, 1) * 0.03, 0.0) * level
    out += widen(lp(G.bird_chirps(dur, r, 0.2, "sparrow"), 6000, 1) * 0.02, r, 9, 1.0) * level
    return out


def wink_ting(r):
    """the wink 'ting': a tiny very high bell on E8 over a soft E7 body (above / at the edge of the speech band)"""
    return W.wink_ting(r)

# Sound effects specific to "The Great Moon Hoax" (own numpy synthesis): printing-press roll, paper flaps and stacks, bell
# dings, a ratcheting telescope hoist, crowd gasps, laughs / chuckles, coin-bag clinks, phone scroll blips, a wondrous
# eyepiece swell, a unicorn's soft munch, bat-wing flocks. Generic helpers come from sfx_gen / sfx_bat / sfx_emu /
# sfx_whale / sfx_pig (earlier shorts).
import numpy as np
from dsp import (SR, TAU, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, widen, place)
import sfx_gen as G
import sfx_bat as B
import sfx_emu as E
import sfx_whale as W
import sfx_pig as P
import instruments as I


def press_roll(dur, r):
    """a flatbed press chugging: heavy thump + dark clack per stroke (4 -> 6.5 per s), a rolling whirr underneath"""
    n = ns(dur)
    t = np.arange(n) / SR
    y = np.zeros(n)
    tm = 0.02
    while tm < dur - 0.1:
        u = tm / dur
        rate = 4.0 + 2.5 * u
        d = ns(0.16)
        tt_ = np.arange(d) / SR
        thump = np.sin(phase(88 * (1 + 0.6 * np.exp(-tt_ / 0.02)))) * np.exp(-tt_ / 0.05) * 1.0
        clack = bp(r.standard_normal(d), 220, 1400, 1) * np.exp(-tt_ / 0.016) * 0.9
        roll = bp(r.standard_normal(d), 120, 700, 1) * np.exp(-tt_ / 0.07) * 0.5
        G._place_mono(y, (thump + clack + roll) * r.uniform(0.8, 1.0), tm)
        tm += 1 / rate * r.uniform(0.96, 1.04)
    whirr = lp(colored(n, r, 1.0), 420, 2) * (0.6 + 0.4 * np.sin(TAU * 11 * t))
    y = y + 0.9 * whirr / (np.std(whirr) + 1e-9) * 0.25
    e = np.minimum(1, t / 0.15) * np.minimum(1, (dur - t) / 0.12)
    return fades(y * e, 0.005, 0.05)


def paper_flap(r, size=1.0):
    """one sheet flapping off the press: a soft 'fwap' of paper"""
    d = 0.2
    n = ns(d)
    t = np.arange(n) / SR
    air = bp(r.standard_normal(n), 400, 3500, 1) * np.sin(np.pi * np.clip(t / 0.12, 0, 1)) ** 1.5 * np.exp(-t / 0.07)
    snap = bp(r.standard_normal(n), 800, 2800, 1) * np.exp(-t / 0.006) * 0.7
    thump = np.sin(phase(130 * np.ones(n))) * np.exp(-t / 0.025) * 0.35
    return fades((air + snap + thump) * size, 0.002, 0.04)


def paper_pile(r, size=1.0):
    """a stack of papers settling: a dull soft 'flump' with a little slide"""
    d = 0.35
    n = ns(d)
    t = np.arange(n) / SR
    th = np.sin(phase(95 * (1 + 0.4 * np.exp(-t / 0.015)))) * np.exp(-t / 0.05)
    sl = bp(r.standard_normal(n), 300, 2200, 1) * np.exp(-t / 0.09) * (1 - np.exp(-t / 0.01)) * 0.6
    return fades((th + sl) * size, 0.002, 0.08)


def bell(r, f=1000.0, d=1.6):
    """a small brass desk bell 'ding' (a few inharmonic partials, long ring)"""
    t = tt(d)
    y = modal(d, [(f, 1.0, 0.7), (f * 2.4, 0.4, 0.35), (f * 4.1, 0.18, 0.18), (f * 6.3, 0.06, 0.08)], r)
    y += hp(r.standard_normal(len(t)), 3000) * np.exp(-t / 0.0015) * 0.08
    return fades(y * 0.6, 0.0005, 0.2)


def ratchet(dur, r, rate0=18.0, rate1=8.0):
    """a winch pawl ratcheting: dry wooden clicks slowing down"""
    n = ns(dur)
    y = np.zeros(n)
    tm = 0.0
    while tm < dur - 0.05:
        u = tm / dur
        rate = rate0 + (rate1 - rate0) * u
        c = modal(0.06, [(r.uniform(900, 1300), 1.0, 0.01), (r.uniform(2200, 2800), 0.4, 0.006)], r)
        G._place_mono(y, c * r.uniform(0.6, 1.0), tm)
        tm += 1 / rate * r.uniform(0.9, 1.1)
    return fades(y, 0.01, 0.05)


def hoist(dur, r):
    """workers hoist the giant telescope: rope + pulley creaks, a pawl ratchet and a few timber thumps"""
    cr = G.creak(dur, r, 28, 55, G.WOOD, None, 0.25, 0.04, 1.0)
    rt = ratchet(dur * 0.9, r, 14, 7) * 0.8
    y = cr.copy()
    y[: len(rt)] += rt[: len(y)]
    for k, tm in enumerate(np.linspace(0.1, dur - 0.2, 4)):
        G._place_mono(y, W.sand_thud(r, 0.6)[: ns(0.3)] * 0.6, tm)
    return fades(y, 0.01, 0.1)


def laugh(dur, r, base=125.0, rate=5.5, a=1.0, bright=1.0):
    """a man laughing 'ha-ha-ha' / 'heh-heh': pitch-dipping voiced bursts at `rate` per second"""
    n = ns(dur)
    t = np.arange(n) / SR
    env = np.zeros(n)
    f0 = np.full(n, float(base))
    tm = 0.02
    k = 0
    while tm < dur - 0.08:
        L = (1 / rate) * r.uniform(0.9, 1.1)
        m0 = ns(tm)
        m = min(n - m0, ns(L * 0.8))
        if m > 10:
            u = np.linspace(0, 1, m)
            env[m0:m0 + m] = np.maximum(env[m0:m0 + m], np.minimum(1, u / 0.12) * np.exp(-u * 2.2) * (a * (0.75 + 0.25 * r.random())))
            f0[m0:m0 + m] = base * (1.25 - 0.3 * u) * (1 - 0.01 * k)
        tm += L
        k += 1
    forms = G.vowel_track(n, [(0, "a"), (dur, "A")])
    amp = lp(env, 90, 1) * np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.06)
    y = G.vox(f0, forms, amp, r, 1.0, tilt=1.0 / max(bright, 0.3), breath=0.5)
    return fades(y, 0.01, 0.05)


def belly_laugh(dur, r, base=118.0):
    """the old astronomer's big laugh: a ha-ha-ha run that speeds up, then wheezes"""
    y = laugh(dur * 0.8, r, base, 6.0, 1.0)
    wz = G.vox(np.full(ns(dur * 0.2), base * 2.0), G.vowel_track(ns(dur * 0.2), [(0, "i"), (dur * 0.2, "i")]),
               np.sin(np.pi * np.linspace(0, 1, ns(dur * 0.2))) * 0.5, r, 1.0, tilt=1.2, breath=0.4)
    return fades(np.concatenate([y, wz]), 0.01, 0.06)


def crowd_gasp(r, k=6):
    """a crowd drawing in a breath: several overlapping breathy intakes, panned wide"""
    d = 0.5
    out = np.zeros((2, ns(d + 0.2)))
    for i in range(k):
        g = P.gasp(r, r.uniform(0.28, 0.4), r.uniform(0.85, 1.25))
        place(out, pan(g * r.uniform(0.6, 1.0), r.uniform(-0.8, 0.8)), r.uniform(0.0, 0.12))
    return fades(out, 0.01, 0.1)


def oooh(r, dur=0.8, base=190.0):
    """a soft collective 'ooooh' of delight: two voices, rise and settle (woman + man)"""
    out = np.zeros((2, ns(dur)))
    for i, (b_, p) in enumerate([(base, -0.4), (base * 0.62, 0.35), (base * 1.4, 0.0)]):
        n = ns(dur)
        t = np.arange(n) / SR
        f0 = b_ * (1 + 0.12 * np.sin(np.pi * t / dur))
        forms = G.vowel_track(n, [(0, "u"), (dur, "o")])
        amp = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.2
        out += pan(G.vox(f0, forms, amp, r, 1.0, tilt=1.1, breath=0.2, fmax=3500), p) * 0.6
    return fades(out, 0.02, 0.15)


def coin_clink(r):
    """a heavy little coin bag landing with a 'chk-ching': clinks + a short bell ring"""
    d = 0.8
    y = np.zeros(ns(d))
    for i, tm in enumerate([0.0, 0.035, 0.07, 0.11]):
        G._place_mono(y, G.clink(r, r.uniform(3000, 5200), 0.14, 1.0) * r.uniform(0.5, 1.0), tm)
    G._place_mono(y, modal(0.7, [(3520.0, 1.0, 0.25), (5300.0, 0.3, 0.12)], r) * 0.5, 0.05)
    return fades(y, 0.0005, 0.15)


def phone_blip(r, f=1240.0):
    """a soft 'tk' feed-scroll blip (round, short)"""
    d = 0.07
    t = tt(d)
    y = np.sin(phase(f * (1 + 0.05 * np.exp(-t / 0.01)))) * np.exp(-t / 0.014) + 0.3 * np.sin(phase(2 * f)) * np.exp(-t / 0.008)
    return fades(y, 0.0008, 0.015)


def phone_scroll(dur, r):
    """a thumb scrolling a feed: irregular little blips with soft swipes between"""
    n = ns(dur)
    y = np.zeros(n)
    tm = 0.0
    while tm < dur - 0.1:
        G._place_mono(y, phone_blip(r, r.choice([1046.5, 1244.5, 1568.0, 1318.5])) * r.uniform(0.5, 1.0), tm)
        G._place_mono(y, bp(r.standard_normal(ns(0.09)), 900, 3000, 1) * np.sin(np.pi * np.linspace(0, 1, ns(0.09))) * 0.25, tm + 0.12)
        tm += r.uniform(0.22, 0.42)
    return fades(y, 0.005, 0.05)


def magic_swell(dur, r, glints=7):
    """the eyepiece view: a soft airy swell with little rising glass glints (kept dark/low)"""
    sw = G.whoosh(dur, r, 0.55, 300, 2000, 0.9, 0.25, 0.1)
    y = np.zeros(ns(dur))
    y[: len(sw)] += sw[: len(y)]
    for k in range(glints):
        f = 1046.5 * 2 ** (r.choice([0, 2, 4, 7, 9, 12]) / 12)
        G._place_mono(y, modal(0.5, [(f, 0.5, 0.25), (f * 2.76, 0.1, 0.1)], r) * 0.25, dur * (0.15 + 0.7 * k / glints))
    return fades(y, 0.02, 0.2)


def rainbow_sparkle(r, notes=6):
    """a unicorn's mane sparkling: a quick run of tiny bell notes rising (glock)"""
    y = np.zeros(ns(1.4))
    for k in range(notes):
        f = I.m2f(84 + [0, 2, 4, 7, 9, 12][k % 6] + 12 * (k // 6))
        G._place_mono(y, I.glock(f, 0.4, r, 0.8)[: ns(0.7)], 0.07 * k)
    return fades(y, 0.0005, 0.2)


def munch(r, dur=0.8):
    """a unicorn grazing on crystal flowers: soft crunchy chews"""
    return P.chew(r, dur, 3.4, 1.0)


def newsboy(r, base=260.0):
    """a far newsboy shout ('Extra!'): a kid-pitched 'hey!' with a bright ring"""
    seed = 0
    while rng(seed).integers(3) != 2:       # always the short 'HEY!' kind (0.3-0.45 s), never the long 'hur-RAH'
        seed += 1
    return G.hurrah(rng(seed), base, 1.25, True)


def man_bat_wave(r):
    """a tiny friendly man-bat squeak + a couple of flaps as it pops over the Moon's rim"""
    y = np.zeros(ns(0.7))
    G._place_mono(y, B.squeaks(r, 2, 0.1, 0.3) * 0.6, 0.0)
    G._place_mono(y, lp(B.flaps(0.35, r, 12.0, 1.2), 3000, 1), 0.05)
    return fades(y, 0.002, 0.1)


def loop_whee(r):
    """a man-bat loop-de-loop: a soft slide-whistle 'wheee' up, over and down"""
    return I.slide_whistle([(0.0, 79), (0.12, 88), (0.24, 84), (0.36, 91), (0.5, 76)], 0.5, r, vib=0.3)


def hat_doff(r):
    """a top hat tipped: felt brush + a soft thump"""
    y = bp(colored(ns(0.25), r, 0.8), 250, 1600, 1) * np.sin(np.pi * np.linspace(0, 1, ns(0.25))) ** 1.4
    return fades(y, 0.01, 0.06)


def fan_flutter(r, dur=0.8):
    """a lady fanning herself: quick soft paper-fan flutters"""
    n = ns(dur)
    y = np.zeros(n)
    tm = 0.0
    while tm < dur - 0.1:
        G._place_mono(y, bp(r.standard_normal(ns(0.07)), 500, 2600, 1) * np.sin(np.pi * np.linspace(0, 1, ns(0.07))) * 0.7, tm)
        tm += 0.1 * r.uniform(0.85, 1.15)
    return fades(y, 0.01, 0.1)


def pip(r):
    """a floating heart 'pip': a small round bubble"""
    return W.bloop(r) * 0.5


def paper_float(r, dur=1.1):
    """a newspaper drifting upward: slow soft cloth/paper flutters"""
    return P.flap_cloth(r, dur, 5)


def cup_clink(r):
    """a china teacup set on its saucer"""
    return modal(0.35, [(r.uniform(2300, 2700), 1.0, 0.04), (r.uniform(5200, 5900), 0.4, 0.02)], r) * 0.6

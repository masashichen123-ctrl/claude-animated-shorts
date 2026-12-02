# Sound effects specific to "The War of the Bucket" (own numpy synthesis): shield clangs, a small-army cheer, rope creaks and wooden
# thuds, cute bell 'tings', marching stomps, domino helmet clatter, camera shutter clicks, flag flips, an "ahh" aria hint, applause.
# Generic helpers come from sfx_gen / sfx_bat / sfx_emu / sfx_whale / sfx_pig / sfx_moon (earlier shorts).
import numpy as np
from dsp import (SR, TAU, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, widen, place, peq)
import sfx_gen as G
import sfx_bat as B
import sfx_emu as E
import sfx_whale as W
import sfx_pig as P
import sfx_moon as M
import instruments as I


def shield_clang(r, size=1.0, dark=1.0):
    """one wooden-and-iron shield clang: a round 'bonk' (wood + iron boss), tonal partials low so it sits dark"""
    d = 0.5
    t = tt(d)
    f = r.uniform(380, 560)
    y = modal(d, [(f, 1.0, 0.09), (f * 2.31, 0.6, 0.06), (f * 3.9, 0.35 / dark, 0.035), (f * 5.7, 0.2 / dark, 0.02)], r)
    y += np.exp(-t / 0.03) * np.sin(phase(r.uniform(110, 150) * (1 + 0.3 * np.exp(-t / 0.01)))) * 0.9
    y += bp(r.standard_normal(len(t)), 500, 4500, 1) * np.exp(-t / 0.004) * 0.7
    return fades(y * size, 0.0005, 0.08)


def clash_cloud(dur, r, rate=5.0, size=1.0):
    """a whole battle's worth of shields, clubs and helmets bonking comically: random clangs + a low murmur of scuffle"""
    n = ns(dur)
    out = np.zeros((2, n))
    tm = r.uniform(0, 0.15)
    while tm < dur - 0.3:
        a = r.uniform(0.35, 1.0)
        place(out, pan(shield_clang(r, a * size, 1.4), r.uniform(-0.8, 0.8)), tm)
        tm += r.exponential(1 / rate) * 0.8 + 0.07
    out += pan(lp(colored(n, r, 1.0), 600, 2) * 0.35 * (0.6 + 0.4 * smooth_noise(n, r, 3.0)), 0.0)
    return fades(out, 0.03, 0.2)


def cheer(dur, r, people=7, base=(130, 230), kid=0.25):
    """a small cheerful army cheering: overlapping 'hurrah / hooray / hey' voices (formant synthesis), dark-ish"""
    n = ns(dur)
    out = np.zeros((2, n))
    for p in range(people):
        b0 = r.uniform(*base)
        sc = 1.25 if r.uniform() < kid else r.uniform(0.95, 1.1)
        x = G.hurrah(r, b0, sc, sc > 1.2)
        k = r.uniform(0, max(0.01, dur * 0.55))
        pos = int(r.uniform(-0.8, 0.8) * 100) / 100
        place(out, pan(lp(x, 3500, 1) * r.uniform(0.5, 1.0), pos), k)
    return fades(out / np.sqrt(people) * 1.6, 0.02, 0.2)


def rope_creak(dur, r, lo=40, hi=80, level=1.0):
    return fades(G.creak(dur, r, lo, hi, G.WOOD, None, 0.25, 0.04, 1.0) * level, 0.01, 0.1)


def wood_thud(r, size=1.0, f=150.0):
    """a bucket / crate set on stone or wood: round knock with a short woody ring"""
    d = 0.45
    t = tt(d)
    y = np.exp(-t / 0.05) * np.sin(phase(f * 0.6 * (1 + 0.5 * np.exp(-t / 0.012)))) * 1.1
    y += modal(d, [(f * 1.55, 0.7, 0.05), (f * 3.1, 0.35, 0.03), (f * 5.2, 0.15, 0.015)], r)
    y += lp(r.standard_normal(len(t)), 1800, 1) * np.exp(-t / 0.006) * 0.4
    return fades(y * size, 0.0005, 0.08)


def bucket_clank(r, size=1.0):
    """the iron handle of the bucket clanking on its rope ring + a drip or two"""
    d = 0.7
    y = np.zeros(ns(d))
    G._place_mono(y, modal(0.5, [(r.uniform(880, 1000), 1.0, 0.07), (r.uniform(2150, 2400), 0.5, 0.04), (r.uniform(3400, 3800), 0.25, 0.02)], r) * 0.6, 0.0)
    for tm in (0.12, 0.31, 0.45):
        f = r.uniform(900, 1500)
        tdr = np.arange(ns(0.05)) / SR
        G._place_mono(y, np.sin(phase(f * (1 + 2 * tdr))) * np.exp(-tdr / 0.01) * 0.3, tm)
    return fades(y * size, 0.001, 0.1)


def ting(r, f=1760.0, d=1.4, size=1.0):
    """cute bell 'ting': a small bright bell, soft attack, two inharmonic partials"""
    t = tt(d)
    y = modal(d, [(f, 1.0, 0.5), (f * 2.76, 0.28, 0.2), (f * 5.4, 0.07, 0.07)], r)
    y += hp(r.standard_normal(len(t)), 4500) * np.exp(-t / 0.0006) * 0.12
    return fades(y * 0.5 * size, 0.0005, 0.12)


def trophy_ping(r):
    """a little golden cup popping up: a two-note glock ping + a sparkle"""
    y = np.zeros(ns(1.4))
    for tm, f in [(0.0, 1318.5), (0.09, 1975.5)]:
        G._place_mono(y, I.glock(f, 0.5, r, 1.0)[: ns(1.0)], tm)
    for k in range(4):
        G._place_mono(y, ting(r, 3136.0 * 2 ** ([0, 4, 7, 12][k] / 12), 0.5, 0.18), 0.2 + 0.06 * k)
    return fades(y, 0.0005, 0.2)


def stomps_col(r, men=18, size=1.0):
    x, pre = E.parade_step(r, men, 0.009, 0.5, 0.15)
    return x * size, pre


def domino_clatter(r, dur=1.0):
    """soldiers toppling like dominoes: wooden 'tock' knocks cascading, with metal helmet bongs and a rolling helmet"""
    n = ns(dur)
    y = np.zeros((2, n))
    tm, g = 0.0, 0.25
    k = 0
    while tm < dur * 0.6:
        f = r.uniform(420, 800)
        tock = modal(0.2, [(f, 1.0, 0.03), (f * 2.4, 0.4, 0.02), (f * 4.1, 0.2, 0.01)], r) + np.exp(-tt(0.2) / 0.03) * np.sin(phase(r.uniform(100, 150))) * 0.6
        place(y, pan(tock * (0.5 + 0.5 * min(1, k / 4)) * r.uniform(0.6, 1.0), -0.6 + 1.2 * min(1, tm / (dur * 0.6))), tm)
        if k % 3 == 1:
            place(y, pan(shield_clang(r, 0.35, 1.0)[: ns(0.3)], r.uniform(-0.7, 0.7)), tm + 0.02)
        tm += 0.085 * (0.92 ** k) + 0.02
        k += 1
    roll = W.hubcap_roll(r, 0.6)
    place(y, pan(roll * 0.5, 0.4), dur * 0.5)
    return fades(y, 0.002, 0.15)


def wah_down(r, dur=0.7):
    """a soft, sad slide-trombone 'waaah' (only in sfx if needed; mostly the score does it)"""
    return I.slide_whistle([(0.0, 74), (0.15, 73.5), (dur, 62)], 0.35, r, vib=0.3) * 0.5


def shutter(r, size=1.0):
    """a phone / camera shutter: two tiny clicks + a faint 'bloop' of a digital chirp"""
    d = 0.22
    y = np.zeros(ns(d))
    for tm, f in [(0.0, 2100), (0.045, 3300)]:
        G._place_mono(y, modal(0.05, [(f * r.uniform(0.95, 1.05), 1.0, 0.006), (f * 2.3, 0.4, 0.004)], r), tm)
    G._place_mono(y, fades(np.sin(phase(np.linspace(1900, 2600, ns(0.05)))) * 0.2, 0.002, 0.02), 0.09)
    return fades(y * size, 0.0003, 0.03)


def flag_flip(r, size=1.0):
    """the castle flag flips over: a cloth 'fwap' and a soft rope-rattle of the pole"""
    y = P.flag_snap(r, 1.0)
    return fades(y * size, 0.0005, 0.08)


def aria(dur, r, f0=587.33):
    """a synthesized soprano 'ahh' hint: formant voice with vibrato, a short arch (a soft pad-like phrase, not a sample)"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    notes = np.interp(u, [0, 0.25, 0.55, 0.8, 1.0], [0, 0, 4, 7, 7])
    f = f0 * 2 ** (notes / 12) * (1 + 0.012 * np.sin(TAU * 5.6 * t) * np.clip(t / 0.4, 0, 1))
    forms = G.vowel_track(n, [(0, "a"), (dur, "a")])
    # a soft hint under "opera was made about" (the last word 'it' is very quiet, so it ducks out of the way), then it opens out
    # into the narration gap that follows
    shape = np.interp(t, [0, 0.9, 1.0, 1.5, 1.52, 1.62], [0.16, 0.14, 0.004, 0.004, 0.004, 0.7])
    amp = np.clip(t / 0.35, 0, 1) * np.clip((dur - t) / 0.2, 0, 1) ** 1.5 * shape
    y = G.vox(f, forms, amp, r, 1.12, tilt=1.0, breath=0.12, fmax=4500)
    return fades(y, 0.02, 0.2)


def applause_swell(dur, r, people=34, peak=0.5):
    n = ns(dur)
    t = np.arange(n) / SR
    env = np.minimum(1, t / (dur * peak)) ** 1.5 * np.clip((dur - t) / (dur * 0.3), 0, 1)
    return G.applause(dur, r, people, env)


def page_glow(dur, r):
    """a page lighting up: a warm airy shimmer rising (dark)"""
    return M.magic_swell(dur, r, 6)


def bucket_pop(r):
    """a tiny bucket popping out of the page: a round 'bloop' + a wooden knock"""
    y = np.zeros(ns(0.4))
    G._place_mono(y, W.bloop(r), 0.0)
    G._place_mono(y, wood_thud(r, 0.5, 220.0)[: ns(0.25)], 0.1)
    return fades(y, 0.001, 0.05)

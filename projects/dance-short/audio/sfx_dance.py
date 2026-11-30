# Story-specific sound generators for "The Dancing Plague": built from the shared kit (sfx_gen / sfx_chicago / sfx_marathon / sfx_vault ...).
import numpy as np
from dsp import SR, TAU, ns, tt, rng, lp, hp, bp, pan, st, place, fades, phase, colored, smooth_noise
import instruments as I
import sfx_gen as G
import sfx_chicago as C
import sfx_marathon as M
import sfx_vault as V
import sfx_bat as B
import sfx_whale as W
import sfx_emu as E


def _mix(n, parts):
    out = np.zeros(n)
    for x, t in parts:
        i = ns(t)
        a, b = max(0, i), min(n, i + len(x))
        if b > a:
            out[a:b] += x[a - i: b - i]
    return out


def steps(r, times, dark=1800, soft=1.0, kind="cobble", amps=None):
    """a run of footsteps / heel clicks at the given times (s, relative to the event start)"""
    n = ns(max(times) + 0.4)
    parts = []
    for i, t in enumerate(times):
        a = (amps[i] if amps else 1.0) * r.uniform(0.8, 1.0)
        x = V.cobble_step(r, soft) if kind == "cobble" else E.heel_click(r)
        parts.append((np.asarray(x, float) * a, t))
    return fades(lp(_mix(n, parts), dark, 2), 0.002, 0.03)


def dance_steps(r, t0, t1, bpm=138.0, dark=1800, off_amp=0.6):
    """Frau Troffea's heels on the cobbles: a step on every beat, a lighter one on the off-beat (eighths)"""
    E_ = 60.0 / bpm / 2
    k = int((t1 - t0) / E_) + 1
    times = [i * E_ for i in range(k) if i * E_ <= t1 - t0]
    amps = [1.0 if i % 2 == 0 else off_amp for i in range(len(times))]
    return steps(r, times, dark, 1.0, "cobble", amps)


def purse_chink(r):
    """a heavy purse changing hands: a dull coin-bag thump and a short shower of coin chinks"""
    n = ns(0.8)
    thump = np.asarray(V.coin_bag_thump(r, 1.0), float)
    chinks = np.asarray(V.coin_chinks(r), float)
    return fades(lp(_mix(n, [(thump, 0.0), (chinks * 0.8, 0.02)]), 5000, 1), 0.002, 0.05)


def band_tuning(r, dur=1.0):
    """fiddles and pipes tuning up: a few bowed notes sliding in, a pipe squawk, a drone growl (quiet, round)"""
    n = ns(dur)
    parts = []
    for t, m, d in ((0.0, 55, 0.22), (0.28, 62, 0.2), (0.52, 69, 0.22), (0.8, 76, 0.18)):
        x = I.fiddle(I.m2f(m), d, 0.5, r, vib=0.3, slide=lambda tt_, m=m: 40 * np.clip(tt_ / 0.15, 0, 1))
        parts.append((x, t))
    parts.append((I.reed(I.m2f(50), 0.28, 0.5, r, 0.06) * 0.8, 0.12))
    parts.append((I.drone([I.m2f(38)], 0.9, 0.5, r, att=0.2, rel=0.2) * 1.4, 0.0))
    return fades(lp(_mix(n, parts), 3500, 1), 0.01, 0.1)


def saw(dur, r, strokes=0.28):
    """a carpenter's saw: push / pull strokes of rasping noise"""
    n = ns(dur)
    t = np.arange(n) / SR
    stroke = 0.5 + 0.5 * np.sin(TAU * t / (2 * strokes))
    x = bp(r.standard_normal(n), 1200, 4800, 1) * (0.35 + 0.65 * stroke) * (0.8 + 0.2 * np.sin(TAU * 170 * t))
    x += lp(r.standard_normal(n), 400, 1) * 0.1
    return fades(x, 0.05, 0.1)


def hammer_train(r, times, big=0.8, dark=1500):
    n = ns(max(times) + 0.9)
    parts = [(np.asarray(G.hammer_hit(r, big), float) * r.uniform(0.85, 1.0), t) for t in times]
    return fades(lp(_mix(n, parts), dark, 2), 0.002, 0.05)


def plank_crash(r, dark=1400):
    """a stage coming down: timber tearing, wood cracks, planks clattering on the ground"""
    n = ns(1.4)
    parts = [(np.asarray(G.timber_tear(r, 0.6), float), 0.0), (np.asarray(G.wood_crack(r), float) * 0.8, 0.12),
             (np.asarray(W.crate_stack(r, 1.4), float), 0.3), (np.asarray(W.crate_stack(r, 0.9), float) * 0.7, 0.62),
             (np.asarray(G.wood_crack(r), float) * 0.5, 0.9)]
    return fades(lp(_mix(n, parts), dark, 2), 0.004, 0.12)


def door_boom(r):
    """the big guildhall doors swing open: a long low creak, then a heavy boom as they hit the wall"""
    n = ns(1.6)
    parts = [(np.asarray(G.creak(0.9, r, 70, 120, scale=0.55), float) * 3.0, 0.0), (lp(np.asarray(W.boom_hit(r), float).mean(0), 700, 2) * 1.0, 0.7)]
    return fades(lp(_mix(n, parts), 1500, 2), 0.01, 0.2)


def swishes(r, times, dark=2200):
    n = ns(max(times) + 0.6)
    parts = [(np.asarray(G.whoosh(0.34, r, 0.45, 500, 3200, 0.9, 0.3, 0.2), float).mean(0) if np.ndim(G.whoosh(0.1, r)) > 1 else np.asarray(G.whoosh(0.34, r, 0.45, 500, 3200, 0.9, 0.3, 0.2), float), t) for t in times]
    return fades(lp(_mix(n, parts), dark, 2), 0.01, 0.1)


def star_chimes(r, k=4, gap=0.075):
    n = ns(0.4 + gap * k + 1.0)
    parts = [(I.glock(I.m2f(m), 0.5, r, 0.9), i * gap) for i, m in enumerate([93, 97, 100, 105, 98][:k])]
    return fades(_mix(n, parts), 0.002, 0.2)


def wobble(r, dur=0.8):
    """a dizzy wobbling 'woo-ooo-ooo': a swaying low sine, dark"""
    n = ns(dur)
    t = np.arange(n) / SR
    f = 250 * (1 + 0.28 * np.sin(TAU * 3.2 * t) - 0.3 * t / dur)
    y = np.sin(phase(f)) + 0.3 * np.sin(2 * phase(f))
    return fades(lp(y, 900, 2) * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.7, 0.01, 0.05)


def flops(r, times, size=1.0):
    n = ns(max(times) + 0.6)
    parts = [(np.asarray(M.flop_thud(r, size * r.uniform(0.8, 1.1), 800), float), t) for t in times]
    return fades(_mix(n, parts), 0.002, 0.05)


def drum_thud(r, size=1.0):
    """the X stamped on a drum: a stamp thud over a hollow drum boom"""
    x = np.asarray(B.stamp(r), float)
    d = np.asarray(I.bass_drum(0.9, r, 0.6, 90.0), float)
    n = max(len(x), len(d))
    out = np.zeros(n)
    out[: len(x)] += x * 0.7
    out[: len(d)] += d
    return fades(lp(out, 1200, 2), 0.002, 0.08)


def paper_rustle(dur, r):
    """a chart being waved and rustled: paper flutters of soft noise"""
    n = ns(dur)
    u = np.arange(n) / SR
    x = bp(colored(n, r, 0.4), 900, 5500, 1) * (0.3 + 0.7 * np.abs(smooth_noise(n, r, 9.0))) * np.sin(np.pi * np.clip(u / dur, 0, 1)) ** 0.6
    return fades(x, 0.04, 0.1)


def prayer(dur, r, level=1.0):
    """a hushed murmur of praying voices (dark)"""
    return C.murmur(dur, r, 6, level, 700)


def crowd_feet(dur, r, rate=5.5, people=14, dark=1500, murmur=0.6):
    return st(M.frantic_feet(dur, r, rate, dark)) * 0.8 + C.murmur(dur, r, people, murmur, dark)


def sway_murmur(dur, r):
    return C.murmur(dur, r, 9, 1.0, 900)


def applause_swell(r, dur=1.3):
    """a small round of applause that swells and fades"""
    x = st(G.applause(dur, r, 14))
    t = np.arange(x.shape[1]) / SR
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.2
    return fades(x * env[None, :], 0.02, 0.1)

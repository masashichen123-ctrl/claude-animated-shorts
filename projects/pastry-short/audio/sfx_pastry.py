# Sound effects specific to "The Pastry War" (own numpy synthesis): a ship's creak and sea, a soft cartoon cannon boom, a bouncy
# pastry boing, a shop doorbell, a tray-of-pastries crash, an alarm bell and a siren wail, a scroll unrolling, a coin tower, a
# bill stamp, a harbour wall of ships, cartoon broadsides, popping bricks, a flag raise, a tea cup clink, a handshake and a relieved
# sigh, a coin bag thud, montage ticks, a pastry bite crunch. Generic helpers come from sfx_gen / sfx_bat / sfx_emu / sfx_whale /
# sfx_pig / sfx_moon / sfx_bucket (earlier shorts). Every generator returns a mono or stereo clip (peaks are normalised by sfx.py).
import numpy as np
from dsp import (SR, TAU, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, widen, place, peq)
import sfx_gen as G
import sfx_bat as B
import sfx_emu as E
import sfx_whale as W
import sfx_pig as P
import sfx_moon as M
import sfx_bucket as K
import instruments as I


def _env(n, att, tau):
    t = np.arange(n) / SR
    return (1 - np.exp(-t / att)) * np.exp(-t / tau)


def sails_creak(dur, r):
    """a wooden ship under sail: slow timber creaks, a rope groan and a flap of canvas (dark)"""
    n = ns(dur)
    y = np.zeros((2, n))
    place(y, pan(K.rope_creak(dur * 0.8, r, 38, 70, 0.9), -0.3), 0.0)
    place(y, pan(K.rope_creak(dur * 0.6, r, 55, 95, 0.6), 0.4), dur * 0.3)
    for tm in (0.5 * dur, 0.85 * dur):
        place(y, pan(P.flap_cloth(r, 0.4, 2) * 0.6, r.uniform(-0.5, 0.5)), tm)
    return fades(y, 0.05, 0.2)


def cannon_boom(r, size=1.0, dark=1.0):
    """a CARTOON cannon: a round sub 'whoomp' with a short soft noise puff and a tiny wooden 'tok' (never a harsh crack).
    dark=1 keeps everything under ~250 Hz + a murmur; dark<1 lets a little more body through"""
    d = 1.1
    n = ns(d)
    t = np.arange(n) / SR
    sub = np.sin(phase(52 * (1 + 1.3 * np.exp(-t / 0.05)))) * (1 - np.exp(-t / 0.003)) * np.exp(-t / 0.2) * 1.3
    body = np.sin(phase(130 * (1 + 0.6 * np.exp(-t / 0.03)))) * np.exp(-t / 0.09) * 0.8
    puff = lp(colored(n, r, 1.2), 600 / dark, 2) * (1 - np.exp(-t / 0.012)) * np.exp(-t / 0.16) * 0.7
    tok = bp(r.standard_normal(n), 300, 1200, 1) * np.exp(-t / 0.008) * 0.25
    y = sub + body + puff + tok
    return fades(widen(lp(y, 900 / dark, 2), r, 6, 0.3) * size, 0.0, 0.2)


def smoke_whoomf(r, size=1.0):
    """a big soft cartoon smoke puff 'fwoomf' (dark, airy)"""
    return fades(P.smoke_puff(r, 1.1, size) * 1.0, 0.003, 0.2)


def pastry_boing(r):
    """a bouncy pastry boing: two quick springy hops of descending size"""
    y = np.zeros(ns(1.1))
    G._place_mono(y, E.spring_boing(r, 0.7) * 0.9, 0.0)
    G._place_mono(y, E.spring_boing(r, 0.5)[: ns(0.4)] * 0.4 * np.linspace(1, 0.2, ns(0.4)), 0.34)
    return fades(y, 0.002, 0.15)


def doorbell(r, dur=1.0):
    """a shop door's little bell on a spring: a bright jangle then two soft rings"""
    y = np.zeros(ns(dur + 0.4))
    for k, (tm, f) in enumerate([(0.0, 2349.0), (0.07, 3136.0), (0.16, 2637.0), (0.30, 3136.0), (0.46, 2349.0)]):
        G._place_mono(y, modal(0.7, [(f * r.uniform(0.99, 1.01), 1.0, 0.25), (f * 2.76, 0.3, 0.1), (f * 5.4, 0.08, 0.04)], r) * (0.9 ** k) * 0.5, tm)
    G._place_mono(y, hp(r.standard_normal(ns(0.1)), 3500) * np.exp(-tt(0.1) / 0.02) * 0.1, 0.0)
    return fades(y, 0.0005, 0.25)


def door_burst(r):
    """the shop door bursting open: a dark wooden bump + a creak (low)"""
    y = np.zeros(ns(0.6))
    G._place_mono(y, K.wood_thud(r, 1.0, 110.0)[: ns(0.4)], 0.0)
    G._place_mono(y, K.rope_creak(0.3, r, 120, 200, 0.4), 0.15)
    return fades(y, 0.001, 0.1)


def tray_crash(r, part="all"):
    """a tray of pastries flying: a tinny tray clatter on the floor, soft squishy splats and a few crumbs. part: 'low' = the dark
    thump + a muffled splat (sits under a spoken word), 'high' = the clear clatter + tin ring + splat tail (moved into a gap)"""
    d = 1.3
    n = ns(d)
    t = np.arange(n) / SR
    y = np.zeros(n)
    if part in ("low", "all"):
        G._place_mono(y, K.wood_thud(r, 1.0, 95.0)[: ns(0.35)] * 1.2, 0.0)
        G._place_mono(y, lp(W.splat(r, 0.9, 600), 600, 2)[: ns(0.5)], 0.05)
    if part in ("high", "all"):
        for k, tm in enumerate([0.0, 0.13, 0.22, 0.31, 0.38, 0.45, 0.5]):
            f = r.uniform(900, 1700) * (1 + 0.1 * k)
            G._place_mono(y, modal(0.35, [(f, 1.0, 0.12 / (1 + 0.5 * k)), (f * 2.45, 0.5, 0.06), (f * 4.3, 0.2, 0.03)], r) * (0.8 ** k) * 0.7, tm)
        G._place_mono(y, W.splat(r, 0.8, 2500)[: ns(0.6)] * 0.8, 0.16)
        for tm in r.uniform(0.2, 0.9, 8):
            G._place_mono(y, G.clink(r, r.uniform(1500, 3200), 0.06, 0.4) * 0.2, tm)
    return fades(y, 0.0005, 0.25)


def alarm_bell(dur, r, ring_rate=13.0, f=1130.0):
    """a fire-alarm style ringing bell: the clapper hammering a bell at ring_rate Hz, a warm resonant ring (dark partials)"""
    n = ns(dur)
    y = np.zeros(n)
    tm = 0.0
    k = 0
    while tm < dur - 0.05:
        hit = modal(0.25, [(f, 1.0, 0.09), (f * 2.4, 0.35, 0.04), (f * 0.5, 0.25, 0.1)], r) * (1.0 if k % 2 == 0 else 0.8)
        G._place_mono(y, hit, tm)
        tm += 1 / ring_rate * r.uniform(0.95, 1.05)
        k += 1
    return fades(y, 0.01, 0.3)


def siren(dur, r, f_lo=420.0, f_hi=720.0, rate=1.5):
    """a soft cartoon wailing siren: a rounded sine-ish tone sliding between f_lo and f_hi"""
    n = ns(dur)
    t = np.arange(n) / SR
    f = f_lo + (f_hi - f_lo) * 0.5 * (1 - np.cos(TAU * rate * t))
    ph = phase(f)
    y = np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.1 * np.sin(3 * ph)
    y = lp(y, 1800, 2)
    return fades(y * np.minimum(1, t / 0.1) * np.minimum(1, (dur - t) / 0.2), 0.02, 0.2)


def scroll_unroll(dur, r):
    """a giant bill scroll unrolling: a papery whirr that accelerates and rolls across the floor, ending in a soft thump"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    rate = 18 + 40 * u
    pulses = (np.sin(phase(rate)) > 0.1).astype(float)
    paper = bp(colored(n, r, 0.4), 700, 4500, 1) * (0.5 + 0.5 * smooth_noise(n, r, 25.0))
    flut = lp(pulses, 400, 1)
    env = np.minimum(1, t / 0.05) * np.clip((dur - t) / 0.25, 0, 1)
    y = (paper * (0.35 + 0.65 * flut) * 1.0) * env
    thump = np.zeros(n)
    G._place_mono(thump, K.wood_thud(r, 0.7, 90.0)[: ns(0.3)], dur - 0.25)
    return fades(y * 0.8 + thump * 0.8, 0.01, 0.1)


def coin_tower(dur, r, n_coins=12):
    """big gold coins stacking into a tower: clinks that climb in pitch as the stack grows, then a soft settle"""
    y = np.zeros(ns(dur + 0.6))
    for k in range(n_coins):
        tm = dur * (k / n_coins) ** 0.9
        f = 2200 * (1 + 0.035 * k) * r.uniform(0.98, 1.02)
        c = modal(0.4, [(f, 1.0, 0.07), (f * 1.52, 0.6, 0.05), (f * 2.9, 0.3, 0.03)], r) * 0.5
        G._place_mono(c, G.clink(r, f * 1.3, 0.08, 0.5) * 0.4, 0.0)
        c += np.exp(-tt(0.4) / 0.015) * np.sin(phase(r.uniform(190, 260))) * 0.4
        G._place_mono(y, c * r.uniform(0.7, 1.0), tm)
    return fades(y, 0.002, 0.3)


def coin_cascade(r):
    """a final clatter of loose coins settling on the tower: a handful of quick clinks"""
    y = np.zeros(ns(0.7))
    for tm in np.sort(r.uniform(0, 0.3, 9)):
        G._place_mono(y, G.clink(r, r.uniform(2800, 5000), 0.1, 0.8) * r.uniform(0.3, 0.8), tm)
    return fades(y, 0.001, 0.2)


def bill_stamp_low(r):
    """the bill stamp: a dark round THUD (nothing above ~350 Hz)"""
    return fades(P.stamp_thud(r)[: ns(0.4)], 0.0, 0.18)


def bill_stamp_high(r):
    """the bill stamp's slap + a papery ink 'chk' and the bill's rustle, for the gap after the word"""
    y = B.stamp(r)[: ns(0.45)] * 0.7
    G._place_mono(y, bp(r.standard_normal(ns(0.3)), 1500, 5500, 1) * np.exp(-tt(0.3) / 0.06) * 0.15, 0.05)
    return fades(y, 0.0005, 0.1)


def harbour_waves(dur, r):
    """rolling harbour waves: surf swells + a hull slosh (dark)"""
    return fades(W.surf(dur, r, 0.5), 0.2, 0.3)


def hull_knock(r, size=1.0):
    """a wooden ship's hull bumping its neighbour: round timber knock + a short creak"""
    y = np.zeros(ns(0.6))
    G._place_mono(y, K.wood_thud(r, size, r.uniform(85, 120))[: ns(0.4)], 0.0)
    G._place_mono(y, K.rope_creak(0.35, r, 60, 110, 0.5), 0.05)
    return fades(y, 0.001, 0.15)


def brick_shower(dur, r, n_pops=14, dark=False):
    """stone blocks popping into the air like toys: bouncy pops (a little 'bloop' + a stone 'tonk') cascading, random pitch"""
    y = np.zeros((2, ns(dur + 0.4)))
    for k in range(n_pops):
        tm = r.uniform(0, dur * 0.85) ** 1.0
        f = r.uniform(380, 900)
        tonk = modal(0.2, [(f, 1.0, 0.04), (f * 2.2, 0.4, 0.02)], r) + np.exp(-tt(0.2) / 0.02) * np.sin(phase(r.uniform(150, 260))) * 0.5
        pop = np.sin(phase(f * 0.7 * (1 + 0.8 * np.exp(-tt(0.1) / 0.02)))) * np.exp(-tt(0.1) / 0.03) * 0.4
        x = tonk
        x[: len(pop)] += pop
        place(y, pan(x * r.uniform(0.5, 1.0), r.uniform(-0.8, 0.8)), tm)
    if dark:
        y = lp(y, 900, 2)
    return fades(y, 0.002, 0.2)


def flag_raise(dur, r):
    """a flag hauled up a pole: a pulley rattle and a cloth flap, ending in a taut 'fwap' (dark-ish)"""
    n = ns(dur)
    y = np.zeros((2, n))
    place(y, pan(M.ratchet(dur * 0.7, r, 14.0, 20.0) * 0.5, 0.2), 0.0)
    place(y, pan(P.flag_snap(r, 1.0), 0.0), dur * 0.7)
    return fades(y, 0.01, 0.1)


def cup_set(r):
    """a china teacup set on its saucer: a clink + a tiny spoon tinkle"""
    y = np.zeros(ns(0.6))
    G._place_mono(y, M.cup_clink(r) * 1.4, 0.0)
    G._place_mono(y, M.cup_clink(r) * 0.5, 0.11)
    G._place_mono(y, G.clink(r, 3600, 0.1, 0.5) * 0.3, 0.2)
    return fades(y, 0.0005, 0.1)


def handshake(r):
    """two hands clasping over a scroll: a soft cloth grab + two gentle pumps (dark)"""
    y = np.zeros(ns(0.9))
    G._place_mono(y, lp(P.flap_cloth(r, 0.3, 1), 900, 2) * 0.9, 0.0)
    for tm in (0.18, 0.42, 0.62):
        G._place_mono(y, K.wood_thud(r, 0.35, 190.0)[: ns(0.2)] * 0.6, tm)
        G._place_mono(y, lp(bp(r.standard_normal(ns(0.1)), 400, 1800, 1) * np.exp(-tt(0.1) / 0.03) * 0.3, 900, 2), tm)
    return fades(y, 0.002, 0.2)


def sigh(r, dur=0.9, level=1.0):
    """a relieved sigh: breath through a slowly closing 'ahh' (noise through two moving formants, falling)"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    nz = r.standard_normal(n)
    y = np.zeros(n)
    for f0, f1, q, g in [(780, 520, 5.0, 1.0), (1250, 900, 6.0, 0.5)]:
        f = f0 + (f1 - f0) * u
        # time-varying resonator via block bandpass
        blk = ns(0.03)
        for a in range(0, n - blk, blk):
            fc = float(f[a])
            seg = bp(nz[max(0, a - blk): a + 2 * blk], fc * 0.85, fc * 1.18, 1)
            y[a:a + blk] += seg[min(a, blk): min(a, blk) + blk][: len(y[a:a + blk])] * g
    env = np.sin(np.pi * np.clip(u, 0, 1)) ** 1.4 * (1 - 0.5 * u)
    return fades(lp(y, 2500, 2) * env * level, 0.05, 0.25)


def coin_bag_low(r):
    """a heavy coin bag landing: a dark round thud (sub) + a muffled rustle of coins"""
    y = np.zeros(ns(0.7))
    G._place_mono(y, K.wood_thud(r, 1.1, 78.0)[: ns(0.4)], 0.0)
    G._place_mono(y, lp(M.coin_clink(r), 1100, 2) * 0.4, 0.04)
    return fades(y, 0.0005, 0.2)


def montage_tick(r, size=1.0):
    """a quick montage tick: a clockwork-ish 'tk' with a soft woodblock body (mid-high)"""
    y = B.tick(r, False, size)
    z = np.zeros(ns(0.1))
    G._place_mono(z, y, 0.0)
    G._place_mono(z, I.woodblock(0.35, r, 1050.0, 0.08)[: ns(0.08)], 0.0)
    return fades(z, 0.0005, 0.03)


def shrink_pop(r):
    """a picture shrinking into a tiny icon: a quick falling 'bwip' + a pop (dark-ish)"""
    d = 0.22
    t = tt(d)
    y = np.sin(phase(900 * np.exp(-t / 0.07) + 220)) * np.exp(-t / 0.07) * 0.8
    y += np.exp(-np.maximum(t - 0.12, 0) / 0.02) * (t > 0.12) * np.sin(phase(380)) * 0.3
    return fades(lp(y, 2200, 2), 0.002, 0.04)


def bite_crunch(r):
    """a satisfied bite into a flaky cream pastry: a crisp crackle of shell (a few quick noise bursts), a soft cream squish and a
    low chomp"""
    d = 0.7
    n = ns(d)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for tm in np.sort(r.uniform(0.0, 0.14, 14)):
        L = ns(r.uniform(0.004, 0.012))
        burst = bp(r.standard_normal(L), r.uniform(1800, 3200), r.uniform(4000, 6500), 1) * np.exp(-np.arange(L) / SR / 0.003)
        G._place_mono(y, burst * r.uniform(0.4, 1.0), tm)
    y *= 0.9
    chomp = np.sin(phase(150 * (1 + 0.5 * np.exp(-t / 0.02)))) * np.exp(-t / 0.05) * 0.9
    sq = bp(colored(n, r, 0.8), 300, 1600, 1) * np.clip((t - 0.06) / 0.04, 0, 1) * np.exp(-np.maximum(t - 0.06, 0) / 0.08) * 0.35
    return fades(y + chomp + sq, 0.0005, 0.2)


def sea_ambience_parts(close=0.6):
    return lambda d, r: W.surf(d, r, close)

# New sound generators for "The Great Stink" (London 1858): the green stink (drone, squelchy swells, queasy wobble), clothes pegs,
# despatch-box bang, the Thames (lap, barges, gulls), toilet flush + pipes + drips, sun + thermometer, the cauldron river + ladle,
# sniffs, velvet curtains in chemicals, tickle + hat pop, the Stygian ferry + lantern, stink-monster squeaks, calendar flips,
# ward murmur + coughs + funeral-cart creak, yawn + newspaper, boot stampede, stamp + coins + till, map, tunnel (echo, pickaxe, shovels,
# stream), beam engine, countryside, teacup. Built on the shared kit (dsp / sfx_gen / sfx_emu / sfx_bat / sfx_marathon / sfx_chicago /
# sfx_whale / sfx_pigeon / sfx_vault).
import numpy as np
from dsp import (SR, TAU, ns, tt, rng, lp, hp, bp, reson, colored, smooth_noise, fades, phase, modal, pan, st, place, widen,
                 make_ir, convolve_st)
import sfx_gen as G
import sfx_emu as E
import sfx_bat as B
import sfx_marathon as M
import sfx_chicago as C
import sfx_whale as W
import sfx_pigeon as P
import sfx_vault as V


def _env(n, att, tau):
    t = np.arange(n) / SR
    return (1 - np.exp(-t / max(att, 1e-4))) * np.exp(-t / tau)


def _pm(buf, x, t):
    G._place_mono(buf, x, t)


# ================================================================ the green stink
def stink_drone(dur, r, level=1.0):
    """the growing low 'stink' drone: a hollow 52 / 55 / 78 Hz cluster beating slowly with a queasy 0.6 Hz sway + dark brown noise"""
    n = ns(dur)
    t = np.arange(n) / SR
    out = np.zeros((2, n))
    sway = 1 + 0.35 * np.sin(TAU * 0.6 * t + 1.0)
    for ch, (f1, f2, f3) in enumerate(((52.0, 55.3, 78.0), (52.8, 54.6, 77.0))):
        y = np.sin(phase(np.full(n, f1) * (1 + 0.01 * np.sin(TAU * 0.4 * t)))) + np.sin(phase(np.full(n, f2))) + 0.6 * np.sin(phase(np.full(n, f3)))
        y += 0.35 * np.sin(phase(np.full(n, f1 * 2.01)) + 0.7)
        y += lp(colored(n, r, 2.0), 220, 2) * 0.9
        y = reson(y, 140, 1.2) * 0.5 + y
        out[ch] = y * sway
    return lp(out, 420, 2) * 0.55 * level


def squelch_swell(dur, r, level=1.0):
    """a green cloud rolling in: slow squelchy swell of dark gurgles + a gooey resonance gliding up (all below ~700 Hz)"""
    n = ns(dur)
    t = np.arange(n) / SR
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.3
    gur = G.bubbles(dur, r, 14 + 24 * e, 90, 420, (0.012, 0.045), None, (2, 7)) * 1.2
    f = 130 + 160 * np.clip(t / dur, 0, 1) + 22 * np.sin(TAU * 3.1 * t)
    ph = phase(f)
    goo = (np.sin(ph) + 0.5 * np.sin(2 * ph + 0.4)) * (0.55 + 0.45 * np.sin(TAU * 5.2 * t)) ** 2
    goo = reson(goo, 330, 1.6) * 0.6 + 0.4 * goo
    wet = bp(colored(n, r, 0.9), 150, 700, 1) * (0.5 + 0.5 * smooth_noise(n, r, 4.5)) ** 2 * 0.7
    return fades(lp(widen((gur + goo + wet) * e, r, 9, 0.5), 700, 2) * level, 0.02, 0.05)


def peg_snap(r, dark=1300):
    """a wooden clothes peg snapping shut on a nose: a tiny spring 'tak' + a dull wood 'tok' (dark)"""
    d = 0.14
    t = tt(d)
    y = modal(d, [(r.uniform(780, 860), 1.0, 0.012), (r.uniform(1500, 1700), 0.5, 0.008), (r.uniform(2700, 3100), 0.25, 0.005)], r)
    y += bp(r.standard_normal(len(t)), 500, 3500, 1) * np.exp(-t / 0.002) * 0.5
    y += np.sin(phase(150 * (1 + 0.3 * np.exp(-t / 0.01)))) * np.exp(-t / 0.02) * 0.6
    return fades(lp(y, dark, 2), 0.0, 0.03)


def pegs(r, k=3, gap=0.07, dark=1100):
    y = np.zeros(ns(0.2 + gap * k))
    for i in range(k):
        _pm(y, peg_snap(r, dark) * r.uniform(0.7, 1.0), i * gap * r.uniform(0.8, 1.2))
    return fades(y, 0.0, 0.05)


def despatch_thump(r):
    """a gavel on the despatch box: a deep oak-box 'dunk' (sub 85 Hz + box resonance 170 / 330 Hz) with a dusty puff; dark"""
    d = 0.8
    t = tt(d)
    y = np.sin(phase(88 * (1 + 0.35 * np.exp(-t / 0.012)))) * _env(len(t), 0.0008, 0.11) * 1.4
    y += modal(d, [(r.uniform(165, 180), 0.8, 0.07), (r.uniform(320, 350), 0.5, 0.04), (r.uniform(610, 680), 0.25, 0.02)], r)
    y += bp(r.standard_normal(len(t)), 300, 1800, 1) * np.exp(-t / 0.004) * 0.7
    pf = bp(colored(len(t), r, 0.8), 150, 900, 1) * (1 - np.exp(-t / 0.03)) * np.exp(-t / 0.2) * 0.7
    return fades(lp(y + pf, 1000, 2), 0.0, 0.1)


def green_puff(r, size=1.0):
    """the green stink puff that bursts from the box: a round dark 'ffwoomp' (air + a wobbling low note)"""
    d = 0.9
    t = tt(d)
    pf = bp(colored(len(t), r, 0.8), 150, 1300, 1) * (1 - np.exp(-t / 0.02)) * np.exp(-t / 0.2) * 1.3
    w = np.sin(phase(140 * (1 + 0.25 * np.exp(-t / 0.1)) * (1 + 0.06 * np.sin(TAU * 7 * t)))) * _env(len(t), 0.01, 0.2) * 0.5
    return fades(lp((pf + w) * size, 900, 2), 0.003, 0.15)


# ================================================================ the Thames
def river_bed(dur, r, level=1.0, dirty=1.0, gulls=0.0):
    """the Thames beside the camera: slow lapping + sticky bubbles (dirty), a breeze, bluebottles, a far gull (gulls > 0)"""
    n = ns(dur)
    out = G.water_bed(dur, r, 0.45 + 0.4 * dirty, 0.6) * 0.8
    out = out + G.breeze(dur, r, 0.35, 0.15, 700)
    if dirty > 0.3:
        out = out + E.flies(dur, r, 2, 0.16 * dirty)
    if gulls > 0:
        y = np.zeros(n)
        tm = r.uniform(0.3, 1.2)
        while tm < dur - 0.7:
            _pm(y, W.gull(r, far=0.35) * 0.5, tm)
            tm += r.uniform(2.2, 4.5) / gulls
        out = out + pan(y, r.uniform(-0.6, 0.6))
    return out * level


def barge_creak(dur, r):
    """a barge's timbers and mooring rope groaning on the swell: low wood creak + a rope squeak, dark"""
    y = G.creak(dur, r, 35, 60, G.TIMBER, [(0, 0), (0.25, 0.8), (0.6, 1.0), (1, 0)], 0.2, 0.03, 0.9)
    y += 0.3 * G.creak(dur, r, 120, 170, G.WOOD, [(0, 0), (0.5, 0.7), (1, 0)], 0.15, 0.02, 0.6)
    return fades(lp(y, 900, 2), 0.04, 0.1)


# ================================================================ the toilets
def toilet_flush(r, dur=2.4):
    """a Victorian cistern flush: the chain 'clunk', a rush of water and a swirling vortex falling in pitch, a gurgle at the end"""
    n = ns(dur)
    t = np.arange(n) / SR
    y = np.zeros(n)
    _pm(y, modal(0.25, [(r.uniform(260, 300), 0.8, 0.05), (r.uniform(640, 720), 0.5, 0.03)], r) * 0.5 + bp(r.standard_normal(ns(0.25)), 300, 2500, 1) * np.exp(-tt(0.25) / 0.006) * 0.5, 0.0)
    rush = bp(colored(n, r, 0.6), 250, 2800, 1) * np.clip((t - 0.1) / 0.25, 0, 1) * np.exp(-np.clip(t - 0.5, 0, None) / 0.9)
    f = 900 * np.exp(-np.clip(t - 0.4, 0, None) / 0.9) + 140
    vort = reson(colored(n, r, 0.3), 1.0, 1.0) * 0 + bp(colored(n, r, 0.4), 120, 1500, 1)
    vort = vort * (0.5 + 0.5 * np.sin(phase(f / 18)))
    vort *= np.clip((t - 0.3) / 0.3, 0, 1) * np.exp(-np.clip(t - 0.8, 0, None) / 0.8)
    gur = G.bubbles(dur, r, 28 * np.clip(t - 1.1, 0, 1.0) * np.exp(-np.clip(t - 1.6, 0, None) / 0.5) + 1, 120, 600, (0.012, 0.04), None, (-2, 3)) * 0.8
    y += rush * 0.9 + vort * 0.9 + gur
    return fades(y, 0.002, 0.2)


def pipe_run(dur, r):
    """water running down a wall pipe: a hollow gurgling run, dark"""
    n = ns(dur)
    t = np.arange(n) / SR
    y = bp(colored(n, r, 0.6), 160, 1100, 1) * (0.7 + 0.3 * smooth_noise(n, r, 3))
    y = reson(y, 380, 3.0) * 0.5 + y
    y += G.bubbles(dur, r, 14, 150, 500, (0.01, 0.03), None, (2, 6)) * 0.7
    return fades(lp(y, 900, 2) * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.5, 0.05, 0.12)


def pipe_bloop(r, big=1.0):
    """a pipe emptying into the river: a fat round 'bloop' (falling-then-rising bubble) + a wet slap; dark"""
    d = 0.5
    t = tt(d)
    f = (240 + 330 * (t / 0.18)) * (1 + 0.4 * np.exp(-t / 0.02)) * big
    f = np.where(t < 0.18, f, (240 + 330) * big * np.exp(-(t - 0.18) / 0.25))
    y = np.sin(phase(f)) * np.sin(np.pi * np.clip(t / 0.4, 0, 1)) ** 1.1
    y += bp(colored(len(t), r, 0.6), 200, 1400, 1) * np.exp(-t / 0.05) * (1 - np.exp(-t / 0.004)) * 0.5
    y += G.bubbles(d, r, 40 * np.exp(-t / 0.15) + 1, 200, 900, (0.008, 0.02), np.exp(-t / 0.2)) * 0.4
    return fades(lp(y, 900, 2), 0.0, 0.1)


def drips(r, k=3, f0=1250.0, gap=0.16):
    y = np.zeros(ns(0.8 + k * gap))
    for i in range(k):
        _pm(y, M.drip(r, f0 * r.uniform(0.85, 1.2)) * (1 - 0.18 * i), i * gap * r.uniform(0.85, 1.25))
    return fades(y, 0.0, 0.2)


# ================================================================ sun, thermometer, cauldron
def sun_rise(r, dur=0.7):
    """the sun beating down: a rising shimmering whistle + a heat sizzle (the rising whistle of the heat wave)"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    f = 380 * (1 + 3.4 * u ** 1.6) * (1 + 0.012 * np.sin(TAU * 7 * t))
    y = np.sin(phase(f)) + 0.2 * np.sin(2 * phase(f))
    y *= u ** 1.3 * (0.8 + 0.2 * np.sin(TAU * 11 * t))
    y += hp(colored(n, r, 0.2), 3000) * u ** 2 * 0.08
    return fades(y * 0.7, 0.02, 0.05)


def thermo_pop(r):
    """the thermometer bulb bursting: a dark 'bwip-pop' (a falling sine + a short glassy pop), then a wobbly 'bwoing'"""
    d = 0.5
    t = tt(d)
    y = np.sin(phase(320 * np.exp(-t / 0.03) + 90)) * _env(len(t), 0.0008, 0.07) * 1.3
    y += bp(r.standard_normal(len(t)), 500, 3500, 1) * np.exp(-t / 0.004) * 0.9
    y += np.sin(phase(260 * (1 + 0.5 * np.exp(-t / 0.15)) * (1 + 0.1 * np.sin(TAU * 14 * t)))) * _env(len(t), 0.02, 0.12) * 0.35
    return fades(y, 0.0, 0.08)


def cauldron(dur, r, level=1.0):
    """the river as a bubbling cauldron: big slow green bubbles (120-650 Hz) + a simmer + a soft steam hiss, dark"""
    n = ns(dur)
    t = np.arange(n) / SR
    e = np.clip(t / (dur * 0.3), 0, 1)
    b = G.bubbles(dur, r, 4 + 22 * e, 110, 650, (0.015, 0.06), None, (1, 5)) * 1.1
    sim = bp(colored(n, r, 1.0), 150, 900, 1) * (0.4 + 0.6 * e) * 0.5
    steam = lp(colored(n, r, 0.2), 1300, 2) * 0.12 * e
    return fades(lp(widen(b + sim + steam, r, 9, 0.5), 1100, 2) * level, 0.05, 0.1)


def ladle_stir(r, dur=1.0):
    """a giant ladle stirring thick green soup: a slow swirling slosh (a noise band wheeling 150-700 Hz) + a wooden knock on the pot"""
    n = ns(dur)
    t = np.arange(n) / SR
    wheel = 0.5 + 0.5 * np.sin(TAU * 1.5 * t)
    y = bp(colored(n, r, 0.8), 130, 750, 1) * (0.35 + 0.65 * wheel) * np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.8
    y += G.bubbles(dur, r, 20 + 14 * wheel, 120, 520, (0.012, 0.04), None, (1, 4)) * 0.6
    _pm(y, modal(0.2, [(r.uniform(190, 220), 0.6, 0.04), (r.uniform(440, 500), 0.3, 0.025)], r) * 0.4, 0.12)
    return fades(lp(y, 900, 2), 0.03, 0.1)


def big_blorp(r):
    """a huge green bubble belching up: a low rising 'blorp' + a fat splatter"""
    d = 0.9
    t = tt(d)
    f = 95 + 190 * np.clip(t / 0.35, 0, 1) ** 1.3
    y = np.sin(phase(f)) * np.sin(np.pi * np.clip(t / 0.45, 0, 1)) ** 1.2 * 1.2
    y += W.splat(r, 0.7, 800)[: len(t)] * 0.6 if False else 0
    y += G.bubbles(d, r, 30 * np.exp(-(t - 0.3).clip(0) / 0.2) * (t > 0.3) + 1, 150, 900, (0.01, 0.03), np.clip(t - 0.3, 0, None) > 0, (2, 8)) * 0.5
    return fades(lp(y, 1000, 2), 0.004, 0.15)


# ================================================================ breaths and sniffs
def inhale(r, dur=0.8, dark=1400, deep=1.0):
    """a deep happy breath in through the nose: a swelling airy 'hhhaahh' (noise 300-3000 Hz, a soft low body)"""
    n = ns(dur)
    t = np.arange(n) / SR
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.1 * (0.6 + 0.4 * t / dur)
    y = bp(colored(n, r, 0.4), 350, 3200, 1) * e
    y += lp(colored(n, r, 1.0), 500, 2) * e * 0.5 * deep
    return fades(lp(y, dark, 2) * 0.8, 0.03, 0.08)


def sniff_run(r, k=2):
    """a sharp sniff-sniff"""
    return B.sniff(r, k)


# ================================================================ curtains
def curtain_dunk(r, size=1.0):
    """a heavy velvet curtain plunged into a bucket of chemical: a cloth 'whumph' + a thick slosh + a fizzing glug; dark"""
    d = 1.1
    t = tt(d)
    y = np.sin(phase(75 * (1 + 0.5 * np.exp(-t / 0.02)))) * _env(len(t), 0.003, 0.09) * 1.0
    y += bp(colored(len(t), r, 0.6), 160, 1400, 1) * _env(len(t), 0.02, 0.18) * 0.9
    y += G.bubbles(d, r, 38 * np.exp(-t / 0.3) + 2, 150, 800, (0.01, 0.03), np.exp(-t / 0.35), (2, 7)) * 0.8
    y += hp(colored(len(t), r, 0.2), 2500) * np.exp(-t / 0.25) * 0.05
    return fades(lp(y * size, 1200, 2), 0.002, 0.2)


def curtain_flap(r):
    """a soaked velvet curtain flung up and hung over the window: a heavy flapping 'whomp-whomp' + the rings sliding on the rail"""
    d = 0.9
    n = ns(d)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for tm, a in ((0.0, 1.0), (0.2, 0.7), (0.38, 0.45)):
        L = ns(0.18)
        _pm(y, bp(colored(L, r, 0.9), 90, 800, 1) * np.sin(np.pi * np.linspace(0, 1, L)) ** 1.5 * a, tm)
    for tm in np.sort(r.uniform(0.35, 0.8, 8)):
        _pm(y, modal(0.06, [(r.uniform(900, 1300), 0.4, 0.01)], r) * 0.12, tm)
    return fades(lp(y, 1500, 2), 0.01, 0.1)


def chem_fizz(dur, r):
    """a bucket of green chemical fizzing: tiny bubbles + a soft hiss, quiet"""
    n = ns(dur)
    y = G.bubbles(dur, r, 60, 900, 2600, (0.003, 0.01), None, (6, 16)) * 0.35
    y += hp(colored(n, r, 0.2), 2500) * 0.03 * (0.6 + 0.4 * smooth_noise(n, r, 5))
    return fades(lp(y, 2800, 2), 0.05, 0.1)


def tickle(r):
    """a green stink finger poking through the curtain and tickling a nose: a wiggly squeaky 'wheeoo-hoo' of tiny bubbles"""
    d = 0.6
    t = tt(d)
    f = 520 * (1 + 0.5 * np.sin(TAU * 9 * t) * np.clip(t / 0.1, 0, 1)) * (1 + 0.8 * t / d)
    y = np.sin(phase(f)) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.2 * 0.6
    y += G.bubbles(d, r, 40, 300, 1200, (0.006, 0.02), None, (3, 9)) * 0.6
    return fades(lp(y, 2500, 2), 0.02, 0.1)


def hat_pop(r):
    """a top hat popped off a head: a dull 'fwup' (air) + a cork-like pop, dark"""
    d = 0.35
    t = tt(d)
    y = np.sin(phase(180 * np.exp(-t / 0.02) + 100)) * _env(len(t), 0.0008, 0.05) * 0.9
    y += G.whoosh(d, r, 0.1, 300, 1500, 0.7, 0.1, 0.1)[: len(t)] * 0.6
    return fades(lp(y, 1500, 2), 0.001, 0.08)


def hat_land(r):
    """a top hat landing on a floor and rolling a little: a hollow 'bonk' + a wobbling roll"""
    d = 0.8
    t = tt(d)
    y = modal(d, [(r.uniform(240, 280), 0.9, 0.05), (r.uniform(520, 600), 0.4, 0.03)], r)
    y += np.sin(phase(110 * (1 + 0.3 * np.exp(-t / 0.01)))) * _env(len(t), 0.001, 0.04) * 0.6
    for tm, a in ((0.22, 0.4), (0.37, 0.25), (0.48, 0.15)):
        _pm(y, modal(0.1, [(r.uniform(240, 300), 0.5, 0.03)], r) * a, tm)
    return fades(lp(y, 1400, 2), 0.0, 0.1)


# ================================================================ Disraeli's underworld
def ferry_creak(dur, r):
    """the ferryman's boat on the Styx: slow oar-lock creaks + the black water lapping (dark, soft)"""
    y = G.creak(dur, r, 28, 50, G.WOOD, [(0, 0), (0.15, 0.8), (0.4, 0.3), (0.65, 0.9), (1, 0)], 0.2, 0.03, 0.8)
    n = len(y)
    y += bp(colored(n, r, 1.0), 120, 700, 1) * (0.5 + 0.5 * smooth_noise(n, r, 1.2)) * 0.4
    return fades(lp(y, 700, 2), 0.05, 0.15)


def lantern_clink(r):
    """a ferryman's iron lantern swinging: a bright small 'clink-link' of a handle on a ring (placed in a gap)"""
    y = np.zeros(ns(0.7))
    for tm, f, a in ((0.0, 2300.0, 1.0), (0.11, 2850.0, 0.6), (0.2, 2500.0, 0.35)):
        _pm(y, G.clink(r, f, 0.4, 0.7) * a, tm)
    return fades(y * 0.7, 0.0, 0.15)


def monster_squeak(r):
    """a tiny green stink monster squeaking 'eep': a thin little chirp mostly above 4 kHz"""
    f0 = r.uniform(4300, 6300)
    return hp(B.squeak(r, f0=f0, dur=r.uniform(0.07, 0.12), up=bool(r.random() < 0.6)), 2500, 1)


def monster_squeaks(r, k=5, span=0.6):
    y = np.zeros(ns(span + 0.3))
    for tm in np.sort(r.uniform(0, span, k)):
        _pm(y, monster_squeak(r) * r.uniform(0.5, 1.0), tm)
    return fades(y, 0.0, 0.1)


# ================================================================ cholera, calendar, ward
def calendar_flips(r, k=3, gap=0.11, dark=2200):
    """calendar pages flipping back (a soft 'fwip' each; the pages tear off and flutter)"""
    out = np.zeros(ns(0.25 + gap * k))
    for i in range(k):
        n = ns(0.15)
        u = np.linspace(0, 1, n)
        x = bp(colored(n, r, 0.5), 700, 4500, 1) * np.sin(np.pi * u) ** 2 * (1 - 0.4 * u)
        _pm(out, x * r.uniform(0.7, 1.0), i * gap * r.uniform(0.9, 1.1))
    return fades(lp(out, dark, 2), 0.003, 0.06)


def riffle(r, dur=0.6, dark=2600):
    """a calendar riffling fast: a speeding-up flutter of page flicks (bp 700-3500 Hz) ending in a flap"""
    n = ns(dur)
    y = np.zeros(n)
    tm = 0.0
    gap = 0.045
    while tm < dur - 0.08:
        L = ns(0.02)
        _pm(y, bp(r.standard_normal(L), 700, 3800, 1) * np.sin(np.pi * np.linspace(0, 1, L)) ** 2 * r.uniform(0.4, 1.0), tm)
        tm += gap * r.uniform(0.8, 1.2)
        gap = max(0.011, gap * 0.9)
    _pm(y, bp(r.standard_normal(ns(0.05)), 500, 3000, 1) * np.exp(-tt(0.05) / 0.012) * 0.6, dur - 0.07)
    return fades(lp(y, dark, 2), 0.0, 0.04)


def ward_murmur(dur, r, level=1.0):
    """a long hospital ward: a low room tone, soft weak murmurs, a sheet rustle, a slow far clock; dark and gentle"""
    n = ns(dur)
    y = pan(lp(colored(n, r, 1.5), 400, 2) * 0.35, 0.0)
    y = y + C.murmur(dur, r, 6, 0.55, 900)
    y = y + C.sickroom(dur, r, 0.4)
    return y * level


def cart_creak(dur, r):
    """a tiny funeral cart passing outside the window: a slow wheel creak + soft hoof clops, quiet and far (gentle)"""
    y = M.wagon_creak(dur, r)
    return fades(lp(y, 600, 2) * 0.8, 0.1, 0.2)


# ================================================================ Parliament lounging and running
def yawn(r, dur=1.1):
    """a big slow man's yawn: a rising 'aaah' that falls into a sigh (breathy, low)"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    f0 = 100 * (1 + 0.35 * np.sin(np.pi * np.clip(u / 0.7, 0, 1)) - 0.15 * u)
    forms = G.vowel_track(n, [(0, "o"), (dur * 0.4, "a"), (dur, "er")])
    amp = np.sin(np.pi * np.clip(u, 0, 1)) ** 1.0 * (0.4 + 0.6 * np.clip(u * 2, 0, 1))
    y = G.vox(f0, forms, amp, r, 1.05, tilt=1.3, breath=1.0, fmax=3500)
    return fades(lp(y, 2200, 2), 0.04, 0.1)


def newspaper(r, dur=0.6):
    """a newspaper shaken open and rustled: crackly paper bursts, a flap (bp 800-5000)"""
    n = ns(dur)
    y = np.zeros(n)
    for tm in np.sort(r.uniform(0.0, dur - 0.12, 14)):
        L = ns(r.uniform(0.02, 0.06))
        _pm(y, bp(r.standard_normal(L), 900, 5500, 1) * np.sin(np.pi * np.linspace(0, 1, L)) ** 2 * r.uniform(0.3, 1.0), tm)
    _pm(y, bp(colored(ns(0.12), r, 0.8), 200, 1800, 1) * np.sin(np.pi * np.linspace(0, 1, ns(0.12))) * 0.8, 0.0)
    return fades(y, 0.004, 0.08)


def stampede(dur, r, runners=5, dark=1300):
    """a stampede of boots: several runners' scuffy steps overlapping at different rates (dark, no brightness)"""
    out = np.zeros((2, ns(dur)))
    for i in range(runners):
        y = M.frantic_feet(dur, r, rate=5.0 + 0.7 * i + r.uniform(0, 0.6), dark=dark)
        out += pan(y, r.uniform(-0.8, 0.8)) * r.uniform(0.5, 1.0)
    e = np.clip(np.arange(out.shape[1]) / SR / 0.35, 0, 1)
    return fades(out * e / np.sqrt(runners), 0.02, 0.15)


def hats_flap(dur, r):
    """top hats flapping in the air as the MPs sprint: leathery 'fwap-fwap' flutters"""
    y = B.flaps(dur, r, 7.5, 0.9) * 1.1
    return fades(lp(y, 1800, 2), 0.02, 0.1)


# ================================================================ money
def stamp_thud(r, dark=900):
    """a big rubber stamp slammed on the bill: a heavy desk 'thud' + a papery slap, dark"""
    return fades(lp(B.stamp(r), dark, 2), 0.0, 0.05)


def coin_crash(r, dur=1.4):
    """a mountain of coin bags crashing down: bag thumps, a rumble of rolling coins (heavy rattle), the pile settling (dark)"""
    n = ns(dur)
    t = np.arange(n) / SR
    y = np.zeros(n)
    for tm, s in ((0.0, 1.0), (0.1, 0.8), (0.19, 0.9), (0.3, 0.6), (0.44, 0.5)):
        _pm(y, V.coin_bag_thump(r, s * 1.3), tm)
    y += G.rattle(dur, r, 70, np.exp(-t / 0.5), True)[:n] * 0.5 * (t > 0.05)
    return fades(lp(y, 1200, 2), 0.003, 0.2)


def coin_shower(r, dur=1.2):
    """coins pouring and settling after the crash: a thinning cloud of bright little chinks"""
    return V.coin_chinks(r, dur)


def cheque_flutter(r, dur=0.8):
    """a cheque waved in a hand: a quick papery flutter"""
    n = ns(dur)
    y = np.zeros(n)
    tm = 0.0
    while tm < dur - 0.1:
        L = ns(0.03)
        _pm(y, bp(r.standard_normal(L), 900, 4500, 1) * np.sin(np.pi * np.linspace(0, 1, L)) ** 2 * r.uniform(0.4, 1.0), tm)
        tm += r.uniform(0.04, 0.09)
    return fades(lp(y, 3000, 2), 0.01, 0.1)


def till_thunk(r):
    """the till's drawer opening: a 'ka-thunk' (low)"""
    y = modal(0.3, [(r.uniform(130, 150), 1.0, 0.05), (r.uniform(300, 340), 0.5, 0.03)], r) + bp(r.standard_normal(ns(0.3)), 400, 2500, 1) * np.exp(-tt(0.3) / 0.01) * 0.3
    return fades(lp(y, 1200, 2), 0.0, 0.1)


def till_ching(r):
    """the bell of the till: a double 'ching' (very high, mostly above 4.5 kHz)"""
    y = np.zeros(ns(1.3))
    for tm, f, a in ((0.0, 5400.0, 1.0), (0.1, 5400.0 * 1.26, 0.9)):
        _pm(y, modal(1.2, [(f, a, 0.4), (f * 1.5, 0.2 * a, 0.12), (f / 2, 0.2 * a, 0.45)], r) + hp(r.standard_normal(ns(1.2)), 4500) * np.exp(-tt(1.2) / 0.0008) * 0.1 * a, tm)
    return fades(y * 0.5, 0.001, 0.2)


# ================================================================ the sewer
def tunnel_room(dur, r, level=1.0):
    """a vast brick-arched tunnel like a cathedral: a deep low room tone, a far drip with a long echo, a faint distant clatter"""
    n = ns(dur)
    y = pan(lp(colored(n, r, 1.6), 300, 2) * 0.45, 0.0)
    y = y + 0.0
    ir = make_ir(2.8, 71, pre=0.03, hf=1.6)
    dr = np.zeros(n)
    tm = r.uniform(0.2, 0.8)
    while tm < dur - 0.6:
        _pm(dr, M.drip(r, r.uniform(850, 1300)) * r.uniform(0.3, 0.7), tm)
        tm += r.uniform(0.9, 2.0)
    y = y + 0.5 * convolve_st(dr, ir)[:, :n]
    return y * level


def stream(dur, r, level=1.0):
    """a brown stream flowing in a neat brick channel: a smooth rushing flow (200-1800 Hz) + a few round bubbles, dark"""
    n = ns(dur)
    out = np.zeros((2, n))
    for ch in range(2):
        f = bp(colored(n, r, 0.8), 180, 1700, 1) * (0.7 + 0.3 * smooth_noise(n, r, 1.5))
        f += G.bubbles(dur, r, 12, 200, 900, (0.008, 0.025), None, (2, 6)) * 0.4
        out[ch] = f
    return fades(lp(out, 1800, 2) * 0.7 * level, 0.1, 0.1)


def pick_tap(r):
    """a worker's pickaxe tapping the clay: a dull iron 'tonk' + the earth's 'thok' (small)"""
    d = 0.4
    t = tt(d)
    y = modal(d, [(r.uniform(520, 600), 0.7, 0.03), (r.uniform(1300, 1500), 0.35, 0.02), (r.uniform(2700, 3100), 0.15, 0.01)], r)
    y += np.sin(phase(95 * (1 + 0.3 * np.exp(-t / 0.01)))) * _env(len(t), 0.001, 0.05) * 0.8
    y += bp(r.standard_normal(len(t)), 300, 2500, 1) * np.exp(-t / 0.004) * 0.5
    return fades(y, 0.0, 0.08)


def footsteps(r, k=4, gap=0.34, soft=0.8):
    """a confident man's leather soles on a plank floor: heel clicks with a floorboard thump (dark-ish)"""
    out = np.zeros((2, ns(k * gap + 0.4)))
    for i in range(k):
        y = V.cobble_step(r, soft * r.uniform(0.85, 1.0))
        y += 0.5 * G.stroll_step(r, 0.2)[: len(y)] if False else 0
        place(out, pan(y, -0.15 + 0.3 * (i % 2)), i * gap * r.uniform(0.97, 1.03))
    return out


def beam_engine(dur, r, rate=2.3, level=1.0):
    """a Victorian beam engine pumping: a heavy dark 'chuff-thump' on every stroke (rate Hz) + a rocking creak + steam sighs"""
    n = ns(dur)
    t = np.arange(n) / SR
    y = np.zeros(n)
    k = 0
    tm = 0.0
    while tm < dur - 0.3:
        L = ns(0.28)
        tl = np.arange(L) / SR
        ch = bp(colored(L, r, 0.7), 80, 900, 1) * (1 - np.exp(-tl / 0.01)) * np.exp(-tl / 0.09) * 1.3
        th = np.sin(phase(52 * (1 + 0.4 * np.exp(-tl / 0.02)))) * _env(L, 0.003, 0.07) * 1.0
        _pm(y, (ch + th) * (1.0 if k % 2 == 0 else 0.75), tm)
        tm += 1.0 / rate * r.uniform(0.98, 1.02)
        k += 1
    y += G.creak(dur, r, 18, 30, G.TIMBER, [(0, 0.3), (0.5, 1.0), (1, 0.3)], 0.2, 0.02, 0.7)[:n] * 0.25
    y += lp(colored(n, r, 0.3), 1100, 2) * 0.08 * (0.5 + 0.5 * np.sin(TAU * rate * t / 2))
    return fades(lp(pan(y, 0.0), 1200, 2) * level, 0.03, 0.2)


def countryside(dur, r, level=1.0):
    """the green edge of London: a light breeze, rustling leaves, far birdsong (sparse, dark-ish)"""
    n = ns(dur)
    out = G.breeze(dur, r, 0.6, 0.2, 800)
    out = out + pan(G.bird_chirps(dur, r, 0.25, "blackbird") * 0.12, -0.3) + pan(G.bird_chirps(dur, r, 0.3, "sparrow") * 0.09, 0.4)
    return out * level


def birds(dur, r, kind="sparrow", density=0.8):
    return pan(G.bird_chirps(dur, r, density, kind) * 0.3, r.uniform(-0.5, 0.5))


def teacup(r):
    """a china teacup set on its saucer: a bright small 'clink' + a faint ring"""
    d = 0.6
    t = tt(d)
    y = modal(d, [(r.uniform(3000, 3300), 1.0, 0.07), (r.uniform(5100, 5500), 0.4, 0.04), (r.uniform(1500, 1700), 0.3, 0.05)], r)
    y += hp(r.standard_normal(len(t)), 3000) * np.exp(-t / 0.0008) * 0.3
    return fades(y * 0.6, 0.0, 0.12)


def hat_tip(r):
    """a top hat tipped: a soft felt 'fwip' + a tiny brim brush, dark"""
    return fades(lp(M.hat_fwip(r) * 1.4, 1200, 2), 0.0, 0.05)


def clean_river(dur, r, level=1.0):
    """the clean sparkling Thames: gentle lapping, a fresh breeze, a few gulls (no flies, no stink)"""
    return river_bed(dur, r, level, dirty=0.0, gulls=0.0)

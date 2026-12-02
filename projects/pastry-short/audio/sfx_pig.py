# Sound effects specific to "The Pig War" (own numpy synthesis): the pig (oink, squeal, snuffle, chewing, trotting hooves),
# flags + cannon wheels, the friendly musket pop + smoke puff, kettle-like steam whistle, foot stomps, rowboat + oars,
# funnel chuffs, ship horn + bell, fuse sizzle, tumbleweed, bugle + muffled drum roll, halo ting + wing flap, question-mark
# pop, calendar leaves, card shuffle, monocle plink, war-cloud swirl, ceremonial fanfare. Helpers from the earlier shorts
# (sfx_gen / sfx_bat / sfx_emu / sfx_whale) are used for the beds and the generic bits.
import numpy as np
from dsp import (SR, TAU, ns, tt, rng, lp, hp, bp, colored, smooth_noise, fades, phase, modal, pan, st, widen, place, shape)
import sfx_gen as G
import sfx_bat as B
import sfx_emu as E
import sfx_whale as W
import instruments as I


def _pm(buf, x, t):
    G._place_mono(buf, x, t)


# ================================================================ the pig
def _formant_voice(f0, forms, amp, n, r, bw=(110, 160, 230), rough=0.0):
    """harmonic source with time-varying formant weighting (additive): f0 (n,), forms (n, 3), amp (n,)"""
    ph = phase(f0)
    y = np.zeros(n)
    K = int(min(40, 6000 / max(f0.min(), 60)))
    rg = 1 + rough * smooth_noise(n, r, 70)
    for k in range(1, K + 1):
        fk = k * f0
        w = np.zeros(n)
        for j, b in enumerate(bw):
            w += (1.0 / (1 + 0.6 * j)) * np.exp(-0.5 * ((fk - forms[:, j]) / (b * 2.0)) ** 2)
        w += 0.05 / k
        y += w / k ** 0.5 * np.sin(k * ph + r.uniform(0, TAU)) * (fk < 6500)
    return y * amp * rg


def oink(r, scale=1.0, dur=0.42):
    """a cartoon pig 'oink': a short 'oi' rise then a nasal 'nk' fall; rough grunty source, nasal formants (friendly, not harsh)"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    f0 = scale * np.interp(u, [0, 0.12, 0.45, 1.0], [150, 250, 200, 105])
    f0 = f0 * (1 + 0.03 * smooth_noise(n, r, 25))
    forms = np.zeros((n, 3))
    forms[:, 0] = np.interp(u, [0, 0.35, 0.6, 1], [520, 430, 380, 330])
    forms[:, 1] = np.interp(u, [0, 0.35, 0.6, 1], [1000, 2100, 1500, 1250])
    forms[:, 2] = np.interp(u, [0, 1], [2500, 2700])
    amp = np.interp(u, [0, 0.06, 0.5, 0.8, 1], [0, 1, 0.85, 0.5, 0]) ** 1.2
    y = _formant_voice(f0, forms, amp, n, r, rough=0.35)
    nasal = bp(r.standard_normal(n), 1000, 2200, 1) * np.interp(u, [0, 0.55, 0.75, 1], [0, 0, 0.25, 0.0]) * 0.25
    return fades(lp(y + nasal * np.abs(y).max(), 4500, 2), 0.004, 0.03)


def oinks(r, k=2, scale=1.0, gap=0.46):
    y = np.zeros(ns(gap * k + 0.5))
    for i in range(k):
        _pm(y, oink(r, scale * r.uniform(0.95, 1.08)) * (1 - 0.12 * i), i * gap)
    return y


def squeal(r, dur=0.62):
    """the tumbling pig's surprised squeal: a high glide up and a wobbling fall, a comic 'weeee-oink' (soft, rounded)"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    f0 = np.interp(u, [0, 0.18, 0.55, 0.85, 1], [380, 900, 760, 330, 170]) * (1 + 0.035 * np.sin(TAU * 9 * t))
    forms = np.zeros((n, 3))
    forms[:, 0] = np.interp(u, [0, 0.5, 1], [650, 500, 420])
    forms[:, 1] = np.interp(u, [0, 0.5, 1], [1500, 2000, 1300])
    forms[:, 2] = 2900
    amp = np.interp(u, [0, 0.05, 0.6, 1], [0, 1, 0.8, 0]) ** 1.3
    y = _formant_voice(f0, forms, amp, n, r, bw=(140, 200, 260), rough=0.1)
    return fades(lp(y, 4200, 2), 0.004, 0.04)


def snuffle(r, dur=1.2, rate=5.5, level=1.0):
    """a pig rooting in dirt: rapid wet snorts and sniffs"""
    n = ns(dur)
    y = np.zeros(n)
    tm = r.uniform(0, 0.1)
    while tm < dur - 0.12:
        d = r.uniform(0.05, 0.1)
        m = ns(d)
        e = np.sin(np.pi * np.linspace(0, 1, m)) ** 0.8
        x = bp(colored(m, r, 0.4), 500, 2400, 1) * e + lp(colored(m, r, 0.9), 400, 1) * e * 0.6
        _pm(y, x * r.uniform(0.6, 1.0), tm)
        tm += r.uniform(0.7, 1.3) / rate
    return fades(y * level, 0.02, 0.05)


def chew(r, dur=1.2, rate=4.0, level=1.0):
    """happy chewing / munching: soft wet 'smk' squelches with a tiny crunch, regular like a pig that has all day"""
    n = ns(dur)
    y = np.zeros(n)
    tm = r.uniform(0, 0.15)
    while tm < dur - 0.15:
        d = 0.11
        m = ns(d)
        t = np.arange(m) / SR
        sq = bp(colored(m, r, 0.6), 350, 1500, 1) * (np.exp(-t / 0.03) * (1 - np.exp(-t / 0.004)))
        crunch = bp(r.standard_normal(m), 1500, 4500, 1) * np.exp(-t / 0.004) * 0.25
        thump = np.exp(-t / 0.02) * np.sin(TAU * 140 * t) * 0.4
        _pm(y, (sq + crunch + thump) * r.uniform(0.7, 1.0), tm)
        tm += (1.0 / rate) * r.uniform(0.9, 1.1)
    return fades(y * level, 0.01, 0.05)


def trot(r, dur=0.8, rate=7.0, width=0.5):
    """a plump pig trotting on firm ground: quick two-by-two little hoof 'tup-tup' pairs, light and woody"""
    n = ns(dur)
    out = np.zeros((2, n))
    tm = r.uniform(0, 0.05)
    k = 0
    while tm < dur - 0.1:
        m = ns(0.12)
        t = np.arange(m) / SR
        hoof = modal(0.12, [(r.uniform(520, 700), 1.0, 0.018), (r.uniform(1200, 1700), 0.4, 0.008)], r)
        thud = np.exp(-t / 0.02) * np.sin(TAU * 95 * t)
        x = hoof * 0.6 + thud
        p = np.clip(-width + 2 * width * (tm / dur) + 0.1 * r.normal(), -1, 1)
        place(out, pan(x * r.uniform(0.7, 1.0) * (1 if k % 2 == 0 else 0.7), p), tm)
        tm += (1 / rate) * (0.55 if k % 2 == 0 else 1.45)
        k += 1
    return fades(out, 0.01, 0.05)


def gasp(r, dur=0.3, scale=1.0):
    """a sharp surprised intake of breath: 'hhaa' (breathy, vowel-ish), two decorrelated voices make 'both sides'"""
    n = ns(dur)
    u = np.linspace(0, 1, n)
    e = np.sin(np.pi * u ** 0.7) ** 1.4
    nz = r.standard_normal(n)
    y = (bp(nz, 700 * scale, 1500 * scale, 2) + 0.7 * bp(nz, 1800 * scale, 3200 * scale, 2)) * e
    return fades(y, 0.01, 0.06)


# ================================================================ hook: flags, wheels
def flag_snap(r, size=1.0):
    """a flag cracking taut in a gust: cloth 'fwap' (short, round) with a tiny flutter tail"""
    d = 0.5
    n = ns(d)
    t = np.arange(n) / SR
    snap = bp(r.standard_normal(n), 400, 3000, 1) * np.exp(-t / 0.012) * (1 - np.exp(-t / 0.0012)) * 1.6
    body = np.exp(-t / 0.04) * np.sin(phase(180 * (1 + 0.5 * np.exp(-t / 0.01)))) * 0.4
    fl = bp(r.standard_normal(n), 300, 2400, 1) * np.exp(-t / 0.12) * (0.5 + 0.5 * np.sin(TAU * 17 * t)) * 0.35
    return fades((snap + body + fl) * size, 0.0, 0.05)


def cannon_wheels(dur, r, level=1.0):
    """barrels swinging round on creaky wooden wheels: slow wooden creak + a low rolling rumble"""
    n = ns(dur)
    cr = G.creak(dur, r, 55, 90, G.WOOD, None, 0.15, 0.04, 1.0)
    roll = lp(colored(n, r, 1.0), 220, 2) * (0.6 + 0.4 * smooth_noise(n, r, 9)) * 0.7
    y = np.zeros((2, n))
    y += pan(cr[:n] if len(cr) >= n else np.pad(cr, (0, n - len(cr))), -0.35) * 0.8
    y += pan(np.roll(cr, ns(0.05))[:n], 0.35) * 0.6
    y += st(roll)
    return fades(y * level, 0.03, 0.08)


# ================================================================ the shot
def musket_cock(r):
    """flintlock being cocked: a ratchet click-click then a dry 'clack' (small and woody, a little cartoon-cute)"""
    d = 0.35
    y = np.zeros(ns(d))
    for tm, f, g in [(0.0, 2300, 0.7), (0.07, 2900, 0.8), (0.19, 1500, 1.0)]:
        _pm(y, modal(0.1, [(f * r.uniform(0.97, 1.03), 1.0, 0.007), (f * 2.4, 0.3, 0.004), (f * 0.5, 0.6, 0.012)], r) * g, tm)
    return fades(y, 0.0005, 0.03)


def musket_pop(r):
    """the friendly cartoon BANG: a round low 'pomp' (a falling sub sweep + a little dark air and a soft cork), everything above
    ~350 Hz rolled off, short"""
    d = 0.5
    n = ns(d)
    t = np.arange(n) / SR
    sub = np.exp(-t / 0.09) * np.sin(phase(130 * (1 + 0.5 * np.exp(-t / 0.015)) * np.exp(-t / 0.35)))
    air = lp(colored(n, r, 0.9), 300, 2) * np.exp(-t / 0.06) * 1.4
    cork = np.exp(-t / 0.02) * np.sin(TAU * 220 * t) * 0.3
    y = (sub * 1.5 + air + cork) * (1 - np.exp(-t / 0.0015))
    return fades(lp(y, 450, 2), 0.0, 0.1)


def smoke_puff(r, dur=0.9, size=1.0):
    """a big soft white puff of smoke: breathy 'fwoomf' blooming and thinning (dark)"""
    n = ns(dur)
    t = np.arange(n) / SR
    e = (1 - np.exp(-t / 0.05)) * np.exp(-t / 0.25)
    y = lp(colored(n, r, 0.7), 900, 2) * e * 1.2 + bp(r.standard_normal(n), 400, 1800, 1) * e * 0.12
    return fades(y * size, 0.004, 0.15)


def pig_tumble(r, dur=0.6):
    """the pig tumbling over a fence: soft bouncing thuds, a little rustle, a wooden fence rattle"""
    y = np.zeros(ns(dur))
    for tm, g in [(0.05, 1.0), (0.2, 0.75), (0.32, 0.5), (0.43, 0.3)]:
        _pm(y, W.sand_thud(r, 0.8 * g)[: ns(0.2)] * g, tm)
    _pm(y, lp(G.rattle(0.18, r, 40, None) * 0.15, 1500, 1), 0.04)
    return fades(y, 0.002, 0.05)


# ================================================================ trading post, stomps, whistle
def steam_whistle(r, dur=0.3):
    """Griffin's steam whistle, kettle-like: a rising pitch to ~2.1 kHz with a breathy edge, cut short; comedic and friendly"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    f = np.interp(u, [0, 0.35, 1], [1250, 1900, 2150]) * (1 + 0.012 * np.sin(TAU * 7 * t))
    ph = phase(f)
    y = np.sin(ph) + 0.35 * np.sin(2 * ph + 0.4) + 0.12 * np.sin(3 * ph)
    e = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.05)
    nz = bp(r.standard_normal(n), 1500, 4500, 1) * 0.18
    return fades((y + nz) * e, 0.003, 0.03)


def steam_hiss(dur, r, level=1.0):
    """steam puffing from his ears: soft breathy puffs (dark)"""
    n = ns(dur)
    t = np.arange(n) / SR
    e = (0.55 + 0.45 * np.sin(TAU * 4.5 * t - 1)) ** 2 * np.minimum(1, t / 0.1) * np.minimum(1, (dur - t) / 0.2)
    return fades(bp(colored(n, r, 0.5), 500, 2600, 1) * e * level, 0.02, 0.1)


def stomp(r, size=1.0):
    """a single foot stamped down on boards / earth: low thump + a woody knock (dark and round)"""
    d = 0.3
    t = tt(d)
    th = np.exp(-t / 0.05) * np.sin(phase(95 * (1 + 0.4 * np.exp(-t / 0.012)))) * 1.1
    kn = modal(d, [(r.uniform(180, 240), 0.6, 0.03), (r.uniform(420, 520), 0.35, 0.02)], r)
    sc = lp(colored(len(t), r, 0.8), 800, 1) * np.exp(-t / 0.02) * 0.4
    return fades((th + kn + sc) * size, 0.0, 0.06)


def fence_creak(r, dur=0.4):
    return G.creak(dur, r, 70, 120, G.WOOD, None, 0.15, 0.03, 1.2)


# ================================================================ beach: rowboat, funnels, horn, bell
def oar_stroke(r):
    """one rowing stroke: oarlock creak + the blade dipping (a soft 'plup' of water) and the drip off the blade"""
    d = 0.9
    y = np.zeros(ns(d))
    cr = G.creak(0.28, r, 85, 140, G.WOOD, None, 0.2, 0.03, 1.5) * 0.4
    _pm(y, cr, 0.0)
    n = ns(0.3)
    t = np.arange(n) / SR
    dip = bp(colored(n, r, 0.5), 300, 2200, 1) * np.exp(-t / 0.07) * (1 - np.exp(-t / 0.01)) * 0.9
    _pm(y, dip, 0.22)
    _pm(y, G.bubbles(0.4, r, 24, 300, 1800, (0.01, 0.03), None, (3, 7)) * 0.2, 0.3)
    return fades(y, 0.003, 0.08)


def rowing(dur, r, strokes_per_s=0.95):
    n = ns(dur)
    out = np.zeros((2, n))
    tm, k = 0.0, 0
    while tm < dur - 0.5:
        out_ = oar_stroke(r)
        place(out, pan(out_, -0.4 if k % 2 == 0 else 0.4), tm)
        tm += 1.0 / strokes_per_s * r.uniform(0.95, 1.05)
        k += 1
    return fades(out, 0.02, 0.1)


def boat_landing(r):
    """the rowboat's keel grinding up the sand and stopping: gritty scrape, a soft bump"""
    d = 0.9
    n = ns(d)
    t = np.arange(n) / SR
    sc = bp(colored(n, r, 0.5), 250, 2400, 1) * np.exp(-t / 0.28) * (1 - np.exp(-t / 0.02)) * (0.6 + 0.4 * smooth_noise(n, r, 30))
    bump = np.exp(-(t - 0.4) / 0.04) * np.sin(TAU * 75 * t) * (t > 0.4) * 1.2
    return fades(sc + bump, 0.01, 0.12)


def boots_on_sand(dur, r, steps=5):
    n = ns(dur)
    y = np.zeros((2, n))
    for i in range(steps):
        tm = (i + r.uniform(0, 0.3)) * dur / steps * 0.9
        place(y, pan(lp(W.sand_thud(r, 0.7), 900, 1), r.uniform(-0.6, 0.6)), tm)
    return y


def funnel_chuffs(dur, r, ships=3, rate=2.4):
    """steam chuffing from the funnels of a line of warships: slow soft 'ch-ch-ch' bursts + engine thrum (dark, stereo)"""
    n = ns(dur)
    out = np.zeros((2, n))
    for s in range(ships):
        y = np.zeros(n)
        tm = r.uniform(0, 0.3)
        rt = rate * r.uniform(0.9, 1.1)
        while tm < dur - 0.2:
            m = ns(0.16)
            t = np.arange(m) / SR
            ch = bp(colored(m, r, 0.6), 250, 1600, 1) * np.exp(-t / 0.05) * (1 - np.exp(-t / 0.008))
            ch += np.exp(-t / 0.04) * np.sin(TAU * 62 * t) * 0.5
            _pm(y, ch * r.uniform(0.7, 1.0), tm)
            tm += 1 / rt
        out += pan(y, -0.7 + 0.7 * s)
    return fades(out / np.sqrt(ships) * 1.3, 0.05, 0.12)


def ship_horn(r, dur=0.8, f=98.0, fall=0.03):
    """a ship's horn: a warm low toot with a slow attack and a slight droop; harmonics to ~900 Hz (soft, friendly)"""
    n = ns(dur)
    t = np.arange(n) / SR
    ph = phase(f * (1 + 0.012 * np.minimum(1, t / 0.08)) * (1 - fall * np.clip((t - dur * 0.6) / (dur * 0.4), 0, 1)))
    y = np.zeros(n)
    for k in range(1, 11):
        y += k ** -1.1 * np.sin(k * ph + r.uniform(0, TAU)) * np.exp(-0.5 * ((k * f - 380) / 420) ** 2)
    e = np.minimum(1, t / 0.07) * np.minimum(1, (dur - t) / 0.12)
    return fades(y * e + lp(colored(n, r, 0.7), 400, 1) * e * 0.08, 0.01, 0.1)


def ship_bell(r, n_dings=2, gap=0.55, f=1020.0):
    d = gap * n_dings + 1.2
    y = np.zeros(ns(d))
    for i in range(n_dings):
        ff = f * (1.0 if i % 2 == 0 else 1.06)
        _pm(y, modal(1.4, [(ff, 1.0, 0.5), (ff * 2.7, 0.35, 0.25), (ff * 5.1, 0.12, 0.1), (ff * 0.5, 0.2, 0.4)], r) + hp(r.standard_normal(ns(1.4)), 3000) * np.exp(-tt(1.4) / 0.002) * 0.06, i * gap)
    return fades(y * 0.6, 0.0005, 0.15)


def flap_cloth(r, dur=0.5, k=3):
    """shakos / hankies waved goodbye: a few soft cloth swishes (dark)"""
    y = np.zeros(ns(dur))
    for i in range(k):
        m = ns(0.15)
        e = np.sin(np.pi * np.linspace(0, 1, m)) ** 1.5
        _pm(y, bp(colored(m, r, 0.5), 400, 2400, 1) * e * r.uniform(0.6, 1.0), i * dur / (k + 0.5))
    return fades(y, 0.01, 0.05)


# ================================================================ standoff
def sandbag(r):
    """a sandbag thrown onto the pile: soft dense thud + sand shifting"""
    d = 0.3
    t = tt(d)
    th = np.exp(-t / 0.045) * np.sin(phase(80 * (1 + 0.3 * np.exp(-t / 0.01)))) * 1.1
    sd = lp(colored(len(t), r, 0.7), 1500, 1) * np.exp(-t / 0.06) * 0.5
    return fades(th + sd, 0.0, 0.05)


def fuse_sizzle(dur, r):
    """a long fuse burning down: a hiss + dense crackling sparks (the American cannon, kept soft)"""
    y = B.crackle(dur, r, 140, 0.6, 1.0) * 0.5
    y += hp(colored(ns(dur), r, 0.2), 2500, 1) * 0.25 * (0.6 + 0.4 * smooth_noise(ns(dur), r, 30))
    return fades(y, 0.01, 0.04)


def bird_tweet(r):
    """a single cheerful bird 'tweet-tweet'"""
    y = np.zeros(ns(0.4))
    for tm, f0, f1 in [(0.0, 3300, 4600), (0.14, 3500, 4900)]:
        m = ns(0.09)
        t = np.arange(m) / SR
        f = np.linspace(f0, f1, m)
        _pm(y, np.sin(phase(f)) * np.sin(np.pi * t / 0.09) ** 1.5 * 0.5, tm)
    return fades(y, 0.005, 0.05)


def tumbleweed(dur, r):
    """a tumbleweed rolling past: dry scratchy rustle with soft hopping thumps"""
    n = ns(dur)
    t = np.arange(n) / SR
    hop = (0.5 + 0.5 * np.sin(TAU * 2.6 * t)) ** 2
    y = bp(colored(n, r, 0.3), 1500, 5000, 1) * hop * (0.5 + 0.5 * smooth_noise(n, r, 40)) * 0.5
    y += lp(colored(n, r, 0.9), 300, 1) * hop * 0.4
    e = np.sin(np.pi * np.linspace(0, 1, n)) ** 0.8
    return fades(y * e, 0.05, 0.1)


# ================================================================ funeral
def bugle(notes, r, vel=0.6, kind="soft"):
    """notes = [(t, dur, midi)]; a soft, slightly muted bugle (comic, warm): brass in 'soft' voicing, a small wobble on the last note"""
    total = max(t + d for t, d, m in notes) + 0.25
    y = np.zeros(ns(total))
    for i, (t, d, m) in enumerate(notes):
        last = i == len(notes) - 1
        x = I.brass(I.m2f(m), d, vel, r, kind=kind, scoop=-30.0, fall=(1.2 if last else 0.0), vib=(0.3 if last else 0.0))
        _pm(y, lp(x, 2600, 2), t)
    return fades(y, 0.004, 0.08)


def drum_roll(dur, r, v0=0.25, v1=0.8):
    """a muffled ceremonial snare roll (dull, covered drum), crescendo"""
    y = np.zeros(ns(dur + 0.3))
    for t, v in I.snare_roll(0.0, dur, v0, v1, r, rate=22.0):
        _pm(y, lp(I.snare(v, r, 0.18, tune=0.8, snappy=0.4, buzz=True), 1400, 2) * 0.6, t)
    return fades(y, 0.01, 0.1)


def drum_tap(r, v=0.8):
    return lp(I.snare(v, r, 0.25, tune=0.8, snappy=0.5), 1600, 2)


def halo_ting(r):
    """the pig's halo ghost: two tiny angelic bell notes (very high, soft) + a shimmer"""
    d = 1.6
    y = np.zeros(ns(d))
    for tm, f in [(0.0, 3136.0), (0.12, 4186.0)]:
        _pm(y, modal(1.2, [(f, 1.0, 0.4), (f * 2.0, 0.1, 0.25), (f * 0.5, 0.15, 0.4)], r), tm)
    return fades(y * 0.5, 0.0005, 0.2)


def wing_flap(r, k=3):
    """a little angel wing flap: soft feathered 'fwp-fwp-fwp'"""
    return fades(lp(B.flaps(0.5, r, 8.0, 1.3), 3500, 1), 0.005, 0.05)


def question_pop(r):
    """the question mark pops up above the island: a rising 'huh?' (slide-whistle-ish, round) + a bubble pop"""
    sw = I.slide_whistle([(0.0, 74), (0.1, 74.5), (0.2, 82)], 0.5, r) * 0.7
    bl = W.bloop(r) * 0.6
    y = np.zeros(ns(0.3))
    y[: len(sw)] += sw[: len(y)]
    _pm(y, bl, 0.2)
    return fades(y, 0.002, 0.05)


# ================================================================ years, camps, Kaiser
def leaf_flip(r, size=1.0):
    """one calendar leaf flipping off: paper 'fwip' (soft)"""
    d = 0.14
    n = ns(d)
    t = np.arange(n) / SR
    y = bp(r.standard_normal(n), 1200, 5000, 1) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5 * np.exp(-t / 0.05)
    tick = bp(r.standard_normal(n), 800, 3000, 1) * np.exp(-t / 0.003) * 0.4
    return fades((y + tick) * size, 0.002, 0.03)


def leaf_flurry(dur, r, k=7, accel=True):
    y = np.zeros((2, ns(dur + 0.2)))
    for i in range(k):
        u = (i / max(1, k - 1))
        tm = dur * (u ** 1.3 if accel else u) * 0.95
        place(y, pan(leaf_flip(r, r.uniform(0.6, 1.0)), r.uniform(-0.5, 0.5)), tm)
    return y


def card_shuffle(r, dur=0.55):
    """a riffle shuffle: a fast stream of tiny card clicks (rise + fall) and a soft 'brrrp'"""
    n = ns(dur)
    t = np.arange(n) / SR
    y = np.zeros(n)
    tm = 0.02
    while tm < dur - 0.05:
        u = tm / dur
        gap = 0.012 - 0.005 * np.sin(np.pi * u)
        _pm(y, bp(r.standard_normal(ns(0.012)), 1500, 5500, 1) * np.exp(-np.arange(ns(0.012)) / SR / 0.003) * r.uniform(0.5, 1.0), tm)
        tm += gap * r.uniform(0.7, 1.3)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 0.5
    return fades(y * e, 0.005, 0.04)


def monocle_plink(r):
    """the monocle catches the light: a tiny glassy 'plink' (above the voice's main band, very short)"""
    d = 0.7
    f = 3520.0
    y = modal(d, [(f, 1.0, 0.18), (f * 1.52, 0.4, 0.1), (f * 2.3, 0.15, 0.06)], r)
    y += hp(r.standard_normal(ns(d)), 4000) * np.exp(-tt(d) / 0.0006) * 0.15
    return fades(y * 0.5, 0.0004, 0.1)


def dust_poof(r, size=1.0):
    """a dust puff off the map after the stamp: soft 'ffhh' (dark) and a tiny cloud sparkle"""
    d = 0.9
    n = ns(d)
    t = np.arange(n) / SR
    e = (1 - np.exp(-t / 0.03)) * np.exp(-t / 0.2)
    return fades((lp(colored(n, r, 0.7), 1000, 2) * e + bp(r.standard_normal(n), 600, 3000, 1) * e * 0.1) * size, 0.004, 0.15)


def stamp_thud(r):
    """the Kaiser's stamp: B.stamp rebuilt dark and round (heavy sub + desk thunk), the bright slap only a hint"""
    d = 0.7
    t = tt(d)
    sub = np.exp(-t / 0.08) * np.sin(phase(65 * (1 + 0.5 * np.exp(-t / 0.012)))) * 1.3
    desk = modal(d, [(r.uniform(105, 118), 0.9, 0.09), (r.uniform(230, 260), 0.45, 0.05)], r, glide=0.03)
    slap = lp(r.standard_normal(len(t)), 900, 2) * np.exp(-t / 0.01) * 0.5
    return fades(sub + desk + slap, 0.0, 0.1)


# ================================================================ finale
def war_swirl(dur, r):
    """a stormy war-cloud swirl: a rising + falling wind roar, low rumble, thin far thunder cracks (dark)"""
    n = ns(dur)
    t = np.arange(n) / SR
    u = t / dur
    env = np.sin(np.pi * np.clip(u, 0, 1)) ** 1.3
    w = lp(colored(n, r, 1.0), 700, 2) * (0.7 + 0.3 * np.sin(TAU * 3.0 * t))
    rum = lp(colored(n, r, 1.2), 140, 2) * 1.2
    sw = bp(colored(n, r, 0.5), 400, 2200, 1) * (0.5 + 0.5 * np.sin(TAU * 1.5 * t)) ** 2 * 0.3
    th = np.zeros(n)
    for tm in [0.2 * dur, 0.55 * dur, 0.8 * dur]:
        m = ns(0.5)
        tt_ = np.arange(m) / SR
        _pm(th, lp(colored(m, r, 1.0), 300, 2) * np.exp(-tt_ / 0.15) * 0.8, tm)
    return fades(st(widen(w + rum + sw + th, r, 13, 0.8)) * env, 0.03, 0.1)


def marching(dur, r, rate=2.0, men=18):
    """a column of soldiers marching: unison boot thumps at `rate` steps / s"""
    n = ns(dur)
    out = np.zeros((2, n))
    tm, k = 0.0, 0
    while tm < dur - 0.2:
        x, pre = E.parade_step(r, men, 0.008, 0.5, 0.0)
        place(out, x * (1.0 if k % 2 == 0 else 0.85), tm)
        tm += 1 / rate
        k += 1
    return fades(out, 0.02, 0.08)


def fanfare(notes, r, vel=0.6):
    """a ceremonial brass fanfare (soft cornet voicing, gentle): notes = [(t, dur, midi)]"""
    total = max(t + d for t, d, m in notes) + 0.4
    y = np.zeros(ns(total))
    for t, d, m in notes:
        x = I.brass(I.m2f(m), d, vel, r, kind="horn", scoop=-24.0)
        _pm(y, lp(x, 3200, 2), t)
    return fades(y, 0.004, 0.2)

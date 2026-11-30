# Synthesized instruments for the original march (all own additive / modal synthesis):
# brass (tuba, after-beat horns, stabs), glockenspiel, vibraphone, music box, fife, human whistle (phrase-level with
# portamento, scoops, vibrato, breath), field snare (strokes, flams, buzz rolls), clash cymbal, triangle, timpani,
# warm pad, plucked strings, brushes.
import numpy as np
from scipy import signal
from dsp import SR, TAU, ns, tt, rng, lp, hp, bp, reson, peq, colored, smooth_noise, ramp, fades, shape, phase, modal


def m2f(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def _env(n, att, dur_n, rel, curve=1.5):
    e = np.ones(n)
    a = max(1, ns(att))
    e[:a] = np.linspace(0, 1, a) ** curve
    if dur_n < n:
        e[dur_n:] *= np.linspace(1, 0, n - dur_n) ** 2
    return e


# ---------------------------------------------------------------- brass
def brass(f, dur, vel=0.8, r=None, kind="tuba", scoop=-22.0, rel=0.07, fall=0.0, bend=None, vib=0.0):
    """additive brass: louder = brighter (brassy blat on the attack), lip scoop, small formant per instrument"""
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    att = {"tuba": 0.035, "horn": 0.025, "stab": 0.012, "soft": 0.09, "bone": 0.03, "cornet": 0.018}[kind]
    env = _env(n, att, ns(dur), rel)
    env *= 1 + (0.25 if kind == "stab" else 0.14) * vel * np.exp(-((t - att) / 0.035) ** 2)
    env *= (0.72 if kind == "stab" else 0.85) + (0.28 if kind == "stab" else 0.15) * np.exp(-t / (0.09 if kind == "stab" else 0.16))
    cents = scoop * np.exp(-t / 0.03) + 4 * smooth_noise(n, r, 3.0)
    if fall:
        cents += fall * 100 * np.clip((t - dur * 0.55) / (dur * 0.45 + rel), 0, 1) ** 2
    if bend is not None:
        cents = cents + bend(t)
    if vib:
        cents = cents + vib * np.clip((t - 0.15) / 0.2, 0, 1) * np.sin(TAU * 5.4 * t + r.uniform(0, TAU))
    ph = phase(f * 2 ** (cents / 1200))
    form = {"tuba": (420, 260), "horn": (900, 450), "stab": (1100, 700), "soft": (380, 220), "bone": (620, 380), "cornet": (1250, 650)}[kind]
    top = {"tuba": 2400, "horn": 5000, "stab": 7000, "soft": 1500, "bone": 4200, "cornet": 7500}[kind]
    K = max(1, int(min(48, top / (f * (2 ** (-1.0) if bend is not None else 1.0)))))
    bc = (1.8 + 6.5 * vel * env ** 1.4) * (1.3 if kind == "stab" else 1.0)
    y = np.zeros(n)
    for k in range(1, K + 1):
        fk = k * f
        ak = k ** -0.75 / (1 + (k / bc) ** 3) * (1 + 1.2 * np.exp(-((fk - form[0]) / form[1]) ** 2))
        y += ak * np.sin(k * ph + r.uniform(0, TAU))
    nz = bp(r.standard_normal(n), 300, 3000, 1) * np.exp(-t / 0.02) * 0.04 * vel
    return (y * env + nz) * vel


# ---------------------------------------------------------------- mallets / bells
def glock(f, vel=0.7, r=None, dur=1.8):
    r = r or rng(0)
    t = tt(dur)
    k = (880.0 / f) ** 0.35
    y = modal(dur, [(f, 1.0, 1.25 * k), (f * 2.756, 0.30 * vel, 0.22 * k), (f * 5.404, 0.12 * vel, 0.07), (f * 8.933, 0.05 * vel, 0.025)], r)
    click = hp(r.standard_normal(len(t)), 3000) * np.exp(-t / 0.0007) * 0.25 * vel
    return fades((y + click) * vel, 0.0005, 0.05)


def vibes(f, vel=0.6, r=None, dur=1.6, damp=None, trem=5.2, trem_depth=0.25):
    """vibraphone: bars tuned 1 : 4 : 10, soft mallet, motor tremolo, damper at `damp` s"""
    r = r or rng(0)
    t = tt(dur)
    y = modal(dur, [(f, 1.0, 2.2), (f * 3.98, 0.16 * vel, 0.32), (f * 9.9, 0.04 * vel, 0.06)], r)
    y += hp(r.standard_normal(len(t)), 1500) * np.exp(-t / 0.0015) * 0.05 * vel
    y *= 1 - trem_depth * (0.5 + 0.5 * np.sin(TAU * trem * t + r.uniform(0, TAU)))
    if damp is not None and damp < dur:
        k = ns(damp)
        y[k:] *= np.exp(-np.arange(len(t) - k) / SR / 0.06)
    return fades(y * vel, 0.002, 0.05)


def musicbox(f, vel=0.6, r=None, dur=1.6):
    """music-box tine (cantilever partials 1 : 6.27 : 17.55) with a tiny pluck click"""
    r = r or rng(0)
    t = tt(dur)
    y = modal(dur, [(f, 1.0, 1.1), (f * 2.0, 0.04, 0.4), (f * 6.27, 0.13 * vel, 0.08), (f * 17.55, 0.05 * vel, 0.02)], r)
    y += hp(r.standard_normal(len(t)), 4000) * np.exp(-t / 0.0006) * 0.12 * vel
    return fades(y * vel, 0.0005, 0.05)


def triangle(vel=0.5, r=None, dur=1.6, f=1320.0):
    r = r or rng(0)
    modes = [(f, 1.0, 1.4), (f * 2.71, 0.6, 0.9), (f * 4.63, 0.45, 0.7), (f * 6.02, 0.3, 0.5), (f * 7.75, 0.2, 0.35), (f * 9.4, 0.12, 0.25)]
    y = modal(dur, modes, r)
    t = tt(dur)
    y += hp(r.standard_normal(len(t)), 5000) * np.exp(-t / 0.001) * 0.3
    return fades(y * vel * 0.4, 0.0003, 0.08)


# ---------------------------------------------------------------- winds
def fife(f, dur, vel=0.7, r=None, rel=0.05):
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    env = _env(n, 0.018, ns(dur), rel, 1.2)
    env *= 1 + 0.1 * np.exp(-((t - 0.02) / 0.02) ** 2)
    vib = 11 * np.clip((t - 0.18) / 0.2, 0, 1) * np.sin(TAU * 5.6 * t + r.uniform(0, TAU))
    cents = 18 * np.exp(-t / 0.015) + vib + 3 * smooth_noise(n, r, 4.0)
    ph = phase(f * 2 ** (cents / 1200))
    y = np.sin(ph) + 0.20 * np.sin(2 * ph + 0.5) + 0.10 * np.sin(3 * ph + 1.1) + 0.035 * np.sin(4 * ph)
    nz = r.standard_normal(n)
    breath = reson(nz, f, 5) * 0.10 + hp(nz, 3000) * 0.015
    chiff = bp(nz, f * 1.5, min(f * 4, 16000), 1) * np.exp(-t / 0.012) * 0.25
    return (y * env + breath * env + chiff) * vel


def whistle(notes, r, detune=0.0, jit=0.010, lag=0.0, vib_rate=5.7, vib_depth=16.0, breath=0.05, bright=0.035,
            falter=None, gate=0.93, scoop=-70.0, ctrl=1000):
    """one person whistling a phrase. notes = [(t, dur, midi, vel)], legato notes glide into each other.
    falter = (time, semitones): pitch droops and the whistle dies out (nervous). Returns (start_time, mono)."""
    notes = sorted(notes)
    t0 = notes[0][0] + lag - 0.15
    t1 = notes[-1][0] + notes[-1][1] + lag + 0.4
    nc = int((t1 - t0) * ctrl) + 2
    tc = t0 + np.arange(nc) / ctrl
    logf = np.full(nc, np.nan)
    amp = np.zeros(nc)
    onset_off = np.zeros(nc)
    vib_env = np.zeros(nc)
    starts = []
    prev_end = -1e9
    for i, (ts, d, m, v) in enumerate(notes):
        s = ts + lag + r.normal(0, jit)
        e = s + d * gate
        nxt = notes[i + 1][0] + lag if i + 1 < len(notes) else 1e9
        legato = (s - prev_end) < 0.06
        a, b = int((s - t0) * ctrl), int((min(e, nxt) - t0) * ctrl)
        logf[a:b] = np.log2(m2f(m + detune / 100.0))
        amp[a:b] = v
        if not legato:
            k = np.arange(nc - a)
            onset_off[a:] += scoop * np.exp(-k / ctrl / 0.028)
        else:  # tongued articulation between legato notes
            k0 = max(0, a - 18)
            amp[k0:a + 6] = np.minimum(amp[k0:a + 6], 0.45 * v) if a + 6 <= nc else amp[k0:a + 6]
        if d > 0.3:
            ln = b - a
            u = np.clip((np.arange(ln) / ctrl - 0.16) / 0.22, 0, 1)
            vib_env[a:b] = np.maximum(vib_env[a:b], u)
        starts.append(s)
        prev_end = e
    # fill pitch through rests with the last pitch (so glides and releases stay on pitch)
    idx = np.where(~np.isnan(logf))[0]
    logf = np.interp(np.arange(nc), idx, logf[idx])
    # portamento: one-pole smoothing of the pitch line, asymmetric attack/release smoothing of the amplitude
    logf = signal.lfilter([1 - np.exp(-1 / (0.016 * ctrl))], [1, -np.exp(-1 / (0.016 * ctrl))], logf - logf[0]) + logf[0]
    a_att, a_rel = np.exp(-1 / (0.012 * ctrl)), np.exp(-1 / (0.035 * ctrl))
    sm = np.zeros(nc)
    acc = 0.0
    for i in range(nc):
        c = a_att if amp[i] > acc else a_rel
        acc = c * acc + (1 - c) * amp[i]
        sm[i] = acc
    amp = sm
    cents = onset_off + vib_depth * vib_env * np.sin(TAU * vib_rate * (tc - t0) + r.uniform(0, TAU))
    drift = signal.sosfiltfilt(signal.butter(2, 2.5 / (ctrl / 2), output="sos"), r.standard_normal(nc)) if nc > 64 else np.zeros(nc)
    cents += 5 * drift / (np.max(np.abs(drift)) + 1e-9)
    if falter:
        tf, semi = falter
        u = np.clip((tc - tf) / 0.38, 0, 1)
        cents += semi * 100 * u ** 1.6
        amp *= np.clip(1 - (tc - tf - 0.12) / 0.3, 0, 1)
    f = 2 ** logf * 2 ** (cents / 1200)
    n = int((t1 - t0) * SR)
    ta = np.arange(n) / SR
    fa = np.interp(ta, tc - t0, f)
    aa = np.interp(ta, tc - t0, amp)
    ph = phase(fa)
    y = np.sin(ph) + bright * np.sin(2 * ph + 0.4) + 0.008 * np.sin(3 * ph + 1.0)
    nz = r.standard_normal(n)
    fr_t = lambda T: np.interp(T, ta, fa)
    br = shape(nz, lambda T, F: np.exp(-0.5 * (np.log2(np.maximum(F[:, None], 20) / fr_t(T)[None, :]) / 0.09) ** 2), 2048, 256)
    air = hp(nz, 2500) * 0.25
    y = aa * (y + breath * 0.7 * br / (np.std(br) + 1e-9) + breath * air)
    return t0, fades(y, 0.005, 0.05)


# ---------------------------------------------------------------- drums
def snare(vel=0.8, r=None, dur=0.34, tune=1.0, snappy=1.0, buzz=False):
    """field (military) snare: head modes with tension pitch drop + snare wires + stick click"""
    r = r or rng(0)
    n = ns(dur)
    t = np.arange(n) / SR
    f0 = 196 * tune * (1 + 0.07 * vel * np.exp(-t / 0.01))
    ph = phase(f0)
    body = (0.9 * np.exp(-t / 0.05) * np.sin(ph) + 0.5 * np.exp(-t / 0.035) * np.sin(1.593 * ph + 1)
            + 0.3 * np.exp(-t / 0.028) * np.sin(2.136 * ph + 2) + 0.22 * np.exp(-t / 0.022) * np.sin(2.296 * ph + 0.5)
            + 0.14 * np.exp(-t / 0.018) * np.sin(2.653 * ph + 1.3))
    nz = r.standard_normal(n)
    tail = 0.055 + 0.07 * vel if not buzz else 0.035
    wires = bp(nz, 1700, 10500, 2) * np.exp(-t / tail) * (1 - np.exp(-t / 0.0012))
    wires = peq(wires, 4200, 3, 0.8)
    click = hp(r.standard_normal(n), 2500) * np.exp(-t / 0.0007)
    y = 0.55 * body * vel ** 1.2 + 0.85 * snappy * wires * vel ** 1.15 + 0.3 * click * vel
    return fades(y, 0.0002, 0.02)


def snare_roll(t_start, t_end, v0, v1, r, rate=28.0):
    """buzz roll: strokes at ~rate/s with velocity ramp; returns list of (t, vel)"""
    out = []
    t = t_start
    i = 0
    while t < t_end:
        u = (t - t_start) / max(t_end - t_start, 1e-6)
        v = (v0 + (v1 - v0) * u ** 1.3) * (0.85 + 0.3 * (i % 2)) * r.uniform(0.9, 1.08)
        out.append((t + r.normal(0, 0.002), v))
        t += 1.0 / rate
        i += 1
    return out


def cymbal(vel=0.7, r=None, dur=2.4, bright=1.0):
    """clash cymbal: dense inharmonic partials + hiss, highs fade first"""
    r = r or rng(0)
    n = ns(dur)
    t = np.arange(n) / SR
    y = np.zeros(n)
    fs = np.exp(r.uniform(np.log(380), np.log(12500), 150))
    for f in fs:
        tau = 1.6 * (900 / f) ** 0.45
        y += r.uniform(0.3, 1.0) * np.exp(-t / tau) * np.sin(TAU * f * t + r.uniform(0, TAU)) / np.sqrt(150)
    hiss = hp(r.standard_normal(n), 5200, 2) * np.exp(-t / (0.7 * bright)) * 0.6
    y = (y + hiss) * (1 - np.exp(-t / 0.002))
    y += bp(r.standard_normal(n), 2000, 9000, 1) * np.exp(-t / 0.006) * 0.8
    return fades(y * vel, 0.0005, 0.2)


def timpani(f, vel=0.8, r=None, dur=2.2):
    r = r or rng(0)
    t = tt(dur)
    modes = [(f, 1.0, 1.5), (f * 1.504, 0.55, 0.9), (f * 1.742, 0.3, 0.6), (f * 2.0, 0.35, 0.5), (f * 2.245, 0.18, 0.4), (f * 2.494, 0.12, 0.3)]
    y = modal(dur, modes, r, glide=0.025 * vel, glide_tau=0.06)
    thump = lp(r.standard_normal(len(t)), 400, 2) * np.exp(-t / 0.018) * 0.9
    return fades((y + thump) * vel, 0.001, 0.1)


def brush(vel=0.5, r=None, dur=0.35, swish=False):
    r = r or rng(0)
    n = ns(dur)
    t = np.arange(n) / SR
    nz = bp(r.standard_normal(n), 900, 9000, 1)
    if swish:
        e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    else:
        e = np.exp(-t / 0.045) * (1 - np.exp(-t / 0.003))
    return nz * e * vel * 0.5


# ---------------------------------------------------------------- strings / pads
def pluck(f, vel=0.7, r=None, dur=0.9, bright=0.5, pos=0.17):
    """plucked string (pizzicato) by additive partials with frequency-dependent decay"""
    r = r or rng(0)
    t = tt(dur)
    K = max(1, int(min(28, 7000 / f)))
    tau0 = 0.55 * (110 / f) ** 0.35
    y = np.zeros_like(t)
    for k in range(1, K + 1):
        ak = abs(np.sin(np.pi * k * pos)) / k ** (1.3 - 0.6 * bright)
        tau = tau0 / (1 + 0.45 * (k - 1) * (f / 150) ** 0.4)
        fk = k * f * np.sqrt(1 + 2e-5 * k * k)
        y += ak * np.exp(-t / tau) * np.sin(TAU * fk * t + r.uniform(0, TAU))
    y += lp(r.standard_normal(len(t)), 700) * np.exp(-t / 0.008) * 0.15
    return fades(y * vel * (1 - np.exp(-t / 0.0015)), 0.0005, 0.06)


def pad(freqs, dur, vel=0.5, r=None, att=0.6, rel=0.9, warm=900.0, detune=7.0, trem=None):
    """warm pad: three detuned saw voices per note through a gentle roll-off; stereo"""
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    env = np.ones(n)
    a = ns(att)
    env[:a] = ramp(a)
    d = ns(dur)
    env[d:] *= ramp(n - d)[::-1]
    out = np.zeros((2, n))
    for f in freqs:
        for vi, (dc, pn) in enumerate([(-detune, -0.6), (0.0, 0.0), (detune, 0.6)]):
            cents = dc + 3 * np.sin(TAU * r.uniform(0.15, 0.4) * t + r.uniform(0, TAU))
            ph = phase(f * 2 ** (cents / 1200))
            K = max(1, int(min(30, 4000 / f)))
            y = np.zeros(n)
            for k in range(1, K + 1):
                y += (1 / k) / (1 + (k * f / warm) ** 2) * np.sin(k * ph + r.uniform(0, TAU))
            th = (pn + 1) * np.pi / 4
            out[0] += y * np.cos(th)
            out[1] += y * np.sin(th)
    if trem is not None:
        out *= trem(t)[None, :]
    return out * env[None, :] * vel / np.sqrt(len(freqs) * 3)


# ================================================================ bush band (added for "The Great Emu War")
def banjo(f, vel=0.7, r=None, dur=0.8, mute=0.0):
    """5-string banjo pluck: bright partials (picked near the bridge), fast decay, skin-head resonance + pick click"""
    r = r or rng(0)
    t = tt(dur)
    K = max(1, int(min(30, 9000 / f)))
    tau0 = 0.42 * (196 / f) ** 0.4 * (1 - 0.6 * mute)
    y = np.zeros_like(t)
    for k in range(1, K + 1):
        ak = abs(np.sin(np.pi * k * 0.09)) / k ** 0.75
        tau = tau0 / (1 + 0.6 * (k - 1) * (f / 200) ** 0.3)
        fk = k * f * np.sqrt(1 + 4e-5 * k * k)
        y += ak * np.exp(-t / tau) * np.sin(TAU * fk * t + r.uniform(0, TAU))
    y = peq(y, 1150, 7.0, 1.4)
    y = peq(y, 2900, 4.0, 1.2)
    nz = r.standard_normal(len(t))
    head = reson(nz, r.uniform(380, 450), 6) * np.exp(-t / 0.03) * 0.5
    click = hp(nz, 2500) * np.exp(-t / 0.0006) * 0.35
    y = (y / 3.0 + head + click) * (1 - np.exp(-t / 0.0008))
    return fades(y * vel, 0.0003, 0.04)


def accordion(freqs, dur, vel=0.5, r=None, att=0.035, rel=0.06, musette=9.0, bellows=None, bright=1.0):
    """free-reed accordion chord/note: per note two reeds (musette detune -> gentle beating), reed spectrum with a
    nasal formant, bellows swell; stereo (bass side left, treble right)"""
    r = r or rng(0)
    if np.isscalar(freqs):
        freqs = [freqs]
    n = ns(dur + rel)
    t = np.arange(n) / SR
    env = np.ones(n)
    a = max(1, ns(att))
    env[:a] = ramp(a)
    d = ns(dur)
    if d < n:
        env[d:] *= ramp(n - d)[::-1]
    env *= 1 + 0.06 * np.exp(-((t - att) / 0.03) ** 2)
    if bellows is not None:
        env *= bellows(t)
    out = np.zeros(n)
    for f in freqs:
        for dc in (-musette / 2, musette / 2):
            cents = dc + 2.0 * smooth_noise(n, r, 2.0)
            ph = phase(f * 2 ** (cents / 1200))
            K = max(1, int(min(40, 6500 / f)))
            ph0 = r.uniform(0, TAU)
            for k in range(1, K + 1):
                fk = k * f
                ak = (1 / k ** 0.85) * (1 + 1.6 * np.exp(-((fk - 1300 * bright) / 700) ** 2)) / (1 + (fk / (3800 * bright)) ** 2)
                if k % 2 == 0:
                    ak *= 0.55
                out += ak * np.sin(k * (ph + ph0))
    out *= env / (len(freqs) * 2)
    out += hp(r.standard_normal(n), 2000) * env * 0.004
    return fades(out * vel, 0.002, 0.03)


def lagerphone(vel=0.7, r=None, dur=0.32, stomp=True):
    """lagerphone / jingle stick: bottle caps on a broom handle, stamped on the ground: wooden thump + a burst of
    small bright tin jingles"""
    r = r or rng(0)
    n = ns(dur)
    t = np.arange(n) / SR
    y = np.zeros(n)
    caps = int(r.integers(26, 38))
    for i in range(caps):
        tm = abs(r.normal(0.006, 0.018)) + (0.035 * r.uniform() if r.uniform() < 0.35 else 0)
        f0 = np.exp(r.uniform(np.log(2600), np.log(7200)))
        c = modal(0.09, [(f0, 1.0, r.uniform(0.006, 0.02)), (f0 * r.uniform(1.6, 2.2), 0.6, 0.008), (f0 * r.uniform(2.6, 3.4), 0.3, 0.004)], r)
        k = ns(tm)
        m = min(len(c), n - k)
        if m > 0:
            y[k:k + m] += c[:m] * r.uniform(0.25, 1.0) * np.exp(-tm / 0.05)
    y = hp(y, 1800, 2) * 0.35
    if stomp:
        th = np.exp(-t / 0.03) * np.sin(phase(r.uniform(95, 120) * (1 + 0.25 * np.exp(-t / 0.008))))
        y += th * 0.8 + bp(r.standard_normal(n), 300, 1500, 1) * np.exp(-t / 0.008) * 0.3
    return fades(y * vel, 0.0002, 0.03)


def bass_drum(vel=0.7, r=None, dur=0.6, f=58.0):
    r = r or rng(0)
    t = tt(dur)
    y = np.exp(-t / 0.18) * np.sin(phase(f * (1 + 0.5 * np.exp(-t / 0.015))))
    y += 0.4 * np.exp(-t / 0.12) * np.sin(phase(f * 1.6 * (1 + 0.4 * np.exp(-t / 0.015))))
    y += lp(r.standard_normal(len(t)), 1200, 1) * np.exp(-t / 0.006) * 0.4
    return fades(y * vel, 0.0005, 0.08)


def woodblock(vel=0.6, r=None, f=950.0, dur=0.15):
    r = r or rng(0)
    t = tt(dur)
    y = modal(dur, [(f, 1.0, 0.03), (f * 2.62, 0.4, 0.012), (f * 4.1, 0.15, 0.006)], r)
    y += bp(r.standard_normal(len(t)), 1500, 6000, 1) * np.exp(-t / 0.0015) * 0.4
    return fades(y * vel, 0.0002, 0.02)


def slide_whistle(pts, vel=0.6, r=None, vib=0.0):
    """slide whistle: pure tone following pts = [(t, midi)] with breath noise"""
    r = r or rng(0)
    dur = pts[-1][0]
    n = ns(dur)
    t = np.arange(n) / SR
    m = np.interp(t, [p[0] for p in pts], [p[1] for p in pts])
    if vib:
        m = m + vib * np.sin(TAU * 7.0 * t)
    f = m2f(m)
    ph = phase(f)
    env = np.minimum(1, t / 0.03) * np.minimum(1, (dur - t) / 0.06)
    y = np.sin(ph) + 0.06 * np.sin(2 * ph) + 0.03 * hp(r.standard_normal(n), 3000)
    return fades(y * env * vel, 0.003, 0.03)


def reed(f, dur, vel=0.6, r=None, rel=0.05, stacc=False):
    """bassoon-ish double reed for the emus' sneaky motif: odd-heavy partials, nasal formants at 500 / 1150 Hz"""
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    env = _env(n, 0.02, ns(dur), rel, 1.2)
    if stacc:
        env *= np.exp(-t / max(dur * 0.6, 0.04))
    cents = -12 * np.exp(-t / 0.02) + 3 * smooth_noise(n, r, 4.0)
    ph = phase(f * 2 ** (cents / 1200))
    K = max(1, int(min(30, 5000 / f)))
    y = np.zeros(n)
    for k in range(1, K + 1):
        fk = k * f
        ak = (1 / k) * (1.0 if k % 2 else 0.6) * (1 + 2.0 * np.exp(-((fk - 500) / 220) ** 2) + 1.0 * np.exp(-((fk - 1150) / 300) ** 2))
        y += ak * np.sin(k * ph + r.uniform(0, TAU))
    y += bp(r.standard_normal(n), 800, 3000, 1) * 0.02
    return fades(y * env * vel / 2, 0.002, 0.03)


# ================================================================ chill bed (added for the re-score)
def rhodes(f, dur, vel=0.5, r=None, rel=0.25, trem=0.0):
    """electric-piano tine: warm fundamental, soft 2nd harmonic, short bell partial, gentle bark on hard hits"""
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    tau = 1.6 * (220 / f) ** 0.3
    y = (np.exp(-t / tau) * np.sin(TAU * f * t)
         + 0.18 * vel * np.exp(-t / (tau * 0.4)) * np.sin(TAU * 2 * f * t + 0.3)
         + 0.10 * vel * np.exp(-t / 0.08) * np.sin(TAU * 7.1 * f * t + 1.1) * (f * 7.1 < SR * 0.45))
    y *= (1 - np.exp(-t / 0.004))
    e = np.ones(n)
    d = ns(dur)
    if d < n:
        e[d:] = np.linspace(1, 0, n - d) ** 2
    if trem:
        e *= 1 - trem * (0.5 + 0.5 * np.sin(TAU * 4.5 * t))
    return fades(y * e * vel, 0.001, 0.03)


def soft_kick(vel=0.5, r=None):
    r = r or rng(0)
    t = tt(0.45)
    y = np.exp(-t / 0.13) * np.sin(phase(52 * (1 + 0.6 * np.exp(-t / 0.02))))
    y += lp(r.standard_normal(len(t)), 300, 2) * np.exp(-t / 0.01) * 0.2
    return fades(y * vel, 0.002, 0.05)


def shaker(vel=0.3, r=None, dur=0.09):
    r = r or rng(0)
    t = tt(dur)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return bp(r.standard_normal(len(t)), 4000, 11000, 2) * e * vel


# ================================================================ night colours (added for "The Bat Bomb")
def celesta(f, vel=0.5, r=None, dur=1.4):
    """celesta: felt hammer on a steel bar over a wooden resonator - nearly pure fundamental, a faint octave,
    a short metallic overtone, soft felt thump"""
    r = r or rng(0)
    t = tt(dur)
    k = (880.0 / f) ** 0.3
    y = modal(dur, [(f, 1.0, 0.75 * k), (f * 2.0, 0.07, 0.3 * k), (f * 4.16, 0.06 * vel, 0.04)], r)
    y += lp(r.standard_normal(len(t)), 1800, 2) * np.exp(-t / 0.002) * 0.08 * vel
    y *= 1 - np.exp(-t / 0.0015)
    return fades(y * vel, 0.0005, 0.06)


def pizz(f, vel=0.6, r=None, dur=0.45):
    """string pizzicato (short, round, a little woody body)"""
    r = r or rng(0)
    y = pluck(f, vel, r, dur=dur, bright=0.45, pos=0.13)
    t = tt(dur)
    body = np.exp(-t / 0.03) * np.sin(TAU * min(f, 300) * 0.98 * t) * 0.12 * vel
    return fades(lp(y + body, 5000, 2), 0.0005, 0.04)


# ================================================================ medieval-fair colours (added for "The Dancing Plague")
def fiddle(f, dur, vel=0.6, r=None, rel=0.05, vib=1.0, slide=None):
    """bowed string: sawtooth-ish partials with body formants (~1.2 / 2.8 kHz), bow scrape, delayed vibrato, a small scoop up"""
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    env = _env(n, 0.035, ns(dur), rel, 1.2)
    cents = -22 * np.exp(-t / 0.03) + vib * 14 * np.clip((t - 0.12) / 0.15, 0, 1) * np.sin(TAU * 5.7 * t + r.uniform(0, TAU)) + 3 * smooth_noise(n, r, 5.0)
    if slide is not None:
        cents = cents + slide(t)
    ph = phase(f * 2 ** (cents / 1200))
    K = int(max(2, min(22, 6500 / f)))
    y = np.zeros(n)
    for k in range(1, K + 1):
        fk = k * f
        ak = k ** -1.05 * (1 + 1.5 * np.exp(-((fk - 1200) / 500) ** 2) + 0.8 * np.exp(-((fk - 2800) / 700) ** 2))
        y += ak * np.sin(k * ph + r.uniform(0, TAU))
    scrape = bp(r.standard_normal(n), 1800, 6000, 1) * 0.035 * (0.4 + 0.6 * np.exp(-t / 0.05))
    y = (y * 0.5 + scrape) * env
    return fades(lp(y, 5200, 1) * vel, 0.002, 0.03)


def recorder(f, dur, vel=0.5, r=None, rel=0.05):
    """soft recorder / pipe: near-sine with a faint 2nd and 3rd, a breath of air, a tiny chiff, light vibrato"""
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    env = _env(n, 0.03, ns(dur), rel, 1.2)
    cents = 12 * np.exp(-t / 0.02) + 6 * np.clip((t - 0.2) / 0.2, 0, 1) * np.sin(TAU * 5.0 * t + r.uniform(0, TAU)) + 2 * smooth_noise(n, r, 4.0)
    ph = phase(f * 2 ** (cents / 1200))
    y = np.sin(ph) + 0.13 * np.sin(2 * ph + 0.4) + 0.04 * np.sin(3 * ph + 1.0)
    nz = r.standard_normal(n)
    breath = reson(nz, f * 2, 4) * 0.05 + hp(nz, 2500) * 0.008
    chiff = bp(nz, f * 1.5, min(f * 4, 12000), 1) * np.exp(-t / 0.015) * 0.12
    return fades((y * env + breath * env + chiff) * vel, 0.002, 0.03)


def drone(freqs, dur, vel=0.5, r=None, att=0.45, rel=0.4):
    """bagpipe drone: reedy odd-leaning partials, two slightly detuned copies per pitch (slow beating), dark roll-off"""
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    env = np.ones(n)
    a = ns(att)
    env[:a] = ramp(a)
    d = ns(dur)
    if d < n:
        env[d:] = ramp(n - d)[::-1]
    y = np.zeros(n)
    for f in freqs:
        for dc in (-2.5, 2.5):
            ph = phase(np.full(n, f * 2 ** (dc / 1200)) * (1 + 0.0006 * np.sin(TAU * 0.35 * t + r.uniform(0, TAU))))
            for k in range(1, 15):
                ak = k ** -0.9 * (1.0 if k % 2 else 0.55) * (1 + 1.6 * np.exp(-((k * f - 520) / 260) ** 2))
                y += ak * np.sin(k * ph + r.uniform(0, TAU))
    y = lp(y, 1500, 2) * env / (len(freqs) * 6)
    return fades(y * vel, 0.01, 0.05)


def hand_drum(kind="dum", vel=0.6, r=None):
    """frame / hand drum: 'dum' (low centre stroke), 'tek' (edge slap), 'ta' (soft rim tick)"""
    r = r or rng(0)
    if kind == "dum":
        t = tt(0.4)
        y = np.exp(-t / 0.11) * np.sin(phase(105 * (1 + 0.55 * np.exp(-t / 0.025))))
        y += 0.25 * np.exp(-t / 0.05) * np.sin(TAU * 210 * t)
        y += lp(r.standard_normal(len(t)), 700, 2) * np.exp(-t / 0.012) * 0.35
    elif kind == "tek":
        t = tt(0.16)
        y = bp(r.standard_normal(len(t)), 1300, 5200, 1) * np.exp(-t / 0.022) * 0.7 + 0.3 * np.exp(-t / 0.035) * np.sin(TAU * 330 * t)
    else:
        t = tt(0.08)
        y = bp(r.standard_normal(len(t)), 2200, 6500, 1) * np.exp(-t / 0.011) * 0.5 + 0.2 * np.exp(-t / 0.02) * np.sin(TAU * 520 * t)
    return fades(y * vel, 0.0005, 0.02)


def lute(f, vel=0.6, r=None, dur=0.7):
    """lute-like pluck: a pluck plus a quieter octave course a hair sharp, a small pick click"""
    r = r or rng(0)
    y = pluck(f, vel, r, dur=dur, bright=0.5, pos=0.14)
    y2 = pluck(f * 2 * 1.0012, vel * 0.45, r, dur=dur * 0.8, bright=0.4, pos=0.14)
    n = max(len(y), len(y2))
    out = np.zeros(n)
    out[: len(y)] += y
    out[: len(y2)] += y2
    return fades(out, 0.0005, 0.05)

# Chill score for "The Dancing Plague" (Strasbourg 1518): a laid-back, warm, sparse acoustic bed (fingerpicked nylon guitar, round
# upright bass, brushes + shaker + soft kick, a soft honky upright piano, Rhodes and vibes) with a light medieval-fair wink: a soft
# recorder, a hand (frame) drum, a lute-like pluck, a bagpipe drone and, for the in-world band, a bowed fiddle and a mellow cornett.
# D dorian / D major. Two speeds: 92 bpm swung (the chill bed) and a straight 138 (152 in the chaos) dance feel for the shots with
# dancing (1, 3, 6, 7), still played softly. The in-world band plays one ORIGINAL 8-bar tune (TUNE below, own notes, D dorian).
# Comedy beats are soft: a bassoon "wah" for the council chief's plan going wrong, a record-wind-down fiddle slide when the
# dancers wobble, glockenspiel star chimes, a stop dead on the red X, a hush at the shrine, a warm D6/9 resolve with the "ting".
import numpy as np
from dsp import SR, TAU, ns, tt, rng, pan, place, dbg, make_ir, convolve_st, integrated, lp, hp, fades
import instruments as I
import timeline as T

N = ns(T.DUR)
BPM = 92.0
B = 60.0 / BPM            # chill beat
SW = 2 / 3                # swung eighth
F = I.m2f
fr = T.fr

# chord: (bass root, piano comp voicing, guitar picking notes [thumb, thumb 2, finger, finger])
CH = {
    "Dm7": (38, [53, 57, 60, 64], [38, 45, 53, 60]),
    "Cmaj7": (36, [55, 59, 62, 64], [48, 55, 59, 64]),
    "Am7": (45, [55, 57, 60, 64], [45, 52, 55, 60]),
    "G6": (43, [55, 59, 62, 64], [43, 50, 55, 64]),
    "Gm7": (43, [53, 58, 62, 65], [43, 50, 58, 65]),
    "Bb6": (46, [53, 55, 58, 62], [46, 53, 58, 62]),
    "Fmaj9": (41, [57, 60, 64, 67], [41, 48, 57, 64]),
    "F69": (41, [57, 62, 65, 67], [41, 48, 57, 67]),
    "Em7": (40, [52, 55, 59, 62], [40, 47, 55, 62]),
    "A7": (45, [55, 57, 61, 64], [45, 52, 55, 61]),
    "D69": (38, [54, 57, 62, 64], [38, 45, 54, 64]),
    "Dmaj": (38, [54, 57, 62, 66], [38, 45, 54, 62]),
    "C6": (36, [52, 55, 60, 64], [48, 55, 60, 64]),
}
LAZY = ["Dm7", "G6", "Dm7", "Am7"]
WARM = ["D69", "G6", "D69", "A7"]
SOLEMN = ["Dm7", "Bb6", "Gm7", "Am7"]
TUNE_CH = ["Dm7", "Cmaj7", "Dm7", "Am7", "Dm7", "Cmaj7", "G6", "Dm7"]

# the band's 8-bar tune in eighth notes (MIDI, None = rest); original, D dorian
TUNE = [[74, 77, 81, 77, 74, 77, 76, 74], [72, 76, 79, 76, 72, 76, 74, 72], [74, 77, 81, 84, 81, 77, 74, 77], [76, 72, 69, 72, 76, 79, 76, None],
        [74, 77, 81, 77, 74, 77, 76, 74], [72, 76, 79, 83, 84, 79, 76, 72], [71, 74, 79, 74, 71, 74, 76, 74], [74, None, 69, None, 74, None, None, None]]
ANSWER = [(0.0, 0.3, 74), (SW, 0.3, 72), (1.0, 0.9, 69)]            # D C A answer
LIFT = [(0, 0.3, 62), (0.5, 0.3, 66), (1.0, 0.5, 69)]               # D F# A

R = rng(1518)


def _r():
    return rng(int(R.integers(1 << 30)))


# ---------------------------------------------------------------- the upright piano (own additive synthesis)
def piano(f, vel=0.5, r=None, dur=1.0, honky=7.0, rel=0.12, wobble=0.0):
    """soft old upright: two strings per note detuned +-honky/2 cents (the honky-tonk beat), slightly stretched
    partials, felt hammer (soft = darker), two-stage decay (prompt + aftersound), damper at `dur`; wobble = slow pitch
    sway in cents (woozy)"""
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    K = int(max(2, min(14, 5200 / f)))
    tau0 = 2.6 * (220 / f) ** 0.55
    bright = 0.35 + 0.5 * vel
    Bi = 0.00025 * (f / 262) ** 0.5
    sway = 1 + (wobble / 1200 * np.log(2)) * np.sin(TAU * 0.9 * t + r.uniform(0, TAU)) if wobble else 1.0
    y = np.zeros(n)
    for s, c in enumerate((-honky / 2, honky / 2)):
        fs = f * 2 ** (c / 1200)
        for k in range(1, K + 1):
            fk = k * fs * np.sqrt(1 + Bi * k * k)
            if fk > 9000:
                break
            ak = abs(np.sin(np.pi * k / 7.5)) / k ** (1.9 - 1.1 * bright)
            tau = tau0 / (1 + 0.35 * (k - 1))
            e = 0.65 * np.exp(-t / (tau * 0.25)) + 0.35 * np.exp(-t / tau)
            ph = TAU * fk * np.cumsum(np.broadcast_to(sway, t.shape)) / SR if wobble else TAU * fk * t
            y += ak * e * np.sin(ph + r.uniform(0, TAU))
    y *= 0.5
    y += lp(r.standard_normal(n), 900, 2) * np.exp(-t / 0.006) * 0.12 * vel        # felt thump
    y *= 1 - np.exp(-t / 0.0018)
    d = ns(dur)
    if d < n:
        y[d:] *= np.exp(-np.arange(n - d) / SR / 0.05)
    y = lp(y, 1800 + 3500 * vel, 2)
    return fades(y * vel, 0.0005, 0.03)


class Band:
    def __init__(self):
        self.tr, self.cues, self.cuts = {}, [], []

    def add(self, name, x, t, p=0.0, g=1.0):
        if name not in self.tr:
            self.tr[name] = np.zeros((2, N))
        place(self.tr[name], pan(x, p) if np.ndim(x) == 1 else x, t, g)

    def cue(self, t, d):
        self.cues.append((t, d))


def groove(b, t0, t1, chords, layers=("gtr", "bass", "piano", "brush", "shaker", "kick"), vel=1.0, honky=7.0, wobble=0.0,
           half=False, walk=False, bpm=BPM):
    """lay the band from t0 to t1; chords = names (one bar of 4 beats each, looped) or (name, beats) pairs.
    piano comps soft chords on beats 2 and 4 (the ragtime after-beat, laid back); half = half-time feel (woozy);
    walk = upright walks quarter notes (the dogs)"""
    B = 60.0 / bpm
    seq = [(c, 4) if isinstance(c, str) else c for c in chords]
    tb, i = t0, 0
    while tb < t1 - 0.05:
        name, nb = seq[i % len(seq)]
        root, pv, gt = CH[name]
        nxt = CH[seq[(i + 1) % len(seq)][0]][0]
        beat = 0
        while beat < nb:
            t = tb + beat * B
            if t >= t1 - 0.02:
                break
            if "gtr" in layers and (not half or beat % 2 == 0):
                b.add("gtr", I.pluck(F(gt[0] if beat % 2 == 0 else gt[1]), 0.55 * vel * R.uniform(0.9, 1.05), _r(), dur=1.2, bright=0.25, pos=0.22), t + R.normal(0, 0.006), -0.3)
                if t + SW * B < t1 - 0.02:
                    b.add("gtr", I.pluck(F(gt[2 + (beat % 2)]), 0.38 * vel * R.uniform(0.85, 1.05), _r(), dur=0.9, bright=0.3, pos=0.2), t + SW * B + R.normal(0, 0.008), -0.35)
            if "piano" in layers and beat in (1, 3) and (not half or beat == 1):
                for k, m in enumerate(pv):
                    b.add("piano", piano(F(m), 0.3 * vel * R.uniform(0.85, 1.0), _r(), 0.28 if not half else 0.9, honky, wobble=wobble),
                          t + 0.03 + 0.008 * k + R.normal(0, 0.004), 0.3 - 0.12 * k)
            if "bass" in layers:
                if walk:
                    m = [root, root + 4, root + 7, nxt - 1 if nxt - 1 > root else nxt + 1][beat % 4]
                    hit = True
                else:
                    m = root if beat == 0 else root + 7
                    hit = beat in ((0,) if half else (0, 2))
                if hit:
                    m = m - 12 if m > 47 else m
                    b.add("bass", lp(I.pluck(F(m), 0.8 * vel, _r(), dur=1.1 if not half else 1.8, bright=0.05, pos=0.35), 900, 2), t + 0.01, 0.0)
            if "banjo" in layers and beat in (1, 3):
                b.add("banjo", I.banjo(F(gt[2 + (beat // 2)] + 12), 0.34 * vel * R.uniform(0.85, 1.05), _r(), 0.5, 0.5), t + SW * B + 0.01, 0.35)
            if "kick" in layers and beat in ((0,) if half else (0, 2)):
                b.add("kick", I.soft_kick(0.5 * vel, _r()), t)
            if "brush" in layers and beat in (1, 3):
                b.add("brush", I.brush(0.4 * vel, _r(), dur=0.4 if not half else 0.7, swish=True), t - 0.08, 0.15)
            if "shaker" in layers:
                b.add("shaker", I.shaker(0.3 * vel, _r()), t, 0.4)
                if t + SW * B < t1 - 0.02:
                    b.add("shaker", I.shaker(0.18 * vel, _r()), t + SW * B, 0.4)
                if walk and t + B / 3 < t1:
                    b.add("shaker", I.shaker(0.12 * vel, _r()), t + B / 3, 0.4)
            beat += 1
        tb += nb * B
        i += 1


def line(b, t0, notes, vel=0.42, beat=None, p=0.1, honky=7.0, track="lead", wobble=0.0, octave=False):
    """the piano right hand: notes = [(offset beats, length beats, midi)]"""
    bt = beat or B
    for e, d, m in notes:
        x = piano(F(m), vel * R.uniform(0.92, 1.03), _r(), d * bt, honky, wobble=wobble)
        if octave:
            x = x + 0.4 * np.pad(piano(F(m - 12), vel * 0.8, _r(), d * bt, honky), (0, 0))[: len(x)]
        b.add(track, x, t0 + e * bt + R.normal(0, 0.005), p)


def sparkle(b, t, notes, vel=0.25, p=0.3, gap=0.09, inst="celesta"):
    for k, m in enumerate(notes):
        x = I.celesta(F(m), vel, _r(), 1.4) if inst == "celesta" else I.vibes(F(m), vel, _r(), dur=1.4, trem_depth=0.12)
        b.add(inst, x, t + k * gap, p)


def pizz_run(b, t0, notes, gap=0.1, vel=0.4, p=0.1):
    for k, m in enumerate(notes):
        b.add("pizz", I.pizz(F(m), vel * R.uniform(0.92, 1.05), _r(), 0.45), t0 + k * gap, p)


def cut(b, t, fade=0.06):
    """fade every track out at t (only what is already written: later material is added after the cut)"""
    b.cuts.append(t)
    g = np.ones(N)
    a = ns(t)
    g[a:a + ns(fade)] = np.linspace(1, 0, ns(fade)) ** 1.5
    g[a + ns(fade):] = 0
    for k in b.tr:
        b.tr[k] *= g[None, :]


def chord_hit(b, t, name, vel=0.4, strum=0.05, bass=True, dur=1.8, honky=7.0):
    """a warm sustained chord: rolled guitar, piano, low bass"""
    root, pv, gt = CH[name]
    for k, m in enumerate(gt):
        b.add("gtr", I.pluck(F(m), 0.45 * vel / 0.4, _r(), dur=dur, bright=0.25), t + strum * k, -0.3)
    for k, m in enumerate(pv):
        b.add("piano", piano(F(m), vel, _r(), dur * 0.9, honky), t + 0.012 * k, 0.3 - 0.12 * k)
    if bass:
        b.add("bass", lp(I.pluck(F(root if root <= 47 else root - 12), 0.8, _r(), dur=dur, bright=0.05, pos=0.35), 900, 2), t, 0.0)




def bass_note(b, t, m, vel=0.7, dur=1.0):
    b.add("bass", lp(I.pluck(F(m), vel, _r(), dur=dur, bright=0.05, pos=0.35), 900, 2), t, 0.0)




def bwomp(b, t, m=34, vel=0.55, dur=0.34, fall=1.6, p=0.0):
    """a soft tuba 'bwomp' (music-hall wink for the stink): a low note that scoops in flat and sags"""
    b.add("tuba", I.brass(F(m), dur, vel, _r(), kind="tuba", scoop=-45.0, rel=0.09, fall=fall), t, p)


def wah(b, t, m=53, vel=0.5, steps=(0, -1, -3), gap=0.2, dur=0.2):
    """a soft bassoon 'wah-wah-waaah' sliding down"""
    for k, d in enumerate(steps):
        b.add("reed", I.reed(F(m + d), dur * (2.4 if k == len(steps) - 1 else 1.0), vel * (1 - 0.1 * k), _r(), 0.09), t + k * gap, -0.1)


def rh(b, t, name, dur=1.8, vel=0.3, p=0.2):
    """a warm Rhodes chord (the ward's lullaby)"""
    root, pv, gt = CH[name]
    for k, m in enumerate(pv):
        b.add("rhodes", I.rhodes(F(m), dur, vel * (0.9 + 0.1 * (k % 2)), _r(), 0.3, trem=0.15), t + 0.015 * k, p - 0.15 * k)


def glock(b, t, notes, vel=0.3, gap=0.07, p=0.3):
    for k, m in enumerate(notes):
        b.add("glock", I.glock(F(m), vel, _r(), 1.5), t + k * gap, p - 0.1 * k)


def vib_chord(b, t, notes, vel=0.22, dur=1.6, p=0.2, gap=0.03):
    for k, m in enumerate(notes):
        b.add("vibes", I.vibes(F(m), vel, _r(), dur=dur, trem_depth=0.18), t + k * gap, p - 0.1 * k)




def dance(b, t0, t1, bpm, layers=("lute", "bass", "drum", "shaker"), vel=1.0, chords=TUNE_CH, bar0=0, drum_vel=1.0, t_in=None):
    """the straight dance feel (bar = 4 beats, eighths): lute arpeggio ostinato, upright bass (root / fifth), hand drum, shaker.
    Entered / left at t0 / t1; chords loop every 8 bars"""
    Bd = 60.0 / bpm
    E = Bd / 2
    tb, i = t0, bar0
    slots = {0: "dum", 2: "tek", 3: "ta", 4: "dum", 6: "tek", 7: "ta"}
    while tb < t1 - 0.05:
        name = chords[i % len(chords)]
        root, pv, gt = CH[name]
        for e in range(8):
            t = tb + e * E
            if t >= t1 - 0.02:
                break
            beat, off = divmod(e, 2)
            if t_in is not None and t < t_in - 0.01:
                continue
            if "lute" in layers:
                m = gt[[0, 2, 1, 3][e % 4]]
                b.add("lute", I.lute(F(m + (12 if e % 4 == 3 else 0)), 0.5 * vel * (1.0 if off == 0 else 0.7) * R.uniform(0.9, 1.05), _r(), 0.5), t + R.normal(0, 0.003), -0.3)
            if "bass" in layers and off == 0:
                m = root if beat % 2 == 0 else root + 7
                m = m - 12 if m > 47 else m
                b.add("bass", lp(I.pluck(F(m), 0.8 * vel, _r(), dur=0.55, bright=0.05, pos=0.35), 900, 2), t + 0.008, 0.0)
            if "drum" in layers and e in slots:
                k = slots[e]
                b.add("drum", I.hand_drum(k, (0.7 if k == "dum" else 0.45 if k == "tek" else 0.25) * vel * drum_vel * R.uniform(0.9, 1.05), _r()), t, 0.2 if k != "dum" else 0.0)
            if "shaker" in layers:
                b.add("shaker", I.shaker((0.22 if off == 0 else 0.14) * vel, _r()), t, 0.4)
            if "gtr" in layers and off == 0:
                b.add("gtr", I.pluck(F(pv[beat % 4]), 0.35 * vel, _r(), dur=0.5, bright=0.3), t + 0.01, -0.3)
        tb += 8 * E
        i += 1


def tune(b, t0, t1, bpm, inst="fiddle", track=None, vel=0.5, bar0=0, p=0.1, octave=0, legato=0.9, vib=1.0, t_in=None):
    """play the band's 8-bar tune (looping) from t0; stop at t1"""
    E = 60.0 / bpm / 2
    track = track or inst
    tb, i = t0, bar0
    while tb < t1 - 0.05:
        bar = TUNE[i % 8]
        for e, m in enumerate(bar):
            t = tb + e * E
            if m is None or t >= t1 - 0.02 or (t_in is not None and t < t_in - 0.01):
                continue
            nn = 1
            while e + nn < 8 and bar[e + nn] is None:
                nn += 1
            d = E * (nn - 1 + legato)
            v = vel * R.uniform(0.92, 1.04) * (1.0 if e % 2 == 0 else 0.85)
            f = F(m + octave)
            if inst == "fiddle":
                x = I.fiddle(f, d, v, _r(), vib=vib)
            elif inst == "recorder":
                x = I.recorder(f, d, v, _r())
            elif inst == "vibes":
                x = I.vibes(f, v * 0.8, _r(), dur=min(1.0, d * 2), trem_depth=0.1)
            else:
                x = I.lute(f, v, _r(), 0.6)
            b.add(track, x, t + R.normal(0, 0.004), p)
        tb += 8 * E
        i += 1


def cornett(b, t0, t1, bpm, vel=0.4, chords=TUNE_CH, bar0=0, p=-0.1, two=False):
    """mellow cornett: one sustained chord tone per bar (two per bar when `two`)"""
    Bd = 60.0 / bpm
    tb, i = t0, bar0
    while tb < t1 - 0.2:
        root, pv, gt = CH[chords[i % len(chords)]]
        for j, (off, m) in enumerate(((0, pv[2] + 12), (2, pv[1] + 12))):
            if j == 1 and not two:
                break
            d = min(Bd * (2 if two else 3.8) * 0.92, t1 - (tb + off * Bd) - 0.02)
            if d > 0.2:
                b.add("cornett", I.brass(F(m), d, vel * R.uniform(0.9, 1.0), _r(), kind="soft", scoop=-18.0, rel=0.1, vib=3.0), tb + off * Bd, p)
        tb += 4 * Bd
        i += 1


def drone_on(b, t0, t1, vel=0.4, notes=(38, 45)):
    d = t1 - t0
    b.add("drone", I.drone([F(m) for m in notes], d, vel, _r(), att=min(0.6, d * 0.4), rel=0.3), t0, 0.0)


def fiddle_run(b, t, notes, gap=0.05, vel=0.5, d=0.3, p=0.1):
    for k, m in enumerate(notes):
        b.add("fiddle", I.fiddle(F(m), d if k == len(notes) - 1 else gap * 1.6, vel * (0.8 + 0.2 * k / max(1, len(notes) - 1)), _r()), t + k * gap, p)



def build():
    b = Band()
    s = lambda i: T.shot_t(i)[0]
    tf = fr(T.FLASH)
    BD = 138.0
    Bd = 60.0 / BD

    # 1 HOOK 0 - 5.5: the square dances; a soft medieval underlay at 138 bpm (lute ostinato, upright bass, hand drum, shaker, a recorder
    # tune), the band strikes up @149 (fiddle, bagpipe drone, cornett, louder drum) and stops on the flash
    dance(b, 0.0, 4.93, BD, layers=("lute", "bass", "drum", "shaker"), vel=0.8)
    tune(b, 0.0, 4.93, BD, inst="recorder", vel=0.34, bar0=0)
    cut(b, 4.93, 0.03)
    ts = fr(T.BAND)
    fiddle_run(b, ts, [62, 69, 74, 77], 0.05, 0.5, 0.25)
    dance(b, ts, tf, BD, layers=("lute", "bass", "drum", "shaker"), vel=1.05, drum_vel=1.2)
    tune(b, ts + 0.2, tf, BD, inst="fiddle", vel=0.55, bar0=0)
    cornett(b, ts, tf, BD, 0.45)
    drone_on(b, ts, tf, 0.5)
    cut(b, tf, 0.04)
    b.cue(0.0, "HOOK: a soft medieval-fair underlay at 138 bpm - lute-like ostinato, upright bass, hand drum, shaker, a recorder tune (D dorian: Dm7 Cmaj7 Dm7 Am7)")
    b.cue(ts, "BAND @149: the band strikes up - a fiddle run (D3 A3 D4 F4), the band's original 8-bar tune on fiddle, cornett, bagpipe drone, louder hand drum; stops dead on the flash @165")

    # 2 STREET 5.5 - 11.15: a lazy July morning; vibes with the spire, a recorder answer in the door gap; music stops when she dances
    groove(b, 5.62, 11.12, LAZY, layers=("gtr", "bass", "piano", "brush", "shaker"), vel=0.72)
    line(b, 5.64, LIFT, 0.26, beat=0.12)
    vib_chord(b, fr(T.SPIRE) + 0.02, [62, 66, 69], 0.2, 2.0, 0.2)
    for k, m in enumerate((74, 72, 69)):
        b.add("recorder", I.recorder(F(m), 0.1 if k < 2 else 0.2, 0.4, _r()), 7.89 + 0.11 * k, 0.2)
    cut(b, 11.12, 0.06)
    b.cue(5.62, "THE MORNING: a lazy loop - guitar, bass, piano after-beats, brushes, shaker (Dm7 G6 Dm7 Am7); a rising lift (D F# A) in the gap after 'band.'")
    b.cue(fr(T.SPIRE), "SPIRE @217: a vibes chord (D4 F#4 A4) rings with the far cathedral bell; a 3-note recorder answer in the door gap (7.87-8.24)")
    b.cue(11.12, "FRAU TROFFEA @336: the music stops - only her heels keep the rhythm (SFX) until the baker drops his loaf")

    # 3 JOIN 12.33 - 17.27: her footsteps are the beat (138 bpm grid from 11.2); each joiner adds a layer; the crowd swell adds the fiddle
    A0 = 11.2 + 1.7391304 * 1       # grid anchor: bar starts every 4 beats from 11.2 (1.739 s)
    dance(b, A0, 16.90, BD, layers=("drum", "shaker"), vel=0.7, t_in=fr(T.LOAF) - 0.06)
    dance(b, A0, 16.90, BD, layers=("lute",), vel=0.8, t_in=14.243)
    dance(b, A0, 16.90, BD, layers=("bass",), vel=0.9, t_in=14.678)
    tune(b, A0, 16.90, BD, inst="recorder", vel=0.34, t_in=14.678)
    tune(b, A0, 16.90, BD, inst="fiddle", vel=0.42, t_in=15.765)
    cornett(b, 15.765, 16.9, BD, 0.4, bar0=2)
    drone_on(b, 15.765, 16.9, 0.4)
    cut(b, 16.92, 0.05)
    b.cue(fr(T.LOAF), "LOAF @416: a hand drum + shaker join the footsteps' beat; lute ostinato @14.2 (cobbler), recorder tune + bass @14.7 (child, merchants)")
    b.cue(15.77, "SWELL @472-494: the fiddle, a cornett and the bagpipe drone join as the square fills with hundreds")

    # 4 CHAMBER 17.27 - 22.07: a warm interior; the council chief's hopeful 'wah'; the doctors' tiny jig on lute
    wah(b, 17.0, 50, 0.38, (0, -1, -3), 0.2, 0.13)
    groove(b, 17.45, 21.50, LAZY, layers=("gtr", "bass", "piano", "brush"), vel=0.7)
    for i, nm in enumerate(["Dm7", "Am7"]):
        rh(b, 17.5 + i * 2.6, nm, 2.3, 0.2)
    line(b, 19.58, LIFT, 0.24, beat=0.12)
    tune(b, 21.60, 22.06, 160.0, inst="lute", vel=0.5, p=0.2)
    cut(b, 22.04, 0.03)
    b.cue(17.0, "THE COUNCIL CHIEF: a small bassoon 'wah-wah-waaah' (D3 C#3 B2) in the gap after 'hundreds.'")
    b.cue(17.45, "THE CHAMBER: a warm loop - guitar, bass, piano, brushes, a Rhodes pad (Dm7 G6 Dm7 Am7)")
    b.cue(21.60, "JIG @648-661: the doctors' tiny jig - the dance tune's first notes on lute at 160 bpm")

    # 5 PLAN 22.07 - 26.93: 'Luckily' bright (D major); a glock 'ta-da' for the scroll; the band stops on 'Unluckily', a bassoon 'wah' in the gap, the freeze
    groove(b, 22.12, 24.26, WARM, layers=("gtr", "bass", "piano", "brush", "shaker"), vel=0.85)
    glock(b, 23.93, [86, 90, 93], 0.13, 0.075, 0.2)
    wah(b, 24.29, 52, 0.42, (0, -1, -2), 0.09, 0.09)
    groove(b, 24.62, 25.80, [("Dm7", 4), ("Gm7", 4)], layers=("gtr", "bass"), vel=0.45, half=True)
    cut(b, 25.83, 0.03)
    bwomp(b, T.GULP_T + 0.03, 38, 0.45, 0.4, 2.0, 0.1)
    for k, m in enumerate((62, 60, 57)):
        b.add("pizz", I.pizz(F(m), 0.25, _r(), 0.3), 26.52 + 0.14 * k, 0.15)
    b.cue(22.12, "LUCKILY: bright and warm - guitar, bass, piano, brushes, shaker in D major (D6/9 G6 D6/9 A7); a glockenspiel 'ta-da' (D6 F#6 A6) for the scroll @718")
    b.cue(24.29, "UNLUCKILY: the band stops, a small bassoon 'wah-wah-waaah' (E3 Eb3 D3) in the gap after 'plan.'; then a thin Dm7 / Gm7 guitar + bass")
    b.cue(25.83, "FREEZE @775: everything stops; a soft tuba 'bwomp' (D2) with the gulp in the gap after 'dancing.'; three tiptoe pizz notes")

    # 6 GUILDHALL 26.93 - 31.33: bagpipe drone builds with the doors, drum + lute in step with the hammers, the tuning-up hush, the flourish
    g0 = 27.53
    drone_on(b, 26.97, 30.40, 0.38)
    dance(b, g0, 28.85, BD, layers=("drum", "lute"), vel=0.7)
    dance(b, 30.94, 31.9, BD, layers=("lute", "bass", "drum", "shaker"), vel=0.75, drum_vel=0.9)
    fiddle_run(b, 30.47, [62, 69, 74, 77, 81, 86], 0.055, 0.34, 0.3)
    cornett(b, 30.47, 31.9, BD, 0.32)
    tune(b, 30.94, 31.9, BD, inst="fiddle", vel=0.38, bar0=0)
    b.cue(26.97, "DOORS @809: a low bagpipe drone swells with the guildhall doors; a hand drum + lute pick up the hammers' beat @27.5-28.9")
    b.cue(29.0, "TUNING UP @883-893: the music hushes to the drone while the SFX fiddles and pipes tune")
    b.cue(30.47, "FLOURISH @914: a fiddle run (D3 A3 D4 F4 A4 D5) + cornett, then the band's tune from the professional dancers @928")

    # 7 CHAOS 31.33 - 36.67: the band plays faster (152 bpm), then the dancers wobble: a record-wind-down slide and a woozy slow loop with star chimes
    c0 = fr(958)
    dance(b, c0, 33.27, 152.0, layers=("lute", "bass", "drum", "shaker", "gtr"), vel=1.15, drum_vel=1.25)
    tune(b, c0, 33.27, 152.0, inst="fiddle", vel=0.58, bar0=0)
    tune(b, c0, 33.27, 152.0, inst="recorder", vel=0.3, bar0=0, octave=12)
    cornett(b, c0, 33.27, 152.0, 0.45, two=True)
    drone_on(b, c0, 33.27, 0.5)
    cut(b, 33.28, 0.05)
    b.add("fiddle", I.fiddle(F(74), 0.95, 0.5, _r(), slide=lambda t: -1100 * np.clip(t / 0.9, 0, 1) ** 1.6), 33.30, 0.1)
    groove(b, 33.62, 36.62, ["Dm7", "Gm7", "Dm7", "Am7"], layers=("gtr", "bass", "piano"), vel=0.55, honky=18.0, wobble=22.0, half=True, bpm=76)
    for tm in (33.93, 34.62, 35.32):
        glock(b, tm, [93, 96, 100], 0.14, 0.09, 0.3)
    for tm, m in ((34.28, 34), (35.05, 31), (35.62, 36)):
        bwomp(b, tm, m, 0.42, 0.3, 1.6, 0.0)
    b.cue(c0, "FRANTIC @958: the band plays faster (152 bpm) - fiddle, recorder an octave up, cornett, drone, drum, lute (manic but soft)")
    b.cue(33.28, "WOBBLE @999: the band winds down - the music stops, a fiddle slides down a 6th (D5 -> F4); a woozy half-time loop (76 bpm, detuned piano, Dm7 Gm7 Dm7 Am7)")
    b.cue(33.93, "FLOPS @1015-1075: glockenspiel star chimes (A6 C7 E7) and soft tuba 'bwomps' (D2 G1 C2) as the dancers flop onto benches")

    # 8 BAN 36.67 - 43.0: dusk; a gentle slow loop; a sigh 'wah'; the music STOPS on the red X; hush while the stage is torn down
    groove(b, 36.82, 39.86, SOLEMN, layers=("gtr", "bass", "piano"), vel=0.55, half=True, bpm=80)
    for i, nm in enumerate(["Dm7", "Bb6"]):
        rh(b, 36.9 + i * 3.0, nm, 2.6, 0.22)
    wah(b, 39.15, 57, 0.3, (0, -1, -3), 0.1, 0.1)
    cut(b, 39.88, 0.03)
    b.add("drum", I.hand_drum("dum", 0.7, _r()), fr(T.XSTAMP) + 0.0, 0.0)
    b.cue(36.82, "THE DUSK: a gentle half-time loop (Dm7 Bb6 Gm7 Am7), guitar + bass + piano + a Rhodes pad; a sigh 'wah' in the gap after 'banned'/'minds'")
    b.cue(39.88, "THE RED X @1197: the music STOPS dead on the stamp (a low hand-drum 'dum'); hush through the stage teardown and the nailed-up sign")

    # 9 ROAD 43.0 - 46.17: golden hour; a hopeful slow loop, a hush at the shrine, a single Rhodes chord
    groove(b, 43.18, 44.90, ["Fmaj9", "Cmaj7", "Dm7", "Am7"], layers=("gtr", "bass", "piano", "brush"), vel=0.55, half=True, bpm=78)
    cut(b, 44.93, 0.04)
    rh(b, 45.0, "Fmaj9", 2.2, 0.2, 0.1)
    vib_chord(b, 45.02, [72, 76, 79], 0.12, 2.0, 0.15)
    b.cue(43.18, "GOLDEN HOUR: a hopeful slow loop (Fmaj9 Cmaj7 Dm7 Am7), guitar + bass + piano after-beats")
    b.cue(45.0, "SHRINE @1349: a hush - one Rhodes chord (Fmaj9) and a soft vibes chord, nothing else; one foot keeps tapping (SFX)")

    # 10 LIBRARY 46.17 - 51.33: a curious walk, thinning for the famine, a sour wah on 'disease', a pizz tension for 'stress'
    groove(b, 46.30, 49.42, ["Dm7", "G6", "Em7", "A7"], layers=("gtr", "bass", "piano", "brush", "shaker"), vel=0.68, bpm=100)
    b.add("vibes", I.vibes(F(81), 0.16, _r(), dur=1.4, trem_depth=0.15), fr(T.POINTER) + 0.02, 0.25)
    for k, m in enumerate((72, 69)):
        b.add("vibes", I.vibes(F(m), 0.16, _r(), dur=1.0, trem_depth=0.1), 49.50 + 0.15 * k, 0.2)
    groove(b, 49.55, 50.62, [("Dm7", 4), ("Gm7", 4)], layers=("gtr", "bass"), vel=0.4, half=True, bpm=100)
    wah(b, 50.60, 53, 0.3, (0, -1, -3), 0.12, 0.11)
    for k, m in enumerate((57, 60, 62, 64, 65, 67, 69)):
        b.add("pizz", I.pizz(F(m), 0.22 + 0.02 * k, _r(), 0.3), 50.72 + 0.085 * k, 0.15 - 0.05 * k)
    cut(b, 51.30, 0.03)
    b.cue(46.30, "THE LIBRARY: a curious walk at 100 bpm (Dm7 G6 Em7 A7), guitar + bass + piano + brushes; a vibes note on the pointer @1415")
    b.cue(49.50, "FAMINE @1484: two falling vibes notes and the band thins; a small sour 'wah' under 'disease' @1504")
    b.cue(50.72, "STRESS @1520-1533: a rising pizz run (A3 C4 D4 E4 F4 G4 A4) with the clock's ticks, cut at the dissolve @1540")

    # 11 DUSK 51.33 - 58: quiet; a lone guitar, then a swaying lute pulse; the dance tune on a soft recorder; the warm D6/9 resolve with the wink 'ting'
    groove(b, 51.45, 53.00, ["Dm7", "Am7"], layers=("gtr", "bass"), vel=0.42, half=True, bpm=80)
    dance(b, 53.00, 56.55, 96.0, layers=("lute", "bass", "drum", "shaker"), vel=0.6, drum_vel=0.8)
    tune(b, 54.74, 56.45, 96.0, inst="recorder", vel=0.3, bar0=0)
    cut(b, 56.56, 0.05)
    chord_hit(b, T.WINK_T - 0.04, "D69", 0.32, 0.045, dur=1.8)
    b.add("pizz", I.pizz(F(86), 0.3, _r(), 0.4), T.WINK_T + 0.0, 0.25)
    glock(b, T.WINK_T + 0.02, [93, 98], 0.22, 0.12, 0.3)
    b.cue(51.45, "THE DUSK SQUARE: a lone, quiet guitar + bass (Dm7 Am7), half-time")
    b.cue(53.0, "SWAY @1590: a soft lute pulse at 96 bpm with bass, hand drum, shaker; the band's tune on a faint recorder from 'remember' - the in-joke")
    b.cue(T.WINK_T - 0.04, "WINK @1700: a warm D6/9 (rolled guitar, piano, low D) with a pizz 'ting' (D6) + glockenspiel (A6 D7)")
    end = np.ones(N)
    a = ns(57.2)
    end[a:] = np.linspace(1, 0, N - a) ** 1.3
    for k in b.tr:
        b.tr[k] *= end[None, :]
    return b


TARGET = {"gtr": 0.0, "piano": -3.0, "lead": -4.0, "bass": -2.0, "kick": -9.0, "brush": -14.0, "shaker": -15.0, "pizz": -5.0,
          "celesta": -8.0, "vibes": -8.0, "banjo": -9.0, "tuba": -6.0, "reed": -7.0, "rhodes": -5.0, "glock": -9.0,
          "lute": -2.0, "fiddle": -3.0, "recorder": -6.0, "cornett": -9.0, "drone": -9.0, "drum": -9.0}
SEND = {"gtr": 0.12, "piano": 0.18, "lead": 0.2, "bass": 0.05, "kick": 0.03, "brush": 0.1, "shaker": 0.1, "pizz": 0.15,
        "celesta": 0.3, "vibes": 0.28, "banjo": 0.15, "tuba": 0.08, "reed": 0.12, "rhodes": 0.22, "glock": 0.3,
        "lute": 0.14, "fiddle": 0.2, "recorder": 0.22, "cornett": 0.2, "drone": 0.1, "drum": 0.1}


def render(b, ref=-20.0):
    room = make_ir(1.1, 9, pre=0.012, hf=2.0)
    dry = np.zeros((2, N))
    wet = np.zeros(N)
    levels = {}
    for k, x in b.tr.items():
        if not np.any(x):
            continue
        L = integrated(x)
        g = dbg(ref + TARGET.get(k, -6) - L)
        levels[k] = (round(L, 1), round(ref + TARGET.get(k, -6), 1))
        x = x * g
        dry += x
        wet += SEND.get(k, 0.12) * x.mean(0)
    out = dry + 0.6 * convolve_st(wet, room)
    out = lp(hp(out, 35, 2), 9000, 1)          # soft, warm top
    return out, levels


SECTIONS = [  # (name, start, end) for the level automation in mix.py
    ("hook", 0.0, fr(165)), ("street", fr(165), fr(370)), ("join", fr(370), fr(518)), ("chamber", fr(518), fr(662)),
    ("plan", fr(662), fr(808)), ("guild", fr(808), fr(940)), ("chaos", fr(940), fr(1100)), ("ban", fr(1100), fr(1290)),
    ("road", fr(1290), fr(1385)), ("library", fr(1385), fr(1540)), ("dusk", fr(1540), T.WINK_T - 0.1), ("end", T.WINK_T - 0.1, T.DUR),
]

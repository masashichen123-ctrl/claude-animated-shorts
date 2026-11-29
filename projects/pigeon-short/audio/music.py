# Chill score for "Project Pigeon" (same approved chill style as the whale / emu / bat re-scores, new material).
# A laid-back 1940s-lab acoustic bed at 88 bpm with swung eighths: fingerpicked nylon guitar, warm Rhodes, round upright
# bass, brushes + shaker + a soft kick (no snare cracks, no crashes, no rolls), vibes and celesta sparkles, and the
# espionage-comedy colour: muted "tiptoe" pizzicato chops on the offbeats, a soft clarinet "coo" motif (only in narration
# gaps) and a gentle, very serious low horn on the Navy / Orcon beats. F major day loops, a cooler D-minor "spy" loop for
# the mistakes and the radar room. All composed here (no existing melodies). Comedy beats stay soft: celesta peeks as the
# pigeons look out @125-154, a reversed-vibes shimmer into the flash @166, a stiff pizz run for the officer's salute, a
# soft clarinet "wah" + low pizz plunk for the face-palm @690, a dead stop on the CANCEL stamp @1002 then a falling
# clarinet "wah-wah" in the gap, a low horn for the emblem @1337 and for "Orcon", a clarinet goodbye @1557, a warm resolve
# on Fmaj9 with a celesta "ting" on the wink @1750.
import numpy as np
from dsp import SR, ns, rng, pan, place, dbg, make_ir, convolve_st, integrated, lp, hp, bp, fades, phase, TAU, smooth_noise
import instruments as I
import timeline as T

N = ns(T.DUR)
BPM = 88.0
B = 60.0 / BPM            # one beat = 0.682 s
SW = 2 / 3                # swung eighth: the "&" lands 2/3 through the beat
F = I.m2f
fr = T.fr

# chord: (bass root, Rhodes voicing, guitar picking notes [thumb, thumb 2, finger, finger])
CH = {
    "Fmaj7": (41, [57, 60, 64, 69], [41, 48, 57, 64]),
    "Dm9": (38, [57, 60, 64, 65], [38, 45, 57, 64]),
    "Bbmaj7": (46, [57, 62, 65, 69], [46, 53, 62, 69]),
    "C9sus": (36, [58, 62, 65, 67], [36, 43, 53, 58]),
    "Gm7": (43, [58, 62, 65, 69], [43, 50, 58, 65]),
    "Am7": (45, [55, 60, 64, 67], [45, 52, 60, 64]),
    "D7": (38, [54, 57, 60, 64], [38, 45, 54, 60]),
    "Fmaj9": (41, [57, 60, 64, 67], [41, 48, 57, 64]),
}
DAY = ["Fmaj7", "Dm9", "Bbmaj7", "C9sus"]
SPY = ["Dm9", "Gm7", "Am7", "D7"]
BRIGHT = ["Bbmaj7", "C9sus", "Am7", "Dm9"]

# the pigeon "coo" motif (clarinet): a lazy coo-COO-coo and a sigh down, F major (offset in beats, length in beats, midi)
MOTIF = [(0.0, 0.45, 69), (SW, 0.3, 69), (1.0, 0.9, 72), (2.0, 0.45, 69), (2 + SW, 0.3, 65), (3.0, 1.2, 67)]

R = rng(1943)
CUTS = [fr(T.FLASH), fr(T.STAMP) - 0.05]


def _r():
    return rng(int(R.integers(1 << 30)))


def clar(f, dur, vel=0.4, r=None, rel=0.1, bend=None):
    """a soft clarinet (chalumeau / clarion): odd-harmonic reed tone, slow attack, a touch of breath + late vibrato"""
    r = r or rng(0)
    n = ns(dur + rel)
    t = np.arange(n) / SR
    env = np.minimum(1, t / 0.05) * np.where(t < dur, 1.0, np.exp(-(t - dur) / (rel * 0.35)))
    env *= 1 + 0.05 * np.sin(TAU * 5.0 * t)
    cents = -18 * np.exp(-t / 0.03) + 3 * smooth_noise(n, r, 4.0) + 7 * np.clip((t - 0.2) / 0.3, 0, 1) * np.sin(TAU * 5.0 * t + r.uniform(0, TAU))
    if bend is not None:
        cents = cents + bend(t)
    ph = phase(f * 2 ** (cents / 1200))
    y = np.zeros(n)
    for k, a in ((1, 1.0), (2, 0.07), (3, 0.5), (4, 0.04), (5, 0.28), (6, 0.03), (7, 0.15), (9, 0.07), (11, 0.03)):
        if k * f < 7000:
            y += a * np.sin(k * ph + r.uniform(0, TAU))
    y += bp(r.standard_normal(n), 900, 3500, 1) * 0.025 * np.minimum(1, t / 0.05)
    return fades(lp(y * env * vel / 1.6, 4200, 2), 0.002, 0.03)


def horn(m, dur, vel=0.4, r=None):
    """the 'very serious' low horn: a soft round brass note (no blat)"""
    y = I.brass(F(m), dur, vel, r or _r(), kind="soft", scoop=-10.0, rel=0.25)
    return fades(lp(y, 1400, 2), 0.01, 0.1)


class Band:
    def __init__(self):
        self.tr, self.cues = {}, []

    def add(self, name, x, t, p=0.0, g=1.0):
        if name not in self.tr:
            self.tr[name] = np.zeros((2, N))
        place(self.tr[name], pan(x, p) if np.ndim(x) == 1 else x, t, g)

    def cue(self, t, d):
        self.cues.append((t, d))


def groove(b, t0, t1, chords, layers=("gtr", "bass", "rhodes", "brush", "shaker", "kick", "tip"), vel=1.0):
    """lay the band from t0 to t1; chords = names (one bar of 4 beats each, looped) or (name, beats) pairs"""
    seq = [(c, 4) if isinstance(c, str) else c for c in chords]
    tb, i = t0, 0
    while tb < t1 - 0.05:
        name, nb = seq[i % len(seq)]
        root, rh, gt = CH[name]
        dur = min(nb * B, t1 - tb)
        if "rhodes" in layers:
            for k, m in enumerate(rh):
                b.add("rhodes", I.rhodes(F(m), dur * 0.95, 0.33 * vel * R.uniform(0.9, 1.05), _r(), trem=0.12), tb + 0.012 * k + 0.02, 0.25 - 0.15 * k)
        beat = 0
        while beat < nb:
            t = tb + beat * B
            if t >= t1 - 0.02:
                break
            if "gtr" in layers:     # thumb on the beat, a finger on the swung &
                b.add("gtr", I.pluck(F(gt[0] if beat % 2 == 0 else gt[1]), 0.55 * vel * R.uniform(0.9, 1.05), _r(), dur=1.2, bright=0.25, pos=0.22), t + R.normal(0, 0.006), -0.3)
                if t + SW * B < t1 - 0.02:
                    b.add("gtr", I.pluck(F(gt[2 + (beat % 2)]), 0.38 * vel * R.uniform(0.85, 1.05), _r(), dur=0.9, bright=0.3, pos=0.2), t + SW * B + R.normal(0, 0.008), -0.35)
            if "tip" in layers and beat in (1, 3) and t + SW * B < t1 - 0.05:   # muted tiptoe pizzicato chops on the & of 2 and 4
                for k, m in enumerate(rh[1:3]):
                    b.add("tip", I.pizz(F(m + 12), 0.3 * vel * R.uniform(0.85, 1.05), _r(), 0.16), t + SW * B + 0.015 * k + R.normal(0, 0.004), 0.45)
            if "bass" in layers and beat in (0, 2):
                m = root if beat == 0 else root + 7
                if m > 47:
                    m -= 12
                b.add("bass", lp(I.pluck(F(m), 0.8 * vel, _r(), dur=1.1, bright=0.05, pos=0.35), 900, 2), t + 0.01, 0.0)
            if "kick" in layers and beat in (0, 2):
                b.add("kick", I.soft_kick(0.5 * vel, _r()), t)
            if "brush" in layers and beat in (1, 3):
                b.add("brush", I.brush(0.4 * vel, _r(), dur=0.4, swish=True), t - 0.08, 0.15)
            if "shaker" in layers:
                b.add("shaker", I.shaker(0.3 * vel, _r()), t, 0.4)
                if t + SW * B < t1 - 0.02:
                    b.add("shaker", I.shaker(0.18 * vel, _r()), t + SW * B, 0.4)
            beat += 1
        tb += nb * B
        i += 1


def clar_motif(b, t0, notes=None, vel=0.5, transpose=0, beat=None, p=-0.15):
    """the pigeon 'coo' motif on a soft clarinet; placed only inside narration gaps"""
    bt = beat or B
    fig = MOTIF[:notes] if notes else MOTIF
    for e, d, m in fig:
        b.add("clar", clar(F(m + transpose), d * bt, vel, _r()), t0 + e * bt, p)


def wah(b, t, notes, vel=0.4, p=-0.1, slide=-90, d=0.3, gap=0.2):
    """a soft clarinet 'wah-wah': each note sags down a little"""
    for k, m in enumerate(notes):
        b.add("clar", clar(F(m), d, vel, _r(), bend=lambda tt_, s=slide, d=d: s * np.clip(tt_ / d, 0, 1) ** 2), t + k * gap, p)


def sparkle(b, t, notes, vel=0.25, p=0.3, gap=0.09, damp=None, inst="vibes"):
    for k, m in enumerate(notes):
        if inst == "vibes":
            b.add("vibes", I.vibes(F(m), vel, _r(), dur=1.6, trem_depth=0.15, damp=damp), t + k * gap, p)
        else:
            b.add("celesta", I.celesta(F(m), vel, _r(), 1.4), t + k * gap, p)


def pizz_run(b, t0, notes, gap=0.1, vel=0.4, p=0.1):
    for k, m in enumerate(notes):
        b.add("pizz", I.pizz(F(m), vel * R.uniform(0.92, 1.05), _r(), 0.45), t0 + k * gap, p)


def cut(b, t, fade=0.06):
    """fade every track out at t (only what is already written: later material is added after the cut)"""
    g = np.ones(N)
    a = ns(t)
    g[a:a + ns(fade)] = np.linspace(1, 0, ns(fade))
    g[a + ns(fade):] = 0
    for k in b.tr:
        b.tr[k] *= g[None, :]


def chord_hit(b, t, name, vel=0.4, strum=0.05, bass=True, dur=1.8):
    """a warm sustained chord: rolled guitar, Rhodes, low bass"""
    root, rh, gt = CH[name]
    for k, m in enumerate(gt):
        b.add("gtr", I.pluck(F(m), 0.45 * vel / 0.4, _r(), dur=dur, bright=0.25), t + strum * k, -0.3)
    for k, m in enumerate(rh):
        b.add("rhodes", I.rhodes(F(m), dur * 0.9, vel, _r(), trem=0.1), t + 0.01 * k, 0.25 - 0.15 * k)
    if bass:
        b.add("bass", lp(I.pluck(F(root if root <= 47 else root - 12), 0.8, _r(), dur=dur, bright=0.05, pos=0.35), 900, 2), t, 0.0)


def build():
    b = Band()
    s = lambda i: T.shot_t(i)[0]
    tf = fr(T.FLASH)

    # 1 HOOK 0 - 5.53: tiptoe guitar + Rhodes + a muted pizz walk, no drums; celesta peeks as the pigeons look out
    groove(b, 0.0, tf - 0.03, [("Dm9", 4), ("Gm7", 4)], layers=("gtr", "rhodes", "bass", "tip"), vel=0.75)
    b.cue(0.0, "HOOK: fingerpicked guitar + Rhodes + soft bass + muted tiptoe pizzicato chops (Dm9 - Gm7), no drums")
    for k, (f, m) in enumerate(zip(T.PEEKS, [86, 89, 93])):
        b.add("celesta", I.celesta(F(m), 0.16, _r(), 1.2), fr(f) + 0.03, [-0.35, 0.0, 0.35][k])
    b.cue(fr(T.PEEKS[0]), "PIGEONS PEEK @125 / 139 / 154: three tiny celesta notes (D F A), one per pigeon, left to right")
    for m in [74, 78, 81, 86, 90]:
        x = I.vibes(F(m), 0.26, _r(), dur=0.3, trem_depth=0.1)[::-1]
        b.add("vibes", fades(x, 0.15, 0.004), tf - len(x) / SR, 0.2)
    cut(b, tf, 0.03)
    b.cue(tf, "FLASH @166: a soft reversed-vibes shimmer swells into the frame; the band stops on it")

    # 2 THE PLAN 5.53 - 9.5: smoking silence, then the lab groove creeps in on the chalkboard
    groove(b, 5.88, s(3), [("Fmaj7", 4), ("Dm9", 4)], layers=("gtr", "bass", "rhodes", "brush", "shaker", "tip"), vel=0.85)
    b.cue(5.88, "BOARD: the groove creeps in after the flash - guitar, bass, Rhodes, brushes, shaker, tiptoe pizz (Fmaj7 - Dm9)")
    clar_motif(b, 9.16, notes=3, vel=0.34, beat=0.17)
    b.cue(9.16, "clarinet 'coo-coo-COO' (A A C) in the gap after 'simple.' (9.14-9.54)")

    # 3 THE BOX 9.5 - 12.07
    groove(b, s(3), s(4), [("Bbmaj7", 4), ("C9sus", 4)], vel=0.95)
    for f, m in zip(T.PECKS, [84, 88, 91]):
        b.add("vibes", I.vibes(F(m), 0.12, _r(), dur=0.8, trem_depth=0.1, damp=0.2), fr(f) + 0.1, 0.3)
    b.cue(s(3), "TRAINING BOX: full groove with kick (Bbmaj7 - C9sus); three tiny vibes plinks follow the pellets @309 / 324 / 336 (C E G)")

    # 4 THE NOSE 12.07 - 16.77: lighter; vibes light up with the screens, pizz hops into the seats
    groove(b, s(4), s(5), [("Gm7", 4), ("C9sus", 2), ("Fmaj7", 2)], layers=("gtr", "bass", "rhodes", "brush", "shaker", "tip"), vel=0.9)
    sparkle(b, fr(406), [79], 0.16, -0.3, damp=0.5)
    sparkle(b, fr(416), [84], 0.16, 0.0, damp=0.5)
    sparkle(b, fr(426), [88], 0.16, 0.3, damp=0.5)
    b.cue(fr(406), "SCREENS GLOW @406 / 416 / 426: three vibes notes rising G C E, left to right")
    pizz_run(b, fr(T.HOPS[0]) + 0.05, [65], 0.1, 0.32, -0.4)
    pizz_run(b, fr(T.HOPS[1]) + 0.05, [69], 0.1, 0.32, 0.0)
    pizz_run(b, fr(T.HOPS[2]) + 0.05, [72], 0.1, 0.32, 0.4)
    b.cue(fr(T.HOPS[0]), "PIGEONS HOP IN @438 / 454 / 470: three little pizz steps (F A C)")

    # 5 SCREENS POV + SKY 16.77 - 21.83: bright; a lift on the cut to the sky, a celesta bank as the missile steers
    groove(b, s(5), s(6), BRIGHT, vel=0.95)
    sparkle(b, fr(600), [81, 84, 88, 91, 93], 0.14, 0.2, 0.07)
    b.cue(s(5), "SCREENS: the groove brightens (Bbmaj7 C9sus Am7 Dm9)")
    b.cue(fr(600), "CUT TO THE SKY @600: a little vibes lift (A C E G A)")
    sparkle(b, fr(T.STEER[0]) + 0.05, [86, 89, 93, 96], 0.1, 0.25, 0.1, inst="celesta")
    b.cue(fr(T.STEER[0]), "MISSILE STEERS @607-632: a celesta arpeggio banks upward (D F A C)")

    # 6 MISTAKES + THE RULE 21.83 - 26.77: the cooler 'spy' loop, no kick
    groove(b, s(6), s(7), SPY, layers=("gtr", "bass", "rhodes", "brush", "shaker", "tip"), vel=0.85)
    b.cue(s(6), "MISTAKES: the cooler spy loop (Dm9 Gm7 Am7 D7), tiptoe pizz, no kick")
    ts = fr(T.SLAP)
    wah(b, ts + 0.02, [67, 64], 0.34, -0.1, slide=-80, d=0.2, gap=0.19)
    b.add("pizz", I.pizz(F(38), 0.42, _r(), 0.5), ts + 0.02, 0.0)
    b.cue(ts, "FACE-PALM @690: a soft clarinet 'wah-wah' (G E) + a low pizz plunk in the gap after 'mistakes,'")
    for f, m in zip((748, 756, 782), (84, 88, 93)):
        b.add("celesta", I.celesta(F(m), 0.06, _r(), 1.0), fr(f) + 0.03, [-0.45, 0.0, 0.45][[748, 756, 782].index(f)])
    b.cue(fr(T.AYE[0]), "AYE @748 / 756 / 782: three tiny celesta notes (C E A), the third joins after the head tilt")

    # 7 THE VOTE 26.77 - 28.53: playful, pizz swerves left-right in time with the slips
    groove(b, s(7), s(8), [("Bbmaj7", 2), ("C9sus", 2), ("Bbmaj7", 2), ("Gm7", 2)], layers=("gtr", "bass", "rhodes", "shaker", "tip"), vel=0.85)
    for f, m, p_ in zip((818, 826, 843), (65, 69, 72), (-0.6, 0.6, -0.6)):
        b.add("pizz", I.pizz(F(m), 0.26, _r(), 0.3), fr(f) + 0.02, p_)
    b.add("celesta", I.celesta(F(96), 0.12, _r(), 1.0), fr(844), 0.3)
    b.cue(fr(T.BALLOT[0]), "VOTE @818 / 826 / 836: three pizz notes swerving left-right-left (F A C; the third waits for the end of 'vote.' @843), a celesta blip on the green light @844")

    # 8 THE MONEY 28.53 - 31.43: sunny, kick back in; a happy vibes run on the cha-ching
    groove(b, s(8), s(9), [("Fmaj7", 4), ("Bbmaj7", 4)], vel=1.0)
    sparkle(b, fr(T.CHING) + 0.03, [81, 84, 88, 93], 0.14, 0.3, 0.08)
    b.cue(s(8), "FUNDING: sunny full groove (Fmaj7 - Bbmaj7)")
    b.cue(fr(T.CHING), "CHA-CHING @934: a happy vibes run (A C E A) in the gap after 'start.'")

    # 9 LOFT + CANCEL 31.43 - 33.4: golden, warm; the music STOPS dead on the stamp
    tst = fr(T.STAMP)
    groove(b, s(9), tst - 0.05, [("Bbmaj7", 4), ("C9sus", 4)], layers=("gtr", "bass", "rhodes", "brush", "shaker", "tip"), vel=0.95)
    cut(b, tst - 0.05, 0.05)
    b.cue(s(9), "LOFT: warm golden groove (Bbmaj7 - C9sus), the pigeons flutter @959-984")
    b.cue(tst - 0.05, "CANCEL STAMP @1002: the band stops dead (50 ms fade), silent through 'canceled in 1944.'")
    wah(b, 34.88, [72, 69, 65], 0.34, -0.1, slide=-110, d=0.26, gap=0.24)
    b.add("pizz", I.pizz(F(34), 0.4, _r(), 0.6), 35.30, 0.0)
    b.cue(34.88, "a falling clarinet 'wah-wah-wah' (C A F) + a low pizz in the gap after '1944.' (34.82-35.54)")

    # 10 THE RADAR ROOM 35.54 - 39.47: cool, sparse spy loop; a stiff pizz run for the salute
    groove(b, 35.50, s(11), [("Dm9", 4), ("Gm7", 4)], layers=("gtr", "bass", "rhodes", "shaker", "tip"), vel=0.8)
    b.cue(35.50, "RADAR ROOM: sparse and cool - guitar, bass, Rhodes, shaker, tiptoe pizz (Dm9 - Gm7), no drums")
    pizz_run(b, fr(T.SALUTE) + 0.04, [65, 69, 72, 77], 0.07, 0.22, -0.2)
    b.cue(fr(T.SALUTE), "SALUTE @1172: a stiff little pizz run (F A C F) in the gap after 'birds.'")

    # 11 NAVY OFFICE 39.47 - 45.5 (XF 1184): sober and warm; the low horn for the emblem
    groove(b, s(11), 45.20, [("Dm9", 4), ("Gm7", 4), ("Bbmaj7", 4), ("Am7", 4)], layers=("gtr", "bass", "rhodes", "brush", "tip"), vel=0.8)
    b.cue(s(11), "NAVY (XF @1184): sober, warm groove (Dm9 Gm7 Bbmaj7 Am7), brushes, no kick")
    b.add("horn", horn(57, 1.0, 0.34), fr(1286), 0.0)
    b.add("horn", horn(50, 1.9, 0.42), fr(T.EMBLEM[1]), 0.0)
    b.add("bass", lp(I.pluck(F(38), 0.7, _r(), dur=1.8, bright=0.05, pos=0.35), 900, 2), fr(T.EMBLEM[1]), 0.0)
    b.cue(fr(1286), "NEW NAME @1286: a gentle, very serious low horn (A3)")
    b.cue(fr(T.EMBLEM[1]), "EMBLEM STAMP @1337: the low horn settles on D3 (with the low stamp thud and a held bass D)")

    # 12 ORCON + ELECTRONICS 45.5 - 52.33
    b.add("horn", horn(50, 0.55, 0.38), 45.28, 0.0)
    b.cue(45.28, "PROJECT ORCON: one short 'very serious' horn note (D3) in the gap before 'Orcon.'")
    groove(b, 46.30, 49.10, [("Dm9", 4), ("Gm7", 4)], layers=("gtr", "bass", "rhodes", "brush", "shaker"), vel=0.8)
    sparkle(b, fr(T.YEARS[0]), [72, 74, 77, 79, 81, 84, 86], 0.1, 0.25, 0.1)
    b.cue(46.30, "ORCON: the groove returns light (Dm9 - Gm7); the calendar flips @1408-1429 with a vibes run climbing F-pentatonic")
    # 1950s electronics: steady vibes pulse over Rhodes + bass
    groove(b, 49.12, 52.22, [("Bbmaj7", 4), ("Gm7", 4)], layers=("gtr", "bass", "rhodes", "shaker"), vel=0.8)
    for k in range(int((52.22 - 49.30) / (B / 2))):
        b.add("vibes", I.vibes(F([74, 77, 81, 77][k % 4] + (0 if (k // 4) % 2 == 0 else -2)), 0.1, _r(), dur=0.5, trem_depth=0.1, damp=0.2), 49.30 + k * B / 2, 0.25)
    b.cue(49.12, "ELECTRONICS @1481: steady vibes pulse (tubes warming) over Rhodes + bass (Bbmaj7 - Gm7)")
    wah(b, 51.84, [72, 69, 65], 0.3, -0.2, slide=-60, d=0.28, gap=0.15)
    b.cue(51.84, "GOODBYE @1557: a three-note clarinet 'bye-bye' (C A F) in the gap after 'reliable.'")

    # 13 MODERN OFFICE 52.33 - 54.97 (XF 1570): bright and jaunty
    groove(b, s(13) - 0.05, fr(1649) - 0.05, BRIGHT, vel=1.0)
    b.cue(s(13), "MODERN OFFICE (XF @1570): bright, full groove with kick (Bbmaj7 C9sus Am7 Dm9) as the teasing starts")

    # 14 THE LEDGE 54.97 - 59.0: warm, building; pizz steps climb with the puff; resolve on Fmaj9 with the ting
    tw = fr(T.WINK)
    groove(b, fr(1649) + 0.02, tw - 0.03, [("Dm9", 4), ("Bbmaj7", 4), ("Gm7", 4), ("C9sus", 4)], layers=("gtr", "bass", "rhodes", "brush", "shaker", "tip"), vel=0.85)
    for k, m in enumerate([65, 69, 72, 77, 81]):
        b.add("pizz", I.pizz(F(m), 0.15, _r(), 0.35), fr(T.PUFF[0]) + 0.02 + k * 0.38, 0.2)
    b.cue(fr(1649), "THE LEDGE: warm, brushes + shaker, no kick (Dm9 Bbmaj7 Gm7 C9sus)")
    b.cue(fr(T.PUFF[0]), "PUFF @1688-1730: pizz steps climbing F A C F A as the pigeon swells")
    clar_motif(b, 57.95, notes=3, vel=0.36, beat=0.17)
    b.cue(57.95, "clarinet 'coo-coo-COO' (A A C) in the gap after 'missile.' (57.82-58.3)")
    chord_hit(b, tw, "Fmaj9", 0.36, 0.04, dur=2.0)
    b.add("bass", lp(I.pluck(F(29), 0.6, _r(), dur=1.6, bright=0.05, pos=0.35), 900, 2), tw, 0.0)
    for k, m in enumerate([91, 96]):
        b.add("celesta", I.celesta(F(m), 0.28, _r(), 1.6), tw + 0.12 + 0.09 * k, 0.15)
    b.cue(tw, "WINK @1750: warm resolve on Fmaj9 (rolled guitar, Rhodes, low F) with a celesta 'ting' (G - C), under the SFX bell")
    end = np.ones(N)
    a = ns(58.3)
    end[a:] = np.linspace(1, 0, N - a) ** 1.5
    for k in b.tr:
        b.tr[k] *= end[None, :]
    return b


TARGET = {"gtr": 0.0, "rhodes": -3.0, "bass": -2.0, "kick": -9.0, "brush": -16.0, "shaker": -19.0, "pizz": -5.0, "tip": -10.0,
          "celesta": -7.0, "vibes": -8.0, "clar": -6.0, "horn": -8.0}
SEND = {"gtr": 0.12, "rhodes": 0.15, "bass": 0.05, "kick": 0.03, "brush": 0.1, "shaker": 0.1, "pizz": 0.15, "tip": 0.12,
        "celesta": 0.3, "vibes": 0.25, "clar": 0.25, "horn": 0.2}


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
    out = lp(hp(out, 35, 2), 6500, 2)          # soft, lo-fi top (keeps shakers / brushes off the sibilants)
    return out, levels


SECTIONS = [  # (name, start, end) for the level automation in mix.py
    ("hook", 0.0, fr(T.FLASH)), ("board", fr(T.FLASH), fr(285)), ("box", fr(285), fr(362)), ("nose", fr(362), fr(503)),
    ("screens", fr(503), fr(655)), ("rule", fr(655), fr(803)), ("vote", fr(803), fr(856)), ("cash", fr(856), fr(943)),
    ("loft", fr(943), fr(T.STAMP) - 0.05), ("stop", fr(T.STAMP) - 0.05, 35.5), ("radar", 35.5, fr(1184)),
    ("navy", fr(1184), 45.2), ("orcon", 45.2, fr(1481)), ("elec", fr(1481), fr(1570)), ("office", fr(1570), fr(1649)),
    ("ledge", fr(1649), T.DUR),
]

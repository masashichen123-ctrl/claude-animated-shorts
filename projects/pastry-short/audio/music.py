# Chill score for "The Pastry War": a laid-back 4/4 bolero lilt (78 bpm, D minor with warm major lifts) with a light French musette
# wink: fingerpicked nylon guitar (a tresillo "bolero" figure in the Mexican scenes), a soft musette accordion, warm Rhodes, round
# upright bass, brushes + shaker + a soft kick, pizzicato for the comic bits, vibes + celesta glints, one muted-trumpet "wah" on the
# Unluckily turn, and a warm D-major resolve with a celesta "ting" on the final wink @1360. Theme PASTRY (D F E | A D C Bb A) and all
# riffs are original.
import numpy as np
from dsp import SR, ns, rng, pan, place, dbg, make_ir, convolve_st, integrated, lp, hp, fades, bp
import instruments as I
import timeline as T

N = ns(T.DUR)
BPM = 78.0
B = 60.0 / BPM            # one beat; a 4/4 bar = 4 beats = 3.08 s
E8 = B / 2
F = I.m2f
fr = T.fr

# chord: (bass root, Rhodes voicing, guitar picking notes [thumb, 2nd, 3rd, 4th])
CH = {
    "Dm7": (38, [53, 57, 60, 64], [38, 45, 53, 60]),
    "Dm9": (38, [55, 57, 60, 64], [38, 45, 57, 64]),
    "Gm7": (43, [53, 58, 62, 65], [43, 50, 58, 62]),
    "A7": (45, [52, 55, 57, 61], [45, 52, 55, 61]),
    "Bbmaj7": (46, [53, 57, 58, 62], [46, 53, 57, 62]),
    "Fmaj7": (41, [53, 57, 60, 64], [41, 48, 57, 64]),
    "Fmaj9": (41, [52, 57, 60, 67], [41, 48, 57, 64]),
    "C7": (48, [52, 55, 58, 60], [48, 55, 58, 64]),
    "Am7": (45, [55, 57, 60, 64], [45, 52, 60, 64]),
    "Dmaj9": (38, [54, 57, 61, 64], [38, 45, 54, 61]),
    "Cmaj9": (48, [55, 59, 62, 64], [48, 55, 59, 62]),
}
R = rng(1838)
CUTS = []                 # every hard music cut / boundary (click check in mix.py)


def _r():
    return rng(int(R.integers(1 << 30)))


def trumpet(f, dur, vel=0.5, r=None, fall=0.0, vib=0.0):
    """muted trumpet: a nasal, soft-edged horn voice"""
    x = I.brass(f, dur, vel, r or _r(), kind="cornet", scoop=-35.0, rel=0.06, fall=fall, vib=vib)
    return hp(lp(x, 2600, 2), 250, 1)


def accd(notes, dur, vel=0.3, att=0.12, rel=0.25):
    """soft musette accordion chord with a slow bellows swell"""
    sw = lambda t: 0.75 + 0.25 * np.sin(np.pi * np.clip(t / (dur + rel), 0, 1))
    return lp(I.accordion([F(m) for m in notes], dur, vel, _r(), att=att, rel=rel, musette=11.0, bellows=sw, bright=0.8), 4200, 1)


class Band:
    def __init__(self):
        self.tr, self.cues = {}, []

    def add(self, name, x, t, p=0.0, g=1.0):
        if name not in self.tr:
            self.tr[name] = np.zeros((2, N))
        place(self.tr[name], pan(x, p) if np.ndim(x) == 1 else x, t, g)

    def cue(self, t, d):
        self.cues.append((t, d))


def groove(b, t0, t1, chords, layers=("gtr", "bass", "rhodes", "brush", "kick", "accd"), vel=1.0, style="lilt"):
    """lay a 4/4 groove from t0 to t1; chords = names (one bar each, looped) or (name, beats) pairs.
    style 'lilt': fingerpicked 8ths (thumb, fingers); 'bolero': a 3+3+2 tresillo strum figure"""
    seq = [(c, 4) if isinstance(c, str) else c for c in chords]
    tb, i = t0, 0
    while tb < t1 - 0.05:
        name, nb = seq[i % len(seq)]
        root, rh, gt = CH[name]
        dur = min(nb * B, t1 - tb)
        if "rhodes" in layers:
            for k, m in enumerate(rh):
                b.add("rhodes", I.rhodes(F(m), dur * 0.95, 0.28 * vel * R.uniform(0.9, 1.05), _r(), trem=0.12), tb + 0.012 * k + 0.02, 0.25 - 0.15 * k)
        if "accd" in layers and dur > 1.2:     # a soft musette chord, breathing in and out once per chord
            b.add("accd", accd(rh[1:], dur * 0.85, 0.5 * vel, 0.25, 0.4), tb + 0.05, 0.15)
        pat = [(0, 0, 0.52), (1, 2, 0.30), (2, 3, 0.34), (3, 2, 0.30), (4, 1, 0.42), (5, 2, 0.30), (6, 3, 0.34), (7, 2, 0.30)]
        if style == "bolero":
            pat = [(0, 0, 0.52), (3, 3, 0.4), (6, 2, 0.36), (7, 3, 0.26)]
        if "gtr" in layers:
            for e_, gi, v_ in pat:
                te = tb + e_ * E8
                if e_ < nb * 2 and te < t1 - 0.05:
                    b.add("gtr", I.pluck(F(gt[gi]), v_ * vel * R.uniform(0.9, 1.05), _r(), dur=1.2 if gi == 0 else 0.7, bright=0.25, pos=0.22),
                          te + R.normal(0, 0.005), -0.3)
        for beat in range(nb):
            t = tb + beat * B
            if t >= t1 - 0.02:
                break
            if "bass" in layers:
                m = root if beat % 2 == 0 else root + 7
                while m > 47:
                    m -= 12
                b.add("bass", lp(I.pluck(F(m), (0.8 if beat % 2 == 0 else 0.5) * vel, _r(), dur=1.0 if beat % 2 == 0 else 0.6, bright=0.05, pos=0.35), 900, 2), t + 0.01, 0.0)
            if "kick" in layers and beat % 2 == 0:
                b.add("kick", I.soft_kick(0.36 * vel, _r()), t)
            if "brush" in layers and beat % 2 == 1:
                b.add("brush", I.brush(0.34 * vel, _r(), dur=0.3, swish=True), t - 0.04, 0.15)
                b.add("brush", I.brush(0.2 * vel, _r(), dur=0.2, swish=False), t + E8 + 0.02, 0.15)
        tb += nb * B
        i += 1


def shaker_line(b, t0, t1, vel=0.22):
    k = 0
    t = t0
    while t < t1 - 0.05:
        b.add("shaker", I.shaker(vel * R.uniform(0.7, 1.0) * (1.0 if k % 2 == 0 else 0.7), _r()), t + (0.02 if k % 2 else 0.0), 0.2)
        t += E8
        k += 1


def sparkle(b, t, notes, vel=0.25, p=0.3, gap=0.09, damp=None):
    for k, m in enumerate(notes):
        b.add("vibes", I.vibes(F(m), vel, _r(), dur=1.6, trem_depth=0.15, damp=damp), t + k * gap, p)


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
    CUTS.append(t)


def chord_hit(b, t, name, vel=0.4, strum=0.05, bass=True, dur=1.8, acc=True):
    """a warm sustained chord: rolled guitar, Rhodes, low bass, (musette accordion)"""
    root, rh, gt = CH[name]
    for k, m in enumerate(gt):
        b.add("gtr", I.pluck(F(m), 0.45 * vel / 0.4, _r(), dur=dur, bright=0.25), t + strum * k, -0.3)
    for k, m in enumerate(rh):
        b.add("rhodes", I.rhodes(F(m), dur * 0.9, vel, _r(), trem=0.1), t + 0.01 * k, 0.25 - 0.15 * k)
    if acc:
        b.add("accd", accd(rh[1:], dur * 0.8, 0.5 * vel / 0.4, 0.3, 0.5), t + 0.04, 0.15)
    if bass:
        b.add("bass", lp(I.pluck(F(root if root <= 47 else root - 12), 0.8, _r(), dur=dur, bright=0.05, pos=0.35), 900, 2), t, 0.0)


def pastry_theme(b, t0, vel=0.3, p=0.2, fn="accd"):
    """PASTRY theme (D minor): D F E | A D C Bb A, told by the musette accordion with a little lilt"""
    fig = [(0.0, 74, 0.5), (1.0, 77, 0.5), (2.0, 76, 1.0), (3.5, 69, 0.5), (4.5, 74, 0.5), (5.0, 72, 0.5), (6.0, 70, 0.5), (7.0, 69, 1.4)]
    for o, m, d in fig:
        b.add(fn, accd([m], d * E8 * 1.6 + 0.1, vel, 0.04, 0.18), t0 + o * E8, p)


def pad_swell(b, t, notes, dur, vel=0.2, p=0.0):
    b.add("rhodes", I.pad([F(m) for m in notes], dur, vel, _r(), att=0.8, rel=1.0, warm=700.0), t, p)


def build():
    b = Band()
    tf = fr(T.FLASH)
    s = lambda f: fr(f)

    # 1 HOOK 0 - 5.87: a ship at sea (sparse bolero lilt), the cannon puff, the bounce, the flash
    groove(b, 0.30, 4.55, [("Dm7", 2), ("Bbmaj7", 2), ("Gm7", 2), ("A7", 2)], layers=("gtr", "bass", "rhodes"), vel=0.8, style="bolero")
    shaker_line(b, 0.3, 4.5, 0.2)
    b.add("accd", accd([62, 65, 69], 2.0, 0.4, 0.5, 0.6), 2.4, 0.2)
    b.cue(0.30, "HOOK: a quiet bolero lilt (Dm7 Bbmaj7 Gm7 A7), fingerpicked guitar in a 3+3+2 figure, upright bass, Rhodes, a shaker; an accordion note after 1838")
    pizz_run(b, 5.22, [74, 69, 74, 81], 0.1, 0.3, 0.1)
    b.cue(5.22, "THE BOUNCE @157: four pizz notes (D A D A) as the pastries bounce after the cannon puff")
    sparkle(b, 5.0, [81, 86, 90], 0.14, 0.3, 0.14)
    for m in [86, 90, 93, 98]:
        x = I.vibes(F(m), 0.28, _r(), dur=0.6, trem_depth=0.1)[::-1]
        b.add("vibes", fades(x, 0.15, 0.004), tf - len(x) / SR, 0.2)
    cut(b, tf, 0.03)
    b.cue(tf, "FLASH @176: a reversed-vibes shimmer swells into the frame; the band stops on it")

    # 2 THE SHOP 5.87 - 13.33: the lilt proper starts, warm; the tray crash stops it
    groove(b, 6.0, s(376) - 0.04, [("Dm7", 4), ("Gm7", 4), ("A7", 4), ("Dm7", 4)], layers=("gtr", "bass", "rhodes", "brush", "kick", "accd"), vel=0.9)
    shaker_line(b, 8.4, s(376) - 0.2, 0.18)
    b.cue(6.0, "THE SHOP @180: the lilt starts - guitar, upright bass, Rhodes, brushes, soft kick, musette accordion (Dm7 Gm7 A7 Dm7)")
    pastry_theme(b, 8.65, 0.30, 0.25)
    b.cue(8.65, "THE STROLL @260: the PASTRY theme (D F E | A D C Bb A) on the accordion as the pastry cook strolls and the street pans by")
    cut(b, s(376), 0.03)
    b.cue(s(376), "THE CRASH @376: the music stops dead as the tray flies")
    b.add("pizz", I.pizz(F(50), 0.32, _r(), 0.5), 13.18, 0.0)
    b.add("pizz", I.pizz(F(45), 0.30, _r(), 0.5), 13.38, 0.0)
    b.cue(13.18, "after the crash: two sad falling pizz notes (D3 A2) in the gap")

    # 3 THE DEMAND 13.33 - 17.83: a grumbly pizz walk, the king's alarm
    groove(b, 13.55, 17.78, [("Dm7", 4), ("A7", 4), ("Dm7", 2), ("A7", 2)], layers=("bass", "rhodes", "gtr"), vel=0.75)
    for k in range(10):
        b.add("pizz", I.pizz(F([50, 53, 57, 53, 50, 53, 57, 61, 57, 53][k] + 12), 0.24, _r(), 0.3), 14.9 + k * B, -0.1 + 0.02 * k)
    b.cue(13.55, "THE DEMAND @407: a grumbly Dm7 A7 pulse - bass, guitar, Rhodes; a pizz staccato walk under the king (@447)")
    for k, m in enumerate([62, 65, 68, 71]):
        b.add("pizz", I.pizz(F(m), 0.28 + 0.03 * k, _r(), 0.3), 17.28 + 0.13 * k, 0.1)
    cut(b, s(535) - 0.0, 0.1)
    b.cue(s(535), "THE EMERGENCY @487-535: a rising pizz heave (D F Ab B) into the dissolve; the groove fades at the XF")

    # 4 THE BILL 17.83 - 23.0: a formal little waltz-march, the stamp stops it
    groove(b, 17.92, s(669) - 0.04, [("Gm7", 4), ("A7", 4), ("Dm7", 4), ("Bbmaj7", 2), ("A7", 2)], layers=("gtr", "bass", "rhodes", "brush", "accd", "kick"), vel=0.85)
    for k in range(6):
        b.add("pizz", I.pizz(F([57, 62, 65, 69, 65, 62][k]), 0.22, _r(), 0.3), s(559) + k * 0.2, 0.1)
    b.cue(17.92, "THE BILL @538 (XF): formal Gm7 A7 Dm7 Bbmaj7, guitar / bass / Rhodes / brushes / accordion; pizz ticks under the coin tower @559")
    cut(b, s(669), 0.03)
    b.cue(s(669), "THE STAMP @669: the music stops dead on the bill stamp")
    chord_hit(b, 22.78, "Dm7", 0.26, 0.05, dur=1.4)
    b.cue(22.78, "after the stamp: a soft Dm7 shrug-chord in the gap before 'Mexico said no'")

    # 5 THE BLOCKADE 23.0 - 26.5: a bolero guitar for Mexico's 'no', then the tense warships
    groove(b, 23.05, 24.2, [("Dm7", 4)], layers=("gtr", "bass", "rhodes"), vel=0.75, style="bolero")
    groove(b, 24.4, 26.3, [("Gm7", 2), ("A7", 2), ("Dm7", 4)], layers=("gtr", "bass", "rhodes", "kick"), vel=0.8, style="bolero")
    pizz_run(b, s(733) + 0.1, [50, 53, 57, 62], 0.18, 0.26, -0.2)
    b.cue(23.05, "MEXICO SAYS NO @690: a firm bolero tresillo on Dm7 (guitar, bass, Rhodes)")
    b.cue(s(733) + 0.1, "THE FLEET @733: Gm7 A7 Dm7 in a low bolero, with four rising pizz steps as the ships line up")
    cut(b, 26.35, 0.05)

    # 6 THE FORTRESS 26.5 - 32.0: proud golden major (Luckily), the thin-out and the wah (Unluckily)
    groove(b, 26.72, 29.62, [("Fmaj7", 4), ("Bbmaj7", 4), ("C7", 4), ("Fmaj7", 4)], layers=("gtr", "bass", "rhodes", "brush", "kick", "accd"), vel=0.95)
    shaker_line(b, 26.8, 29.5, 0.18)
    b.cue(26.72, "LUCKILY @801: the proud lift (Fmaj7 Bbmaj7 C7 Fmaj7), full band with the accordion")
    for k, (m, dt, d_, fl) in enumerate([(74, 0.0, 0.14, 0.0), (72, 0.15, 0.16, 1.2)]):
        b.add("trumpet", trumpet(F(m), d_, 0.2, _r(), fall=fl), 29.62 + dt, 0.1)
    b.cue(29.62, "THE TURN @890: a tiny muted-trumpet 'wah-waah' (D C) in the gap before 'Unluckily'")
    groove(b, 29.95, 31.55, [("Dm7", 4)], layers=("gtr", "bass", "rhodes"), vel=0.55)
    b.cue(29.95, "UNLUCKILY @898: the band thins to guitar / bass / Rhodes on Dm7")
    cut(b, 31.56, 0.03)
    for k, (m, dt, d_, fl) in enumerate([(74, 0.0, 0.17, 0.0), (72, 0.19, 0.17, 0.0), (69, 0.38, 0.5, 1.4)]):
        b.add("trumpet", trumpet(F(m), d_, 0.25, _r(), fall=fl), 31.60 + dt, 0.1)
    b.cue(31.60, "THE 'WAH' @948: a soft muted-trumpet 'wah-wah-waaah' (D C A, the last falling) after 'navy.'")

    # 7 THE BOMBARDMENT 32.0 - 34.83: dusk, a low sparse pedal; a small lift at the flag
    groove(b, 32.25, 33.75, [("Dm7", 4)], layers=("bass", "rhodes", "gtr"), vel=0.5, style="bolero")
    b.cue(32.25, "THE BROADSIDE @966: a low sparse Dm7 pedal (bass, Rhodes, a few guitar notes), no drums, under the cannon booms")
    pizz_run(b, s(1013) + 0.04, [62, 65, 69, 74], 0.09, 0.14, 0.1)
    chord_hit(b, 34.40, "Bbmaj7", 0.22, 0.04, dur=1.6)
    b.cue(s(1013), "THE FLAG @1013: a little pizz lift (D F A D) as the flag goes up; a warm Bbmaj7 chord blooms in the gap after 'port.' under the cheer")

    # 8 THE TEA 34.83 - 39.17: laid-back relief, the handshake sparkle, the coin-bag stop
    groove(b, 35.03, s(1148) - 0.04, [("Fmaj7", 4), ("Dm7", 4), ("Gm7", 4), ("C7", 4)], layers=("gtr", "bass", "rhodes", "brush", "kick", "accd"), vel=0.9)
    shaker_line(b, 35.5, 38.2, 0.16)
    b.cue(35.03, "THE TEA @1051: the relaxed lilt (Fmaj7 Dm7 Gm7 C7), guitar / bass / Rhodes / brushes / accordion")
    sparkle(b, s(1095) + 0.05, [72, 76, 79, 84, 88], 0.13, 0.3, 0.09)
    b.cue(s(1095), "THE HANDSHAKE @1095: a vibes arpeggio rises (C E G C E) as the dove appears")
    cut(b, s(1148), 0.03)
    b.cue(s(1148), "THE COIN BAG @1148: the music stops dead as the bag thuds")
    chord_hit(b, 38.78, "Dm7", 0.24, 0.05, dur=1.3)
    b.cue(38.78, "after 'pay.': a soft Dm7 shrug-chord (the resigned sigh)")

    # 9 THE MONTAGE 39.17 - 42.07: sparse ticks, then the pull-back and the lilt returns
    groove(b, 39.35, 41.85, [("Dm7", 4), ("A7", 4)], layers=("bass", "rhodes", "gtr"), vel=0.55)
    for k, tt_ in enumerate([39.60, 40.62, 41.30]):
        b.add("pizz", I.pizz(F([62, 65, 69][k]), 0.3, _r(), 0.3), tt_, -0.2 + 0.2 * k)
    b.cue(39.35, "THE MONTAGE @1181: a hushed Dm7 A7 (bass, Rhodes, thin guitar) with three pizz ticks (D F A) in the narration gaps")
    groove(b, 42.10, 44.30, [("Bbmaj7", 4), ("Gm7", 4), ("Dm7", 4), ("A7", 4)], layers=("gtr", "bass", "rhodes", "brush", "accd"), vel=0.75)
    b.cue(42.10, "THE PULL-BACK @1262: the warm lilt returns (Bbmaj7 Gm7 Dm7 A7), accordion over the tiny table")
    cut(b, 44.64, 0.03)
    tw = fr(1360)
    chord_hit(b, 44.72, "Dmaj9", 0.30, 0.05, dur=2.0)
    b.cue(44.72, "THE BITE @1340: the lilt thins out after the crunch and a warm Dmaj9 resolve blooms (rolled guitar, Rhodes, accordion, low D)")
    for k, m in enumerate([93, 100]):
        b.add("celesta", I.celesta(F(m), 0.26, _r(), 1.8), tw + 0.02 + 0.09 * k, 0.15)
    b.cue(tw, "THE WINK @1360: a celesta 'ting' (A6 E7) over the held Dmaj9")
    end = np.ones(N)
    a = ns(45.45)
    end[a:] = np.linspace(1, 0, N - a) ** 1.5
    for k in b.tr:
        b.tr[k] *= end[None, :]
    return b


TARGET = {"gtr": 0.0, "rhodes": -3.0, "bass": -2.0, "kick": -9.0, "brush": -14.0, "pizz": -4.0, "celesta": -7.0, "vibes": -8.0,
          "accd": -7.0, "shaker": -17.0, "trumpet": -6.0}
SEND = {"gtr": 0.12, "rhodes": 0.15, "bass": 0.05, "kick": 0.03, "brush": 0.1, "pizz": 0.15, "celesta": 0.3, "vibes": 0.25,
        "accd": 0.25, "shaker": 0.1, "trumpet": 0.25}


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
    out = lp(hp(out, 35, 2), 9000, 1)          # soft, lo-fi top
    return out, levels


SECTIONS = [  # (name, start, end) for the level automation in mix.py
    ("hook", 0.0, fr(T.FLASH)), ("shop", fr(T.FLASH), fr(400)), ("demand", fr(400), fr(535)), ("bill", fr(535), fr(690)),
    ("blockade", fr(690), fr(795)), ("fortress", fr(795), fr(960)), ("bombard", fr(960), fr(1045)), ("tea", fr(1045), fr(1175)),
    ("montage", fr(1175), fr(1262)), ("finale", fr(1262), T.DUR),
]

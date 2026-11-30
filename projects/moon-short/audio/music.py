# Chill score for "The Pig War" (same approved chill style as the earlier re-scores, new material).
# A laid-back rural-coast acoustic bed at 88 bpm with swung eighths in D major: fingerpicked nylon guitar, warm Rhodes,
# round upright bass, brushes + shaker + a soft kick, vibes sparkles, with a light military-farce wink: a very soft
# muted snare "tattoo" (played dull and low, almost pizzicato), a muted-trumpet "call" and a little fife.
# Themes (all composed here, no existing melodies, no anthems or famous marches):
#   HEROIC (tongue in cheek): A4 D5 F#5-- E5 D5 E5 F#5 ... it climbs grandly and then loses its nerve (standoff @770+).
#   FUNERAL march: a slow, gently comic B-minor tread (oom-pah pizz bass, tapping snare, muted trumpet) that turns
#   major on the halo ghost's thumbs-up (@896-923 + 31.4 s).
#   Final: the heroic theme sincere and warm over a Dmaj9 resolve, a celesta 'ting' on the pig's wink @1610.
import numpy as np
from dsp import SR, ns, rng, pan, place, dbg, make_ir, convolve_st, integrated, lp, hp, fades, bp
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
    "Dmaj7": (38, [54, 57, 61, 64], [38, 45, 54, 61]),
    "Bm7": (47, [57, 62, 66, 69], [47, 54, 62, 66]),
    "Gmaj7": (43, [55, 59, 62, 66], [43, 50, 59, 66]),
    "A7sus": (45, [55, 57, 62, 64], [45, 52, 55, 62]),
    "A7": (45, [55, 57, 61, 64], [45, 52, 55, 61]),
    "Em9": (40, [55, 59, 62, 66], [40, 52, 59, 66]),
    "Bm": (47, [54, 59, 62, 66], [47, 54, 59, 62]),
    "F#7": (42, [54, 58, 61, 64], [42, 49, 58, 61]),
    "Dmaj9": (38, [57, 61, 64, 66], [38, 45, 57, 64]),
    "Gm": (43, [55, 58, 62, 67], [43, 50, 58, 62]),
    "Gmaj9": (43, [57, 59, 62, 66], [43, 50, 59, 62]),
}
DAY = ["Dmaj7", "Bm7", "Gmaj7", "A7sus"]
SOFT = ["Bm7", "Em9", "Gmaj7", "A7sus"]
STATELY = ["Gmaj7", "A7", "Dmaj7", "A7sus"]

R = rng(1859)


def _r():
    return rng(int(R.integers(1 << 30)))


def uke(f, vel=0.4, r=None, dur=0.35):
    y = I.pluck(f, vel, r, dur=dur, bright=0.55, pos=0.12)
    return lp(y, 6500, 2)


def trumpet(f, dur, vel=0.5, r=None, fall=0.0, vib=0.0):
    """muted trumpet: a nasal, soft-edged horn voice (cornet formant, top rolled off ~2.6 kHz, a bit of low cut)"""
    x = I.brass(f, dur, vel, r or _r(), kind="cornet", scoop=-35.0, rel=0.06, fall=fall, vib=vib)
    return hp(lp(x, 2600, 2), 250, 1)


class Band:
    def __init__(self):
        self.tr, self.cues = {}, []

    def add(self, name, x, t, p=0.0, g=1.0):
        if name not in self.tr:
            self.tr[name] = np.zeros((2, N))
        place(self.tr[name], pan(x, p) if np.ndim(x) == 1 else x, t, g)

    def cue(self, t, d):
        self.cues.append((t, d))


def groove(b, t0, t1, chords, layers=("gtr", "bass", "rhodes", "brush", "shaker", "kick", "uke"), vel=1.0):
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
        ukv = sorted({(m % 12) + 60 for m in rh})
        beat = 0
        while beat < nb:
            t = tb + beat * B
            if t >= t1 - 0.02:
                break
            if "gtr" in layers:     # thumb on the beat, a finger on the swung &
                b.add("gtr", I.pluck(F(gt[0] if beat % 2 == 0 else gt[1]), 0.55 * vel * R.uniform(0.9, 1.05), _r(), dur=1.2, bright=0.25, pos=0.22), t + R.normal(0, 0.006), -0.3)
                if t + SW * B < t1 - 0.02:
                    b.add("gtr", I.pluck(F(gt[2 + (beat % 2)]), 0.38 * vel * R.uniform(0.85, 1.05), _r(), dur=0.9, bright=0.3, pos=0.2), t + SW * B + R.normal(0, 0.008), -0.35)
            if "uke" in layers and beat in (1, 3) and t + SW * B < t1 - 0.05:   # a soft chop on the & of 2 and 4
                for k, m in enumerate(ukv):
                    b.add("uke", uke(F(m), 0.3 * vel * R.uniform(0.85, 1.05), _r(), 0.22), t + SW * B + 0.012 * k + R.normal(0, 0.004), 0.45)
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


def _unused_whistle_motif(b, t0, notes=None, vel=0.5, transpose=0, beat=None, p=-0.15):
    """the WHALE motif whistled (soft, a touch of vibrato); placed only inside narration gaps"""
    bt = beat or B
    fig = MOTIF[:notes] if notes else MOTIF
    ns_ = [(t0 + e * bt, d * bt, m + transpose, vel) for e, d, m in fig]
    ts, y = I.whistle(ns_, _r(), vib_depth=12.0, breath=0.04)
    b.add("whistle", lp(y, 5000, 2), ts, p)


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


def chord_hit(b, t, name, vel=0.4, strum=0.05, bass=True, dur=1.8):
    """a warm sustained chord: rolled guitar, Rhodes, low bass"""
    root, rh, gt = CH[name]
    for k, m in enumerate(gt):
        b.add("gtr", I.pluck(F(m), 0.45 * vel / 0.4, _r(), dur=dur, bright=0.25), t + strum * k, -0.3)
    for k, m in enumerate(rh):
        b.add("rhodes", I.rhodes(F(m), dur * 0.9, vel, _r(), trem=0.1), t + 0.01 * k, 0.25 - 0.15 * k)
    if bass:
        b.add("bass", lp(I.pluck(F(root if root <= 47 else root - 12), 0.8, _r(), dur=dur, bright=0.05, pos=0.35), 900, 2), t, 0.0)


def melody(b, name, t0, notes, fn, vel=0.5, p=0.0, transpose=0, beat=None):
    """notes = [(beat offset, length in beats, midi)] played by fn(f, dur, vel, r)"""
    bt = beat or B
    for o, d, m in notes:
        b.add(name, fn(F(m + transpose), max(0.05, d * bt * 0.92), vel * R.uniform(0.92, 1.05), _r()), t0 + o * bt, p)


def tattoo(b, t0, beats, vel=0.4, fancy=True, p=0.2):
    """a soft muted snare tattoo (dull, low, almost pizzicato): a tap on 2 and 4 with a little ra-ta-ta pickup"""
    for k in range(beats):
        t = t0 + k * B
        if k % 2 == 1:
            hits = [(0.0, 1.0), (0.5, 0.45), (0.75, 0.7)] if fancy else [(0.0, 1.0)]
        else:
            hits = [(0.0, 0.3)] if fancy else []
        for o, v in hits:
            x = lp(I.snare(0.55 * v * vel / 0.4, _r(), 0.2, tune=0.85, snappy=0.45), 3200, 2)
            b.add("snare", x, t + o * B, p)


def oompah(b, t0, chords, beats, vel=0.8):
    """the funeral tread: bass on 1 and 3 (root, fifth), pizz chord stabs on 2 and 4, light rhodes"""
    for k in range(beats):
        name = chords[(k // 2) % len(chords)] if isinstance(chords, list) else chords
        root, rh, gt = CH[name]
        t = t0 + k * B
        if k % 2 == 0:
            m = root if (k // 2) % 2 == 0 else root + 7
            if m > 47:
                m -= 12
            b.add("bass", lp(I.pluck(F(m), 0.8 * vel, _r(), dur=0.9, bright=0.05, pos=0.35), 900, 2), t + 0.01, 0.0)
        else:
            for j, m in enumerate(rh[1:]):
                b.add("pizz", I.pizz(F(m), 0.3 * vel, _r(), 0.3), t + 0.012 * j, 0.1 + 0.1 * j)


def build():
    b = Band()
    s = lambda i: T.shot_t(i)[0]
    tf = fr(T.FLASH)

    # 1 HOOK 0 - 4.9: sparse guitar + Rhodes (no drums); a soft vibes pair as the pig trots in; shimmer into the flash
    groove(b, 0.36, 4.55, [("Dmaj7", 4), ("Gmaj7", 2), ("A7sus", 2)], layers=("gtr", "rhodes"), vel=0.8)
    b.cue(0.36, "HOOK: fingerpicked nylon guitar + Rhodes, no drums (Dmaj7 - Gmaj7 - A7sus), the two armies glare")
    for k, m in enumerate([78, 81, 85]):
        b.add("vibes", I.vibes(F(m), 0.12, _r(), dur=0.9, trem_depth=0.1, damp=0.25), fr(133) + 0.09 * k, -0.3 + 0.3 * k)
    b.cue(fr(133), "PIG TROTS IN @133: three tiny damped vibes notes (F# A C#) climb")
    for m in [74, 78, 81, 86]:
        x = I.vibes(F(m), 0.26, _r(), dur=0.6, trem_depth=0.1)[::-1]
        b.add("vibes", fades(x, 0.15, 0.004), tf - len(x) / SR, 0.2)
    cut(b, tf, 0.03)
    b.cue(tf, "FLASH @147: a soft reversed-vibes shimmer swells into the frame; the band stops on it")

    # 2 THE PIG CU 4.9 - 6.47: smoking silence, a held soft Rhodes chord, a deadpan two-note pizz 'hmph' after 'pig,'
    for k, m in enumerate([57, 61, 64]):
        b.add("rhodes", I.rhodes(F(m), 1.3, 0.24, _r(), trem=0.15), 5.0 + 0.02 * k, 0.2 - 0.2 * k)
    b.add("bass", lp(I.pluck(F(38), 0.6, _r(), dur=1.3, bright=0.05, pos=0.35), 900, 2), 5.0, 0.0)
    pizz_run(b, 5.95, [57, 55], 0.22, 0.4, -0.1)
    b.cue(5.0, "THE PIG CU: a soft held Dmaj colour under the deadpan chewing")
    b.cue(5.95, "a flat two-note pizz 'hmph' (A - G) after 'pig,' as the pig stares")

    # 3 THE ISLAND 6.47 - 10.33: the groove starts on the day loop; a pizz tug on the rope-pull
    groove(b, fr(194) + 0.0, s(3), DAY)
    b.cue(fr(194), "MAP ZOOM @194: the groove starts - guitar, upright bass, Rhodes, brushes + shaker + soft kick (Dmaj7 Bm7 Gmaj7 A7sus)")
    pizz_run(b, fr(276), [50, 55, 50, 55], 0.2, 0.3, -0.2)
    b.cue(fr(276), "ROPE-PULL @276: a little back-and-forth pizz tug (D G D G) as the officers pull the map")

    # 4 GARDEN 10.33 - 15.0: lighter, no kick; bass+Rhodes thin on 'found a pig'; wobbly Rhodes when the pig roots
    groove(b, s(3), 12.60, [("Gmaj7", 4), ("Dmaj7", 4)], layers=("gtr", "bass", "rhodes", "brush", "shaker", "uke"), vel=0.85)
    b.cue(s(3), "GARDEN (XF-ish soft cut @310): lighter groove, no kick, a ukulele-ish chop on the offbeats (Gmaj7 Dmaj7)")
    for k, m in enumerate([55, 59, 62]):
        x = I.rhodes(F(m), 1.0, 0.22, _r(), trem=0.0)
        tt_ = np.arange(len(x)) / SR
        x = x * (1 - 0.3 * (0.5 + 0.5 * np.sin(2 * np.pi * 6.5 * tt_)))
        b.add("rhodes", x, 12.72 + 0.03 * k, 0.1)
    groove(b, 12.75, 14.56, [("Em9", 4)], layers=("bass", "rhodes", "gtr"), vel=0.7)
    b.cue(12.72, "THE PIG ROOTS @382: a wobbly Rhodes smear, the band thins to bass, Rhodes and guitar (Em9)")
    # the tension before the shot: bass pedal + a held Rhodes, then silence for the BANG
    b.add("bass", lp(I.pluck(F(40), 0.7, _r(), dur=1.0, bright=0.05, pos=0.35), 900, 2), 14.75, 0.0)
    for k, m in enumerate([59, 62, 66]):
        b.add("rhodes", I.rhodes(F(m), 0.7, 0.22, _r(), trem=0.0), 14.76 + 0.02 * k, 0.1)
    cut(b, 15.26, 0.03)
    b.cue(14.75, "HE RAISES THE MUSKET @451: a low E pedal + a held Rhodes chord ... the music STOPS dead at 15.26 for the BANG @460")

    # 5 THE POST 15.83 - 19.67: the groove creeps back, a bit sly (Bm7 - Em9), a wah on the whistle
    groove(b, 15.88, s(5) - 0.02, [("Bm7", 4), ("Em9", 4)], layers=("gtr", "bass", "rhodes", "shaker"), vel=0.85)
    b.cue(15.88, "THE POST: the groove creeps back in after the BANG - guitar, bass, Rhodes, shaker (Bm7 Em9), a little sly")
    for k, (m, dt) in enumerate([(66, 0.0), (65, 0.14), (64, 0.28)]):
        b.add("pizz", I.pizz(F(m - 12), 0.35, _r(), 0.4), 17.93 + dt, 0.0)
    b.cue(17.93, "the whistle gag @537: a little falling pizz (F# F E) in the gap after 'company,'")

    # 6 THE LANDING + WARSHIPS 19.67 - 25.67: the groove with a soft tattoo; a muted trumpet call as the Marines arrive
    groove(b, s(5), 22.34, DAY, layers=("gtr", "bass", "rhodes", "brush", "shaker", "kick"), vel=0.85)
    tattoo(b, s(5) + 2 * B, 8, 0.28, fancy=False, p=-0.2)
    b.cue(s(5), "LANDING (XF-ish @590): the day groove returns with a faint muted snare tap on 2 and 4 - the first hint of the military")
    melody(b, "trumpet", 22.40, [(0.0, 0.18, 74), (0.28, 0.18, 74), (0.56, 0.45, 78)], lambda f, d, v, r: trumpet(f, d, v, r), 0.34, 0.15)
    b.cue(22.40, "WARSHIPS: a soft muted-trumpet 'call' (D D F#) in the gap before 'The British'")
    groove(b, 22.80, 25.55, [("Gmaj7", 4), ("A7sus", 4)], layers=("gtr", "bass", "rhodes", "brush", "shaker"), vel=0.9)
    tattoo(b, 22.80, 4, 0.30, fancy=True, p=-0.2)
    tattoo(b, 24.56, 4, 0.36, fancy=True, p=-0.2)
    fp = [(0.0, 0.5, 78), (0.5, 0.5, 81), (1.0, 1.0, 85)]
    melody(b, "fife", 23.9, fp, lambda f, d, v, r: I.fife(f, d, v, r), 0.26, 0.4)
    b.cue(22.80, "THREE WARSHIPS: the groove thickens (Gmaj7 A7sus) with a soft snare tattoo; a tiny fife flourish (F# A C#) at 'and hundreds'")

    # 7 THE STANDOFF 25.67 - 28.87: the tongue-in-cheek HEROIC theme: muted trumpet + fife over a marching groove
    tH = 25.70
    groove(b, tH, 27.18, ["Dmaj7", "Gmaj7"], layers=("gtr", "bass", "rhodes", "brush", "kick"), vel=0.95)
    heroic = [(0.0, 0.5, 69), (0.5, 0.5, 74), (1.0, 1.5, 78), (2.5, 0.5, 76), (3.0, 0.25, 74), (3.25, 0.25, 76), (3.5, 0.5, 78)]
    melody(b, "trumpet", tH, heroic, lambda f, d, v, r: trumpet(f, d, v, r), 0.42, 0.1)
    melody(b, "fife", tH, heroic, lambda f, d, v, r: I.fife(f, d, v, r), 0.24, 0.4, transpose=12)
    tattoo(b, tH, 8, 0.42, fancy=True, p=-0.2)
    b.cue(tH, "STANDOFF: the HEROIC theme (A D F#-- E D E F#), muted trumpet + fife an octave up over a marching groove, tattoo on the snare - a very serious little band")
    # the fuse: the band thins to one held chord with a tremolo shiver, a rising pizz tick
    cut(b, 27.18, 0.05)
    for k, m in enumerate([57, 62, 66]):
        b.add("rhodes", I.rhodes(F(m), 1.15, 0.2, _r(), trem=0.3), 27.2 + 0.015 * k, 0.1)
    b.add("bass", lp(I.pluck(F(38), 0.6, _r(), dur=1.2, bright=0.05, pos=0.35), 900, 2), 27.2, 0.0)
    for k in range(5):
        b.add("pizz", I.pizz(F(74 + 2 * k), 0.16 + 0.03 * k, _r(), 0.25), 27.55 + 0.17 * k, 0.2)
    b.cue(27.2, "THE FUSE @836: the band drops to a tremolo Rhodes chord, a little rising pizz tick (D E F# G# A#) of tension")
    # the stamp: the deflating 'wah' after the foot comes down, relief
    for k, (m, dt) in enumerate([(78, 0.0), (76, 0.2), (74, 0.4), (71, 0.62)]):
        b.add("trumpet", trumpet(F(m), 0.2 if k < 3 else 0.6, 0.3, _r(), fall=(1.5 if k == 3 else 0.0)), 28.42 + dt, 0.1)
    b.cue(28.42, "THE FOOT STAMPS IT OUT @851: the heroic tune deflates - a sad muted-trumpet 'wah-wah-wah-waah' (F# E D B, last falling)")

    # 8 THE FUNERAL 28.87 - 31.73: a slow, gently comic B-minor tread; turns major on the ghost's thumbs-up
    tFu = 29.40
    oompah(b, 29.0, ["Bm", "F#7"], 4, 0.75)
    b.add("bass", lp(I.pluck(F(47), 0.7, _r(), dur=0.9, bright=0.05, pos=0.35), 900, 2), 29.0, 0.0)
    oompah(b, tFu, ["Bm", "F#7", "Bm"], 3, 0.8)
    tattoo(b, tFu, 3, 0.34, fancy=False, p=-0.2)
    fun = [(0.0, 1.0, 71), (1.0, 0.5, 71), (1.5, 0.5, 74), (2.0, 1.2, 73)]
    melody(b, "trumpet", tFu, fun, lambda f, d, v, r: trumpet(f, d, v, r, vib=0.15), 0.34, -0.1)
    b.cue(29.0, "FUNERAL: a slow oom-pah tread (Bm F#7), pizz bass + chord taps, a tapping muted snare")
    b.cue(tFu, "FUNERAL march tune: B B D C#-- on a muted trumpet, mock-solemn")
    for k, (m, dt) in enumerate([(66, 0.0), (69, 0.1), (74, 0.2), (78, 0.3)]):
        b.add("celesta", I.celesta(F(m), 0.24, _r(), 1.2), 31.40 + dt, 0.2)
    b.add("rhodes", I.rhodes(F(62), 0.9, 0.24, _r()), 31.40, 0.0)
    b.cue(31.40, "THE GHOST'S THUMBS-UP: the key turns major - a celesta run (F# A D F#) up out of the minor")

    # 9 THE SURVEYOR 31.73 - 34.33: a curious, head-scratching walk (pizz bass + vibes), a question hanging on 'island'
    for k, (m, dt) in enumerate([(47, 0.0), (49, 0.68), (50, 1.36), (52, 2.04)]):
        b.add("bass", lp(I.pluck(F(m - 12 if m > 47 else m), 0.55, _r(), dur=0.6, bright=0.05, pos=0.35), 900, 2), 31.80 + dt, 0.0)
    groove(b, 31.78, 34.22, [("Bm7", 2), ("Em9", 2)], layers=("rhodes", "gtr"), vel=0.7)
    for k, m in enumerate([86, 83, 88]):
        b.add("vibes", I.vibes(F(m), 0.14, _r(), dur=1.2, trem_depth=0.12, damp=0.25), 32.5 + 0.35 * k, 0.3)
    b.cue(31.78, "THE SURVEYOR'S TABLE: a curious pizz-bass walk (B C# D E) under Bm7 - Em9, a few vibes 'hmm' notes")
    b.add("vibes", I.vibes(F(81), 0.24, _r(), 1.3), 34.28, 0.2)
    b.add("vibes", I.vibes(F(83), 0.26, _r(), 1.3), 34.36, -0.2)
    b.cue(34.28, "QUESTION MARK @1019: a rising vibes pair (A B) left hanging, unresolved")

    # 10 TWELVE YEARS 34.33 - 40.33: the full groove, bright; vibes arpeggio on the calendar flurries; thins for the crickets pan
    groove(b, 34.40, 38.45, DAY, vel=0.95)
    for k, m in enumerate([74, 78, 81, 85, 88]):
        b.add("vibes", I.vibes(F(m), 0.14, _r(), dur=1.0, trem_depth=0.12), 35.72 + 0.07 * k, 0.3)
    b.cue(34.40, "TWELVE YEARS (XF @1030): the full bright groove (Dmaj7 Bm7 Gmaj7 A7sus), uke chop and shaker")
    b.cue(35.72, "CALENDAR @1065: a little vibes arpeggio up (D F# A C# E) as the last leaves go")
    groove(b, 38.45, 40.30, [("Gmaj7", 4), ("Dmaj7", 2)], layers=("gtr", "bass", "rhodes", "shaker"), vel=0.75)
    b.cue(38.45, "PAN ACROSS THE ISLAND @1157: the groove thins to guitar, bass, Rhodes, shaker (Gmaj7 Dmaj7) under the crickets")

    # 11 THE KAISER 40.33 - 45.5: a stately little pomp, pizz walking bass + Rhodes; stop on the STAMP; resume for '1872'
    t = 40.45
    groove(b, 40.45, 42.66, STATELY, layers=("gtr", "bass", "rhodes", "shaker"), vel=0.75)
    melody(b, "trumpet", 41.25, [(0.0, 0.4, 69), (0.5, 0.4, 74), (1.0, 1.0, 78)], lambda f, d, v, r: trumpet(f, d, v, r), 0.2, 0.1)
    cut(b, 42.66, 0.03)
    b.cue(40.45, "THE KAISER (XF @1210): a stately groove (Gmaj7 A7 Dmaj7 A7sus), guitar, bass, Rhodes, shaker; the trumpet hints the heroic theme (A D F#)")
    b.cue(42.66, "THE STAMP @1282: the music stops dead for the THUD")
    groove(b, 43.90, 45.20, ["Bm7", "Em9"], layers=("gtr", "bass", "rhodes"), vel=0.7)
    b.cue(43.90, "after the stamp: silence through '1872' begins, then a gentle Bm7 - Em9 groove (guitar, bass, Rhodes) slips back in under the long number")

    # 12 THE MARINES GO HOME 45.5 - 47.0: warm and wistful (Gmaj7 Bm7), a lazy fife 'goodbye' in the gap after 'home.'
    groove(b, 45.58, 46.85, [("Gmaj7", 4), ("Bm7", 4)], layers=("gtr", "bass", "rhodes", "brush", "shaker"), vel=0.8)
    b.cue(45.58, "THE MARINES GO HOME: warm and wistful - Gmaj7 Bm7 with brushes")
    melody(b, "fife", 46.88, [(0.0, 0.4, 85), (0.5, 0.3, 83), (0.9, 0.8, 81)], lambda f, d, v, r: I.fife(f, d, v, r), 0.2, 0.3)
    b.cue(46.88, "a tiny fife 'goodbye' (C# B A) in the gap after 'home.'")

    # 13 THE FINALE 47.0 - 51.6: the groove comes up brighter, the tattoo builds with the marching; the war cloud turns it stormy
    groove(b, 47.48, 49.50, DAY, layers=("gtr", "bass", "rhodes", "brush", "shaker", "kick"), vel=0.9)
    tattoo(b, 47.48, 6, 0.36, fancy=True, p=-0.2)
    b.cue(47.48, "TWO GREAT POWERS @1424: the day groove with the snare tattoo")
    tattoo(b, 49.20, 6, 0.55, fancy=True, p=-0.2)
    for tbeat in range(6):
        b.add("timp", I.timpani(F(38 if tbeat % 2 == 0 else 45), 0.35, _r(), 1.0), 49.55 + tbeat * B * 0.5, 0.0)
    b.cue(49.20, "SOLDIERS @1499: the tattoo builds with the marching feet, a soft timpani tick underneath")
    cut(b, 50.50, 0.05)
    for k, m in enumerate([55, 58, 62, 67]):
        b.add("rhodes", I.rhodes(F(m), 1.1, 0.26, _r(), trem=0.35), 50.55 + 0.02 * k, 0.1 - 0.1 * k)
    b.add("bass", lp(I.pluck(F(31), 0.7, _r(), dur=1.1, bright=0.05, pos=0.35), 900, 2), 50.55, 0.0)
    b.add("timp", I.timpani(F(31), 0.55, _r(), 1.5), 50.62, 0.0)
    b.cue(50.55, "THE WAR CLOUD @1516: a stormy Gm shiver - tremolo Rhodes, low pedal, a soft timpani rumble")

    # 14 THE MONUMENT 51.6 - 55: the HEROIC theme made sincere over a Dmaj9 resolve; the wink ting @1610
    tw = fr(1610)
    groove(b, 51.60, tw - 0.03, [("Gmaj7", 4), ("A7", 2), ("Dmaj7", 2)], vel=0.95)
    melody(b, "trumpet", 51.62, [(0.0, 0.5, 69), (0.5, 0.5, 74), (1.0, 1.2, 78), (3.25, 0.4, 76), (3.8, 1.5, 74)],
           lambda f, d, v, r: trumpet(f, d, v, r, vib=0.15), 0.30, 0.1, beat=B * 0.78)
    b.cue(51.60, "THE MONUMENT @1546 (golden hour): the heroic theme, now sincere on a muted trumpet over the full groove (Gmaj7 A7 Dmaj7)")
    chord_hit(b, tw, "Dmaj9", 0.36, 0.04, dur=2.4)
    b.add("bass", lp(I.pluck(F(38), 0.6, _r(), dur=1.8, bright=0.05, pos=0.35), 900, 2), tw, 0.0)
    for k, m in enumerate([86, 93]):
        b.add("celesta", I.celesta(F(m), 0.3, _r(), 1.8), tw + 0.12 + 0.09 * k, 0.15)
    melody(b, "trumpet", tw + 0.5, [(0.0, 0.5, 69), (0.6, 0.5, 74), (1.2, 2.0, 78)], lambda f, d, v, r: trumpet(f, d, v, r, vib=0.15), 0.22, 0.1)
    b.cue(tw, "THE WINK @1610: warm resolve on Dmaj9 (rolled guitar, Rhodes, low D) with a celesta 'ting' (D6 - A7); the trumpet sings the theme's first notes")
    end = np.ones(N)
    a = ns(54.0)
    end[a:] = np.linspace(1, 0, N - a) ** 1.5
    for k in b.tr:
        b.tr[k] *= end[None, :]
    return b


TARGET = {"gtr": 0.0, "rhodes": -3.0, "bass": -2.0, "kick": -9.0, "brush": -14.0, "shaker": -16.0, "pizz": -4.0,
          "celesta": -7.0, "vibes": -8.0, "uke": -7.0, "trumpet": -6.0, "fife": -10.0, "snare": -11.0, "timp": -9.0}
SEND = {"gtr": 0.12, "rhodes": 0.15, "bass": 0.05, "kick": 0.03, "brush": 0.1, "shaker": 0.1, "pizz": 0.15, "celesta": 0.3,
        "vibes": 0.25, "uke": 0.12, "trumpet": 0.25, "fife": 0.25, "snare": 0.1, "timp": 0.2}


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
    ("hook", 0.0, fr(T.FLASH)), ("pig", fr(T.FLASH), fr(194)), ("island", fr(194), fr(310)), ("garden", fr(310), 15.26),
    ("bang", 15.26, 15.88), ("post", 15.88, fr(590)), ("landing", fr(590), 25.67), ("standoff", 25.67, 27.38), ("fuse", 27.38, 28.9),
    ("funeral", 28.9, 31.73), ("surveyor", 31.73, 34.33), ("years", 34.33, 40.33), ("kaiser", 40.33, 45.4),
    ("goodbye", 45.4, 47.4), ("finale", 47.4, 51.6), ("monument", 51.6, T.DUR),
]

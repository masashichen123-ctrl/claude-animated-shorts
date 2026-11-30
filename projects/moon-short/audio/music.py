# Chill score for "The Great Moon Hoax": a gentle 1830s parlour waltz meets moonlight (3/4 at 90 bpm, G major with a
# lydian shimmer): fingerpicked nylon guitar, warm Rhodes, round upright bass, a soft kick and brushes, a music-box and
# celesta for the lunar sparkle, vibes glints, pizzicato for the cheeky bits, a muted trumpet for the one "wah".
# Themes (original): MOON (B D G-- F# E D) on the music box, a sleepy lunar shimmer of rising celesta/vibes notes,
# a sly pizzicato SCRIBBLE tread for the writer, a sheepish pizz/minor turn for the confession, and the Moon theme made
# warm over a Gmaj9 resolve with a celesta 'ting' on the final wink @1500.
import numpy as np
from dsp import SR, ns, rng, pan, place, dbg, make_ir, convolve_st, integrated, lp, hp, fades, bp
import instruments as I
import timeline as T

N = ns(T.DUR)
BPM = 90.0
B = 60.0 / BPM            # one beat = 0.667 s; a 3/4 bar = 2.0 s
F = I.m2f
fr = T.fr

# chord: (bass root, Rhodes voicing, guitar picking notes [thumb, 2nd, 3rd, 4th])
CH = {
    "Gmaj7": (43, [55, 59, 62, 66], [43, 50, 59, 66]),
    "Gmaj9": (43, [57, 59, 62, 66], [43, 50, 59, 62]),
    "Em7": (40, [55, 59, 62, 64], [40, 47, 55, 62]),
    "Em9": (40, [55, 59, 62, 66], [40, 52, 59, 66]),
    "Cmaj9": (48, [55, 59, 62, 64], [48, 55, 59, 64]),
    "Am7": (45, [55, 57, 60, 64], [45, 52, 60, 64]),
    "D7sus": (50, [55, 57, 60, 62], [38, 45, 55, 60]),
    "D7": (50, [54, 57, 60, 62], [38, 45, 54, 60]),
    "Bm7": (47, [57, 62, 66, 69], [47, 54, 62, 66]),
    "Am": (45, [57, 60, 64, 67], [45, 52, 60, 64]),
}
SOFT = ["Em7", "Cmaj9", "Am7", "D7sus"]
MOONS = ["Gmaj7", "Em7", "Cmaj9", "D7sus"]
STATELY = ["Cmaj9", "Am7", "D7sus", "Gmaj7"]

R = rng(1835)


def _r():
    return rng(int(R.integers(1 << 30)))


def trumpet(f, dur, vel=0.5, r=None, fall=0.0, vib=0.0):
    """muted trumpet: a nasal, soft-edged horn voice (cornet formant, top rolled off ~2.6 kHz, a bit of low cut)"""
    x = I.brass(f, dur, vel, r or _r(), kind="cornet", scoop=-35.0, rel=0.06, fall=fall, vib=vib)
    return hp(lp(x, 2600, 2), 250, 1)


def mbox(b, t, m, vel=0.3, p=0.2, dur=1.6):
    b.add("mbox", I.musicbox(F(m), vel * R.uniform(0.92, 1.05), _r(), dur), t, p)


class Band:
    def __init__(self):
        self.tr, self.cues = {}, []

    def add(self, name, x, t, p=0.0, g=1.0):
        if name not in self.tr:
            self.tr[name] = np.zeros((2, N))
        place(self.tr[name], pan(x, p) if np.ndim(x) == 1 else x, t, g)

    def cue(self, t, d):
        self.cues.append((t, d))


def groove(b, t0, t1, chords, layers=("gtr", "bass", "rhodes", "brush", "kick", "mbox"), vel=1.0):
    """lay a waltz from t0 to t1; chords = names (one 3-beat bar each, looped) or (name, beats) pairs"""
    seq = [(c, 3) if isinstance(c, str) else c for c in chords]
    tb, i = t0, 0
    while tb < t1 - 0.05:
        name, nb = seq[i % len(seq)]
        root, rh, gt = CH[name]
        dur = min(nb * B, t1 - tb)
        if "rhodes" in layers:
            for k, m in enumerate(rh):
                b.add("rhodes", I.rhodes(F(m), dur * 0.95, 0.30 * vel * R.uniform(0.9, 1.05), _r(), trem=0.12), tb + 0.012 * k + 0.02, 0.25 - 0.15 * k)
        beat = 0
        while beat < nb:
            t = tb + beat * B
            if t >= t1 - 0.02:
                break
            if "gtr" in layers:     # thumb on 1, fingers rolling up on 2 and 3
                n_ = gt[0] if beat == 0 else (gt[2] if beat == 1 else gt[3])
                b.add("gtr", I.pluck(F(n_), (0.55 if beat == 0 else 0.38) * vel * R.uniform(0.9, 1.05), _r(), dur=1.4 if beat == 0 else 0.9,
                                     bright=0.25, pos=0.22), t + R.normal(0, 0.006), -0.3)
            if "mbox" in layers and beat == 1 and (i % 2 == 0) and t < t1 - 0.4:       # a music-box tine on 2, every other bar
                mbox(b, t + 0.01, rh[(i // 2) % 4] + 12, 0.22 * vel, 0.3 - 0.1 * (i % 3), 1.4)
            if "bass" in layers and beat in (0, 2):
                m = root if beat == 0 else root + 7
                while m > 47:
                    m -= 12
                b.add("bass", lp(I.pluck(F(m), (0.8 if beat == 0 else 0.5) * vel, _r(), dur=1.0 if beat == 0 else 0.6, bright=0.05, pos=0.35), 900, 2), t + 0.01, 0.0)
            if "kick" in layers and beat == 0:
                b.add("kick", I.soft_kick(0.45 * vel, _r()), t)
            if "brush" in layers and beat in (1, 2):
                b.add("brush", I.brush(0.38 * vel, _r(), dur=0.4, swish=True), t - 0.06, 0.15)
            beat += 1
        tb += nb * B
        i += 1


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


def moon_theme(b, t0, vel=0.3, p=0.2, slow=1.0):
    """MOON theme on the music box (G major): B D G-- F# E D | E C B--"""
    fig = [(0.0, 71), (1.0, 74), (2.0, 79), (4.0, 78), (4.7, 76), (5.4, 74), (6.0, 76), (7.0, 72), (8.0, 71)]
    for o, m in fig:
        mbox(b, t0 + o * B * slow, m + 0, vel, p, 2.0)


def build():
    b = Band()
    s = lambda i: T.shot_t(i)[0]
    tf = fr(T.FLASH)

    # 1 HOOK 0 - 7.47: sparse guitar + Rhodes + a music-box tine, no drums; the Moon rises into a shimmer; the flash cuts it
    groove(b, 0.30, 4.0, [("Gmaj7", 3), ("Em7", 3), ("Cmaj9", 3)], layers=("gtr", "rhodes", "mbox"), vel=0.8)
    b.cue(0.30, "HOOK: fingerpicked nylon guitar + Rhodes + a music-box tine, no drums (Gmaj7 Em7 Cmaj9), the newsboy runs down the street")
    for k, m in enumerate([79, 83, 86, 91]):
        b.add("vibes", I.vibes(F(m), 0.20, _r(), dur=1.4, trem_depth=0.1), 4.07 + 0.11 * k, -0.3 + 0.2 * k)
    for k, m in enumerate([55, 59, 62, 66]):
        b.add("rhodes", I.rhodes(F(m), 3.1, 0.24, _r(), trem=0.18), 4.10 + 0.03 * k, 0.2 - 0.12 * k)
    b.add("bass", lp(I.pluck(F(43), 0.6, _r(), dur=2.8, bright=0.05, pos=0.35), 900, 2), 4.10, 0.0)
    b.cue(4.07, "THE MOON RISES @122: four rising vibes notes (G B D F#) and a held Gmaj7 with a Rhodes tremolo, a lunar shimmer")
    mbox(b, 5.90, 91, 0.26, 0.3, 1.0)
    mbox(b, 6.10, 95, 0.24, 0.1, 1.0)
    b.cue(5.90, "THE MAN-BAT POPS UP @177: two tiny music-box tines (G6 B6) like a hop and a wave")
    for m in [79, 83, 86, 91]:
        x = I.vibes(F(m), 0.28, _r(), dur=0.6, trem_depth=0.1)[::-1]
        b.add("vibes", fades(x, 0.15, 0.004), tf - len(x) / SR, 0.2)
    cut(b, tf, 0.03)
    b.cue(tf, "FLASH @224: a soft reversed-vibes shimmer swells into the frame; the band stops on it")

    # 2 THE PRESS 7.57 - 12.17: the waltz starts; a celesta 'ba-ding' on the Sun stamp; the groove stays light
    groove(b, 7.58, s(3) - 0.05, ["Am7", "D7", "Gmaj7", "Em7"], layers=("gtr", "bass", "rhodes", "brush", "kick"), vel=0.9)
    b.cue(7.58, "THE PRESS ROOM @230: the waltz starts - guitar, upright bass, Rhodes, brushes, a soft kick (Am7 D7 Gmaj7 Em7)")
    for k, m in enumerate([79, 86]):
        b.add("celesta", I.celesta(F(m), 0.26, _r(), 1.2), 8.17 + 0.1 * k, 0.2)
    b.cue(8.17, "THE SUN STAMP @245: a tiny celesta 'ba-ding' (G6 D7)")
    for k, m in enumerate([67, 71, 74, 79, 83, 86]):
        b.add("pizz", I.pizz(F(m), 0.16 + 0.015 * k, _r(), 0.3), 9.03 + 0.1 * k, 0.1)
    b.cue(9.03, "SIX PAPERS @271-286: six little rising pizz notes (G B D G B D) under the six flaps")

    # 3 THE OBSERVATORY 12.17 - 17.67: stately; a rising pizz 'heave' on the telescope hoist
    groove(b, s(3) + 0.02, 14.5, STATELY, layers=("gtr", "bass", "rhodes", "brush", "kick", "mbox"), vel=0.9)
    b.cue(s(3) + 0.02, "THE OBSERVATORY @365 (XF): a stately waltz (Cmaj9 Am7 D7sus Gmaj7) with a music-box tine, brushes and a soft kick")
    groove(b, 14.62, 17.62, [("D7sus", 3), ("Gmaj7", 3)], layers=("gtr", "bass", "rhodes"), vel=0.75)
    for k, m in enumerate([55, 59, 62, 67, 71]):
        b.add("pizz", I.pizz(F(m), 0.22 + 0.03 * k, _r(), 0.3), 15.03 + 0.16 * k, -0.1)
    b.cue(15.03, "THE HOIST @451-473: the band thins to guitar, bass, Rhodes (D7sus Gmaj7); a rising pizz 'heave' (G B D G B)")
    for k, m in enumerate([86, 91, 95]):
        b.add("vibes", I.vibes(F(m), 0.14, _r(), dur=1.4, trem_depth=0.12, damp=0.3), 16.60 + 0.16 * k, 0.3)
    b.cue(16.60, "THE PAN TO THE MOON @496: three high vibes notes (D G B) glint")

    # 4 THE EYEPIECE 17.67 - 22.0: wonder - the MOON theme on a music box over a floating chord, sleepy lunar shimmer
    groove(b, 17.72, 22.0, [("Gmaj9", 3), ("Bm7", 3), ("Cmaj9", 3), ("Em9", 3)], layers=("rhodes", "bass", "gtr"), vel=0.7)
    b.cue(17.72, "THE EYEPIECE @534: the groove melts to a floating chord bed (Gmaj9 Bm7 Cmaj9 Em9), no drums")
    moon_theme(b, 18.25, 0.30, 0.2)
    b.cue(18.25, "THE LUNAR LANDSCAPE @547: the MOON theme (B D G-- F# E D) on the music box")
    for k, m in enumerate([79, 83, 86, 88, 91, 95]):
        b.add("celesta", I.celesta(F(m), 0.16, _r(), 1.4), 18.73 + 0.07 * k, 0.3 - 0.1 * k)
    b.cue(18.73, "THE UNICORN @562: a rainbow of celesta notes (G B D E G B) glides up")
    for k, (m, dt) in enumerate([(86, 0.0), (88, 0.15), (91, 0.3), (88, 0.45), (86, 0.6), (83, 0.75)]):
        b.add("pizz", I.pizz(F(m - 12), 0.22, _r(), 0.25), 19.80 + dt, -0.3 + 0.12 * k)
    b.cue(19.80, "THE MAN-BAT FLOCK @594-622: a flapping little pizz flutter (D E G E D B), left to right")

    # 5 THE DESK 22.0 - 25.87: a sly, playful pizz-walk for the scribbling writer
    groove(b, 22.0, 25.84, [("Am7", 3), ("D7", 3), ("Gmaj7", 3), ("Em7", 3)], layers=("gtr", "bass", "rhodes", "brush"), vel=0.8)
    for bar in range(2):
        for k, m in enumerate([45, 47, 50]):
            b.add("pizz", I.pizz(F(m), 0.3, _r(), 0.4), 22.2 + bar * 2.0 + k * B, 0.0)
    b.cue(22.0, "THE DESK @660: a sly little waltz (Am7 D7 Gmaj7 Em7) with a pizzicato bass walk (A B D) under the scribbling")
    for k, m in enumerate([86, 91, 95, 98]):
        b.add("vibes", I.vibes(F(m), 0.16, _r(), dur=1.2, trem_depth=0.1), 22.77 + 0.08 * k, 0.3)
    b.cue(22.77, "THE THOUGHT BUBBLE @683: four vibes notes (D G B D) rise")

    # 6 THE STAND 25.87 - 29.1: the warm full groove, hearts float up
    groove(b, 25.88, 29.12, MOONS, layers=("gtr", "bass", "rhodes", "brush", "kick", "mbox"), vel=0.95)
    b.cue(25.88, "THE NEWSPAPER STAND @776: the warm full waltz (Gmaj7 Em7 Cmaj9 D7sus)")
    for k, m in enumerate([86, 91, 95]):
        b.add("celesta", I.celesta(F(m), 0.2, _r(), 1.4), 26.43 + 0.12 * k, 0.3)
    b.cue(26.43, "HEARTS FLOAT UP @793: three celesta notes (D G B)")

    # 7 SALES 29.1 - 33.9
    groove(b, 29.13, 30.95, ["Gmaj7", "Em7"], layers=("gtr", "bass", "rhodes", "brush", "kick"), vel=1.0)
    for k, m in enumerate([67, 71, 74, 79, 83, 86, 91]):
        b.add("vibes", I.vibes(F(m), 0.16 + 0.015 * k, _r(), dur=1.1, trem_depth=0.1), 29.18 + 0.1 * k, 0.1 + 0.05 * k)
    b.add("celesta", I.celesta(F(95), 0.28, _r(), 1.4), 29.92, 0.2)
    b.cue(29.13, "LUCKILY @874: the groove brightens; a vibes arpeggio climbs with the growing stack (G B D G B D G) and a celesta 'ting' (B6) on the coin-bag crown @896")
    groove(b, 30.98, 32.40, ["Em7", "Am7"], layers=("gtr", "bass", "rhodes"), vel=0.7)
    b.cue(30.98, "UNLUCKILY @929: the groove turns a little wistful and thins (Em7 Am7)")
    cut(b, 32.42, 0.05)
    b.add("rhodes", I.rhodes(F(57), 1.0, 0.18, _r(), trem=0.0), 32.5, 0.1)
    b.add("rhodes", I.rhodes(F(60), 1.0, 0.18, _r(), trem=0.0), 32.52, 0.0)
    b.add("pizz", I.pizz(F(45), 0.25, _r(), 0.4), 32.55, 0.0)
    b.cue(32.42, "THE EMPTY MOON @975: the music thins to a held Am; a lone pizz note under the cricket (the band stops at 32.42)")
    for k, (m, dt, d_, fl) in enumerate([(74, 0.0, 0.2, 0.0), (72, 0.24, 0.2, 0.0), (69, 0.48, 0.5, 1.4)]):
        b.add("trumpet", trumpet(F(m), d_, 0.26, _r(), fall=fl), 33.64 + dt, 0.1)
    b.cue(33.64, "THE PUNCHLINE: a soft muted-trumpet 'wah-wah-waaah' (D C A, the last falling) in the gap after 'any of it.'")

    # 8 THE STUDY 33.9 - 36.13: a gentle chuckle - a bouncy light waltz
    groove(b, 34.30, 36.10, ["Gmaj7", "D7", "Gmaj7"], layers=("gtr", "bass", "rhodes", "brush"), vel=0.85)
    for k, m in enumerate([79, 79, 83, 79, 86, 86, 91]):
        b.add("celesta", I.celesta(F(m), 0.15 + 0.01 * k, _r(), 0.5), 34.40 + 0.17 * k + (0.04 if k % 2 else 0), 0.25)
    b.cue(34.30, "THE CHUCKLE @1031: a light bouncy waltz (Gmaj7 D7) with a giggling celesta figure (G G B G D D G)")

    # 9 THE CONFESSION 36.13 - 39.93: sheepish and minor; a stop on the stamp; a rueful vibes turn
    groove(b, 36.20, 38.08, ["Em7", "Am7"], layers=("gtr", "bass", "rhodes"), vel=0.75)
    b.cue(36.20, "THE CONFESSION @1085: a sheepish, slower minor-ish waltz (Em7 Am7), guitar bass and Rhodes only")
    for k, (m, dt) in enumerate([(64, 0.0), (62, 0.18)]):
        b.add("pizz", I.pizz(F(m), 0.3, _r(), 0.4), 37.30 + dt, 0.0)
    cut(b, 38.10, 0.03)
    b.cue(38.10, "THE STAMP @1144: the music stops dead for the THUD")
    groove(b, 38.50, 39.40, ["Cmaj9", "Gmaj7"], layers=("gtr", "bass", "rhodes"), vel=0.7)
    b.cue(38.50, "after the stamp: the guitar, bass and Rhodes slip back in (Cmaj9 Gmaj7) with a shrug")
    for k, m in enumerate([86, 83, 79]):
        b.add("vibes", I.vibes(F(m), 0.18, _r(), dur=1.0, trem_depth=0.1), 38.80 + 0.14 * k, 0.2)
    b.cue(38.80, "THE BUBBLE POPS @1163: three falling vibes notes (D B G), a cheeky shrug")
    b.add("vibes", I.vibes(F(81), 0.22, _r(), 1.3), 39.52, 0.2)
    b.add("vibes", I.vibes(F(83), 0.24, _r(), 1.3), 39.60, -0.2)
    cut(b, 39.80, 0.05)
    b.cue(39.52, "a rising vibes pair (A B) left hanging before the phone; the band stops at 39.80")

    # 10 THE PHONE 39.93 - 43.3: staccato music-box 'feed' pings; the question mark stops everything
    for k in range(10):
        m = [79, 83, 86, 83, 91, 86, 83, 88, 83, 79][k]
        mbox(b, 40.45 + 0.22 * k, m, 0.2, -0.3 + 0.07 * k, 0.5)
    groove(b, 40.0, 42.62, [("Em7", 3), ("Cmaj9", 3)], layers=("bass", "rhodes", "brush"), vel=0.7)
    b.cue(40.0, "THE PHONE @1198 (XF): a quiet bass + Rhodes + brush bed; staccato music-box pings (G B D B G D B E B G) like a scrolling feed @1213")
    cut(b, 42.64, 0.03)
    b.add("rhodes", I.rhodes(F(62), 0.5, 0.14, _r(), trem=0.0), 43.07, 0.0)
    b.cue(42.64, "THE QUESTION MARK @1280: the music stops dead; a single held Rhodes note (D) hangs in the gap after 'true,'")

    # 11 THE 1835 STREET 43.3 - 47.1: the warm waltz returns, the MOON theme grows in
    groove(b, 43.32, 47.10, ["Gmaj7", "Em7", "Cmaj9", "D7sus"], layers=("gtr", "bass", "rhodes", "brush", "kick", "mbox"), vel=0.95)
    b.cue(43.32, "THE 1835 STREET @1299: the warm waltz returns (Gmaj7 Em7 Cmaj9 D7sus)")
    moon_theme(b, 44.15, 0.22, 0.25, 0.9)
    b.cue(44.15, "HATS TO THE MOON @1324: the MOON theme (B D G-- F# E D) on the music box")

    # 12 THE MOON 47.1 - 50.0: shimmer, a warm resolve and a 'ting'; the pause before the ting
    groove(b, 47.12, 49.88, [("Cmaj9", 3), ("Em9", 3), ("Am7", 3), ("D7sus", 3)], layers=("gtr", "bass", "rhodes", "brush"), vel=0.8)
    for k, m in enumerate([79, 83, 86, 88, 91]):
        b.add("vibes", I.vibes(F(m), 0.17, _r(), dur=1.8, trem_depth=0.1), 47.40 + 0.12 * k, -0.2 + 0.1 * k)
    b.cue(47.12, "THE BIG MOON @1413: a lunar shimmer - groove (Cmaj9 Em9 Am7 D7sus) with vibes notes rising (G B D E G)")
    tw = fr(1500)
    cut(b, 49.93, 0.03)
    chord_hit(b, tw, "Gmaj9", 0.34, 0.04, dur=2.6)
    b.add("bass", lp(I.pluck(F(43), 0.6, _r(), dur=1.8, bright=0.05, pos=0.35), 900, 2), tw, 0.0)
    for k, m in enumerate([91, 98]):
        b.add("celesta", I.celesta(F(m), 0.28, _r(), 1.8), tw + 0.12 + 0.09 * k, 0.15)
    b.cue(tw, "THE WINK @1500: warm resolve on Gmaj9 (rolled guitar, Rhodes, low G) with a celesta 'ting' (G6 - D7)")
    end = np.ones(N)
    a = ns(50.0)
    end[a:] = np.linspace(1, 0, N - a) ** 1.5
    for k in b.tr:
        b.tr[k] *= end[None, :]
    return b


TARGET = {"gtr": 0.0, "rhodes": -3.0, "bass": -2.0, "kick": -9.0, "brush": -14.0, "pizz": -4.0, "celesta": -7.0, "vibes": -8.0,
          "mbox": -8.0, "trumpet": -6.0}
SEND = {"gtr": 0.12, "rhodes": 0.15, "bass": 0.05, "kick": 0.03, "brush": 0.1, "pizz": 0.15, "celesta": 0.3, "vibes": 0.25,
        "mbox": 0.3, "trumpet": 0.25}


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
    ("hook", 0.0, fr(T.FLASH)), ("press", fr(T.FLASH), s3 := fr(365)), ("cape", fr(365), 17.7), ("eyepiece", 17.7, 22.0),
    ("desk", 22.0, 25.87), ("stand", 25.87, 29.1), ("sales", 29.1, 33.9), ("study", 33.9, 36.13),
    ("confess", 36.13, 39.93), ("phone", 39.93, 43.3), ("street", 43.3, 47.1), ("moon", 47.1, T.DUR),
]

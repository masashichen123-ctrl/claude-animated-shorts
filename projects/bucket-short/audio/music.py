# Chill score for "The War of the Bucket": a laid-back northern-Italian 6/8 lilt (a very quiet tarantella wink, 75 dotted-quarter
# bpm, A minor with warm major lifts): fingerpicked nylon guitar, a playful mandolin figure, warm Rhodes, round upright bass, brushes
# + a soft kick, pizzicato for the tiptoeing / sly bits, vibes + celesta glints, one muted-trumpet "wah" on the Unluckily turn, and a
# warm Amaj9 resolve with a celesta 'ting' on the final wink @1400. Themes (BUCKET: A C E | D C B A) and riffs are original.
import numpy as np
from dsp import SR, ns, rng, pan, place, dbg, make_ir, convolve_st, integrated, lp, hp, fades, bp
import instruments as I
import timeline as T

N = ns(T.DUR)
BPM = 75.0
B = 0.8                   # one dotted-quarter beat; a 6/8 bar = 2 beats = 1.6 s; an eighth = B/3
E8 = B / 3
F = I.m2f
fr = T.fr

# chord: (bass root, Rhodes voicing, guitar picking notes [thumb, 2nd, 3rd, 4th])
CH = {
    "Am7": (45, [57, 60, 64, 67], [45, 52, 60, 64]),
    "Am9": (45, [55, 59, 60, 64], [45, 52, 59, 64]),
    "Dm7": (50, [53, 57, 60, 64], [38, 45, 53, 60]),
    "G7": (43, [53, 59, 62, 67], [43, 50, 59, 65]),
    "Cmaj7": (48, [52, 55, 59, 64], [48, 55, 59, 64]),
    "Cmaj9": (48, [55, 59, 62, 64], [48, 55, 59, 62]),
    "Fmaj7": (41, [52, 57, 60, 65], [41, 48, 57, 64]),
    "Fmaj9": (41, [52, 57, 60, 67], [41, 48, 57, 64]),
    "E7": (40, [56, 59, 62, 64], [40, 47, 56, 62]),
    "Amaj9": (45, [56, 59, 61, 64], [45, 52, 61, 64]),
}
R = rng(1325)


def _r():
    return rng(int(R.integers(1 << 30)))


def trumpet(f, dur, vel=0.5, r=None, fall=0.0, vib=0.0):
    """muted trumpet: a nasal, soft-edged horn voice"""
    x = I.brass(f, dur, vel, r or _r(), kind="cornet", scoop=-35.0, rel=0.06, fall=fall, vib=vib)
    return hp(lp(x, 2600, 2), 250, 1)


def mando(f, vel=0.4, dur=0.5, rep=3):
    """mandolin: a bright short pluck re-picked quickly (tremolo), thin and woody"""
    y = np.zeros(ns(dur + 0.3))
    for k in range(rep):
        x = I.pluck(f, vel * (0.78 ** k) * R.uniform(0.92, 1.05), _r(), dur=0.32, bright=0.75, pos=0.10)
        o = ns(0.052 * k)
        y[o:o + len(x)] += x[: len(y) - o]
    return fades(hp(lp(y, 6500, 2), 260, 1), 0.0005, 0.05)


class Band:
    def __init__(self):
        self.tr, self.cues = {}, []

    def add(self, name, x, t, p=0.0, g=1.0):
        if name not in self.tr:
            self.tr[name] = np.zeros((2, N))
        place(self.tr[name], pan(x, p) if np.ndim(x) == 1 else x, t, g)

    def cue(self, t, d):
        self.cues.append((t, d))


def groove(b, t0, t1, chords, layers=("gtr", "bass", "rhodes", "brush", "kick", "mando"), vel=1.0, riff=True):
    """lay a 6/8 lilt from t0 to t1; chords = names (one 2-beat bar each, looped) or (name, beats) pairs"""
    seq = [(c, 2) if isinstance(c, str) else c for c in chords]
    tb, i = t0, 0
    while tb < t1 - 0.05:
        name, nb = seq[i % len(seq)]
        root, rh, gt = CH[name]
        dur = min(nb * B, t1 - tb)
        if "rhodes" in layers:
            for k, m in enumerate(rh):
                b.add("rhodes", I.rhodes(F(m), dur * 0.95, 0.30 * vel * R.uniform(0.9, 1.05), _r(), trem=0.12), tb + 0.012 * k + 0.02, 0.25 - 0.15 * k)
        for beat in range(nb):
            t = tb + beat * B
            if t >= t1 - 0.02:
                break
            if "gtr" in layers:     # thumb on the beat, fingers lilting on the 2nd and 3rd eighth
                for e_, n_, v_ in [(0, gt[0], 0.52), (1, gt[2], 0.34), (2, gt[3], 0.36)]:
                    if t + e_ * E8 < t1 - 0.05:
                        b.add("gtr", I.pluck(F(n_), v_ * vel * R.uniform(0.9, 1.05), _r(), dur=1.2 if e_ == 0 else 0.7, bright=0.25, pos=0.22),
                              t + e_ * E8 + R.normal(0, 0.005), -0.3)
            if "mando" in layers and (i + beat) % 2 == 1 and t < t1 - 0.4:    # the playful figure: a re-picked note + a quick turn
                a, c_ = rh[(i + beat) % 4] + 12, rh[(i + beat + 2) % 4] + 12
                b.add("mando", mando(F(a), 0.30 * vel, 0.3), t + 2 * E8 + 0.01, 0.35)
                if (i // 2) % 2 == 0:
                    b.add("mando", mando(F(c_), 0.22 * vel, 0.2, 2), t + 2.5 * E8 + 0.01, 0.35)
            if "bass" in layers:
                m = root if beat % 2 == 0 else root + 7
                while m > 47:
                    m -= 12
                b.add("bass", lp(I.pluck(F(m), (0.8 if beat % 2 == 0 else 0.5) * vel, _r(), dur=1.0 if beat % 2 == 0 else 0.6, bright=0.05, pos=0.35), 900, 2), t + 0.01, 0.0)
            if "kick" in layers and beat % 2 == 0:
                b.add("kick", I.soft_kick(0.42 * vel, _r()), t)
            if "brush" in layers:
                b.add("brush", I.brush(0.34 * vel, _r(), dur=0.3, swish=True), t + 1.5 * E8 - 0.03, 0.15)
                b.add("brush", I.brush(0.2 * vel, _r(), dur=0.2, swish=False), t + 2 * E8 + 0.07, 0.15)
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


def bucket_theme(b, t0, vel=0.3, p=0.2, slow=1.0, fn="mando"):
    """BUCKET theme (A minor): A C E | D C B A, the mandolin telling it with a smile (a little lilt on the turn)"""
    fig = [(0.0, 69, 0.5), (1.0, 72, 0.5), (2.0, 76, 1.0), (3.5, 74, 0.5), (4.5, 72, 0.5), (5.0, 71, 0.5), (6.0, 69, 1.4)]
    for o, m, d in fig:
        b.add(fn, mando(F(m), vel, d * 0.4 + 0.1, 3), t0 + o * E8 * 2 * slow, p)


def pad_swell(b, t, notes, dur, vel=0.2, p=0.0):
    b.add("rhodes", I.pad([F(m) for m in notes], dur, vel, _r(), att=0.8, rel=1.0, warm=700.0), t, p)


def build():
    b = Band()
    tf = fr(T.FLASH)
    s = lambda f: fr(f)

    # 1 HOOK 0 - 7.93: the clash (sparse lilt: guitar, bass, mandolin, shaker), the tiptoe to the well, the bucket glow, the flash
    groove(b, 0.30, 4.7, ["Am7", "Am7", "Dm7", "E7"], layers=("gtr", "bass", "mando", "rhodes"), vel=0.8)
    for k in range(10):
        b.add("shaker", I.shaker(0.22 * R.uniform(0.7, 1.0), _r()), 0.3 + k * 0.4 + (0.13 if k % 2 else 0.0), 0.2)
    b.cue(0.30, "HOOK: a quiet lilt (Am7 Am7 Dm7 E7) - fingerpicked guitar, upright bass, mandolin figure, Rhodes, a shaker; no drums, under the battle clash")
    pizz_run(b, s(140), [57, 60, 64, 60, 64, 69], 0.12, 0.2, -0.1)
    b.cue(s(140), "THE TIPTOE @140: six staccato pizz notes (A C E C E A) as the blue-green soldiers sneak up on the well")
    chord_hit(b, s(162) - 0.02, "Cmaj7", 0.30, 0.05, dur=2.0)
    b.cue(s(162), "THE BUCKET LIFT @162: a warm Cmaj7 bloom under the money shot")
    sparkle(b, s(179), [76, 79, 84, 88, 91], 0.16, 0.3, 0.16)
    pad_swell(b, 6.0, [57, 60, 64, 67], 1.7, 0.18)
    b.cue(s(179), "GLOW @179: a vibes shimmer (E G C E G) and a soft pad swell, building to the flash")
    for m in [88, 91, 95, 100]:
        x = I.vibes(F(m), 0.28, _r(), dur=0.6, trem_depth=0.1)[::-1]
        b.add("vibes", fades(x, 0.15, 0.004), tf - len(x) / SR, 0.2)
    cut(b, tf, 0.03)
    b.cue(tf, "FLASH @238: a reversed-vibes shimmer swells into the frame; the band stops on it")

    # 2 THE TWO CITIES 7.93 - 11.83: the lilt proper starts, golden
    groove(b, 8.0, s(355) - 0.05, ["Am7", "Dm7", "G7", "Cmaj7"], layers=("gtr", "bass", "rhodes", "brush", "kick", "mando"), vel=0.9)
    b.cue(8.0, "THE CITIES @252: the lilt starts - guitar, upright bass, Rhodes, brushes, soft kick, mandolin (Am7 Dm7 G7 Cmaj7)")
    b.add("mando", mando(F(69), 0.3, 0.3), s(317) + 0.02, -0.6)
    b.add("mando", mando(F(76), 0.3, 0.3), s(334) + 0.02, 0.6)
    b.cue(s(317), "BOLOGNA / MODENA @317 / @334: two answering mandolin notes (A4 left, E5 right) as the banners wave")

    # 3 THE MARCH 11.83 - 16.67: a pompous strut - bass + pizz quarter steps, soft kick, mandolin under
    groove(b, s(355) + 0.02, s(500) - 0.05, ["Dm7", "Am7", "Dm7", "E7"], layers=("gtr", "bass", "rhodes", "kick", "brush", "mando"), vel=0.95)
    for k in range(8):
        b.add("pizz", I.pizz(F([38, 45, 38, 45, 43, 45, 40, 47][k] + 12), 0.26, _r(), 0.25), s(437) + k * 0.4 + 0.2, 0.0)
    b.cue(s(355) + 0.02, "THE MARCH @358: Dm7 Am7 Dm7 E7 with a soft kick on every beat; pizz offbeat strut @437-482")

    # 4 THE BATTLEFIELD 16.67 - 21.0: proud (Luckily), the turn (Unluckily), a stop on the tumble, a soft 'wah'
    groove(b, s(500) + 0.02, 19.50, ["Cmaj7", "Fmaj7", "G7", "Cmaj7"], layers=("gtr", "bass", "rhodes", "brush", "kick", "mando"), vel=1.0)
    b.cue(s(500) + 0.02, "LUCKILY @505: the proud lilt (Cmaj7 Fmaj7 G7 Cmaj7), full band")
    groove(b, 19.52, 20.14, ["Am7"], layers=("gtr", "bass", "rhodes"), vel=0.7)
    b.cue(19.52, "UNLUCKILY @587: the band thins to guitar / bass / Rhodes on Am7")
    cut(b, s(605), 0.03)
    b.cue(s(605), "THE TUMBLE @605: the music stops dead on the dominoes")
    for k, (m, dt, d_, fl) in enumerate([(74, 0.0, 0.2, 0.0), (72, 0.24, 0.2, 0.0), (69, 0.48, 0.5, 1.4)]):
        b.add("trumpet", trumpet(F(m), d_, 0.26, _r(), fall=fl), 20.55 + dt, 0.1)
    b.cue(20.55, "THE 'WAH' @617: a soft muted-trumpet 'wah-wah-waaah' (D C A, the last falling) after 'anyway,'")

    # 5 THE WELL 21.0 - 25.17: warm trophy stroll, the captain whistles
    groove(b, s(635) + 0.02, 24.2, ["Am7", "Dm7", "G7", "Cmaj7"], layers=("gtr", "bass", "rhodes", "brush", "mando"), vel=0.85)
    b.cue(s(635) + 0.02, "THE TROPHY @653: the warm lilt (Am7 Dm7 G7 Cmaj7) with brushes and mandolin")
    bucket_theme(b, s(677) + 0.05, 0.28, 0.25, 0.8)
    b.cue(s(677), "THE STROLL @677: the BUCKET theme (A C E | D C B A) on the mandolin, whistled-style, as the captain strolls off")
    pizz_run(b, 24.45, [64, 60, 57], 0.22, 0.26, 0.0)
    b.cue(24.45, "THE EMPTY WELL @729: three sad falling pizz notes (E C A)")
    groove(b, 24.3, 25.12, ["Am7"], layers=("rhodes", "bass"), vel=0.6)

    # 6 THE TOWER 25.17 - 29.07: golden hoist and tourists
    groove(b, s(755) + 0.02, s(872) - 0.1, ["Fmaj7", "Cmaj7", "Dm7", "G7"], layers=("gtr", "bass", "rhodes", "brush", "kick", "mando"), vel=0.9)
    b.cue(s(755) + 0.02, "THE TOWER @760: a golden lilt (Fmaj7 Cmaj7 Dm7 G7), upright bass + guitar + mandolin")
    pizz_run(b, s(765), [57, 60, 64, 67, 72], 0.2, 0.24, -0.1)
    b.cue(s(765), "THE HOIST @765: a rising pizz heave (A C E G C)")
    for k, m in enumerate([88, 91, 96]):
        b.add("celesta", I.celesta(F(m), 0.16, _r(), 1.4), s(785) + 0.12 * k, 0.3)
    b.cue(s(785), "THE HOOK @785-802: three celesta notes (E G C) as the bucket settles and glows")

    # 7 THE CASTLE + THE POET 29.07 - 34.33: a flag flip, a calendar whirl, the sly poet
    groove(b, 29.12, 31.55, ["Am7", "E7", "Am7", "Dm7"], layers=("gtr", "bass", "rhodes", "brush", "mando"), vel=0.85)
    b.cue(29.12, "THE CASTLE @874 (XF): Am7 E7 Am7 Dm7, a bit more serious")
    sparkle(b, s(895), [69, 72, 76, 81], 0.14, 0.3, 0.08)
    b.cue(s(895), "THE FLAG FLIP @895-929: four vibes notes (A C E A) as red turns blue-green")
    groove(b, 31.6, 33.1, [("Dm7", 2), ("G7", 2)], layers=("gtr", "bass", "rhodes"), vel=0.7)
    for k, m in enumerate([81, 84, 88, 93, 96, 100]):
        b.add("celesta", I.celesta(F(m), 0.13 + 0.01 * k, _r(), 0.8), s(953) + 0.09 * k, 0.3 - 0.1 * k)
    b.cue(s(953), "THE CALENDAR WHIRL @953-971: a celesta run climbing (A C E A C E)")
    cut(b, 33.16, 0.03)
    groove(b, 33.5, 34.28, [("Dm7", 2), ("G7", 2)], layers=("gtr", "bass", "rhodes"), vel=0.7)
    for bar in range(2):
        for k, m in enumerate([50, 53, 57]):
            b.add("pizz", I.pizz(F(m), 0.3, _r(), 0.4), 33.45 + bar * 0.8 + k * 0.27, 0.0)
    b.cue(33.16, "THE POET @997: a sly pizz walk (D F A) under the quill; 'a poet' hangs in a half-bar of silence")
    for k, m in enumerate([88, 93]):
        b.add("celesta", I.celesta(F(m), 0.22, _r(), 1.2), s(1010) + 0.1 * k, 0.2)
    b.cue(s(1010), "THE LIGHTBULB @1010: a celesta 'ba-ding' (E6 A6)")

    # 8 THE PAGE 34.33 - 39.0: warm and growing, the stuck stamp stops it
    groove(b, 34.40, 38.32, ["Fmaj7", "Cmaj7", "Dm7", "G7"], layers=("gtr", "bass", "rhodes", "brush", "kick", "mando"), vel=0.95)
    b.cue(34.40, "THE PAGE @1032: the warm lilt (Fmaj7 Cmaj7 Dm7 G7), growing")
    sparkle(b, s(1064), [72, 76, 79, 84, 88, 91], 0.15, 0.3, 0.1)
    b.cue(s(1064), "PAGE GLOW @1064: a vibes arpeggio rises (C E G C E G) as the tiny bucket pops out")
    b.add("celesta", I.celesta(F(96), 0.22, _r(), 1.4), s(1083) + 0.02, 0.2)
    b.cue(s(1083), "THE HUGE BUCKET @1083: a celesta 'ting' (C7)")
    cut(b, 38.32, 0.03)
    b.cue(38.32, "THE STAMP @1150: the music stops dead for the sticker")
    chord_hit(b, 38.78, "Cmaj9", 0.30, 0.05, dur=1.6)
    b.cue(38.78, "after 'stuck.': a warm Cmaj9 shrug-chord")

    # 9 THE OPERA 39.0 - 41.17: the curtain, a hush; a pad under the aria; the applause lifts it
    groove(b, 39.1, 41.1, [("Dm7", 2), ("Am7", 2)], layers=("gtr", "bass", "rhodes", "mando"), vel=0.6)
    pad_swell(b, 39.5, [57, 62, 65, 69], 1.6, 0.16)
    b.cue(39.1, "THE OPERA @1170: a hushed lilt (Dm7 Am7) with a soft pad under the aria")
    b.add("celesta", I.celesta(F(93), 0.2, _r(), 1.2), s(1205), 0.3)
    b.add("celesta", I.celesta(F(96), 0.18, _r(), 1.2), s(1205) + 0.12, 0.1)
    b.cue(s(1205), "THE NOTES FLOAT @1205: two celesta notes (A6 C7)")
    cut(b, 41.12, 0.04)

    # 10 THE DUSK 41.17 - 48: slow, wide and warm; thins as the soldiers fade; the glint; the wink and the warm resolve
    groove(b, 41.25, 43.7, ["Fmaj9", "Cmaj7", "Dm7", "E7"], layers=("gtr", "bass", "rhodes", "mando"), vel=0.8)
    b.cue(41.25, "THE DUSK @1235 (XF): a wide slow lilt (Fmaj9 Cmaj7 Dm7 E7), guitar / bass / Rhodes / mandolin, no drums")
    groove(b, 43.7, 46.6, ["Am9", "Fmaj9"], layers=("gtr", "rhodes", "bass"), vel=0.6)
    pad_swell(b, 43.8, [57, 60, 64, 67], 2.4, 0.16)
    b.cue(43.7, "THE FADE @1310-1344: the band thins to Am9 / Fmaj9 with a pad as the soldiers shrink away")
    for k, m in enumerate([96, 100, 103]):
        b.add("vibes", I.vibes(F(m), 0.16, _r(), dur=1.6, trem_depth=0.1), s(1370) + 0.07 * k, 0.25)
    b.cue(s(1370), "THE GLINT @1370: three high vibes notes (C7 E7 G7)")
    tw = fr(1400)
    cut(b, 46.62, 0.03)
    chord_hit(b, tw, "Amaj9", 0.28, 0.04, dur=2.6)
    b.add("bass", lp(I.pluck(F(33), 0.6, _r(), dur=1.8, bright=0.05, pos=0.35), 900, 2), tw, 0.0)
    for k, m in enumerate([93, 100]):
        b.add("celesta", I.celesta(F(m), 0.26, _r(), 1.8), tw + 0.12 + 0.09 * k, 0.15)
    b.cue(tw, "THE WINK @1400: a warm Amaj9 resolve (rolled guitar, Rhodes, low A) with a celesta 'ting' (A6 E7)")
    end = np.ones(N)
    a = ns(47.0)
    end[a:] = np.linspace(1, 0, N - a) ** 1.5
    for k in b.tr:
        b.tr[k] *= end[None, :]
    return b


TARGET = {"gtr": 0.0, "rhodes": -3.0, "bass": -2.0, "kick": -9.0, "brush": -14.0, "pizz": -4.0, "celesta": -7.0, "vibes": -8.0,
          "mando": -6.0, "shaker": -17.0, "trumpet": -6.0}
SEND = {"gtr": 0.12, "rhodes": 0.15, "bass": 0.05, "kick": 0.03, "brush": 0.1, "pizz": 0.15, "celesta": 0.3, "vibes": 0.25,
        "mando": 0.25, "shaker": 0.1, "trumpet": 0.25}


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
    ("hook", 0.0, fr(T.FLASH)), ("cities", fr(T.FLASH), fr(355)), ("march", fr(355), fr(500)), ("battle", fr(500), fr(630)),
    ("well", fr(630), fr(755)), ("tower", fr(755), fr(872)), ("castle", fr(872), fr(1030)), ("page", fr(1030), fr(1170)),
    ("opera", fr(1170), fr(1235)), ("dusk", fr(1235), T.DUR),
]

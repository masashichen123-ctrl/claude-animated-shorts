# Chill score for "The Great Stink" (London 1858) (same approved chill style as the earlier re-scores, new material, new key and
# feel). A laid-back, warm, sparse acoustic bed at 88 bpm with swung eighths and a light Victorian music-hall wink: fingerpicked
# nylon guitar, round upright bass (two-beat; walking for the rush and the sewer work), brushes + shaker + a soft kick (no snare
# cracks, no crashes), a soft honky-tonk upright piano (own additive model) for the lazy after-beats and little answers, a warm
# Rhodes for the ward, vibes + glockenspiel for the sparkle, a soft tuba "bwomp" for every whiff of the stink and a soft bassoon
# "wah" for the sour jokes; F major (tonic F6, F6/9 resolve). All composed here (no existing melodies).
# Comedy beats are soft: a tuba bwomp when the green cloud rolls in @68 and into the swell @426, a low piano "dun" for the despatch
# box @118, a reversed-vibes shimmer into the flash @131, a pizz chain for the bubbling cauldron, a glockenspiel "ta-da" for the
# curtains, a bassoon "wah" on the sniff-and-run, a slow bassoon orator's cadence + vibes for Disraeli's Stygian pool, a gentle
# Rhodes lullaby for the ward (no jokes), a lazy slump then a bouncy rush for the stampede, a stamp "dun" + glock cascade for the
# money, a bright till chord @1127 that sours into a bassoon "wah" on "Unluckily", a pizz tiptoe for the tunnel, a confident
# walking groove for Bazalgette, a spacious vibes tunnel, a countryside glock run and a warm F6/9 resolve with the "ting" on the wink.
import numpy as np
from dsp import SR, TAU, ns, tt, rng, pan, place, dbg, make_ir, convolve_st, integrated, lp, hp, fades
import instruments as I
import timeline as T

N = ns(T.DUR)
BPM = 88.0
B = 60.0 / BPM            # one beat = 0.682 s
SW = 2 / 3                # swung eighth
F = I.m2f
fr = T.fr

# chord: (bass root, piano comp voicing, guitar picking notes [thumb, thumb 2, finger, finger]) in F major
CH = {
    "F6": (41, [57, 60, 62, 65], [41, 48, 57, 62]),
    "D7": (38, [54, 57, 60, 62], [38, 45, 54, 60]),
    "G7": (43, [53, 55, 59, 62], [43, 50, 53, 59]),
    "C7": (36, [52, 55, 58, 62], [48, 55, 58, 64]),
    "Bb6": (46, [53, 55, 58, 62], [46, 53, 58, 62]),
    "Bdim7": (47, [53, 56, 59, 62], [47, 53, 56, 62]),
    "Dm7": (38, [53, 57, 60, 64], [38, 45, 53, 60]),
    "Gm7": (43, [53, 58, 62, 65], [43, 50, 58, 65]),
    "C9sus": (36, [53, 58, 62, 67], [48, 55, 58, 65]),
    "Am7": (45, [55, 57, 60, 64], [45, 52, 55, 60]),
    "F69": (41, [57, 62, 65, 67], [41, 48, 57, 67]),
    "Fmaj9": (41, [57, 60, 64, 67], [41, 48, 57, 64]),
    "Bbm7": (46, [56, 58, 61, 65], [46, 53, 56, 61]),
    "Cmaj7": (36, [55, 59, 62, 64], [48, 55, 59, 64]),
}
LAZY = ["F6", "Bb6", "F6", "C7"]
RAG = ["F6", "D7", "G7", "C7"]
WOOZY = ["Gm7", "C7", "F6", "Bdim7"]
SOLEMN = ["Dm7", "Gm7", "Bb6", "C9sus"]

ANSWER = [(0.0, 0.3, 77), (SW, 0.3, 74), (1.0, 0.9, 72)]            # F D C answer
LIFT = [(0, 0.3, 65), (0.5, 0.3, 69), (1.0, 0.5, 72)]               # F A C

R = rng(1858)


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
           half=False, walk=False):
    """lay the band from t0 to t1; chords = names (one bar of 4 beats each, looped) or (name, beats) pairs.
    piano comps soft chords on beats 2 and 4 (the ragtime after-beat, laid back); half = half-time feel (woozy);
    walk = upright walks quarter notes (the dogs)"""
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


def build():
    b = Band()
    s = lambda i: T.shot_t(i)[0]
    tf = fr(T.FLASH)

    # 1 HOOK 0 - 4.37: guitar + soft piano after-beats + bass, no drums; a tuba bwomp for the green cloud, a dun for the despatch box,
    # a reversed-vibes shimmer into the flash
    groove(b, 0.0, tf - 0.03, [("F6", 4), ("D7", 2), ("Bb6", 2)], layers=("gtr", "piano", "bass"), vel=0.72)
    line(b, 1.84, ANSWER, 0.3, beat=0.12)
    bwomp(b, 2.27, 34, 0.55, 0.4, 1.8, -0.1)
    bwomp(b, 3.32, 29, 0.5, 0.3, 1.0, 0.1)
    b.add("piano", piano(F(29), 0.4, _r(), 0.8, 6.0) + piano(F(41), 0.3, _r(), 0.8, 6.0), fr(T.GAVEL) + 0.01, 0.0)
    for m in [77, 81, 84, 89]:
        x = I.vibes(F(m), 0.22, _r(), dur=0.5, trem_depth=0.1)[::-1]
        b.add("vibes", fades(x, 0.15, 0.02), tf - len(x) / SR, 0.2)
    cut(b, tf, 0.04)
    b.cue(0.0, "HOOK: fingerpicked guitar + soft upright piano after-beats + upright bass (F6 - D7 - Bb6), no drums; the green cloud rolls in")
    b.cue(1.84, "a tiny 3-note piano answer (F D C) in the gap after '1858,' (1.80-2.15)")
    b.cue(2.27, "CLOUD @68: a soft tuba 'bwomp' (Bb1, sags) as the stink cloud rolls in; another low one (F1) as the pegs snap @99")
    b.cue(fr(T.GAVEL), "DESPATCH BOX @118: a low piano 'dun' (F1 + F2)")
    b.cue(tf, "FLASH @131: a soft reversed-vibes shimmer swells into the frame; the band stops on it")

    # 2 RIVER 4.37 - 9.33: a lazy, slightly sour riverside loop; a lift in the gap, a pizz bloop under the pipes
    groove(b, 4.46, s(3), ["F6", "Dm7", "Gm7", "C7"], layers=("gtr", "bass", "piano", "brush", "shaker"), vel=0.78, honky=9.0, wobble=4.0)
    line(b, 6.50, LIFT, 0.28, beat=0.12)
    for tm, m in ((fr(233), 53), (fr(257), 50)):
        b.add("pizz", I.pizz(F(m), 0.34, _r(), 0.4), tm + 0.02, -0.2)
    bwomp(b, 8.57, 29, 0.45, 0.34, 1.4)
    b.add("pizz", I.pizz(F(84), 0.26, _r(), 0.3), T.PEG_FISH + 0.02, 0.3)
    b.cue(4.46, "THE THAMES: a lazy riverside loop - guitar, bass, piano after-beats, brushes, shaker (F6 Dm7 Gm7 C7)")
    b.cue(6.50, "a rising 3-note lift (F A C) in the gap before 'Every' (6.47-6.78)")
    b.cue(fr(233), "PIPES @233 / 257: two low pizz 'bloops' (A2 D2... F3 / D3) and a tuba bwomp (F1) as the pipes empty; a tiny high pizz for the fish's peg @270")

    # 3 HEAT 9.33 - 12.27: half-time, woozy; a vibes shimmer rises with the sun; the cauldron burbles in pizz; a bwomp for the blorp
    groove(b, s(3), s(4) - 0.02, WOOZY, layers=("gtr", "bass", "piano", "shaker"), vel=0.7, honky=14.0, wobble=14.0, half=True)
    for k, m in enumerate([72, 76, 79, 84]):
        x = I.vibes(F(m), 0.2, _r(), dur=0.6, trem_depth=0.12)[::-1]
        b.add("vibes", fades(x, 0.2, 0.02), 9.40 + 0.15 * k + 0.12, 0.25)
    glock(b, T.THERMO_TING, [96, 101], 0.2, 0.09, 0.3)
    for tm, m in ((10.9, 50), (11.22, 53), (11.52, 48)):
        b.add("pizz", I.pizz(F(m), 0.3, _r(), 0.35), tm, 0.2)
    bwomp(b, 11.90, 36, 0.5, 0.4, 2.0, 0.1)
    b.cue(s(3), "THE HEAT WAVE: a half-time, woozy loop - guitar, bass, detuned piano, shaker (Gm7 C7 F6 Bdim7); a reversed-vibes rise with the sun @280")
    b.cue(T.THERMO_TING, "THERMOMETER @299: a tiny glockenspiel 'ting' (C7 F7?) in the gap after 'wave,' (10.41-10.66)")
    b.cue(10.9, "CAULDRON @326: three soft low pizz 'bloops' (D3 F3 C3) and a tuba bwomp (C2) for the ladle's blorp in the gap after 'cook.' (11.87-12.28)")

    # 4 BANK 12.27 - 16.7: stately Parliament loop; a tuba bwomp as the smell moves in; a bassoon 'wah-wah' after the MP runs
    groove(b, s(4) + 0.02, 15.70, [("F6", 2), ("C7", 2), ("F6", 2), ("Bb6", 2)], layers=("gtr", "bass", "piano", "brush"), vel=0.75)
    bwomp(b, 14.24, 31, 0.45, 0.5, 1.2)
    bwomp(b, 15.82, 34, 0.55, 0.45, 2.0)
    wah(b, 16.14, 60, 0.5, (0, -1, -3), 0.17, 0.16)
    b.cue(s(4), "PARLIAMENT'S RIVERBANK: a stately loop (F6 C7 F6 Bb6), guitar + bass + piano + brushes")
    b.cue(14.24, "SWELL @426: a long soft tuba bwomp (C2) as the stink swell drifts in; a bigger sagging one (Bb1) at 'moved in' @473")
    b.cue(16.14, "SNIFF @473: a soft bassoon 'wah-wah-waaah' (C4 B3 A3) in the gap after 'in.' (16.12-16.72)")

    # 5 CURTAINS 16.7 - 21.53: plucky; a glockenspiel 'ta-da' for the hanging; a bwomp when the hat lands
    groove(b, 16.76, T.TADA_T - 0.04, RAG, layers=("gtr", "bass", "piano", "brush", "shaker", "banjo"), vel=0.85, walk=True)
    glock(b, T.TADA_T, [89, 93, 96], 0.3, 0.075, 0.2)
    chord_hit(b, T.TADA_T - 0.01, "F69", 0.24, 0.025, dur=0.8, bass=False)
    groove(b, 20.04, T.HAT_LAND - 0.02, ["Bb6", "F6"], layers=("gtr", "bass", "piano"), vel=0.7)
    bwomp(b, T.HAT_LAND + 0.02, 38, 0.5, 0.36, 1.8)
    groove(b, 21.46, s(6), ["Gm7", "C7"], layers=("gtr", "bass", "piano"), vel=0.65, half=True)
    b.cue(16.76, "THE CURTAINS: a plucky walk with a light banjo (F6 D7 G7 C7)")
    b.cue(T.TADA_T, "TA-DA @563-577: a 3-note glockenspiel 'ta-da' (F6 A6 C7) + F6/9 in the gap after 'block it.' (19.69-19.99)")
    b.cue(T.HAT_LAND, "HAT @612: a tuba bwomp (D2) as the top hat lands in the gap after 'much.' (21.04-21.45)")

    # 6 DISRAELI 21.53 - 25.83: dramatic orator's cadence: low piano + bass, a slow bassoon phrase under Disraeli, vibes for the Styx
    groove(b, s(6) + 0.02, T.CLINK_T - 0.05, ["Dm7", "Gm7", "Dm7", "A7" if False else "C7"], layers=("gtr", "bass", "piano"), vel=0.62, half=True, honky=10.0)
    for tm, m, d in ((21.62, 50, 0.4), (22.14, 53, 0.4), (22.55, 57, 1.05)):
        b.add("reed", I.reed(F(m), d, 0.5, _r(), 0.1), tm, -0.15)
    vib_chord(b, 23.93, [57, 60, 64], 0.2, 1.7, 0.15)
    glock(b, T.CLINK_T, [93], 0.2, 0.0, 0.4)
    for tm, m in ((24.85, 84), (25.0, 88), (25.12, 86), (25.24, 91)):
        b.add("pizz", I.pizz(F(m), 0.2, _r(), 0.2), tm, 0.3)
    bwomp(b, T.GASP_T, 38, 0.5, 0.5, 2.0)
    b.cue(s(6), "DISRAELI: a dramatic half-time loop (Dm7 Gm7 Dm7 C7), a slow bassoon orator's cadence (D3 F3 A3 held) under his speech")
    b.cue(23.14, "STYX @694: a dark vibes chord (A3 C4 E4) swells in the gap after 'pool,' as the underworld opens (not on 'Stygian'); one glockenspiel 'ting' on the lantern in the gap after 'pool,'")
    b.cue(24.85, "MONSTERS @743: four tiny high pizz 'eeps' (C6 E6 D6 G6)")
    b.cue(T.GASP_T, "GASP: a tuba bwomp (D2) as the MPs gasp in the gap after 'horrors.' (26.07-26.48)")

    # 7 WARD 25.83 - 30.5: gentle, no jokes: a warm Rhodes lullaby with a slow guitar arpeggio and a soft low bass
    groove(b, 26.55, T.TUT_T - 0.02, SOLEMN, layers=("gtr", "bass"), vel=0.45, half=True)
    for i, nm in enumerate(["Dm7", "Gm7", "Bb6", "C9sus", "Dm7"]):
        rh(b, 26.62 + i * 2.73, nm, 2.4, 0.26)
    b.add("vibes", I.vibes(F(81), 0.14, _r(), dur=1.4, trem_depth=0.15), 27.6, 0.2)
    chord_hit(b, T.TUT_T + 0.02, "F6", 0.2, 0.05, dur=1.0, bass=False)
    b.cue(s(7), "THE WARD: no jokes - a warm Rhodes lullaby over a slow guitar arpeggio + low bass (Dm7 Gm7 Bb6 C9sus), no drums")
    b.cue(T.TUT_T, "a soft F6 in the gap after 'Londoners.' (30.14-30.44)")

    # 8 RUSH 30.5 - 37.03: a lazy slump, a bouncy stampede, the bill passes: a stamp dun, a glock cascade
    groove(b, 30.52, 31.72, ["F6"], layers=("gtr", "bass", "piano"), vel=0.5, half=True)
    b.add("pizz", I.pizz(F(65), 0.2, _r(), 0.3), 30.55, 0.1)
    groove(b, 31.78, T.STAMPEDE_TAIL + 0.02, RAG, layers=("gtr", "bass", "piano", "brush", "shaker", "kick"), vel=1.0, walk=True)
    groove(b, 33.14, 36.56, RAG, layers=("gtr", "bass", "piano", "brush", "shaker", "banjo", "kick"), vel=0.9, walk=True)
    b.add("piano", piano(F(29), 0.42, _r(), 0.7, 6.0) + piano(F(41), 0.3, _r(), 0.7, 6.0), fr(T.STAMP) + 0.01, 0.0)
    for k, m in enumerate([84, 88, 91, 96]):
        b.add("glock", I.glock(F(m), 0.18, _r(), 1.2), T.CHINKS_T + 0.05 + k * 0.11, 0.3)
    chord_hit(b, T.CHINKS_T + 0.02, "F69", 0.3, 0.04, dur=1.4)
    b.cue(30.52, "NOBODY RUSHED @915: a slow lazy slump (F6, half-time guitar + bass + piano)")
    b.cue(31.78, "STAMPEDE @954: the groove bounces up - walking bass, soft kick, brushes, shaker (F6 D7 G7 C7); a banjo plink from 'within weeks'")
    b.cue(fr(T.STAMP), "STAMP @1023: a low piano 'dun' (F1 + F2); COINS: a four-note glockenspiel cascade (C6 E6 G6 C7) in the gap after 'river.' with the chinks")
    b.cue(T.CHINKS_T, "a warm F6/9 in the gap after 'river.' (36.58-37.01)")

    # 9 TREASURY 37.03 - 42.63: bright and cheerful; the 'ka-ching' chord; sours on 'Unluckily'; a pizz tiptoe; a bwomp for the gulp
    groove(b, s(9) + 0.02, T.KACHING_T - 0.02, [("F6", 4), ("Bb6", 4), ("F6", 4), ("C7", 4)], layers=("gtr", "bass", "piano", "brush", "shaker"), vel=0.95)
    chord_hit(b, T.KACHING_T + 0.0, "F69", 0.32, 0.03, dur=0.9)
    glock(b, T.KACHING_T + 0.03, [96, 100], 0.2, 0.1, 0.3)
    wah(b, 39.04, 53, 0.45, (0, -1, -2), 0.1, 0.1)
    groove(b, 39.80, T.GULP_T - 0.04, [("Dm7", 4), ("Gm7", 4)], layers=("gtr", "bass"), vel=0.5, half=True)
    for k, m in enumerate((60, 63, 62, 65, 64, 67)):
        b.add("pizz", I.pizz(F(m), 0.22, _r(), 0.25), 40.0 + 0.36 * k, 0.15 - 0.06 * k)
    bwomp(b, T.GULP_T + 0.03, 36, 0.5, 0.5, 2.0)
    b.cue(s(9), "LUCKILY: bright and cheerful - guitar, bass, piano, brushes, shaker (F6 Bb6 F6 C7)")
    b.cue(T.KACHING_T, "KA-CHING @1127: an F6/9 chord with two glockenspiel 'ting's (C7 E7) on the till bell in the gap after 'money.' (38.95-39.29)")
    b.cue(39.04, "UNLUCKILY: the band stops; a small bassoon 'wah-wah-waaah' (F3 E3 D3 slide)")
    b.cue(40.0, "THE TUNNEL: a half-time pizz tiptoe over a thin Dm7 / Gm7 guitar + bass; a tuba bwomp for the worker's gulp in the gap after 'city.' (42.14-42.71)")

    # 10 BAZALGETTE 42.63 - 51.0: a confident walking groove; a spacious vibes tunnel; the engine; a countryside glock run
    groove(b, 42.76, fr(T.TUNNEL) - 0.03, [("F6", 4), ("Bb6", 4), ("F6", 4), ("C7", 4)], layers=("gtr", "bass", "piano", "brush", "shaker", "kick"), vel=0.92, walk=True)
    chord_hit(b, 45.80, "Bb6", 0.2, 0.03, dur=0.9, bass=False)
    groove(b, fr(T.TUNNEL), 48.80, [("F6", 4), ("Dm7", 4), ("Gm7", 4), ("C7", 4)], layers=("gtr", "bass"), vel=0.55, half=True, honky=5.0)
    for i, nm in enumerate(["F6", "Dm7", "Gm7", "C7"]):
        root, pv, gt = CH[nm]
        vib_chord(b, fr(T.TUNNEL) + 0.1 + i * 2.73, pv[:3], 0.16, 2.6, 0.15 * (-1) ** i, 0.02)
    groove(b, 48.87, 50.18, [("F6", 4), ("C7", 4)], layers=("gtr", "bass", "piano", "brush", "shaker", "kick"), vel=0.95, walk=True)
    chord_hit(b, 50.30, "F69", 0.3, 0.04, dur=1.6)
    glock(b, 50.32, [84, 88, 91, 96], 0.2, 0.09, 0.3)
    b.cue(42.76, "BAZALGETTE @1284: a confident walking groove, soft kick + brushes (F6 Bb6 F6 C7), in step with his footsteps")
    b.cue(fr(T.TUNNEL), "THE GREAT SEWER @1375: spacious - half-time guitar + bass with sustained vibes chords ringing in the cathedral (F6 Dm7 Gm7 C7)")
    b.cue(48.87, "THE PUMPING STATION @1466: the groove returns, driving but soft (F6 C7)")
    b.cue(50.30, "THE EDGE OF LONDON @1487-1499: an F6/9 with a rising glockenspiel run (F6 A6 C7 F7) in the gap after 'London.' (50.25-50.87)")

    # 11 CLEAN RIVER 51.0 - 55: warm and fresh; the resolve with the 'ting' on the wink
    groove(b, 51.05, T.WINK_T - 0.04, [("F6", 4), ("Bb6", 4), ("F6", 4), ("C9sus", 4)], layers=("gtr", "bass", "piano", "brush", "shaker"), vel=0.78)
    sparkle(b, 52.82, [84, 88], 0.12, 0.3, 0.1, inst="vibes")
    chord_hit(b, T.WINK_T - 0.02, "F69", 0.32, 0.045, dur=1.8)
    b.add("pizz", I.pizz(F(88), 0.3, _r(), 0.4), T.WINK_T + 0.0, 0.25)
    glock(b, T.WINK_T + 0.02, [96, 100], 0.22, 0.12, 0.3)
    b.cue(51.05, "THE CLEAN THAMES (XF @1530): warm and fresh - guitar, bass, piano, brushes, shaker (F6 Bb6 F6 C9sus), major and light")
    b.cue(T.WINK_T - 0.02, "WINK @1610: a warm F6/9 (rolled guitar, piano, low F) with a pizz 'ting' (A6) + glockenspiel (C7 E7), in the gap after 'could.' (54.03)")
    end = np.ones(N)
    a = ns(54.35)
    end[a:] = np.linspace(1, 0, N - a) ** 1.3
    for k in b.tr:
        b.tr[k] *= end[None, :]
    return b


TARGET = {"gtr": 0.0, "piano": -3.0, "lead": -4.0, "bass": -2.0, "kick": -9.0, "brush": -14.0, "shaker": -16.0, "pizz": -5.0,
          "celesta": -8.0, "vibes": -8.0, "banjo": -9.0, "tuba": -6.0, "reed": -7.0, "rhodes": -5.0, "glock": -9.0}
SEND = {"gtr": 0.12, "piano": 0.18, "lead": 0.2, "bass": 0.05, "kick": 0.03, "brush": 0.1, "shaker": 0.1, "pizz": 0.15,
        "celesta": 0.3, "vibes": 0.28, "banjo": 0.15, "tuba": 0.08, "reed": 0.12, "rhodes": 0.22, "glock": 0.3}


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
    ("hook", 0.0, fr(131)), ("river", fr(131), fr(280)), ("heat", fr(280), fr(368)), ("bank", fr(368), fr(501)),
    ("curtains", fr(501), fr(646)), ("dis", fr(646), fr(775)), ("ward", fr(775), fr(915)), ("rush", fr(915), fr(1111)),
    ("treasury", fr(1111), fr(1279)), ("baz", fr(1279), fr(1530)), ("clean", fr(1530), T.WINK_T - 0.1), ("end", T.WINK_T - 0.1, T.DUR),
]

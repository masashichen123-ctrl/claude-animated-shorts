# sound of the full Short (1366 frames): the coin mixer (voice always on top, ducking, limiter, effects) with this Short's voice, its own sleepy swing in G minor (low clarinet, plucked strings, soft marimba) and its own cues.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
ST = [(f, 'snowstep', -17., (-.15, .15)[n % 2]) for n, f in enumerate(range(142, 186, 9))] + [(f, 'snowstep', -17., .1) for f in (226, 234)]
TT = [(f, 'toe', -13., .5 - .13 * n) for n, f in enumerate(range(1225, 1281, 8))]
FL = [(1345 + int(1.35 * n), 'softbump', -10. - .4 * n, -.4 + .12 * n) for n in range(0, 7, 2)]
S = S[:i] + """FRAMES = 1366
CUES = [
    (4, 'snore', -14., .2), (38, 'creakr', -14., -.1), (59, 'boop', -16., 0.), (82, 'nope', -14., 0.), (103, 'ropeb', -10., 0.), (112, 'whoosh_in', -15., .3),
    (133, 'soft_ding', -20., -.2), (158, 'shiver', -15., 0.), (194, 'cloth2', -8., 0.), (201, 'moth', -17., .2), (229, 'sparkle', -15., .3), (258, 'whoosh_in', -17., 0.),
    (273, 'coin_in', -11., 0.), (286, 'boing', -17., 0.), (296, 'boop', -16., 0.), (310, 'yawn', -15., 0.), (332, 'swish', -14., .2), (334, 'softbump', -8., 0.), (343, 'floaty', -17., 0.), (350, 'swish', -13., .3), (354, 'hey2', -14., .3), (361, 'boing', -13., 0.),
    (378, 'steps', -17., -.1), (388, 'steps', -18., .1), (394, 'coins', -14., .2), (424, 'tada', -13., 0.), (437, 'hops', -16., -.1), (458, 'whoosh_in', -18., 0.), (485, 'uh_oh', -8., 0.), (498, 'steps', -18., .1), (506, 'coin_in', -13., 0.), (520, 'tiny_ting', -14., 0.), (523, 'tiny_ting', -14., .1), (527, 'whoosh_in', -17., .2),
    (552, 'softbump', -10., 0.), (575, 'boop', -18., .2), (588, 'giggle', -20., .2), (613, 'heave', -14., -.5), (621, 'ropeb', -9., -.4), (631, 'creakr', -13., -.2), (642, 'rope_yank', -7., -.1), (668, 'boop', -17., 0.),
    (689, 'swish', -15., 0.), (703, 'softbump', -9., 0.), (725, 'creakr', -11., .1), (751, 'creakr', -15., -.1), (777, 'peg_', -9., -.3), (781, 'peg_', -10., .3), (784, 'cloth2', -14., 0.), (796, 'drip', -16., .1), (802, 'swish', -15., .2),
    (825, 'snore', -6., .3), (843, 'snore2', -13., .3), (876, 'droop', -10., -.2), (891, 'drip', -7., -.1), (901, 'splatlet', -13., 0.), (916, 'floaty', -16., 0.),
    (934, 'boop', -18., 0.), (950, 'snore2', -17., .2), (973, 'coo', -17., .1), (984, 'nope', -14., 0.), (995, 'squeak', -16., 0.), (1001, 'nope', -15., 0.), (1018, 'nope', -16., 0.), (1040, 'whoosh_in', -18., 0.),
    (1056, 'drip', -13., .1), (1064, 'swish', -18., 0.), (1077, 'giggle', -20., 0.), (1080, 'scratch', -15., 0.), (1090, 'scratch', -15., 0.), (1103, 'page', -13., 0.), (1121, 'whoosh_in', -18., 0.),
    (1135, 'tick_', -8., .1), (1147, 'tick_', -9., .1), (1158, 'creak', -11., .3), (1172, 'steps', -13., .3), (1211, 'tada', -14., .1), (1282, 'boop', -15., -.1), (1287, 'giggle', -21., -.1), (1298, 'tiptoe', -16., -.3), (1311, 'shing', -8., -.3), (1325, 'shing', -13., -.3), (1335, 'snipp', -3., -.3),
    (1337, 'rope_yank', -11., -.1), (1339, 'fallw', -15., .1), (1349, 'flump', -3., 0.), (1353, 'patter', -14., .2), (1358, 'tiny_ting', -11., 0.), (1360, 'tiny_ting', -13., .1)] + """ + repr(ST + TT + FL) + """
CUES.sort(key=lambda c: c[0])
MUSIC_DIPS = [(120, 132, -3.), (244, 270, -6.), (160, 176, -3.), (483, 496, -6.), (640, 652, -4.), (822, 852, -5.), (872, 906, -5.), (916, 942, -4.), (984, 1050, -4.), (1300, 1334, -5.), (1334, 1349, -14.)]""" + S[k2:]
a = S.index("SECTIONS = ["); S = S[:a] + "SECTIONS = []" + S[S.index("\n]\n", a) + 2:]
S = S.replace("def music():", '''BAR = 1350 / 24
CH = dict(Gm=(43, [58, 62, 67]), Cm=(36, [60, 63, 67]), D7=(38, [57, 60, 66]), Eb=(39, [58, 63, 67]), Bb=(46, [58, 62, 65]), F7=(41, [57, 63, 65]), Am5=(45, [60, 63, 67]))
# one chord a bar, four slow beats; eight swung eighths of tune a bar, 0 = the note before goes on, -1 = silence
SONG = [
    ('clar', 0, "Gm D7", [(67, 0, 0, 70, 69, 0, 67, 0), (66, 0, 69, 0, 62, 0, -1, -1)]),
    ('mar', 2, "Gm Cm D7", [(74, -1, 70, -1, 67, 0, -1, -1), (75, -1, 72, -1, 67, 0, 70, 0), (69, 0, 66, 0, 74, 0, 0, 0)]),
    ('pizz', 5, "Bb F7 Bb Eb D7", [(70, 74, 77, -1, 74, -1, 70, -1), (69, 72, 75, -1, 72, -1, 69, -1), (74, 0, 77, 0, 82, 0, 81, 79), (79, 0, 75, 0, 70, 0, 67, 0), (66, -1, 69, -1, 72, 0, -1, -1)]),
    ('clar', 10, "Gm Cm Gm D7", [(62, 0, 67, 0, 70, 0, 69, 67), (72, 0, 0, 70, 67, 0, 63, 0), (70, 0, 69, 70, 67, 0, 62, 0), (66, 0, 69, 0, 72, 0, 69, 0)]),
    ('mar', 14, "Eb Cm D7", [(79, 0, 75, 0, 70, 0, 75, 0), (75, 0, 72, 0, 67, 0, 72, 0), (74, 0, 69, 0, 66, 0, -1, -1)]),
    ('mar', 17, "Bb Am5", [(74, 0, 0, 0, 70, 0, 77, 0), (75, 0, 72, 0, 69, 0, 67, 0)]),
    ('clar', 19, "D7", [(66, 0, 69, 72, 74, 0, 72, 69)]),
    ('pizz', 20, "Gm Cm Gm D7", [(67, -1, 70, -1, 69, -1, 67, -1), (72, -1, 75, -1, 74, -1, 72, -1), (70, -1, 74, -1, 73, -1, 74, -1), (78, 0, -1, -1, -1, -1, -1, -1)]),
]
def music():
    r = rng(1933); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 8
    at = lambda q: (q // 2) * 2 * e + (q % 2) * 1.30 * e                       # swing
    for lead, b0, cs, tune in SONG:
        for k, c in enumerate(cs.split()):
            t = T((b0 + k) * BAR); root, tri = CH[c]; low = root + 12 if root < 40 else root; w = (low, low + 7 if low < 45 else low - 5, low + 12 if low < 42 else low, low - 1 if low > 41 else low + 2)
            for b in range(4):
                P(pluck(m2f(w[b]), (.46, .34, .40, .32)[b], r, .34, .3), t + 2 * b * e)                                   # walking bass
                if b % 2:
                    P(tap(.06, r), t + 2 * b * e, .3); P(tap(.03, r), t + 2 * b * e + 1.3 * e, .3)
                    for j, nn in enumerate(tri): P(pluck(m2f(nn), .15, r, .16, .4), t + 2 * b * e + .006 * j, -.32 + .14 * j)
            for q, nn in enumerate(tune[k]):
                if nn <= 0: continue
                n_ = q + 1
                while n_ < 8 and tune[k][n_] == 0: n_ += 1
                d = at(n_) - at(q) if n_ < 8 else 8 * e - at(q); s = t + at(q)
                if lead == 'clar': P(clarinet(nn, min(d * .86, .75), .085, r), s, .16)
                elif lead == 'mar': P(marimba(nn, .30, r), s, .2); P(soft(modal(.6, [(m2f(nn), 1, .20)], r), .004) * .09, s, .2)
                else: P(pluck(m2f(nn), .34, r, .16, .5), s, .18); P(marimba(nn - 12, .10, r), s, .1)
    for j, nn in enumerate((43, 50, 58, 62, 67)): P(pluck(m2f(nn), .26 if j else .42, r, .3, .45), T(1350) + .007 * j, -.3 + .15 * j)
    return m
def music_old():''')
S = S.replace("# ------------------------------------------------------------------ assembly", """# ---- this Short's own sounds
def snore(r): return add((0, 1, lp(throat(.34, lambda u: 74 + 26 * u, 430, r) * (1 + .6 * np.sin(TAU * 27 * np.arange(ns(.34)) / SR)), 1400)), (.40, .45, bp(sweep(.30, 900, 500, r, 1.2, .3), 300, 1800)))
def snore2(r): return add((0, .8, lp(throat(.26, lambda u: 88 + 20 * u, 480, r) * (1 + .6 * np.sin(TAU * 25 * np.arange(ns(.26)) / SR)), 1400)), (.28, .5, throat(.18, lambda u: 620 - 160 * u, 900, r)))
def yawn(r): return lp(throat(.62, lambda u: 210 + 130 * np.sin(np.pi * u ** .6) - 60 * u, 760, r), 2000)
def creakr(r): return add((0, .8, bp(np.sign(np.sin(phase(30 + 22 * np.linspace(0, 1, ns(.26))))) * r.uniform(.8, 1, ns(.26)), 300, 1300) * swell(.26, .5)), (.30, .5, bp(np.sign(np.sin(phase(44 - 14 * np.linspace(0, 1, ns(.16))))) * r.uniform(.8, 1, ns(.16)), 300, 1200) * swell(.16, .5)))
def ropeb(r): return add((0, 1, lp(rubber(.13, 170, 230), 1400)), (.05, .8, body(.14, 170, 105, .03, r, .5)))
def shiver(r): return add(*[(.052 * i, .75 + .25 * (i % 2), wood(1250 + 160 * (i % 3), r, .035)) for i in range(11)])
def cloth2(r): return add((0, 1, bp(sweep(.13, 600, 1900, r, .9, .4), 350, 3000)), (.10, .8, bub(330, .09, 1.2)))
def moth(r): return add(*[(.055 * i, .8, bp(r.standard_normal(ns(.03)), 700, 2600) * swell(.03, .3)) for i in range(12)])
def snowstep(r): return add((0, 1, bp(r.standard_normal(ns(.11)), 500, 2200) * swell(.11, .25)), (0, .5, body(.08, 150, 100, .015, r, .6)))
def toe(r): return pluck(m2f((55, 58, 62)[int(r.integers(3))]), .8, r, .14, .5)
def peg_(r): return add((0, 1, wood(1350, r, .05)), (.045, .8, wood(980, r, .05)), (.05, .4, bub(420, .07, .8)))
def droop(r): n = ns(.55); u = np.linspace(0, 1, n); return lp(np.sin(phase(330 + 420 * u ** 2)), 2000) * swell(.55, .6)
def splatlet(r): return add((0, 1, bub(420, .09, -.5)), (0, .6, snap(500, 2400, .009, r)), (.05, .5, bub(300, .08, 1.0)))
def floaty(r): return add(*[(.10 * i, .8 - .1 * i, marimba(n, 1, r)) for i, n in enumerate((82, 79, 74, 70))])
def shing(r): return add((0, .5, bp(sweep(.20, 1400, 3200, r, 1.4, .8), 900, 5200)), (.13, .8, iron(1720, .09, .42, r)), (.13, .35, iron(2310, .06, .3, r)))
def snipp(r): return add((0, .8, iron(2100, .014, .1, r)), (0, .7, snap(1000, 5000, .008, r)), (.05, 1, iron(1650, .02, .14, r)), (.05, .8, body(.10, 260, 150, .02, r, .8)))
def coo(r): return lp(add((0, .8, throat(.12, lambda u: 330 + 40 * np.sin(np.pi * u), 520, r)), (.14, 1, throat(.20, lambda u: 390 - 70 * u + 14 * np.sin(TAU * 5 * u), 560, r))), 1500)
# ------------------------------------------------------------------ assembly""")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../ropebed/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = float(os.environ.get('VG', 5.5))").replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

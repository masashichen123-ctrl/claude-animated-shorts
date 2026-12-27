# sound of the full Short (1497 frames): the coin mixer (voice always on top, ducking, limiter, effects) with this Short's voice, its own waltz in E flat (Vienna on plucked strings, Paris on a small accordion) and its own cues.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
CL = [(f, 'clop', -17., .1) for f in range(252, 350, 13)] + [(f, 'heeltap', -20., -.1) for f in (1164, 1171, 1178)]
SH = [(f, 'papr', -20. + .4 * n, (-.25, .25)[n % 2]) for n, f in enumerate(range(1196, 1240, 9))]
CR = [(f, 'crumbs', -17. - n, p) for n, (f, p) in enumerate(((1376, -.2), (1386, .2), (1396, 0.)))]
S = S[:i] + """FRAMES = 1497
CUES = [
    (1, 'sparkle', -17., 0.), (25, 'nope', -14., 0.), (40, 'cork', -7., 0.), (45, 'spinoff', -14., .2), (58, 'uh_oh', -18., 0.), (72, 'whoosh_in', -14., 0.), (87, 'hatland', -8., 0.), (91, 'jodel', -14., 0.), (108, 'whoosh_in', -14., 0.),
    (138, 'bread_pat', -17., -.1), (149, 'bread_pat', -18., -.1), (160, 'bread_pat', -17., -.1), (171, 'boop', -18., .2), (190, 'bendd', -11., -.1), (204, 'tiny_ting', -14., .2), (208, 'sparkle', -17., .2), (221, 'thunk', -19., -.1), (226, 'patter', -12., 0.), (243, 'whoosh_in', -18., 0.),
    (270, 'neigh', -15., .3), (334, 'hey2', -18., 0.), (356, 'neigh2', -15., .3), (380, 'swish', -14., -.1), (388, 'shing', -10., -.2), (397, 'swish', -17., -.1), (403, 'swish', -15., -.2), (412, 'bigpop', -4., 0.), (416, 'flump', -12., 0.), (424, 'sneeze', -9., 0.),
    (440, 'snipp', -9., -.1), (449, 'claps', -19., .2), (452, 'curtain', -14., -.1), (456, 'lamp_on', -17., -.2), (464, 'shopbell', -15., .3), (493, 'steps', -17., -.3), (512, 'aah', -13., -.2), (515, 'dash', -16., -.2), (526, 'claps', -19., -.2), (548, 'whoosh_in', -17., 0.), (558, 'patter', -19., 0.), (580, 'sparkle', -12., .1), (612, 'pop_in', -17., .2), (619, 'crunch', -13., -.2), (622, 'crunch', -14., .2), (633, 'whoosh_in', -18., .1),
    (641, 'scope', -15., -.2), (668, 'giggle', -18., 0.), (692, 'scratch', -15., 0.), (706, 'scratch', -17., 0.), (717, 'swish', -14., .1), (720, 'gotcha', -8., 0.), (740, 'shopbell', -14., -.4), (746, 'shopbell', -15., 0.), (752, 'shopbell', -16., .4), (760, 'steps', -19., .3), (764, 'floaty', -17., .2), (796, 'giggle', -16., .2), (811, 'pop_in', -18., .1), (829, 'tada', -13., 0.), (837, 'whoosh_in', -17., .1),
    (857, 'bread_pat', -18., .1), (870, 'bread_pat', -18., .1), (879, 'bread_pat', -18., .1), (894, 'heave', -17., 0.), (906, 'flump', -8., 0.), (914, 'boing', -13., .2), (930, 'squelch', -6., 0.), (952, 'swish', -17., .2), (961, 'dull', -12., .1), (965, 'swish', -17., -.2), (972, 'dull', -13., -.1), (976, 'rollc', -18., 0.), (990, 'squelch', -6., 0.), (1001, 'swish', -15., .2), (1008, 'dull', -12., .1), (1016, 'slam', -7., 0.), (1026, 'whoosh_in', -16., .2), (1031, 'rattle', -16., .1),
    (1042, 'bigpop', -3., 0.), (1047, 'rise', -15., 0.), (1057, 'tada', -14., 0.), (1071, 'fanout', -10., 0.), (1094, 'crunch', -9., 0.), (1102, 'whoosh_in', -18., 0.), (1112, 'crunch', -4., 0.), (1115, 'crumbs', -10., 0.), (1123, 'chomp', -18., 0.), (1134, 'crumbs', -14., 0.), (1146, 'uh_oh', -13., 0.), (1151, 'flutter', -13., .3),
    (1187, 'thunk', -15., -.2), (1212, 'page', -11., -.1), (1243, 'coins', -13., -.2), (1250, 'coins', -12., .2), (1257, 'tada', -13., 0.), (1261, 'coins', -12., 0.), (1268, 'coins', -16., 0.), (1274, 'coin_in', -13., 0.),
    (1288, 'floaty', -17., -.2), (1302, 'hatland', -8., -.2), (1306, 'jodel', -15., -.2), (1318, 'boing', -17., .3), (1345, 'crunch', -3., .2), (1349, 'crumbs', -13., .2), (1363, 'whoosh_in', -18., 0.), (1383, 'coo', -14., -.2), (1391, 'coo', -16., .2), (1404, 'coo2', -12., 0.), (1412, 'flutter', -13., 0.), (1420, 'flutter', -12., 0.),
    (1428, 'flutter', -14., .2), (1436, 'flutter', -18., .3), (1457, 'hey2', -20., -.2), (1478, 'tiny_ting', -17., 0.), (1486, 'hops', -18., 0.)] + """ + repr(CL + SH + CR) + """
CUES.sort(key=lambda c: c[0])
MUSIC_DIPS = [(38, 48, -5.), (410, 426, -8.), (440, 446, -4.), (716, 732, -5.), (1032, 1046, -12.), (1110, 1120, -6.), (1254, 1262, -3.), (1343, 1352, -8.), (1374, 1408, -5.), (1452, 1482, -5.)]""" + S[k2:]
a = S.index("SECTIONS = ["); S = S[:a] + "SECTIONS = []" + S[S.index("\n]\n", a) + 2:]
S = S.replace("def music():", '''BAR = 1467 / 45
CH = dict(Eb=(39, [58, 63, 67]), Bb7=(46, [56, 62, 65]), Ab=(44, [60, 63, 68]), Cm=(36, [60, 63, 67]), Fm=(41, [60, 65, 68]), Gm=(43, [58, 62, 67]), G7=(43, [59, 62, 65]), F7=(41, [57, 63, 65]))
# one chord a bar; six eighth notes of tune a bar, 0 = the note before goes on, -1 = silence
SONG = [
    ('acc', 0, "Eb Eb Bb7", [(79, 0, 0, 82, 80, 79), (75, 0, 0, -1, 70, 74), (77, 0, 80, 0, 74, 0)]),
    ('harp', 3, "Ab Eb Fm Bb7", [(84, 0, 80, 0, 75, 0), (82, 0, 79, 0, 75, 0), (80, 0, 77, 0, 72, 0), (74, 0, 77, 0, 80, 0)]),
    ('harp', 7, "Cm Gm Ab Bb7 Cm F7", [(75, 0, 72, 74, 75, 79), (74, 0, 70, 0, -1, -1), (72, 0, 75, 77, 79, 80), (82, 0, 0, 0, 80, 0), (79, 0, 75, 0, 72, 0), (81, 0, 77, 0, 75, 0)]),
    ('acc', 13, "Eb Bb7 Eb Ab Bb7 Eb", [(82, 0, 82, 84, 82, 79), (80, 0, 77, 0, 74, 0), (79, 0, 79, 80, 79, 75), (84, 0, 80, 0, 84, 87), (86, 0, 82, 0, 80, 77), (79, 0, 75, 0, -1, -1)]),
    ('pizz', 19, "Cm G7 Cm Fm G7 Ab", [(72, -1, 75, -1, 74, -1), (71, -1, 74, -1, 67, -1), (72, -1, 75, -1, 79, -1), (80, -1, 77, -1, 72, -1), (74, -1, 71, -1, 79, -1), (75, 0, 80, 0, 84, 0)]),
    ('harp', 25, "Eb Ab Bb7", [(79, 0, 82, 0, 87, 0), (84, 0, 80, 0, 75, 0), (77, 0, 82, 0, 80, 0)]),
    ('pizz', 28, "Eb Fm Bb7 Bb7", [(75, 77, 79, -1, 75, -1), (77, 79, 80, -1, 77, -1), (74, 77, 80, 82, 80, 77), (82, 0, 84, 0, 86, 0)]),
    ('acc', 32, "Eb Ab Bb7", [(87, 0, 0, 86, 84, 82), (84, 0, 0, 82, 80, 77), (82, 0, 80, 0, 74, 0)]),
    ('harp', 35, "Cm Ab Bb7 Eb", [(79, 0, 80, 79, 75, 72), (80, 0, 84, 0, 87, 0), (86, 0, 82, 0, 77, 0), (79, 0, 82, 0, 87, 0)]),
    ('pizz', 39, "Ab Eb F7", [(80, -1, 75, -1, 72, -1), (79, -1, 75, -1, 70, -1), (81, -1, 77, -1, 75, -1)]),
    ('acc', 42, "Fm Bb7 Eb", [(80, 0, 77, 0, 72, 0), (74, 0, 77, 0, 80, 82), (79, 0, 0, 0, 75, 77)]),
]
def accord(n, d, v, r):      # two reeds a hair apart, soft edge
    t = np.arange(ns(d + .06)) / SR; y = sum(np.sin(TAU * m2f(n) * c * h * t + h) * a for c in (1., 1.0045) for h, a in ((1, .6), (2, .34), (3, .22), (4, .10), (5, .06)))
    return y * np.minimum(1, t / .02) * np.clip((d + .05 - t) / .05, 0, 1) * (.8 + .2 * np.exp(-t / .12)) * v
def music():
    r = rng(1839); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 6
    for lead, b0, cs, tune in SONG:
        for k, c in enumerate(cs.split()):
            t = T((b0 + k) * BAR); root, tri = CH[c]; low = root + 12 if root < 40 else root; alt = low + 7 if low < 46 else low - 5
            P(pluck(m2f(low if k % 2 == 0 else alt), .50, r, .42, .3), t); P(lp(body(.10, 130, 85, .02, r, .3), 700) * .16, t)                   # one
            for beat in (2, 4):                                                                                                                 # two, three
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .17, r, .16, .4), t + beat * e + .006 * j, -.32 + .14 * j)
                P(tap(.07 if beat == 2 else .05, r), t + beat * e, .3)
            if lead == 'acc': P(tap(.03, r), t + 5 * e, .3)
            for q, nn in enumerate(tune[k]):
                if nn <= 0: continue
                n_ = q + 1
                while n_ < 6 and tune[k][n_] == 0: n_ += 1
                d = (n_ - q) * e; s = t + q * e + (.012 if q % 2 else 0)
                if lead == 'acc': P(accord(nn, min(d * .88, .7), .055, r), s, .16)
                elif lead == 'harp': P(pluck(m2f(nn), .34, r, .5, .5), s, .18); P(pluck(m2f(nn - 12), .10, r, .4, .4), s, .1); P(marimba(nn, .09, r), s, .2)
                else: P(pluck(m2f(nn), .34, r, .15, .5), s, .18); P(marimba(nn, .16, r), s, .2)
    for j, nn in enumerate((39, 51, 58, 63, 67)): P(pluck(m2f(nn), .26 if j else .42, r, .3, .45), T(1467) + .007 * j, -.3 + .15 * j)
    return m
def music_old():''')
S = S.replace("# ------------------------------------------------------------------ assembly", """# ---- this Short's own sounds
def hoof(f, r): return add((0, 1, wood(f, r, .07)), (0, .7, body(.07, f * .42, f * .28, .014, r, .5)))
def clop(r): return add(*[(o, g, hoof(f, r)) for o, g, f in ((0, .8, 620), (.085, .7, 700), (.22, 1, 560))])
def heeltap(r): return add((0, 1, wood(1180, r, .05)), (.045, .6, wood(860, r, .05)), (0, .4, body(.06, 260, 170, .010, r, .4)))
def neigh(r): return throat(.62, lambda u: 620 + 260 * np.sin(np.pi * u ** .5) - 240 * u + 46 * np.sin(TAU * 7.5 * u) * u, 1250, r)
def neigh2(r): return throat(.30, lambda u: 470 + 160 * u + 34 * np.sin(TAU * 5 * u), 1050, r)
def squelch(r): return add((0, 1, soft(body(.2, 200, 85, .04, r, 1.), .004)), (.03, .6, bub(260, .14, -.5)), (.11, .5, bub(190, .12, 1.4)), (.0, .4, bp(sweep(.24, 1200, 500, r, 1.3, .3), 300, 2200)))
def spinoff(r): return add(*[(.055 * i, .85 ** i, bp(sweep(.07, 700 + 90 * i, 1500 + 130 * i, r, 1.1, .5), 350, 3200)) for i in range(7)])
def hatland(r): return add((0, 1, soft(body(.16, 210, 110, .035, r, .6), .003)), (0, .4, snap(400, 1500, .012, r)), (.06, .5, marimba(75, 1, r)), (.12, .5, marimba(79, 1, r)))
def jodel(r): return add(*[(o, g, clarinet(n, d, .8, r)) for o, n, d, g in ((0, 63, .10, .8), (.12, 70, .09, .8), (.22, 67, .09, .7), (.32, 75, .22, 1))])
def bendd(r): return add((0, .9, lp(rubber(.16, 300, 520), 2200)), (.15, .8, bub(420, .08, 1.3)), (.15, .4, body(.08, 220, 150, .015, r, .5)))
def shing(r): return add((0, .5, bp(sweep(.20, 1400, 3200, r, 1.4, .8), 900, 5200)), (.13, .8, iron(1720, .09, .42, r)), (.13, .35, iron(2310, .06, .3, r)))
def sneeze(r): return add((0, .5, throat(.12, lambda u: 260 + 120 * u, 800, r)), (.15, 1, throat(.12, lambda u: 420 - 180 * u, 1000, r)), (.15, .8, bp(sweep(.24, 2400, 700, r, 1., .15), 400, 4200)))
def snipp(r): return add((0, .8, iron(2100, .014, .1, r)), (.0, .5, snap(1500, 5000, .006, r)), (.07, 1, iron(1650, .016, .12, r)), (.07, .6, snap(1200, 4600, .008, r)))
def shopbell(r): return add(*[(o, g, soft(modal(.4, [(f, 1, .09), (f * 2.7, .3, .04)], r), .001)) for o, g, f in ((0, 1, 1568), (.09, .7, 1864), (.17, .4, 1568))])
def crunch(r): return add(*[(.016 * i + r.uniform(0, .010), r.uniform(.4, 1) * .90 ** i, snap(900 + 120 * (i % 4), 4600, .0035, r, .03)) for i in range(13)], (0, .8, body(.08, 300, 190, .014, r, 1.)), (.05, .4, wood(620, r, .05)))
def crumbs(r): return add(*[(.035 * i + r.uniform(0, .02), r.uniform(.3, 1), wood(r.uniform(1500, 2900), r, .022)) for i in range(11)])
def scope(r): return add(*[(.075 * i, .7 + .15 * i, add((0, 1, iron(760 + 130 * i, .018, .1, r)), (0, .6, wood(540 + 60 * i, r, .05)))) for i in range(3)])
def floaty(r): return add(*[(.10 * i, .8 - .1 * i, marimba(n, 1, r)) for i, n in enumerate((87, 82, 79, 75))])
def fanout(r): return add(*[(.045 * i, .5 + .08 * i, add((0, 1, snap(700, 2600 + 200 * i, .008, r)), (0, .7, marimba((63, 67, 70, 75, 79, 82, 87)[i], .8, r)))) for i in range(7)])
def papr(r): return bp(sweep(.16, 900, 2600, r, .9, .5), 500, 4200) + 0
def coo(r): return lp(add((0, .8, throat(.12, lambda u: 330 + 40 * np.sin(np.pi * u), 520, r)), (.14, 1, throat(.20, lambda u: 390 - 70 * u + 14 * np.sin(TAU * 5 * u), 560, r))), 1500)
def coo2(r): return add((0, 1, coo(r)), (.05, .7, lp(throat(.24, lambda u: 480 - 60 * u, 700, r), 1700)))
# ------------------------------------------------------------------ assembly""")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../croissant/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = float(os.environ.get('VG', 6.6))").replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

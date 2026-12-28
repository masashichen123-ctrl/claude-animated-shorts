# sound of the full Short (1420 frames): the coin mixer (voice always on top, ducking, limiter, effects) with this Short's voice, its own tiptoe tune in D minor (plucked strings, bone xylophone, low clarinet) and its own cues.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
KN = [(f, 'knees', -16. - .5 * n, (-.2, .2)[n % 2]) for n, f in enumerate(range(1114, 1152, 9))]
RU = [(f, 'steps', -17., p) for f, p in ((1157, -.1), (1169, 0.), (1181, .1))]
S = S[:i] + """FRAMES = 1420
CUES = [
    (1, 'creakl', -12., 0.), (15, 'gulp', -15., .2), (29, 'cock', -8., -.1), (33, 'sparkle', -18., -.1), (58, 'uh_oh', -16., .1), (84, 'boop', -17., -.2), (104, 'giggle', -17., .2), (125, 'gotcha', -9., 0.), (144, 'dash', -14., .3), (152, 'flump', -12., .3),
    (163, 'whoosh_in', -18., 0.), (186, 'scratch', -18., -.2), (222, 'claps', -20., .2), (249, 'curtain', -12., 0.), (266, 'moth', -17., .1), (279, 'nope', -14., 0.), (291, 'aah', -17., -.2), (304, 'squeak', -19., .2), (318, 'hoot', -14., .2),
    (330, 'tiptoe', -14., 0.), (350, 'tiptoe', -15., 0.), (368, 'thud', -13., .1), (384, 'rope_yank', -11., 0.), (392, 'dash', -13., -.1), (404, 'steps', -17., -.3), (411, 'aah', -12., .1), (428, 'teeth', -15., 0.), (442, 'whoosh_in', -19., 0.),
    (464, 'bark', -14., -.1), (484, 'pats', -16., .1), (498, 'pop_in', -15., .2), (512, 'bark', -13., -.1), (521, 'whoosh_in', -16., 0.),
    (546, 'brush', -17., .1), (562, 'brush', -18., .1), (578, 'brush', -18., .1), (596, 'idea_ding', -12., 0.), (604, 'lamp_on', -19., 0.), (618, 'brush', -14., .1), (630, 'brush', -15., .1), (643, 'brush', -15., .1), (653, 'pop_in', -10., .1), (657, 'jodel', -15., 0.), (674, 'steps', -17., 0.), (688, 'steps', -18., .1),
    (707, 'clunk', -15., .2), (714, 'shine', -10., 0.), (743, 'clunk', -9., -.1), (750, 'sparkle', -17., 0.), (767, 'creakl', -12., 0.), (781, 'slam', -7., 0.), (786, 'pats', -14., 0.),
    (793, 'earthy', -12., 0.), (800, 'flump', -7., 0.), (808, 'hoot', -15., .2), (828, 'heave', -14., -.2), (840, 'heave2', -14., -.2), (852, 'heave', -14., -.2), (863, 'cock', -10., 0.), (869, 'hey2', -13., -.2),
    (873, 'kaboom', 0., 0.), (881, 'fallw', -16., .1), (890, 'dash', -14., -.4), (901, 'hatland', -8., 0.), (914, 'steps', -17., .3), (936, 'hmph', -16., .2), (959, 'nope', -13., .1), (979, 'heave', -14., .2), (993, 'whoosh_in', -14., 0.), (999, 'dongg', -3., 0.), (1012, 'earthy', -13., 0.), (1021, 'flump', -11., 0.), (1026, 'page', -10., 0.),
    (1050, 'pats', -19., 0.), (1072, 'aww', -18., 0.), (1080, 'sparkle', -16., 0.), (1108, 'uh_oh', -12., 0.), (1140, 'teeth', -17., 0.), (1187, 'crank', -16., .1), (1198, 'shine', -16., .1), (1209, 'chopp', -3., 0.), (1213, 'yelp', -13., 0.), (1222, 'curtain', -12., 0.), (1228, 'slam', -13., 0.),
    (1232, 'lamp_on', -10., 0.), (1268, 'squeak', -16., 0.), (1282, 'squeak', -15., 0.), (1285, 'gulp', -17., .2), (1307, 'lamp_on', -15., -.2), (1312, 'jodel', -15., -.2), (1331, 'lamp_on', -14., .2), (1336, 'coin_in', -15., .2), (1347, 'pock', -16., .2), (1352, 'nope', -8., 0.), (1354, 'vanish', -15., 0.), (1366, 'creakl', -14., 0.), (1376, 'whoom', -13., 0.),
    (1396, 'tadaa', -7., 0.), (1403, 'gavel', 0., 0.), (1408, 'cock', -9., 0.), (1411, 'creakl', -14., 0.)] + """ + repr(KN + RU) + """
CUES.sort(key=lambda c: c[0])
MUSIC_DIPS = [(28, 38, -5.), (126, 134, -5.), (279, 292, -6.), (384, 392, -5.), (596, 606, -5.), (712, 722, -4.), (780, 788, -5.), (862, 900, -14.), (998, 1008, -10.), (1107, 1116, -5.), (1206, 1222, -12.), (1300, 1308, -8.), (1351, 1362, -9.), (1392, 1410, -8.)]""" + S[k2:]
a = S.index("SECTIONS = ["); S = S[:a] + "SECTIONS = []" + S[S.index("\n]\n", a) + 2:]
S = S.replace("def music():", '''BAR = 1408 / 23
CH = dict(Dm=(38, [57, 62, 65]), Gm=(43, [58, 62, 67]), A7=(45, [55, 61, 64]), Bb=(46, [58, 62, 65]), F=(41, [57, 60, 65]), C7=(36, [58, 60, 64]), Eb=(39, [58, 63, 67]), D=(38, [57, 62, 66]))
# one chord a bar, eight eighth notes of tune a bar; 0 = the note before goes on, -1 = silence
SONG = [
    ('pizz', 0, "Dm A7 Dm", [(74, -1, 77, -1, 76, 74, 73, -1), (76, -1, 79, -1, 77, 76, 74, -1), (81, 0, 80, 0, 81, -1, 74, -1)]),
    ('clar', 3, "F C7", [(77, 0, 76, 77, 81, 0, 77, 0), (79, 0, 76, 0, 72, -1, -1, -1)]),
    ('pizz', 5, "Dm Dm Eb", [(62, -1, 65, -1, 69, -1, 68, -1), (62, -1, 65, -1, 70, 69, 68, 67), (75, -1, 74, -1, 70, -1, 67, -1)]),
    ('bone', 8, "A7", [(73, 76, 79, -1, 81, 79, 76, 73)]),
    ('clar', 9, "F Bb F C7", [(81, 0, 0, 79, 77, 0, 72, 0), (74, 0, 77, 0, 82, 0, 81, 79), (81, 0, 84, 0, 81, 79, 77, 0), (76, 0, 79, 0, 82, 0, 79, 76)]),
    ('bone', 13, "Dm Gm A7", [(74, -1, 77, -1, 81, -1, 77, -1), (79, -1, 78, 79, 82, -1, 79, -1), (81, -1, -1, -1, 76, -1, 73, -1)]),
    ('clar', 16, "Bb F", [(74, 0, 77, 0, 82, 0, 0, 81), (81, 0, 77, 0, 72, 0, 77, 0)]),
    ('pizz', 18, "Gm A7", [(70, 74, 70, 74, 69, 74, 67, 74), (69, 73, 76, 79, 81, 79, 76, 73)]),
    ('bone', 20, "Dm Eb A7", [(74, -1, -1, -1, 73, -1, -1, -1), (75, -1, -1, 74, 75, -1, 79, -1), (76, -1, 79, -1, 81, -1, 73, -1)]),
]
def music():
    r = rng(1878); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 8
    for lead, b0, cs, tune in SONG:
        for k, c in enumerate(cs.split()):
            t = T((b0 + k) * BAR); root, tri = CH[c]; alt = root + 7 if root < 42 else root - 5
            for b, n in ((0, root), (4, alt)):
                P(pluck(m2f(n if n > 39 else n + 12), .46, r, .3, .3), t + b * e); P(lp(body(.10, 125, 80, .02, r, .3), 700) * .16, t + b * e)
            for b in (2, 6):
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .16, r, .10, .4), t + b * e + .005 * j, -.32 + .14 * j)
                P(tap(.07, r), t + b * e, .3)
            if lead == 'bone': [P(wood(980, r, .04) * .05, t + b * e, .35) for b in (3, 7)]
            for q, nn in enumerate(tune[k]):
                if nn <= 0: continue
                n_ = q + 1
                while n_ < 8 and tune[k][n_] == 0: n_ += 1
                d = (n_ - q) * e; s = t + q * e + (.030 if q % 2 else 0)
                if lead == 'clar': P(clarinet(nn - 12, min(d * .86, .7), .16, r), s, .16); P(marimba(nn, .06, r), s, .2)
                elif lead == 'bone': P(marimba(nn, .22, r), s, .18); P(wood(m2f(nn + 12), r, .04) * .07, s, .22); P(pluck(m2f(nn - 12), .12, r, .1, .5), s, .1)
                else: P(pluck(m2f(nn), .34, r, .13, .5), s, .18); P(marimba(nn, .12, r), s, .2)
    for j, nn in enumerate((38, 50, 57, 62, 65)): P(pluck(m2f(nn), .24 if j else .40, r, .3, .45), T(1408) + .006 * j, -.3 + .15 * j)
    return m
def music_old():''')
S = S.replace("# ------------------------------------------------------------------ assembly", """# ---- this Short's own sounds
def creakl(r): n = ns(.34); u = np.linspace(0, 1, n); return bp(np.sign(np.sin(phase(30 + 34 * u + 9 * np.sin(TAU * 3 * u)))) * r.uniform(.6, 1, n), 380, 1900) * swell(.34, .3) * .8
def cock(r): return add((0, .8, iron(980, .016, .12, r)), (0, .6, wood(700, r, .05)), (.085, 1, iron(760, .022, .16, r)), (.085, .9, body(.09, 260, 150, .016, r, .6)))
def shine(r): return add((0, .5, bp(sweep(.20, 1300, 3000, r, 1.4, .8), 800, 5000)), (.12, .7, iron(1480, .08, .36, r)), (.12, .8, marimba(81, 1, r)), (.20, .7, marimba(86, 1, r)))
def moth(r): return add(*[(.05 * i, .5 + .5 * np.sin(i * .9) ** 2, bp(r.standard_normal(ns(.035)), 700, 2600) * swell(.035, .3)) for i in range(9)])
def hoot(r): return lp(add((0, .7, throat(.13, lambda u: 350 + 20 * np.sin(np.pi * u), 480, r)), (.20, 1, throat(.30, lambda u: 390 - 60 * u, 520, r))), 1300)
def teeth(r): return add(*[(.045 * i, .6 + .4 * (i % 2), wood(1450 + 160 * (i % 3), r, .03)) for i in range(9)])
def bark(r): return add((0, 1, throat(.09, lambda u: 420 - 170 * u, 900, r)), (0, .5, snap(500, 2200, .01, r)), (.17, .9, throat(.09, lambda u: 440 - 180 * u, 950, r)))
def brush(r): return bp(sweep(.20, 800, 1900, r, .9, .5), 500, 3000)
def jodel(r): return add(*[(o, g, clarinet(n, d, .8, r)) for o, n, d, g in ((0, 65, .10, .8), (.12, 69, .09, .8), (.23, 72, .22, 1))])
def earthy(r): return add(*[(.045 * i + r.uniform(0, .02), r.uniform(.5, 1), add((0, 1, body(.09, 170, 95, .018, r, 1.)), (0, .4, snap(300, 1500, .012, r)))) for i in range(6)])
def kaboom(r): return add((0, 1, body(.55, 190, 46, .13, r, 1.)), (0, .9, snap(250, 3200, .035, r, .3)), (.0, .7, lp(sweep(.6, 1500, 200, r, .8, .05), 1500)), (.05, .5, body(.4, 110, 50, .12, r, .8)), (.30, .30, bub(300, .14, .9)))
def hatland(r): return add((0, 1, soft(body(.16, 210, 110, .035, r, .6), .003)), (0, .4, snap(400, 1500, .012, r)), (.07, .5, marimba(74, 1, r)), (.14, .5, marimba(81, 1, r)))
def dongg(r): return add((0, 1, body(.40, 120, 52, .09, r, .8)), (0, .5, iron(330, .09, .5, r)), (0, .5, snap(200, 1300, .02, r)))
def aww(r): return lp(add((0, 1, throat(.40, lambda u: 330 + 60 * np.sin(np.pi * u) - 60 * u, 760, r)), (.04, .7, throat(.42, lambda u: 235 + 45 * np.sin(np.pi * u) - 40 * u, 620, r))), 2200)
def chopp(r): return add((0, 1, body(.24, 220, 80, .045, r, 1.)), (0, .9, wood(380, r, .1)), (0, .5, iron(1350, .04, .25, r)), (.005, .6, snap(500, 3600, .010, r)))
def yelp(r): return add((0, 1, throat(.20, lambda u: 360 + 260 * np.sin(np.pi * u ** .6), 1100, r)), (.05, .8, throat(.20, lambda u: 270 + 220 * np.sin(np.pi * u ** .6), 900, r)))
def tadaa(r): return add(*[(o, g, add((0, 1, marimba(n, 1, r)), (0, .6, clarinet(n - 12, .22, .8, r)))) for o, n, g in ((0, 74, .8), (.09, 78, .8), (.18, 81, 1))], (0, .5, body(.2, 150, 80, .05, r, .5)))
def gavel(r): return add((0, 1, body(.26, 230, 95, .05, r, .9)), (0, 1, wood(420, r, .12)), (0, .6, wood(760, r, .08)), (.004, .5, snap(400, 2800, .010, r)), (.11, .3, wood(400, r, .08)))
# ------------------------------------------------------------------ assembly""")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coffingun/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = float(os.environ.get('VG', 6.6))").replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

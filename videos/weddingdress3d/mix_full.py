# sound of the full Short (1462 frames): the coin mixer (voice always on top, ducking, limiter, effects) with this Short's voice, its own quick waltz in E flat and its own cues.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1462
CUES = [
    (3, 'sparkle', -17., 0.), (42, 'boop', -18., .1), (71, 'tada', -14., 0.), (91, 'cloth', -12., -.1), (102, 'pop_in', -14., 0.), (113, 'cloth', -12., .1), (124, 'pop_in', -14., 0.), (138, 'cloth', -13., -.1), (146, 'cloth', -13., .1), (153, 'gotcha', -11., 0.), (162, 'boop', -17., 0.),
    (179, 'whoosh_in', -18., 0.), (188, 'giggle', -20., .1), (236, 'cloth', -16., 0.), (246, 'cloth', -17., .2), (251, 'sparkle', -14., 0.), (264, 'whoosh_in', -16., .2), (281, 'honk', -16., .2), (289, 'patter', -17., .1), (293, 'honk', -16., .3), (297, 'whoosh_in', -17., .2), (306, 'ding_dong', -14., 0.), (318, 'whoosh_in', -17., .2), (333, 'claps', -20., 0.), (345, 'claps', -21., 0.),
    (360, 'sparkle', -14., -.1), (391, 'nope', -12., .2), (394, 'fallw', -17., .3), (402, 'flump', -9., .3), (416, 'groan', -18., .3), (430, 'cork', -15., -.2), (434, 'flutter', -16., -.2), (441, 'steps', -17., .3), (450, 'steps', -18., .2), (461, 'slurp', -17., .1), (468, 'drip', -12., 0.), (471, 'long_fall', -17., 0.), (489, 'dash', -15., .2), (502, 'softbump', -13., .1), (506, 'donut_plop', -6., 0.), (511, 'aah', -14., 0.), (518, 'wah', -12., 0.), (523, 'tok', -18., -.2),
    (539, 'fanfare', -13., 0.), (570, 'whoosh_in', -18., 0.), (600, 'claps', -21., 0.), (626, 'giggle', -20., -.1), (654, 'sparkle', -13., -.2), (678, 'whoosh_in', -19., .2), (702, 'gotcha', -13., .2), (710, 'creak', -14., 0.), (714, 'whoom', -13., 0.), (728, 'tiptoe', -19., 0.), (754, 'tada', -12., 0.), (761, 'aah', -16., -.1), (769, 'tiny_ting', -13., -.2), (782, 'whoosh_in', -18., .2), (788, 'hmph', -16., 0.), (801, 'stone', -14., .2), (812, 'hmph', -17., 0.),
    (828, 'crank', -15., -.1), (839, 'crank', -15., -.1), (849, 'crank', -16., -.1), (853, 'page', -14., .1), (860, 'flaps', -15., 0.), (872, 'flaps', -16., .1), (884, 'flaps', -17., .1), (897, 'flaps', -18., 0.), (914, 'catch', -13., -.1), (917, 'sparkle', -16., -.1), (935, 'catch', -13., .2), (940, 'giggle', -16., .1), (954, 'whoosh_in', -17., .1), (974, 'claps', -20., 0.), (984, 'sparkle', -15., 0.), (995, 'claps', -20., 0.),
    (1014, 'whoosh_in', -18., 0.), (1033, 'boop', -17., 0.), (1044, 'ahem', -10., .2), (1050, 'ahem', -11., .2), (1056, 'nope', -11., .2), (1068, 'whoosh_in', -18., .2), (1084, 'tiny_ting', -14., .2), (1111, 'tick_', -16., .1), (1120, 'tick_', -16., .1), (1138, 'cloth', -16., .1), (1160, 'steps', -17., -.2), (1172, 'steps', -17., .1), (1185, 'clunk', -15., .2), (1190, 'clunk', -15., -.2), (1202, 'flash', -8., -.2), (1209, 'flash', -10., .2), (1216, 'flash', -11., -.2),
    (1228, 'sparkle', -15., 0.), (1244, 'whoosh_in', -17., .1), (1257, 'cloth', -17., 0.), (1264, 'tick_', -17., .1), (1272, 'woof', -16., .2), (1276, 'sparkle', -14., 0.), (1287, 'tiny_ting', -17., 0.), (1296, 'tick_', -15., 0.), (1303, 'tick_', -15., 0.), (1310, 'tick_', -16., 0.), (1317, 'cloth', -15., 0.), (1326, 'boop', -16., 0.),
    (1338, 'whoosh_in', -18., 0.), (1364, 'cloth', -15., 0.), (1370, 'sparkle', -14., 0.), (1390, 'uh_oh', -14., -.2), (1396, 'rattle', -18., -.3), (1405, 'rattle', -17., -.2), (1414, 'thud', -9., -.1), (1417, 'dash', -14., .1), (1427, 'splat', -8., .1), (1431, 'curtain', -12., .1), (1438, 'flump', -10., 0.), (1450, 'boop', -15., 0.)]
MUSIC_DIPS = [(390, 408, -5.), (466, 524, -8.), (536, 552, -5.), (752, 760, -4.), (1042, 1062, -7.), (1200, 1206, -4.), (1412, 1442, -6.)]""" + S[k2:]
# a new tune: a quick waltz in E flat, six notes (two bars) to a chord; C minor for the shop, a stately reed for the palace
a = S.index("SECTIONS = ["); b = S.index("\n]\n", a) + 3
S = S[:a] + """EB, AB, B7_, CMI, FMI, GG = (39, [58, 63, 67, 70]), (44, [56, 60, 63, 68]), (46, [56, 62, 65, 68]), (36, [60, 63, 67, 70]), (41, [56, 60, 65, 68]), (43, [59, 62, 65, 67])
SECTIONS = [
    (0, 178, 'pluck', [EB, AB, B7_, EB], [79, 0, 82, 87, 0, 82, 84, 0, 80, 75, 0, 72, 74, 77, 80, 82, 0, 80, 79, 0, 75, 70, 0, 0]),
    (178, 359, 'vibes', [EB, CMI, FMI, B7_], [75, 0, 79, 82, 79, 0, 84, 0, 82, 79, 75, 0, 80, 0, 77, 72, 0, 77, 74, 0, 77, 80, 0, 82]),
    (359, 535, 'reed', [CMI, FMI, GG, CMI], [72, 0, 75, 79, 0, 78, 80, 0, 77, 72, 0, 0, 71, 74, 77, 79, 0, 77, 75, 0, 74, 72, 0, 0]),
    (535, 720, 'reed', [EB, B7_, AB, B7_], [70, 75, 79, 82, 0, 0, 80, 77, 74, 70, 0, 0, 72, 75, 80, 84, 0, 80, 82, 0, 80, 77, 0, 0]),
    (720, 827, 'vibes', [EB, CMI], [87, 0, 82, 79, 0, 82, 84, 0, 79, 75, 0, 72]),
    (827, 1013, 'pluck', [AB, EB, FMI, B7_], [84, 80, 84, 87, 0, 84, 82, 79, 82, 87, 0, 82, 80, 77, 80, 84, 0, 80, 82, 80, 77, 74, 0, 77]),
    (1013, 1175, 'vibes', [CMI, GG, AB, B7_], [75, 0, 0, 72, 0, 75, 74, 0, 0, 71, 0, 74, 72, 0, 75, 80, 0, 75, 77, 0, 74, 70, 0, 0]),
    (1175, 1337, 'reed', [EB, AB, FMI, B7_], [79, 0, 75, 82, 0, 79, 80, 0, 84, 80, 0, 75, 77, 0, 80, 84, 0, 80, 82, 0, 77, 74, 0, 0]),
    (1337, END, 'pluck', [AB, B7_], [84, 0, 80, 75, 0, 80, 82, 80, 77, 74, 0, 70]),
]
""" + S[b:]
def rep(a, b):
    global S
    assert a in S, a; S = S.replace(a, b)
rep("(36, 48, 60, 64, 72)): P(pluck", "(39, 51, 58, 63, 67)): P(pluck"); rep("rng(1696)", "rng(1840)"); rep("len(tune) == 4 * len(chords)", "len(tune) == 6 * len(chords)"); rep("T(f0) + i * q / 4", "T(f0) + i * q / 6"); rep("t = at(4 * k)", "t = at(6 * k)")
rep("for o in (0, .1875, .375, .625, .8125): P(wood(1500, r, .04) * .07", "for o in (0, .5): P(wood(1180, r, .04) * .05"); rep("for i in range(8): P(tap(.05 + .03 * (i % 2), r), t + i * q / 8, -.3)", "for i in range(6): P(tap(.04 + .03 * (i % 3 > 0), r), t + i * q / 6, -.3)"); rep("((.125, .15), (.4375, .13), (.6875, .15))", "((1 / 6, .15), (2 / 6, .12), (4 / 6, .15), (5 / 6, .12))"); rep(".2, .3), t + .375 * q); P(", ".2, .3) * 0, t); P(")
rep("# ------------------------------------------------------------------ assembly", """# ---- wedding sounds
def cloth(r): return add((0, 1, bp(sweep(.30, 500, 2300, r, .8, .45), 300, 3600)), (.06, .4, bp(r.standard_normal(ns(.16)), 1500, 4200) * swell(.16, .4) * .3))
def honk(r): return throat(.16, lambda u: 330 + 60 * np.sin(np.pi * u), 980, r)
def ahem(r): return add((0, .8, throat(.09, lambda u: 255 - 30 * u, 760, r)), (.0, .5, snap(500, 1900, .012, r)), (.12, 1, throat(.12, lambda u: 285 - 70 * u, 820, r)))
def woof(r): return add((0, 1, throat(.10, lambda u: 260 - 110 * u, 620, r)), (.17, .8, throat(.09, lambda u: 280 - 120 * u, 640, r)))
def ding_dong(r): return add((0, .8, soft(modal(.40, [(784, 1, .09), (784 * 2.4, .3, .04)], r), .002)), (.24, .9, soft(modal(.40, [(622, 1, .09), (622 * 2.4, .3, .04)], r), .002)))
def long_fall(r): n = ns(.95); t = np.linspace(0, 1, n); return lp(np.sin(phase(1250 - 800 * t)), 2200) * swell(.95, .2)
def wah(r): return add(*[(o, g, clarinet(n, d, .8, r) * (1 if d < .2 else swell(d + .05, .3))) for o, n, d, g in ((0, 58, .13, .8), (.17, 57, .13, .8), (.34, 56, .34, 1))])
def fanfare(r): return add(*[(o, g, clarinet(n, d, .8, r)) for o, n, d, g in ((0, 63, .08, .7), (.11, 63, .08, .7), (.22, 67, .09, .8), (.34, 70, .10, .8), (.46, 75, .28, 1))])
def flash(r): return add((0, 1, snap(500, 3600, .018, r)), (0, .8, soft(body(.26, 150, 72, .06, r, .8), .003)), (.02, .6, bp(sweep(.34, 1900, 500, r, .9, .12), 300, 3400)))
# ------------------------------------------------------------------ assembly""")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../weddingdress/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = float(os.environ.get('VG', 7.5))")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

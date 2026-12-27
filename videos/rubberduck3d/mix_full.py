# sound of the full Short (1278 frames): the duck voice, an own tune in E flat on one steady beat (24 bars of 52 frames), short effects; the engine of the coin mixer does the rest.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1278
CUES = [
    (30, 'swish', -16., 0.), (43, 'quack', -14., 0.), (51, 'boop', -14., 0.), (63, 'swish', -17., 0.), (74, 'whoosh_in', -14., 0.), (82, 'flowy', -12., 0.), (90, 'patter', -13., .2),
    (112, 'creak', -17., -.2), (150, 'swish', -18., 0.), (194, 'whoosh_in', -15., 0.), (205, 'boop', -17., .3), (221, 'thump', -6., 0.), (228, 'creak', -13., .2), (240, 'slide_', -13., .1), (252, 'creak', -14., .1), (262, 'fallw', -14., 0.), (276, 'plunge', -5., 0.), (283, 'rattle', -14., 0.), (289, 'bigpop', -4., 0.),
    (301, 'patter', -14., 0.), (318, 'plop', -10., -.2), (334, 'quack', -14., -.2), (347, 'plop', -10., 0.), (363, 'squeak', -14., 0.), (372, 'plop', -10., .1), (385, 'bounce_', -13., .1), (397, 'plop', -13., .1), (399, 'plop', -11., .2), (411, 'swish', -14., .2), (426, 'whoosh_in', -14., 0.),
    (436, 'flowy', -15., 0.), (466, 'steps', -16., -.3), (478, 'steps', -17., -.2), (490, 'whoosh_in', -11., 0.), (496, 'patter', -13., 0.), (509, 'steps', -17., -.1), (537, 'pop_in', -13., .2), (551, 'quack', -14., .2), (563, 'pop_in', -13., -.2), (571, 'quack2', -14., -.2), (589, 'bounce_', -13., .2), (595, 'thud', -6., .2), (598, 'tada', -14., .1), (608, 'whoosh_in', -14., 0.),
    (626, 'boop', -16., 0.), (646, 'idea_ding', -13., 0.), (655, 'bounce_', -12., 0.), (668, 'thump', -8., 0.), (671, 'rise', -15., 0.), (683, 'thump', -8., 0.), (686, 'giggle', -16., 0.), (704, 'steps', -16., -.1), (720, 'flowy', -14., 0.), (742, 'pop_in', -15., .2), (766, 'sparkle', -14., 0.), (771, 'tok', -14., -.2),
    (788, 'swish', -15., 0.), (793, 'squeak', -16., -.1), (802, 'whoosh_in', -14., 0.), (814, 'squeak', -16., .1), (822, 'whoosh_in', -14., 0.), (834, 'quack', -15., .1), (847, 'rattle', -13., -.1), (852, 'giggle', -14., 0.), (857, 'whoosh_in', -14., 0.),
    (884, 'swish', -16., 0.), (896, 'whoosh_in', -14., 0.), (914, 'uh_oh', -13., 0.), (927, 'coil_', -20., 0.), (930, 'pop_in', -15., 0.), (945, 'quack', -14., 0.), (953, 'whoosh_in', -16., 0.),
    (966, 'sparkle', -17., 0.), (992, 'teeth', -15., -.2), (1006, 'bounce_', -13., -.2), (1010, 'swish', -15., -.1), (1016, 'flump', -10., 0.), (1021, 'hmph', -15., .2), (1032, 'squeak', -12., 0.), (1038, 'boop', -17., .1),
    (1056, 'slide_', -18., 0.), (1070, 'rise', -17., 0.), (1096, 'swish', -16., 0.), (1106, 'uh_oh', -16., 0.), (1118, 'tok', -13., 0.), (1121, 'sparkle', -13., 0.), (1131, 'plop', -16., .2), (1144, 'plop', -16., .2), (1157, 'plop', -16., .2), (1165, 'whoosh_in', -14., 0.),
    (1176, 'swish', -15., 0.), (1184, 'patter', -14., 0.), (1195, 'pop_in', -14., .2), (1205, 'plop', -14., .3), (1210, 'pop_in', -14., -.2), (1221, 'plop', -14., -.3), (1231, 'hmph', -21., 0.), (1241, 'gurgle', -9., 0.), (1249, 'whoosh_in', -12., 0.), (1261, 'plunge', -10., 0.), (1268, 'quack', -15., 0.)]
MUSIC_DIPS = [(219, 225, -4.), (264, 296, -7.), (536, 548, -4.), (593, 600, -4.), (653, 658, -3.), (912, 920, -4.), (1030, 1036, -4.), (1106, 1114, -5.), (1238, 1250, -6.)]""" + S[k2:]
a = S.index("SECTIONS = ["); b = S.index("\n]\n", a) + 3
S = S[:a] + """Eb, Cm, Ab, Bb, Fm, G7b, Gm = (39, [58, 62, 67, 70]), (36, [60, 63, 67, 70]), (44, [60, 63, 67, 68]), (46, [58, 62, 65, 68]), (41, [60, 63, 65, 68]), (43, [59, 62, 65, 67]), (43, [58, 62, 65, 70])
SECTIONS = [
    (0,    104,  'vibes', [Eb, Ab], [75, 0, 79, 82, 80, 79, 0, 75]),
    (104,  208,  'pluck', [Eb, Bb], [70, 75, 0, 79, 77, 0, 74, 70]),
    (208,  312,  'reed',  [Cm, G7b], [75, 74, 72, 0, 71, 0, 74, 0]),
    (312,  416,  'vibes', [Ab, Bb], [80, 84, 0, 87, 86, 0, 82, 80]),
    (416,  624,  'pluck', [Eb, Gm, Ab, Bb], [79, 0, 75, 79, 82, 0, 79, 74, 72, 75, 80, 0, 77, 0, 74, 0]),
    (624,  780,  'reed',  [Eb, Fm, Bb], [75, 79, 82, 0, 80, 0, 77, 80, 82, 0, 86, 0]),
    (780,  884,  'pluck', [Cm, Ab], [87, 0, 84, 79, 80, 84, 0, 87]),
    (884,  988,  'reed',  [Fm, G7b], [80, 79, 77, 72, 74, 0, 71, 0]),
    (988,  1040, 'vibes', [Cm], [84, 0, 79, 75]),
    (1040, 1196, 'reed',  [Ab, Gm, Bb], [72, 0, 75, 80, 79, 0, 74, 0, 77, 82, 0, 86]),
    (1196, END,  'vibes', [Bb], [82, 80, 77, 74]),
]
def coil_(r): return coil(520, .26, .06, 24)
def plop(r): return add((0, 1, bub(260, .11, 1.5)), (.01, .5, body(.12, 210, 110, .025, r, .7)), (.07, .5, bub(480, .07, 1.2)), (.13, .3, bub(640, .06, 1.1)))
def plunge(r): return add((0, 1, soft(body(.28, 170, 65, .06, r, .9), .003)), (0, .8, bp(sweep(.30, 1600, 500, r, .8, .15), 250, 2800)), *[(.10 + .05 * i, .4 * .85 ** i, bub(300 + 90 * ((i * 3) % 5), .08, 1.2)) for i in range(6)])
def quack(r): return throat(.15, lambda u: 300 + 60 * np.sin(np.pi * u) - 50 * u, 1250, r)
def quack2(r): return throat(.15, lambda u: 360 + 60 * np.sin(np.pi * u) - 60 * u, 1400, r)
def slide_(r): return add((0, 1, bp(sweep(.34, 350, 1100, r, 1., .8), 220, 2200)), (.02, .4, lp(rubber(.30, 300, 190), 1500)))
def teeth(r): return add(*[(.05 * i, .8 + .2 * (i % 2), wood(1250 + 120 * (i % 2), r, .035)) for i in range(7)])
def gurgle(r): return add(*[(.052 * i, .9 - .06 * i, bub(330 - 22 * i + 60 * (i % 2), .10, .9)) for i in range(8)])
""" + S[b:]
for p, q in (("END = FRAMES - 30 ", "END = 1248 "), ("((.125, .15), (.4375, .13), (.6875, .15))", "((.1875, .14), (.5, .12), (.875, .14))"), ("(0, .1875, .375, .625, .8125)", "(0, .1875, .375, .75)"), ("(36, 48, 60, 64, 72)", "(39, 51, 58, 67, 70)"), ("rng(1696)", "rng(1992)"), ("'../voice/", "'../../rubberduck/voice/"), ("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")), ("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = 6.25")): assert p in S, p; S = S.replace(p, q)
S = S.split("if __name__")[0]
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

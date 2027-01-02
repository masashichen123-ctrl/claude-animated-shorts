# sound of the full Short (1305 frames): the zebra voice, an own sea-dance tune in D minor (Dorian turns, 45 frames a bar, slower for the sunset, ends on D major), short effects; the engine of the coin mixer does the rest.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1305
CUES = [
    (8, 'stroke_', -17., .1), (24, 'stroke_', -17., .1), (40, 'stroke_', -17., .1), (50, 'swish', -13., .1), (56, 'splat', -10., .2), (60, 'gull', -13., .2), (70, 'boop', -16., .2), (92, 'aah', -17., -.1), (112, 'squeak', -17., 0.), (131, 'whoosh_in', -13., 0.), (134, 'flowy', -17., 0.),
    (152, 'boop', -17., .1), (198, 'whoosh_in', -16., 0.), (211, 'plop', -10., -.1), (219, 'plop', -11., -.3), (226, 'plop', -11., .2), (231, 'uh_oh', -14., .1), (264, 'patter', -17., 0.), (274, 'swish', -15., 0.), (288, 'whoosh_in', -17., 0.), (330, 'creak', -15., -.1), (342, 'creak', -14., 0.), (346, 'pop_in', -14., 0.), (350, 'stroke_', -15., .1), (359, 'stroke_', -15., .2), (381, 'puffs', -9., -.2), (388, 'whoom', -7., -.2), (394, 'nope', -14., .2), (400, 'whoosh_in', -13., 0.),
    (410, 'whoosh_in', -15., 0.), (420, 'scratch', -18., -.2), (436, 'pop_in', -14., 0.), (489, 'knob', -11., 0.), (497, 'slam', -8., 0.), (516, 'whoosh_in', -16., -.1), (520, 'swish', -14., -.1), (524, 'splat', -5., -.1), (535, 'swish', -14., .1), (539, 'splat', -4., .1), (535, 'clack', -15., -.2), (550, 'clack', -15., .2), (557, 'whoosh_in', -16., .2), (568, 'boop', -17., .2), (578, 'slurp', -14., .1), (583, 'plop', -10., .1), (587, 'giggle', -17., .3), (591, 'splat', -12., 0.),
    (600, 'whoosh_in', -14., 0.), (607, 'steps', -14., -.2), (620, 'steps', -14., -.1), (633, 'steps', -15., 0.), (640, 'crank', -14., .1), (654, 'crank', -15., .1), (668, 'crank', -16., .1), (676, 'gull', -17., -.3), (699, 'coilz', -9., 0.), (706, 'fallw', -15., 0.),
    (718, 'low_pop', -14., 0.), (728, 'drip', -15., .2), (736, 'creak', -12., 0.), (743, 'knob', -10., 0.), (747, 'whoosh_in', -13., 0.), (757, 'sonar', -13., 0.), (763, 'swish', -16., 0.), (771, 'sonar', -13., 0.), (789, 'low_pop', -14., 0.), (802, 'heave', -15., -.1), (806, 'swish', -13., -.1), (811, 'boing', -11., -.1), (817, 'flowy', -13., 0.),
    (832, 'snore', -14., -.2), (849, 'relay', -14., 0.), (853, 'puttl', -13., -.1), (873, 'puttl', -15., -.1), (884, 'aah', -19., .1), (893, 'puttl', -16., -.1), (906, 'whoosh_in', -14., 0.), (914, 'dotz', -15., 0.), (934, 'stake', -9., -.2), (966, 'dotz', -15., .1), (975, 'pop_in', -13., .3), (1003, 'soft_ding', -10., .3), (1018, 'whoosh_in', -16., 0.), (1021, 'crank', -16., 0.), (1032, 'uh_oh', -13., 0.), (1038, 'puttl', -15., -.1), (1054, 'swish', -13., .1), (1057, 'plop', -13., 0.), (1061, 'plop', -13., -.2), (1065, 'plop', -13., .3), (1079, 'boop', -7., 0.), (1086, 'flick', -14., -.1), (1089, 'flowy', -12., 0.),
    (1104, 'boop', -17., -.2), (1126, 'hmph', -17., .2), (1144, 'thunk', -11., .1), (1158, 'groan', -12., 0.), (1163, 'page', -14., -.2), (1167, 'groan', -13., .1), (1174, 'groan', -13., -.1), (1179, 'whoosh_in', -14., 0.),
    (1192, 'tiny_ting', -17., -.1), (1212, 'gull', -18., -.3), (1232, 'flowy', -18., 0.), (1262, 'whoosh_in', -16., 0.), (1285, 'splash_', -6., 0.), (1289, 'horn', -9., 0.)]
MUSIC_DIPS = [(384, 396, -4.), (522, 528, -4.), (537, 544, -4.), (580, 588, -4.), (697, 710, -5.), (750, 788, -4.), (809, 818, -4.), (1050, 1062, -6.), (1076, 1086, -7.)]""" + S[k2:]
a = S.index("SECTIONS = ["); b = S.index("\n]\n", a) + 3
S = S[:a] + """Dm, Cx, Bb, A7x, Gx, Fx, Gm = (38, [62, 65, 69, 74]), (36, [60, 64, 67, 72]), (46, [58, 62, 65, 70]), (45, [61, 64, 67, 69]), (43, [59, 62, 67, 71]), (41, [60, 65, 69, 72]), (43, [58, 62, 67, 70])
SECTIONS = [
    (0,    135,  'pluck', [Dm, Cx, Dm], [74, 77, 81, 77, 76, 0, 79, 76, 74, 0, 69, 0]),
    (135,  405,  'reed',  [Dm, Cx, Bb, A7x, Gm, A7x], [69, 74, 76, 77, 76, 0, 72, 0, 74, 70, 0, 74, 73, 0, 69, 0, 70, 74, 79, 0, 76, 73, 69, 0]),
    (405,  585,  'pluck', [Gx, Dm, Cx, Gx], [83, 0, 79, 83, 81, 77, 0, 74, 79, 0, 76, 79, 83, 86, 0, 83]),
    (585,  720,  'vibes', [Fx, Cx, Dm], [77, 81, 84, 0, 84, 79, 0, 76, 77, 0, 81, 86]),
    (720,  810,  'reed',  [Gm, A7x], [67, 0, 70, 0, 69, 0, 73, 0]),
    (810,  1080, 'pluck', [Dm, Fx, Cx, Gx, Bb, A7x], [74, 0, 77, 81, 0, 84, 81, 0, 79, 76, 0, 72, 74, 79, 0, 83, 82, 0, 77, 74, 73, 76, 0, 79]),
    (1080, 1170, 'reed',  [Gm, A7x], [74, 70, 74, 79, 76, 73, 76, 0]),
    (1170, END,  'vibes', [Bb, Cx], [74, 77, 0, 82, 79, 0, 84, 81]),
]
def stroke_(r): return bp(sweep(.24, 700, 1900, r, 1.1, .5), 500, 3000)
def gull(r): return add((0, 1, throat(.13, lambda u: 900 - 260 * u, 1900, r)), (.17, .9, throat(.13, lambda u: 960 - 300 * u, 1900, r)), (.33, .7, throat(.17, lambda u: 900 - 340 * u, 1800, r)))
def plop(r): return add((0, 1, bub(260, .11, 1.5)), (.01, .5, body(.12, 210, 110, .025, r, .7)), (.07, .5, bub(480, .07, 1.2)), (.13, .3, bub(640, .06, 1.1)))
def puffs(r): return add(*[(.10 * i, .7 + .1 * i, soft(body(.16, 170 - 12 * i, 80, .035, r, 1.), .004)) for i in range(4)])
def coilz(r): return add((0, 1, coil(430, .34, .09, 13)), (.05, .5, coil(610, .30, .08, 17)))
def sonar(r): return soft(modal(.55, [(880, 1, .14), (1762, .15, .06)], r), .003)
def snore(r): n = ns(.42); u = np.linspace(0, 1, n); return bp(np.sign(np.sin(phase(46 - 8 * u))) * r.uniform(.8, 1, n), 180, 900) * swell(.42, .6)
def puttl(r): return add(*[(.075 * i, .8 + .1 * (i % 2), body(.08, 120, 85, .02, r, .8)) for i in range(7)], *[(.06 * i, .25, bub(420 + 60 * ((i * 3) % 5), .06, 1.1)) for i in range(8)])
def dotz(r): return add(*[(.055 * i, .9, marimba(74 + 2 * (i % 4), 1, r)) for i in range(7)])
def splash_(r): return add((0, 1, soft(body(.28, 170, 65, .06, r, .9), .003)), (0, .9, bp(sweep(.40, 1700, 600, r, .8, .2), 250, 3000)), *[(.10 + .05 * i, .35 * .85 ** i, bub(300 + 90 * ((i * 3) % 5), .08, 1.2)) for i in range(6)])
def horn(r): n = ns(.42); t = np.arange(n) / SR; return lp(sum(a * np.sin(TAU * 147 * h * t) for h, a in ((1, 1), (2, .7), (3, .5), (4, .25), (5, .15))) + .6 * np.sin(TAU * 185 * t), 1500) * swell(.42, .15)
""" + S[b:]
for p, q in (("END = FRAMES - 30 ", "END = 1282 "), ("((.125, .15), (.4375, .13), (.6875, .15))", "((.25, .15), (.4375, .11), (.75, .15))"), ("(0, .1875, .375, .625, .8125)", "(0, .25, .4375, .75)"), ("(36, 48, 60, 64, 72)", "(38, 50, 57, 62, 66)"), ("rng(1696)", "rng(1917)"), ("'../voice/", "'../../zebraships/voice/"), ("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")), ("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = 7.2")): assert p in S, p; S = S.replace(p, q)
S = S.split("if __name__")[0]
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

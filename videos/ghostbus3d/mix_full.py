# sound of the full Short (1338 frames): the coin mixer (voice always on top, ducking, limiter, effects) with this Short's voice, its own slow evening tune in D and its own cues.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1338
CUES = [
    (4, 'boop', -20., .1), (24, 'putt', -17., .2), (33, 'putt', -16., 0.), (42, 'putt', -16., -.2), (51, 'putt', -18., -.3), (65, 'shrink', -15., .1), (72, 'softbump', -15., .1), (96, 'whoosh_in', -20., -.2), (109, 'boop', -16., -.1), (135, 'tok', -10., -.1), (147, 'tok', -11., -.1), (168, 'drip', -15., 0.), (186, 'whoosh_in', -18., .2), (203, 'pop_in', -14., 0.), (216, 'honk', -18., -.1), (232, 'honk2', -20., .1), (240, 'honk2', -21., .1), (268, 'hmph', -17., 0.), (283, 'shrugb', -15., 0.),
    (314, 'whoosh_in', -17., .1), (335, 'sparkle', -17., .2), (384, 'whoosh_in', -20., 0.), (424, 'flick', -16., -.1), (437, 'giggle', -20., .2), (446, 'page', -17., 0.), (458, 'flutter', -17., -.1), (470, 'flutter', -18., .1),
    (490, 'steps', -18., -.2), (498, 'steps', -19., -.1), (508, 'idea_ding', -17., 0.), (522, 'cloth', -13., 0.), (531, 'cloth', -14., 0.), (540, 'button', -16., 0.), (546, 'button', -16., .05), (558, 'flick', -15., .1), (564, 'creak', -16., .2), (572, 'steps', -17., .2), (585, 'cloth', -18., 0.), (599, 'softbump', -13., 0.), (616, 'sparkle', -17., .2), (640, 'whoosh_in', -18., .1), (652, 'flutter', -18., .1), (671, 'boop', -18., 0.), (690, 'boop', -17., 0.), (701, 'tick_', -16., .1), (706, 'tick_', -17., .1), (730, 'low_pop', -16., 0.),
    (738, 'steps', -17., -.3), (754, 'steps', -17., 0.), (769, 'steps', -18., .3), (793, 'stretch', -17., -.2), (807, 'nope', -15., 0.), (821, 'shrugb', -17., -.2), (834, 'idea_ding', -11., .2), (849, 'clack', -14., .3), (857, 'page', -15., .1), (866, 'giggle', -20., -.1),
    (876, 'steps', -17., -.3), (889, 'heave', -18., -.2), (897, 'honk', -20., -.3), (911, 'heave', -17., -.1), (919, 'clunk', -7., -.1), (924, 'claps', -20., .2), (933, 'cloth', -18., 0.), (945, 'uh_oh', -14., 0.),
    (964, 'flutter', -17., .3), (976, 'flutter', -18., 0.), (992, 'flutter', -18., -.2), (996, 'hmph', -19., 0.), (1019, 'idea_ding', -16., -.1), (1056, 'steps', -18., 0.), (1085, 'softbump', -9., 0.), (1088, 'cloth', -17., 0.), (1111, 'hmph', -20., 0.), (1130, 'flutter', -18., -.3), (1144, 'tok', -20., -.1), (1149, 'chirp', -18., -.15), (1161, 'chirp', -19., -.1), (1172, 'chirp', -18., -.1), (1182, 'flutter', -17., -.3), (1186, 'steps', -18., .3), (1208, 'softbump', -10., .1),
    (1218, 'cloth', -19., .1), (1267, 'boop', -18., .1), (1287, 'cloth', -17., .1), (1302, 'pat_pat', -19., .1), (1309, 'cloth', -17., 0.), (1312, 'steps', -20., -.3), (1323, 'tada', -13., 0.)]
MUSIC_DIPS = [(45, 57, -6.), (60, 74, -5.), (482, 490, -4.), (676, 692, -5.), (196, 212, -4.), (596, 612, -4.), (712, 733, -3.), (912, 926, -7.), (941, 958, -5.), (1318, 1323, -3.)]""" + S[k2:]
# a new tune: slow evening walk in D, one long bar to a chord, eight quiet steps in it
a = S.index("SECTIONS = ["); b = S.index("\n]\n", a) + 3
S = S[:a] + """D_, G_, A7_, BMI, EMI, FS = (38, [57, 62, 66, 69]), (43, [55, 59, 62, 67]), (45, [55, 61, 64, 67]), (47, [54, 59, 62, 66]), (40, [55, 59, 64, 67]), (42, [57, 61, 66, 69])
SECTIONS = [
    (0, 196, 'vibes', [D_, BMI], [78, 0, 0, 76, 74, 0, 69, 0, 71, 0, 0, 74, 73, 0, 66, 0]),
    (196, 485, 'reed', [G_, D_, A7_], [71, 0, 74, 0, 79, 0, 78, 0, 74, 0, 0, 69, 66, 0, 69, 0, 73, 0, 76, 0, 74, 73, 69, 0]),
    (485, 735, 'vibes', [BMI, G_, FS], [74, 0, 78, 0, 81, 0, 78, 0, 79, 0, 0, 74, 71, 0, 74, 0, 73, 0, 0, 69, 66, 0, 0, 0]),
    (735, 872, 'pluck', [EMI, A7_], [67, 0, 71, 0, 76, 0, 74, 71, 73, 0, 76, 0, 79, 0, 76, 0]),
    (872, 961, 'pluck', [D_], [78, 0, 74, 78, 81, 0, 0, 78]),
    (961, 1124, 'vibes', [BMI, EMI], [66, 0, 0, 71, 74, 0, 73, 0, 71, 0, 0, 67, 64, 0, 0, 0]),
    (1124, END, 'reed', [G_, A7_], [74, 0, 71, 0, 74, 79, 0, 0, 76, 0, 73, 0, 76, 81, 79, 0]),
]
""" + S[b:]
def rep(a, b):
    global S
    assert a in S, a; S = S.replace(a, b)
rep("(36, 48, 60, 64, 72)): P(pluck", "(38, 50, 62, 66, 74)): P(pluck"); rep("rng(1696)", "rng(1907)"); rep("len(tune) == 4 * len(chords)", "len(tune) == 8 * len(chords)"); rep("T(f0) + i * q / 4", "T(f0) + i * q / 8"); rep("t = at(4 * k)", "t = at(8 * k)")
rep("for o in (0, .1875, .375, .625, .8125): P(wood(1500, r, .04) * .07", "for o in (.25, .75): P(wood(860, r, .04) * .04"); rep("P(tap(.05 + .03 * (i % 2), r), t + i * q / 8, -.3)", "P(tap(.022 + .014 * (i % 4 == 2), r), t + i * q / 8, -.3)"); rep("min(d * .85, .55), .08", "min(d * .92, 1.1), .07"); rep("END = FRAMES - 30", "END = 1323"); rep("((.125, .15), (.4375, .13), (.6875, .15))", "((.125, .10), (.25, .12), (.375, .10), (.625, .10), (.75, .12), (.875, .09))"); rep(".2, .3), t + .375 * q); P(", ".2, .3) * 0, t); P(")
rep("# ------------------------------------------------------------------ assembly", """# ---- bus stop sounds
def cloth(r): return add((0, 1, bp(sweep(.30, 500, 2300, r, .8, .45), 300, 3600)), (.06, .4, bp(r.standard_normal(ns(.16)), 1500, 4200) * swell(.16, .4) * .3))
def honk(r): return throat(.16, lambda u: 330 + 60 * np.sin(np.pi * u), 980, r)
def honk2(r): return throat(.09, lambda u: 620 + 160 * np.sin(np.pi * u), 1500, r)
def shrugb(r): return add((0, .8, bub(300, .10, .7)), (.13, .8, bub(250, .11, -.4)))
def stretch(r): return lp(rubber(.26, 220, 340), 1800)
def chirp(r): n = ns(.06); f = lambda a, b: np.sin(phase(a + (b - a) * np.linspace(0, 1, n))) * swell(.06, .3); return lp(add((0, .6, f(2300, 3000)), (.09, .7, f(2600, 3200)), (.18, .5, f(3000, 2300))), 4200)
# ------------------------------------------------------------------ assembly""")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../ghostbus/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = float(os.environ.get('VG', 8.35))")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

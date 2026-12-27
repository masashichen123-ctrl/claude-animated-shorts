# sound of the full Short (1299 frames): the coin mixer (voice always on top, ducking, limiter, effects) with this Short's voice, its own trotting tune in F and its own cues.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
CL = [(f, 'clop', -17. - (3. if 185 < f < 300 else 0.), .1) for f in range(132, 320, 14)] + [(f, 'clip2', -19., .2) for f in range(330, 424, 12)]
WK = [(f, 'heeltap', -17., p) for f, p in ((612, -.1), (623, 0.), (634, .1), (645, .1), (656, .2))] + [(f, 'heeltap', -19., -.1) for f in (946, 957, 967)] + [(f, 'heeltap', -20., .1) for f in (1036, 1047, 1058, 1069)]
S = S[:i] + """FRAMES = 1299
CUES = [
    (2, 'sparkle', -17., 0.), (31, 'tada', -14., 0.), (50, 'tok', -17., -.1), (57, 'tok', -18., -.1), (68, 'glass_drop', -15., .2), (91, 'whoosh_in', -14., .2), (98, 'pop_in', -14., .3), (109, 'neigh', -13., .3), (126, 'whoosh_in', -17., 0.),
    (157, 'hey2', -18., 0.), (188, 'rise', -17., 0.), (203, 'sparkle', -17., 0.), (218, 'whoosh_in', -18., 0.), (239, 'locked', -7., 0.), (262, 'boop', -17., .1), (284, 'whoosh_in', -18., 0.), (306, 'giggle', -17., 0.),
    (440, 'tiptoe', -17., -.1), (468, 'aah', -18., -.1), (497, 'uh_oh', -18., -.1), (531, 'gotcha', -9., 0.), (536, 'sparkle', -14., 0.), (556, 'whoosh_in', -17., 0.),
    (575, 'heave', -17., .1), (586, 'heeltap', -12., .2), (590, 'heeltap', -12., 0.), (594, 'heeltap', -12., -.2), (598, 'claps', -21., 0.), (648, 'boing', -13., .1), (658, 'hey2', -17., -.1),
    (679, 'squelch', -11., .1), (686, 'groan', -15., .1), (694, 'groan', -14., .1), (700, 'cork', -7., .1), (706, 'boing', -16., 0.), (714, 'uh_oh', -17., 0.),
    (724, 'flutter', -18., -.2), (739, 'flutter', -18., .2), (755, 'flutter', -19., -.2), (771, 'rise', -18., .1), (777, 'sparkle', -14., .1), (787, 'flutter', -19., .2), (806, 'giggle', -16., 0.), (822, 'flutter', -19., -.2),
    (833, 'fanfare', -16., 0.), (866, 'tiny_ting', -16., 0.), (901, 'whoosh_in', -18., 0.), (917, 'sparkle', -13., 0.), (938, 'whoosh_in', -17., .2),
    (970, 'tiny_ting', -18., 0.), (978, 'stone', -16., .2), (986, 'nope', -10., .1), (1001, 'swish', -14., 0.), (1009, 'hmph', -17., -.1), (1022, 'whoosh_in', -19., .2),
    (1042, 'sparkle', -18., 0.), (1056, 'giggle', -20., .1), (1100, 'softbump', -14., .1), (1104, 'softbump', -15., -.1), (1112, 'groan', -16., 0.), (1127, 'rub', -16., .1), (1138, 'rub2', -17., -.1), (1153, 'rub', -17., 0.), (1162, 'hmph', -17., 0.),
    (1173, 'dash', -11., 0.), (1175, 'tada', -10., 0.), (1181, 'shoefall', -11., .1), (1188, 'shoefall', -13., -.1),
    (1194, 'whoosh_in', -18., 0.), (1202, 'rub2', -18., -.2), (1220, 'yowl', -17., -.2), (1229, 'rub', -19., -.2), (1250, 'creak', -18., -.1), (1257, 'swish', -14., 0.), (1259, 'neigh2', -12., .3), (1267, 'drip', -15., .3), (1274, 'drip', -16., .3),
    (1280, 'whoosh_in', -16., 0.), (1287, 'boop', -15., 0.)] + """ + repr(CL + WK) + """
CUES.sort(key=lambda c: c[0])
MUSIC_DIPS = [(97, 104, -4.), (236, 246, -5.), (506, 531, -5.), (647, 655, -4.), (680, 703, -5.), (718, 746, -4.), (984, 992, -4.), (1141, 1174, -5.), (1249, 1264, -8.)]""" + S[k2:]
# a different tune: a light trot in F, a turn to D minor on the ride, a stately reed for the court
a = S.index("SECTIONS = ["); b = S.index("\n]\n", a) + 3
S = S[:a] + """F6, BB, C9, DMI, GMI, AMI, AA = (41, [57, 60, 65, 67]), (46, [58, 62, 65, 69]), (36, [58, 62, 64, 67]), (38, [57, 62, 65, 69]), (43, [58, 62, 65, 67]), (45, [57, 60, 64, 67]), (45, [57, 61, 64, 67])
SECTIONS = [
    (0, 130, 'pluck', [F6, BB, C9], [77, 0, 81, 84, 82, 0, 77, 74, 76, 79, 0, 72]),
    (130, 322, 'vibes', [DMI, GMI, DMI, AA], [74, 77, 81, 0, 82, 81, 79, 0, 77, 0, 74, 77, 76, 73, 76, 0]),
    (322, 441, 'reed', [F6, BB, C9], [72, 77, 0, 81, 79, 77, 0, 74, 76, 0, 79, 0]),
    (441, 559, 'pluck', [GMI, AMI, C9], [70, 0, 74, 0, 72, 0, 76, 0, 79, 0, 82, 84]),
    (559, 722, 'reed', [F6, DMI, GMI, C9], [81, 79, 77, 0, 74, 0, 77, 76, 74, 0, 70, 0, 67, 0, 64, 0]),
    (722, 835, 'vibes', [BB, F6, C9], [82, 0, 81, 77, 81, 0, 77, 72, 79, 0, 76, 0]),
    (835, 953, 'reed', [F6, C9, F6], [77, 0, 72, 77, 79, 0, 76, 0, 81, 79, 77, 0]),
    (953, 1030, 'pluck', [DMI, AA], [74, 0, 69, 0, 73, 0, 69, 76]),
    (1030, 1175, 'vibes', [BB, C9, AMI, DMI], [77, 0, 82, 81, 79, 0, 76, 0, 72, 0, 76, 0, 74, 0, 69, 0]),
    (1175, END, 'pluck', [F6, BB, C9], [84, 81, 77, 81, 82, 0, 77, 0, 79, 0, 76, 0]),
]
""" + S[b:]
S = S.replace("(36, 48, 60, 64, 72)): P(pluck", "(41, 53, 60, 65, 69)): P(pluck").replace("# (from, to, lead", "# from, to, lead").replace("rng(1696)", "rng(1599)")
# off-beat hoof feel instead of the clave
S = S.replace("for o in (0, .1875, .375, .625, .8125): P(wood(1500, r, .04) * .07", "for o in (0, .125, .25, .5, .625, .75): P(wood(980 if o in (0, .5) else 1240, r, .04) * .07")
S = S.replace("# ------------------------------------------------------------------ assembly", """# ---- horse and heel sounds
def hoof(f, r): return add((0, 1, wood(f, r, .07)), (0, .7, body(.07, f * .42, f * .28, .014, r, .5)))
def clop(r): return add(*[(o, g, hoof(f, r)) for o, g, f in ((0, .8, 620), (.085, .7, 700), (.22, 1, 560))])
def clip2(r): return add((0, 1, hoof(640, r)), (.19, .8, hoof(560, r)))
def heeltap(r): return add((0, 1, wood(1180, r, .05)), (.045, .6, wood(860, r, .05)), (0, .4, body(.06, 260, 170, .010, r, .4)))
def neigh(r): return throat(.62, lambda u: 620 + 260 * np.sin(np.pi * u ** .5) - 240 * u + 46 * np.sin(TAU * 7.5 * u) * u, 1250, r)
def neigh2(r): return throat(.30, lambda u: 470 + 160 * u + 34 * np.sin(TAU * 5 * u), 1050, r)
def locked(r): return add((0, .8, iron(980, .018, .16, r)), (0, 1, wood(760, r, .08)), (.055, 1, body(.12, 230, 140, .022, r, .6)), (.055, .8, iron(1320, .022, .18, r)))
def squelch(r): return add((0, 1, soft(body(.2, 200, 85, .04, r, 1.), .004)), (.03, .6, bub(260, .14, -.5)), (.11, .5, bub(190, .12, 1.4)), (.0, .4, bp(sweep(.24, 1200, 500, r, 1.3, .3), 300, 2200)))
def glass_drop(r): return add((0, .5, bp(sweep(.24, 1700, 600, r, 1., .4), 350, 3000)), *[(.20 + .035 * i, .6 * .8 ** i, glass(1700 + 260 * ((i * 2) % 5), r, .03, .14)) for i in range(6)])
def shoefall(r): return add(*[(.055 * i + r.uniform(0, .02), r.uniform(.5, 1), add((0, 1, wood(r.uniform(600, 1100), r, .06)), (0, .5, body(.07, 210, 130, .014, r, .6)))) for i in range(7)])
def fanfare(r): return add(*[(o, g, clarinet(n, d, .8, r)) for o, n, d, g in ((0, 65, .09, .7), (.12, 65, .09, .7), (.24, 69, .10, .8), (.37, 72, .26, 1))])
# ------------------------------------------------------------------ assembly""")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../highheels/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = float(os.environ.get('VG', 6.0))")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

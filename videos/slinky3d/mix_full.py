# sound of the full Short (1096 frames): the coin mixer (voice always on top, ducking, limiter, effects) with this Short's voice, its own tune in G and its own cues.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1096
CUES = [
    (1, 'slink', -16., 0.), (13, 'slink', -17., 0.), (25, 'slink', -18., 0.), (37, 'slink', -16., 0.), (49, 'slink', -15., 0.), (55, 'sparkle', -15., 0.), (66, 'settle', -14., 0.),
    (79, 'whoosh_in', -17., 0.), (94, 'creak', -19., -.2), (110, 'creak', -20., .1), (141, 'creak', -20., .1), (160, 'strum', -16., .2), (173, 'creak', -20., -.2), (190, 'strum', -17., .2), (204, 'creak', -19., .1), (223, 'tiny_ting', -17., -.2), (236, 'creak', -19., -.2), (252, 'soft_ding', -16., -.1),
    (277, 'hmph', -17., 0.), (292, 'thunk', -8., .1), (296, 'slink', -13., .1), (305, 'softbump', -11., .2), (317, 'slink', -14., .1), (326, 'softbump', -12., .2), (338, 'slink', -14., .1), (347, 'softbump', -12., .2), (359, 'slink', -15., .1), (370, 'settle', -11., .1), (376, 'idea_ding', -12., 0.), (388, 'claps', -19., -.1),
    (398, 'steps', -13., -.2), (406, 'steps', -13., 0.), (411, 'slam', -10., .1), (419, 'hey2', -14., .3), (436, 'strum', -16., 0.), (450, 'slink', -17., -.1), (464, 'idea_ding', -14., .1), (472, 'slink', -16., -.1), (485, 'claps', -18., .3), (493, 'steps', -14., 0.), (504, 'steps', -15., .2), (510, 'whoosh_in', -18., .1),
    (523, 'heave', -13., 0.), (534, 'thud', -11., 0.), (541, 'groan', -14., 0.), (549, 'flop', -13., 0.), (555, 'ratchet', -17., .1), (559, 'boing', -7., .1), (573, 'rattle', -17., .5), (576, 'slink', -14., .1), (584, 'sparkle', -14., .1), (588, 'whoosh_in', -18., .2),
    (597, 'page', -12., 0.), (603, 'flutter', -14., 0.), (610, 'flutter', -15., 0.), (617, 'flutter', -15., 0.), (630, 'pop_in', -13., 0.), (638, 'steps', -18., -.4), (645, 'tada', -14., 0.),
    (669, 'whoosh_in', -18., 0.), (678, 'steps', -17., -.2), (692, 'steps', -17., 0.), (714, 'scratch', -16., .1), (723, 'hmph', -15., .1), (738, 'pats', -16., .2), (742, 'shrink', -12., 0.), (753, 'flop', -13., 0.),
    (764, 'sparkle', -15., -.2), (778, 'steps', -18., -.3), (797, 'steps', -18., .3), (820, 'steps', -18., .2), (845, 'boop', -16., -.2), (866, 'thunk', -11., -.2), (898, 'boop', -11., -.2), (900, 'slink', -14., -.2), (908, 'slink', -14., -.1), (917, 'slink', -14., 0.), (921, 'aah', -17., .1), (925, 'slink', -14., .1), (934, 'settle', -11., .2),
    (930, 'claps', -15., .1), (939, 'claps', -15., -.1), (944, 'whoosh_in', -15., .2), (952, 'swipe', -12., .4), (954, 'swipe', -13., -.4), (957, 'swipe', -13., .3), (963, 'swipe', -13., .3), (966, 'swipe', -12., -.3), (971, 'uh_oh', -13., 0.), (977, 'pats', -17., .1),
    (985, 'whoosh_in', -18., 0.), (996, 'stretch', -15., 0.), (1013, 'stretch', -15., 0.), (1029, 'zing', -8., 0.), (1040, 'thunk', -9., 0.), (1042, 'settle', -13., 0.), (1044, 'steps', -15., .1), (1056, 'steps', -15., .1), (1066, 'steps', -16., .1), (1078, 'tiny_ting', -16., .1), (1084, 'boop', -12., .1), (1086, 'slink', -14., 0.)]
MUSIC_DIPS = [(290, 298, -4.), (368, 376, -5.), (546, 562, -3.), (709, 756, -6.), (897, 902, -4.), (966, 984, -8.), (1028, 1044, -5.)]""" + S[k2:]
# a different tune: quick stroll in G, one chord every 1.3 to 1.6 s
a = S.index("SECTIONS = ["); b = S.index("\n]\n", a) + 3
S = S[:a] + """GM, C6, D7, EMm, AMm, BMm = (43, [59, 62, 67, 71]), (36, [60, 64, 67, 69]), (38, [60, 62, 66, 69]), (40, [59, 64, 67, 71]), (45, [57, 60, 64, 67]), (47, [59, 62, 66, 69])
SECTIONS = [
    (0, 78, 'pluck', [GM, D7], [79, 83, 86, 0, 84, 81, 78, 0]),
    (78, 271, 'vibes', [GM, C6, AMm, D7], [74, 0, 79, 78, 76, 0, 79, 0, 76, 72, 0, 74, 78, 0, 81, 0]),
    (271, 398, 'pluck', [EMm, C6, D7], [83, 79, 76, 0, 79, 76, 72, 0, 74, 78, 81, 86]),
    (398, 501, 'reed', [GM, C6], [79, 0, 83, 81, 79, 76, 0, 79]),
    (501, 595, 'pluck', [AMm, D7], [72, 76, 0, 81, 78, 0, 74, 0]),
    (595, 669, 'vibes', [C6, D7], [76, 79, 84, 0, 81, 0, 86, 0]),
    (669, 763, 'reed', [EMm, BMm], [71, 0, 67, 0, 66, 0, 62, 0]),
    (763, 949, 'vibes', [GM, EMm, C6, D7], [86, 0, 83, 79, 83, 0, 79, 76, 79, 0, 76, 79, 78, 81, 0, 86]),
    (949, 1066, 'pluck', [C6, AMm, D7], [84, 0, 79, 76, 81, 0, 76, 72, 74, 78, 81, 0]),
]
""" + S[b:]
S = S.replace("(36, 48, 60, 64, 72)): P(pluck", "(43, 55, 62, 67, 71)): P(pluck").replace("# (from, to, lead", "# from, to, lead")
S = S.replace("# ------------------------------------------------------------------ assembly", """# ---- spring sounds: rings laying themselves down one after the other
def ring_(f, r, tau=.016): return soft(modal(.10, [(f, 1, tau), (f * 1.62, .6, tau * .7), (f * 2.7, .3, tau * .5)], r), .0015)
def slink(r): return add(*[(.034 * i + .0012 * i * i, .45 + .55 * np.sin(np.pi * (i + 1) / 10), ring_(1250 + 95 * i if i < 5 else 1720 - 80 * (i - 4), r)) for i in range(9)], (.02, .35, bp(sweep(.30, 900, 2100, r, 1.1, .5), 600, 3200)))
def settle(r): return add((0, .8, body(.12, 200, 120, .024, r, .5)), *[(.03 * i, .8 * .8 ** i, ring_(1150 + 60 * (i % 3), r)) for i in range(7)])
def strum(r): return add(*[(.022 * i, .7, ring_(1500 + 70 * i, r, .012)) for i in range(5)])
def flop(r): return add((0, .8, soft(body(.2, 170, 90, .04, r, .7), .004)), *[(.03 + .036 * i, .6 * .85 ** i, ring_(980 - 40 * i, r)) for i in range(6)])
def stretch(r): return lp(add((0, .5, rubber(.36, 260, 430)), *[(.05 * i, .5, ring_(1000 + 60 * i, r)) for i in range(7)]), 3400)
def zing(r): return add((0, .9, bp(sweep(.34, 700, 3000, r, 1.1, .6), 450, 3600)), (0, .7, web_snap(r)), *[(.04 + .026 * i, .5, ring_(1100 + 110 * i, r, .012)) for i in range(10)])
def swipe(r): return add((0, .7, bp(sweep(.17, 700, 2200, r, 1., .5), 400, 3400)), (.03, .8, body(.09, 230, 150, .016, r, .8)), (.05, .5, ring_(1400, r)))
# ------------------------------------------------------------------ assembly""")
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../slinky/voice")).replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = 6.35")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

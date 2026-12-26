# sound of the full Short "cottoncandy" (1273 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues and its own tune,
# a little fairground rag in G (4/4, one bar = 56 frames, 129 bpm).   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1273; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (6, 'flutter', -18., .1), (12, 'slurp', -18., .1), (38, 'flutter', -14., -.1), (45, 'creak', -17., -.1), (58, 'pop_in', -9., -.1), (66, 'swish', -15., -.2), (88, 'scratch', -15., 0.), (99, 'scratch', -15., 0.), (110, 'scratch', -16., 0.), (117, 'soft_ding', -14., .1), (124, 'whoosh_in', -12., 0.),
    (160, 'scratch', -17., -.1), (172, 'scratch', -17., -.1), (199, 'steps', -16., .3), (212, 'steps', -17., .3), (232, 'pats', -14., 0.), (238, 'sparkle', -15., 0.), (254, 'thump', -11., 0.), (258, 'thud', -12., 0.), (262, 'tin_clang', -12., 0.), (267, 'gear_clonk', -12., 0.), (273, 'whoosh_in', -14., 0.),
    (284, 'coins', -19., .1), (292, 'tick_', -17., -.2), (298, 'tick_', -17., .2), (305, 'boop', -17., 0.), (311, 'ratchet', -15., 0.), (324, 'ratchet', -16., .1), (342, 'arrow', -13., 0.), (350, 'swish', -14., .3), (366, 'boop', -15., -.2), (372, 'boop', -15., .2), (381, 'flutter', -13., 0.),
    (398, 'pop_in', -15., 0.), (410, 'whoom', -8., 0.), (421, 'boop', -14., .3), (430, 'giggle', -18., .3), (438, 'boop', -17., .3), (451, 'boop', -17., .3), (456, 'sparkle', -13., 0.), (464, 'boop', -17., .3), (474, 'swish', -15., -.2), (490, 'scratch', -13., -.2), (497, 'scratch', -14., -.2), (504, 'soft_ding', -14., -.2), (513, 'hmph', -13., .3), (537, 'softbump', -13., .3),
    (540, 'whoosh_in', -13., 0.), (562, 'tada', -16., 0.), (609, 'pock', -11., .2), (625, 'coins', -12., .3), (674, 'page', -14., -.3), (689, 'tiny_ting', -10., -.2), (700, 'tiny_ting', -9., -.1), (707, 'coins', -17., -.2), (722, 'steps', -15., -.3), (741, 'groan', -15., 0.), (752, 'tick_', -15., .1), (758, 'tick_', -15., .1),
    (767, 'gotcha', -8., 0.), (773, 'arrow', -14., 0.), (780, 'steps', -13., .4), (788, 'steps', -13., -.4), (800, 'pop_in', -13., .2), (808, 'pop_in', -14., -.2), (817, 'pop_in', -14., .3), (826, 'pop_in', -14., -.3), (836, 'pop_in', -14., .1), (845, 'whoosh_in', -11., 0.),
    (861, 'whoosh_in', -15., -.2), (870, 'tick_', -14., -.2), (875, 'tick_', -14., -.2), (880, 'tick_', -14., -.2), (885, 'tick_', -14., -.2), (890, 'tick_', -15., -.2), (896, 'ratchet', -15., .2), (914, 'ratchet', -15., .2), (927, 'ratchet', -16., .2), (943, 'gear_clonk', -10., .2), (948, 'sparkle', -16., .2), (966, 'boop', -15., -.3), (983, 'boop', -15., .3), (1015, 'catch', -11., 0.), (1017, 'whoom', -11., 0.),
    (1043, 'creak', -15., 0.), (1052, 'swish', -14., 0.), (1063, 'soft_ding', -14., -.1), (1072, 'thump', -9., .2), (1077, 'whoosh_in', -13., .1), (1096, 'boop', -17., -.2), (1104, 'boop', -17., .2), (1125, 'clunk', -12., 0.), (1134, 'bite', -15., -.2), (1143, 'scratch', -15., .2), (1156, 'pock', -7., 0.), (1160, 'coins', -13., 0.), (1172, 'whoosh_in', -14., 0.),
    (1186, 'swish', -16., .3), (1201, 'tick_', -15., -.3), (1209, 'tick_', -15., -.3), (1217, 'tick_', -15., -.3), (1235, 'hmph', -13., .1), (1250, 'whoosh_in', -11., .1), (1254, 'swish', -16., -.3), (1258, 'giggle', -15., .1), (1265, 'softbump', -14., .1)]
MUSIC_DIPS = [(58, 82, -4.), (408, 420, -4.), (488, 500, -3.), (764, 776, -5.), (1064, 1082, -8.), (1154, 1162, -3.)]""" + S[k2:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''BAR = 56
CH = dict(G=(43, [59, 62, 67]), D7=(38, [60, 62, 66]), C=(36, [60, 64, 67]), Em=(40, [59, 64, 67]), Am=(45, [60, 64, 69]), A7=(45, [61, 64, 67]), B7=(47, [59, 63, 69]), E7=(40, [59, 62, 68]), G7=(43, [59, 65, 67]), Cm=(36, [60, 63, 67]))
# bars: (first bar, lead, chords, melody as one string per bar; eight eighths, . = rest, numbers = notes)
PARTS = [
    (0,  'pizz', 'G E7', ['79 . 83 79 . 86 . .', '80 . 83 80 . 76 . 74']),
    (2,  'reed', 'Am D7 G', ['72 . 76 72 . 69 . .', '66 . 69 72 . 74 . 78', '79 . . 74 . 71 . .']),
    (5,  'bell', 'C Cm', ['76 79 84 79 76 79 84 .', '75 79 84 79 75 79 87 .']),
    (7,  'reed', 'G E7 A7', ['86 . 83 79 . 83 . .', '80 . 76 80 . 83 . .', '81 . 79 76 . 73 . 74']),
    (10, 'fair', 'G B7 Em G7 C', ['74 79 . 83 . 79 74 .', '75 78 . 83 . 81 78 .', '76 79 . 83 . 88 83 .', '86 . 83 . 79 . 77 .', '76 . 72 76 . 79 . .']),
    (15, 'pizz', 'Em Am B7 Em', ['64 . 67 71 . 67 . .', '69 . 72 76 . 72 . .', '71 . 75 78 . 81 . .', '79 . 76 . 71 . 67 .']),
    (19, 'fair', 'C A7', ['72 76 . 79 . 84 79 .', '81 . 79 76 . 73 . .']),
    (21, 'pizz', 'D7', ['74 . 78 . 81 . 84 .'])]
def music():
    r = rng(1897); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 8
    bell = lambda n, v: modal(.5, [(m2f(n), 1, .16), (m2f(n) * 2.76, .22, .06), (m2f(n) * 5.4, .06, .02)], r) * np.minimum(1, np.arange(ns(.5)) / 70) * v
    for b0, lead, chs, tune in PARTS:
        for k, (c, bar) in enumerate(zip(chs.split(), tune)):
            t = T((b0 + k) * BAR); root, tri = CH[c]; fifth = root + 7 if root < 43 else root - 5; lo = 12 if root < 40 else 0
            for o, n, v in ((0, root + lo, .46), (4, fifth + (12 if fifth < 40 else 0), .38)): P(pluck(m2f(n), v, r, .34, .3), t + o * e)
            for o in (2, 6):
                P(tap(.05, r), t + o * e, -.3)
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .13, r, .15, .4), t + o * e + .005 * j, -.35 + .14 * j)
            q = [0 if x == '.' else int(x) for x in bar.split()]
            for i, nn in enumerate(q):
                if not nn: continue
                d = next((j for j in range(i + 1, 8) if q[j]), 8) - i; at = t + i * e + (.10 * e if i % 2 else 0)
                if lead == 'reed': P(clarinet(nn - 12 if nn > 80 else nn, min(d * e * .85, .55), .080, r), at, .15)
                elif lead == 'pizz': P(pluck(m2f(nn), .34, r, .35, .5), at, .2); P(marimba(nn - 12, .09, r), at, .2)
                elif lead == 'bell': P(bell(nn, .16), at, .25 * (-1) ** i)
                else: P(clarinet(nn, min(d * e * .8, .4), .065, r), at, .1); P(bell(nn + 12 if nn < 80 else nn, .08), at, .3)
    for j, nn in enumerate((43, 55, 59, 62, 67, 71)): P(pluck(m2f(nn), .26 if j else .40, r, .3, .45), T(1232) + .02 * j, -.3 + .12 * j)
    P(bell(79, .15), T(1232) + .12, .2)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")).replace("'../voice/", "'../../cottoncandy/voice/")
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 6.0).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

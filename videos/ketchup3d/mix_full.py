# sound of the full Short "ketchup" (1278 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues and its own tune,
# a medicine-show two-step in D (straight eighths, 4/4, 20 bars, about 113 bpm) that creeps into B minor for the empty pill and the secret.
# python3 mix_full.py -> full_mix.wav   (numpy + scipy: the Blender python environment has them)
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1278; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (3, 'soft_ding', -15., 0.), (12, 'boop', -15., 0.), (39, 'splat', -8., 0.), (46, 'boing', -14., 0.), (66, 'whoosh_in', -14., 0.), (80, 'swish', -16., 0.), (109, 'tada', -16., 0.), (124, 'pop1', -15., -.1), (134, 'pop2', -15., .1), (150, 'pop3', -15., -.1), (168, 'boing', -14., 0.), (183, 'sparkle', -14., .1), (202, 'soft_ding', -13., .2),
    (212, 'steps', -16., -.2), (228, 'uh_oh', -14., -.2), (243, 'catch', -9., -.1), (249, 'squeak', -16., -.1), (268, 'steps', -17., .2), (290, 'catch', -9., .2), (298, 'rumble', -15., 0.), (302, 'roll', -13., 0.), (308, 'thump', -14., -.2), (313, 'thump', -14., .2), (319, 'whoosh_in', -12., 0.),
    (327, 'swish', -15., 0.), (337, 'boop', -16., -.1), (361, 'clunk', -9., 0.), (363, 'sparkle', -13., 0.), (386, 'patter', -15., .2), (403, 'cork', -9., 0.), (405, 'pop1', -13., -.2), (409, 'pop2', -13., .2), (413, 'pop3', -13., -.1), (420, 'catch', -14., -.2), (425, 'catch', -14., .2), (436, 'whoosh_in', -11., 0.),
    (447, 'swish', -15., 0.), (456, 'tada', -16., -.1), (467, 'boing', -10., .3), (476, 'boing', -11., -.3), (484, 'boing', -11., .3), (491, 'boing', -12., 0.), (498, 'steps', -15., 0.), (512, 'pop1', -12., -.3), (516, 'pop2', -12., .3), (533, 'swish', -15., .1), (545, 'nope', -14., -.2), (566, 'steps', -17., .3),
    (588, 'boop', -15., 0.), (602, 'squeak', -16., .1), (618, 'tiny_ting', -14., 0.), (662, 'creak', -15., .1), (673, 'cork', -11., .1), (681, 'flutter', -12., 0.), (696, 'flutter', -14., -.1), (713, 'softbump', -14., .1), (719, 'thud', -10., 0.), (740, 'nope', -13., -.2), (764, 'flutter', -17., .1), (777, 'thump', -14., 0.), (781, 'thump', -14., .2), (790, 'steps', -15., -.1), (800, 'steps', -17., .2),
    (817, 'creak', -14., 0.), (826, 'slide', -13., -.3), (832, 'clack', -9., -.3), (838, 'clack', -10., .3), (844, 'clack', -10., -.3), (849, 'clack', -11., .3), (855, 'crash', -13., 0.), (859, 'patter', -17., .1), (866, 'steps', -17., 0.), (883, 'boop', -13., 0.), (890, 'curtain', -13., 0.),
    (906, 'clunk', -12., 0.), (912, 'tiptoe', -16., 0.), (934, 'tiny_ting', -14., 0.), (957, 'boop', -15., 0.), (988, 'pop1', -12., 0.), (1000, 'uh_oh', -14., 0.), (1021, 'curtain', -11., 0.), (1029, 'steps', -17., .2), (1044, 'clack', -17., -.1), (1052, 'pop3', -8., -.1), (1055, 'squeak', -15., -.1), (1059, 'steam', -13., .1), (1064, 'slide', -14., .1), (1073, 'thud', -7., .1),
    (1083, 'swish', -14., 0.), (1101, 'thump', -8., 0.), (1115, 'swish', -15., 0.), (1127, 'soft_ding', -11., .1), (1139, 'swish', -13., 0.), (1154, 'flutter', -17., 0.), (1161, 'tada', -11., 0.), (1172, 'whoosh_in', -13., 0.),
    (1186, 'splat', -14., 0.), (1200, 'splat', -15., 0.), (1213, 'squeak', -15., 0.), (1227, 'splat', -13., 0.), (1235, 'thud', -13., 0.), (1244, 'steps', -17., .2), (1254, 'idea_ding', -14., 0.), (1262, 'swish', -14., 0.), (1268, 'tiny_ting', -13., 0.)]
MUSIC_DIPS = [(672, 734, -8.), (815, 824, -6.), (985, 1002, -8.), (1050, 1057, -5.), (1230, 1246, -8.)]""" + S[k2:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''BAR = 1278 / 20
CH = dict(D=(38, [57, 62, 66]), A7=(45, [57, 61, 67]), G=(43, [59, 62, 67]), E7=(40, [56, 62, 64]), Bm=(47, [59, 62, 66]), Fs=(42, [58, 61, 64]), Em=(40, [59, 64, 67]), D7=(38, [57, 60, 66]), Gm=(43, [58, 62, 67]))
# (lead, chord of the first half, chord of the second half, eight straight eighths; . = rest)
TUNE = [('banj', 'D', 'D', '74 . 69 74 78 . 74 .'), ('banj', 'G', 'A7', '79 78 76 . 73 . 69 .'), ('banj', 'D', 'D', '66 69 74 . 78 76 74 .'), ('banj', 'G', 'D', '71 74 79 . 78 . 74 .'), ('cla', 'Em', 'A7', '. . 67 . 64 . 61 .'),
    ('mar', 'D', 'D7', '78 . 81 . 78 76 74 .'), ('mar', 'G', 'A7', '79 83 86 . 85 . 81 .'),
    ('banj', 'D', 'E7', '74 78 81 . 80 . 76 .'), ('banj', 'A7', 'D', '73 76 81 79 78 . 74 .'), ('piz', 'Bm', 'Bm', '. . 59 . 62 . 66 .'), ('piz', 'Bm', 'Fs', '65 . 66 . 61 . . .'), ('cla', 'Em', 'Fs', '64 . 67 . 66 . . .'),
    ('cla', 'Bm', 'E7', '71 . 69 . 68 . 64 .'), ('banj', 'G', 'A7', '83 79 74 . 73 69 64 .'), ('piz', 'Bm', 'Fs', '. 59 . 62 . 66 . 61'), ('piz', 'Bm', 'Fs', '. 71 . 69 . 66 . 61'), ('mar', 'G', 'D', '. . 71 74 78 . 81 .'),
    ('banj', 'D', 'G', '78 . 81 . 83 . 79 .'), ('mar', 'E7', 'A7', '80 83 88 . 85 83 81 .'), ('banj', 'G', 'A7', '79 . 74 . 73 76 79 81')]
def music():
    r = rng(1834); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); q = T(BAR) / 4; at = lambda i: q * i / 2
    for k, (lead, c0, c1, tune) in enumerate(TUNE):
        t = T(k * BAR); soft = k in (4, 9, 10, 11, 14, 15, 16)
        for h, c in ((0, c0), (1, c1)):
            root, tri = CH[c]; P(pluck(m2f(root), .44, r, .40, .3), t + 2 * h * q)
            if not soft: P(pluck(m2f(root - 5 if root > 42 else root + 7), .34, r, .34, .3), t + (2 * h + 1) * q)
            for b_ in ((.5,) if soft else (.5, 1.5)):
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .12, r, .12, .5), t + (2 * h + b_) * q + .006 * j, -.35 + .14 * j)
        if not soft: [P(tap(.045 if i % 4 == 2 else .024, r), t + at(i), .32) for i in (0, 2, 3, 4, 6)]
        n = [0 if x == '.' else int(x) for x in tune.split()]
        for i, nn in enumerate(n):
            if not nn: continue
            d = next((j for j in range(i + 1, 8) if n[j]), 8); L = at(d) - at(i) if d < 8 else 4 * q - at(i)
            if lead == 'cla': P(clarinet(nn, min(L * .85, .62), .085, r), t + at(i), .15)
            elif lead == 'piz': P(pluck(m2f(nn), .32, r, .34, .5), t + at(i), .2); P(marimba(nn, .08, r), t + at(i), .2)
            elif lead == 'banj': P(pluck(m2f(nn), .30, r, .22, .75), t + at(i), .2); P(pluck(m2f(nn - 12), .13, r, .20, .6), t + at(i) + .012, .1)
            else: P(marimba(nn, .19, r), t + at(i), .2); P(pluck(m2f(nn - 12), .12, r, .25, .5), t + at(i), .05)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio"))
for q in ("voice.wav", "words.json"): n = "os.path.join(HERE, '../voice/%s')" % q; assert n in S, n; S = S.replace(n, repr(os.path.join(H, "../ketchup/voice", q)))
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 6.0).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

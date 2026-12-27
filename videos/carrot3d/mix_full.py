# sound of the full Short "carrot" (1312 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues and its own tune,
# a garden jig in F (6/8, 28 bars, about 77 dotted beats a minute): a dorian turn for old Asia, a pompous march for the theatre, bare plucks for the archive and the rain.
# python3 mix_full.py -> full_mix.wav   (numpy + scipy: the Blender python environment has them)
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1312; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (2, 'boop', -15., 0.), (29, 'soft_ding', -12., 0.), (60, 'pop1', -11., -.3), (89, 'pop3', -11., .3), (104, 'softbump', -13., .2), (110, 'boing', -15., .1),
    (150, 'steps', -17., 0.), (168, 'steps', -17., -.1), (200, 'cork', -11., -.1), (232, 'cork', -11., .1), (247, 'giggle', -17., .2),
    (262, 'swish', -15., 0.), (276, 'chomp', -13., -.1), (299, 'boing', -13., -.1), (306, 'boing', -13., 0.), (313, 'boing', -13., .1), (311, 'drip', -12., 0.), (318, 'drip', -12., 0.), (325, 'drip', -12., .1), (330, 'flowy', -15., 0.), (346, 'low_pop', -8., .1), (367, 'gulp', -8., .1), (380, 'flowy', -15., 0.),
    (394, 'bigpop', -10., 0.), (404, 'softbump', -13., 0.), (411, 'sparkle', -16., 0.), (470, 'patter', -16., -.3), (478, 'steps', -16., .3), (500, 'stake', -11., 0.), (523, 'cork', -9., 0.), (535, 'soft_ding', -11., 0.), (550, 'whoosh_in', -14., .1), (562, 'thump', -13., .4), (566, 'patter', -18., 0.), (577, 'pop1', -14., -.2), (581, 'pop3', -14., .2), (593, 'cork', -9., 0.), (599, 'bigpop', -12., 0.), (609, 'softbump', -12., 0.), (626, 'sparkle', -11., 0.), (649, 'balloon', -12., 0.), (662, 'tada', -10., 0.), (674, 'whoosh_in', -14., 0.),
    (686, 'curtain', -11., 0.), (738, 'slide', -14., -.2), (746, 'clack', -13., -.2), (764, 'creak', -15., -.1), (776, 'tada', -12., -.1), (797, 'claps', -13., 0.), (806, 'curtain', -11., 0.), (820, 'whoosh_in', -14., .2),
    (838, 'tiptoe', -16., 0.), (855, 'slide', -12., .1), (859, 'clack', -10., .1), (865, 'flutter', -13., .2), (878, 'nope', -12., 0.), (890, 'whoosh_in', -15., .2), (920, 'bite', -7., 0.), (926, 'chomp', -12., 0.),
    (938, 'hops', -14., -.1), (951, 'boing', -14., 0.), (967, 'tada', -9., 0.), (983, 'whoosh_in', -14., .2), (992, 'pop1', -12., -.2), (998, 'pop3', -12., .2), (1003, 'pop2', -12., 0.), (1008, 'pop1', -12., .3), (1013, 'pop3', -12., -.3), (1019, 'popcorn', -14., 0.), (1032, 'whoosh_in', -14., .2), (1048, 'drip', -14., -.2), (1056, 'uh_oh', -13., 0.), (1069, 'drip', -15., .2), (1080, 'drip', -16., -.1),
    (1093, 'creak', -15., -.3), (1098, 'whoosh_in', -12., 0.), (1103, 'tada', -13., 0.), (1125, 'slide', -15., 0.), (1136, 'tiny_ting', -11., 0.), (1150, 'swish', -15., 0.), (1163, 'steps', -15., 0.), (1176, 'steps', -16., 0.), (1186, 'unroll', -13., 0.), (1199, 'pats', -14., 0.),
    (1212, 'scratch', -14., .1), (1224, 'scratch', -14., .1), (1236, 'scratch', -14., .1), (1247, 'idea_ding', -12., .1), (1254, 'softbump', -14., .3), (1277, 'giggle', -11., -.3), (1285, 'boing', -11., 0.), (1290, 'squeak', -14., -.2), (1299, 'rise', -14., 0.)]
MUSIC_DIPS = [(866, 892, -8.), (917, 924, -5.), (1048, 1088, -5.)]""" + S[k2:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''BAR = 1312 / 28
CH = dict(F=(41, [57, 60, 65]), C7=(36, [58, 60, 64]), Bb=(46, [58, 62, 65]), Gm=(43, [58, 62, 67]), Dm=(38, [57, 62, 65]), G=(43, [59, 62, 67]), Am=(45, [57, 60, 64]), A7=(45, [57, 61, 67]))
# (lead, chord of the first half, chord of the second half, six eighths of a 6/8 bar; . = rest)
TUNE = [('banj', 'F', 'F', '77 . 72 69 72 77'), ('banj', 'Bb', 'C7', '74 . 70 72 . 76'),
    ('cla', 'Dm', 'G', '74 . 77 79 . 77'), ('cla', 'Dm', 'Am', '76 . 72 74 . .'), ('piz', 'Dm', 'G', '69 74 77 83 . 79'),
    ('mar', 'F', 'Bb', '81 . 77 74 . 77'), ('mar', 'Gm', 'C7', '79 77 74 76 . 72'), ('piz', 'Gm', 'A7', '67 . 70 69 . 61'), ('piz', 'Dm', 'C7', '62 . 65 64 67 70'),
    ('banj', 'F', 'Bb', '72 77 81 82 . 81'), ('banj', 'F', 'C7', '79 . 77 76 . 72'), ('banj', 'Bb', 'C7', '74 77 82 79 . 76'), ('mar', 'F', 'Dm', '77 . 81 77 74 69'), ('mar', 'Gm', 'C7', '70 74 79 76 79 82'),
    ('cla', 'F', 'C7', '72 . 72 77 . 76'), ('cla', 'F', 'Bb', '77 . 81 82 . 77'), ('cla', 'C7', 'F', '79 . 76 77 . .'), ('piz', 'Gm', 'A7', '. 62 . 61 . .'), ('piz', 'Dm', 'A7', '. 65 . 64 . 61'), ('banj', 'Bb', 'C7', '74 . 70 72 74 76'),
    ('banj', 'F', 'Bb', '84 . 81 77 81 82'), ('banj', 'F', 'C7', '84 81 77 79 76 72'), ('cla', 'Dm', 'Gm', '. . 69 70 . 67'), ('mar', 'Bb', 'F', '74 77 82 81 . 77'), ('mar', 'Dm', 'G', '86 . 81 83 . 79'), ('mar', 'Gm', 'C7', '82 79 74 76 79 82'),
    ('banj', 'F', 'Dm', '81 . 77 74 . 77'), ('banj', 'Bb', 'C7', '74 70 74 76 72 76')]
def music():
    r = rng(1603); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 6; at = lambda i: e * i
    for k, (lead, c0, c1, tune) in enumerate(TUNE):
        t = T(k * BAR); soft = k in (7, 17, 18, 22)
        for h, c in ((0, c0), (3, c1)):
            root, tri = CH[c]; P(pluck(m2f(root), .44, r, .40, .3), t + h * e)
            for o_ in ((2,) if soft else (1, 2)):
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .11 if o_ == 2 else .08, r, .12, .5), t + (h + o_) * e + .006 * j, -.35 + .14 * j)
        if not soft: [P(tap(.040 if i == 3 else .022, r), t + at(i), .32) for i in (0, 2, 3, 5)]
        n = [0 if x == '.' else int(x) for x in tune.split()]
        for i, nn in enumerate(n):
            if not nn: continue
            d = next((j for j in range(i + 1, 6) if n[j]), 6); L = at(d) - at(i)
            if lead == 'cla': P(clarinet(nn, min(L * .85, .62), .085, r), t + at(i), .15)
            elif lead == 'piz': P(pluck(m2f(nn), .32, r, .34, .5), t + at(i), .2); P(marimba(nn, .08, r), t + at(i), .2)
            elif lead == 'banj': P(pluck(m2f(nn), .30, r, .22, .75), t + at(i), .2); P(pluck(m2f(nn - 12), .13, r, .20, .6), t + at(i) + .012, .1)
            else: P(marimba(nn, .19, r), t + at(i), .2); P(pluck(m2f(nn - 12), .12, r, .25, .5), t + at(i), .05)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio"))
for q in ("voice.wav", "words.json"): n = "os.path.join(HERE, '../voice/%s')" % q; assert n in S, n; S = S.replace(n, repr(os.path.join(H, "../carrot/voice", q)))
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 6.9).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

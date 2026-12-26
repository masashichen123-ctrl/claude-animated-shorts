# sound of the full Short "playdoh" (1083 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues and its own tune,
# a bouncy swing in B flat (4/4, one bar = 1083/21 frames, about 140 bpm) that turns to G minor in the sooty old house.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1083; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (6, 'squeak', -20., 0.), (17, 'boop', -14., 0.), (45, 'pop_in', -13., 0.), (62, 'swish', -14., 0.), (66, 'steps', -16., .1), (87, 'splat', -8., .1), (95, 'rub', -15., .1), (104, 'sparkle', -15., .1), (111, 'whoosh_in', -15., 0.),
    (134, 'whoosh_in', -18., 0.), (153, 'scratch', -16., .1), (168, 'clunk', -11., -.1), (185, 'creak', -14., -.1), (194, 'creak', -15., -.1), (205, 'pop_in', -14., 0.), (207, 'thump', -5., -.1), (212, 'whoom', -9., 0.), (229, 'cork', -16., .2), (240, 'steps', -17., .3), (262, 'swish', -15., .2),
    (269, 'splat', -13., .1), (283, 'rub', -15., .1), (301, 'rub', -16., .1), (319, 'rub2', -15., .1), (337, 'rub', -16., .1), (353, 'peel', -13., .1), (368, 'pop1', -10., .1), (371, 'sparkle', -13., 0.), (389, 'whoosh_in', -14., -.2), (411, 'heave', -14., -.2), (416, 'steps', -14., -.3), (437, 'clunk', -13., -.1), (442, 'tick_', -12., 0.), (445, 'soft_ding', -15., 0.), (463, 'sparkle', -15., 0.), (478, 'whoosh_in', -17., 0.),
    (499, 'clunk', -15., .1), (507, 'tick_', -15., .2), (512, 'tick_', -15., .2), (523, 'clunk', -14., .2), (524, 'slide', -17., .3), (528, 'boing', -11., .3), (533, 'creak', -17., -.2), (541, 'whoosh_in', -11., 0.), (545, 'softbump', -12., 0.),
    (566, 'boop', -17., 0.), (582, 'boop', -18., 0.), (597, 'idea_ding', -12., 0.), (608, 'steps', -17., -.1), (621, 'pop1', -11., -.1), (633, 'pop1', -13., -.2), (638, 'pop2', -13., .2), (643, 'pop3', -13., -.3), (648, 'pop1', -13., .3), (662, 'pats', -16., -.1), (676, 'giggle', -16., .2),
    (696, 'thump', -8., 0.), (698, 'tada', -12., 0.), (708, 'boing', -15., -.2), (716, 'boing', -15., .2), (722, 'giggle', -14., -.1), (730, 'slide', -12., 0.), (738, 'swish', -14., 0.), (745, 'pop1', -9., -.2), (747, 'pop2', -11., .2), (749, 'pop3', -12., 0.), (762, 'slide', -12., .3), (774, 'whoom', -15., -.2), (783, 'whoosh_in', -10., 0.),
    (790, 'splat', -15., 0.), (805, 'squeak', -12., -.1), (808, 'pop1', -11., 0.), (812, 'boop', -15., .1), (815, 'tiny_ting', -17., .2), (819, 'swish', -14., 0.), (832, 'drip', -13., 0.), (838, 'splat', -13., 0.), (842, 'splat', -15., -.1), (846, 'splat', -15., .1), (860, 'pop1', -14., -.2), (865, 'pop2', -14., 0.), (872, 'pop3', -14., .2), (877, 'unroll', -14., 0.), (880, 'tada', -15., 0.), (887, 'whoosh_in', -15., 0.),
    (900, 'rub', -16., 0.), (914, 'rub', -16., 0.), (932, 'boop', -13., 0.), (942, 'splat', -8., 0.), (950, 'steps', -15., .3), (965, 'splat', -9., 0.), (970, 'squeak', -14., 0.), (980, 'squeak', -15., 0.), (992, 'thud', -13., .1), (1001, 'scratch', -15., .1), (1010, 'scratch', -16., .1), (1019, 'scratch', -16., .1), (1028, 'boop', -14., .2), (1034, 'heave', -15., -.2), (1041, 'pop1', -10., -.1), (1048, 'steps', -17., -.1), (1067, 'squeak', -16., 0.)]
MUSIC_DIPS = [(202, 224, -12.), (527, 545, -8.), (694, 701, -5.), (963, 970, -5.)]""" + S[k2:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''BAR = 1083 / 21
CH = dict(Bb=(46, [58, 62, 65]), Eb=(39, [58, 63, 67]), F7=(41, [57, 63, 65]), Gm=(43, [58, 62, 67]), Cm=(36, [60, 63, 67]), D7=(38, [57, 60, 66]), G7=(43, [59, 62, 65]), C7=(36, [58, 60, 64]), Bb7=(46, [56, 62, 65]))
# (lead, chord of the first half, chord of the second half, eight swung eighths; . = rest)
TUNE = [('mar', 'Bb', 'G7', '70 74 77 . 79 77 74 .'), ('mar', 'Cm', 'F7', '75 . 72 75 77 . . .'),
    ('cla', 'Gm', 'Gm', '. . 62 . 67 . 70 .'), ('cla', 'Cm', 'D7', '72 . 70 . 69 . . .'), ('cla', 'Gm', 'D7', '62 . . 67 66 . . .'), ('cla', 'Gm', 'Cm', '67 70 74 . 75 . 72 .'), ('cla', 'D7', 'D7', '74 . 72 . 69 . 66 .'),
    ('piz', 'Bb', 'Bb7', '65 70 74 . 77 . 80 .'), ('piz', 'Eb', 'C7', '79 . 75 . 76 . 72 .'), ('cla', 'F7', 'F7', '74 . 72 . 69 . 65 .'), ('cla', 'Cm', 'F7', '63 . . . 60 . . .'),
    ('piz', 'Bb', 'G7', '. . 65 . 71 . 74 .'), ('piz', 'Cm', 'F7', '72 75 79 . 77 . 75 .'), ('mar', 'Bb', 'Bb7', '74 . 77 . 82 80 77 .'), ('mar', 'Eb', 'C7', '79 82 87 . 84 82 79 76'), ('mar', 'F7', 'Bb', '77 81 84 . 82 . . .'),
    ('piz', 'Gm', 'C7', '70 74 79 . 76 . 72 .'), ('mar', 'F7', 'Bb', '75 . 81 . 82 . 77 .'), ('piz', 'Eb', 'Bb', '79 . 75 . 74 . 70 .'), ('cla', 'Cm', 'G7', '72 . 75 . 74 71 67 .'), ('mar', 'Cm', 'F7', '72 75 79 82 81 . 77 .')]
def music():
    r = rng(1955); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); q = T(BAR) / 4
    at = lambda i: q * (i // 2 + (.64 if i % 2 else 0))
    for k, (lead, c0, c1, tune) in enumerate(TUNE):
        t = T(k * BAR); old = 2 <= k <= 6
        for h, c in ((0, c0), (1, c1)):
            root, tri = CH[c]; P(pluck(m2f(root), .46, r, .40, .3), t + 2 * h * q); P(pluck(m2f(root + (7 if root < 42 else -5)), .34, r, .34, .3), t + (2 * h + 1) * q) if not old else None
            for b_ in ((1,) if old else (1, 3) if h == 0 else (1,)):
                if b_ == 3: continue
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .13, r, .14, .45), t + (2 * h + b_) * q + .005 * j, -.35 + .14 * j)
        if not old: [P(tap(.045 if i % 2 else .028, r), t + at(i), .32) for i in (1, 3, 5, 7)]
        n = [0 if x == '.' else int(x) for x in tune.split()]
        for i, nn in enumerate(n):
            if not nn: continue
            d = next((j for j in range(i + 1, 8) if n[j]), 8); L = at(d) - at(i) if d < 8 else 4 * q - at(i)
            if lead == 'cla': P(clarinet(nn, min(L * .85, .62), .085, r), t + at(i), .15)
            elif lead == 'piz': P(pluck(m2f(nn), .34, r, .36, .5), t + at(i), .2); P(marimba(nn, .09, r), t + at(i), .2)
            else: P(marimba(nn, .19, r), t + at(i), .2); P(pluck(m2f(nn - 12), .12, r, .25, .5), t + at(i), .05)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio"))
for q in ("voice.wav", "words.json"): n = "os.path.join(HERE, '../voice/%s')" % q; assert n in S, n; S = S.replace(n, repr(os.path.join(H, "../playdoh/voice", q)))
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 6.0).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

# sound of the full Short "treadmill" (1365 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues and its own tune,
# a rolling jig in F (6/8, 28 bars, about 74 dotted beats a minute) that trudges in D minor on the prison wheel and nearly stops for NOTHING, STOP and GUILTY.
# python3 mix_full.py -> full_mix.wav   (numpy + scipy: the Blender python environment has them; the scenes themselves do not need scipy)
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1365; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (3, 'putt', -15., 0.), (20, 'putt', -17., .1), (34, 'putt', -18., -.1), (48, 'clang', -9., 0.), (50, 'uh_oh', -16., 0.), (70, 'whoosh_in', -13., 0.), (82, 'boop', -17., 0.), (108, 'groan', -19., -.2), (128, 'steps', -17., .3), (139, 'idea_ding', -11., .1), (144, 'sparkle', -17., .1), (165, 'groan', -20., -.2), (190, 'unroll', -11., 0.), (201, 'softbump', -15., 0.), (228, 'swish', -15., 0.),
    (241, 'curtain', -12., 0.), (264, 'creak', -16., 0.), (297, 'thump', -8., -.1), (306, 'crank', -13., 0.), (318, 'creak', -14., 0.), (330, 'softbump', -14., 0.), (346, 'thump', -8., 0.), (352, 'creak', -16., .1), (361, 'thump', -7., 0.), (369, 'creak', -14., .1), (380, 'tick_', -16., .3), (386, 'thump', -15., 0.), (393, 'ratchet', -16., .3), (399, 'thump', -15., 0.), (408, 'ratchet', -17., .3), (412, 'thump', -16., 0.), (425, 'thump', -16., 0.),
    (437, 'rumble', -10., 0.), (447, 'tada', -16., 0.), (453, 'hops', -15., -.2), (464, 'hops', -15., 0.), (475, 'hops', -15., .1), (481, 'sparkle', -17., .1), (486, 'whoosh_in', -13., 0.), (491, 'soft_ding', -11., 0.), (500, 'slurp', -14., -.1), (511, 'dash', -12., .2),
    (524, 'creak', -16., -.1), (532, 'crank', -14., -.2), (541, 'splat', -11., .1), (545, 'patter', -12., .2), (553, 'drip', -15., .2), (566, 'gear_clonk', -14., 0.), (576, 'crank', -15., 0.), (583, 'flump', -8., .1), (592, 'steam', -17., .1), (605, 'nope', -17., 0.), (614, 'swish', -14., 0.), (634, 'rattle', -20., 0.), (647, 'flutter', -13., .1), (664, 'tiny_ting', -15., 0.), (676, 'whoosh_in', -14., 0.),
    (700, 'steps', -18., .2), (724, 'swish', -17., .1), (750, 'slam', -5., 0.), (752, 'clunk', -11., -.1), (757, 'bounce_', -14., -.3), (760, 'bounce_', -14., 0.), (764, 'bounce_', -14., .3), (775, 'hmph', -17., .1), (788, 'claps', -13., -.2), (795, 'claps', -13., .2), (802, 'page', -11., 0.), (818, 'web_snap', -17., -.2), (834, 'page', -14., -.1), (841, 'flip', -16., .2), (848, 'flip', -16., -.2), (855, 'flip', -16., .2), (862, 'flip', -15., -.1),
    (873, 'page', -13., 0.), (896, 'swish', -17., 0.), (908, 'thud', -5., -.1), (912, 'sparkle', -15., 0.), (924, 'page', -13., .1), (932, 'tada', -14., 0.), (956, 'whoosh_in', -13., 0.), (969, 'page', -12., 0.), (986, 'creak', -16., .3), (993, 'roll', -13., .2), (1007, 'boing', -13., .1), (1016, 'pats', -14., .1), (1029, 'pats', -16., .1), (1037, 'whoosh_in', -13., 0.), (1049, 'swish', -15., 0.),
    (1060, 'coin_in', -13., -.2), (1071, 'coin_in', -14., .1), (1084, 'coin_in', -14., -.1), (1098, 'coin_in', -15., .1), (1112, 'coin_in', -15., 0.), (1126, 'coin_in', -16., 0.), (1155, 'tick_', -17., 0.), (1175, 'sparkle', -15., .2), (1194, 'hops', -13., .1), (1200, 'steps', -17., .2), (1236, 'squeak', -14., -.1), (1243, 'whimper', -13., -.1), (1253, 'nope', -13., .1), (1268, 'steps', -18., .1), (1292, 'hops', -14., 0.), (1310, 'putt', -17., 0.), (1326, 'putt', -16., 0.), (1341, 'putt', -15., 0.), (1355, 'putt', -15., 0.)]
MUSIC_DIPS = [(644, 684, -9.), (749, 768, -9.), (1186, 1200, -3.), (1236, 1268, -8.)]""" + S[k2:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''def whimper(r): return lp(add((0, 1, rubber(.20, 700, 520)), (.24, .7, rubber(.16, 640, 470))), 2200)
BAR = 1365 / 28
CH = dict(F=(41, [57, 60, 65]), C7=(48, [58, 60, 64]), Bb=(46, [58, 62, 65]), G7=(43, [59, 62, 65]), Dm=(38, [57, 62, 65]), A7=(45, [57, 61, 67]), Gm=(43, [58, 62, 67]), Am=(45, [57, 60, 64]), F7=(41, [57, 60, 63]))
# (lead, chord of the first beat, chord of the second beat, six eighths; . = rest)
TUNE = [('whi', 'F', 'F', '77 76 77 81 . 77'), ('whi', 'Bb', 'Dm', '79 77 74 . . 69'), ('cla', 'Dm', 'Dm', '. . 62 65 . 64'), ('cla', 'Gm', 'A7', '62 . 58 57 . .'), ('cla', 'Gm', 'C7', '. 62 64 67 . 70'),
    ('piz', 'Dm', 'Dm', '50 . 53 57 . 53'), ('piz', 'Dm', 'A7', '50 . . 57 . .'), ('piz', 'Bb', 'A7', '53 . . 61 . .'), ('piz', 'Dm', 'Gm', '62 61 62 65 64 62'), ('whi', 'Bb', 'F', '74 77 82 81 . 77'), ('mar', 'Gm', 'C7', '74 . 70 67 . 64'),
    ('mar', 'F', 'Bb', '69 72 77 74 . 70'), ('mar', 'G7', 'C7', '71 74 79 76 72 70'), ('cla', 'Dm', 'A7', '. 69 . . 67 .'), ('cla', 'Dm', 'Dm', '. . 65 . 64 62'), ('piz', 'Gm', 'A7', '62 . 58 57 . .'),
    ('whi', 'F', 'Bb', '81 84 81 82 . 86'), ('cla', 'F', 'C7', '69 . 72 70 . 67'), ('mar', 'Bb', 'F', '74 . 77 81 . 77'), ('mar', 'Gm', 'C7', '79 82 79 76 . 72'), ('whi', 'F', 'F7', '77 81 84 87 84 81'), ('whi', 'Bb', 'C7', '82 86 82 79 . 76'),
    ('mar', 'F', 'Dm', '77 . 81 77 . 74'), ('mar', 'Gm', 'C7', '74 . 79 76 . 72'), ('whi', 'F', 'Bb', '81 84 89 86 . 82'), ('piz', 'Dm', 'A7', '. 62 . . 61 .'), ('mar', 'Gm', 'C7', '70 . 74 72 . 76'), ('whi', 'F', 'C7', '77 . 79 76 74 72')]
def music():
    r = rng(1913); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 6
    for k, (lead, c0, c1, tune) in enumerate(TUNE):
        t = T(k * BAR); soft = k in (2, 3, 13, 14, 15, 25); slow = k in (5, 6, 7, 8)
        for h, c in ((0, c0), (3, c1)):
            root, tri = CH[c]; P(pluck(m2f(root), .46, r, .42, .3), t + h * e)
            if slow: P(tap(.05, r), t + h * e, .1); P(pluck(m2f(root + 7), .24, r, .3, .3), t + (h + 2) * e)
            for q in ((2,) if soft or slow else (1, 2)):
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .11 if q == 2 else .07, r, .13, .5), t + (h + q) * e + .006 * j, -.35 + .14 * j)
        if not soft: [P(tap(.040 if i == 3 else .022, r), t + i * e, .32) for i in (0, 2, 3, 5)]
        n = [0 if x == '.' else int(x) for x in tune.split()]
        for i, nn in enumerate(n):
            if not nn: continue
            d = next((j for j in range(i + 1, 6) if n[j]), 6); L = (d - i) * e
            if lead == 'cla': P(clarinet(nn, min(L * .9, .7), .085, r), t + i * e, .15)
            elif lead == 'whi': P(clarinet(nn, min(L * .7, .4), .050, r), t + i * e, .15); P(marimba(nn, .13, r), t + i * e, .2)
            elif lead == 'piz': P(pluck(m2f(nn), .34, r, .36, .5), t + i * e, .2); P(marimba(nn + 12, .07, r), t + i * e, .2)
            else: P(marimba(nn, .19, r), t + i * e, .2); P(pluck(m2f(nn - 12), .12, r, .25, .5), t + i * e, .05)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio"))
for q in ("voice.wav", "words.json"): n = "os.path.join(HERE, '../voice/%s')" % q; assert n in S, n; S = S.replace(n, repr(os.path.join(H, "../treadmill/voice", q)))
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 6.0).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

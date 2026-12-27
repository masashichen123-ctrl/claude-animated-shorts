# sound of the full Short "potatochip" (1363 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues, crunches and its own tune,
# a lazy swinging rag in A flat (21 bars, about 111 bpm, swung eighths): clarinet and banjo, F minor stomps for the furious chef, a small music-box turn for England, whispers on plucked strings for the gossip. The beat falls on the crunches of the hotel porch.
# python3 mix_full.py -> full_mix.wav   (numpy + scipy: the Blender python environment has them)
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1363; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (4, 'steam', -14., -.3), (13, 'steam', -15., .3), (26, 'whoosh_in', -15., .3), (35, 'crack', -5., 0.), (52, 'pop3', -16., .2), (62, 'hmph', -17., 0.), (90, 'whoosh_in', -17., 0.), (91, 'curtain', -13., 0.), (99, 'clack', -12., 0.), (108, 'steps', -15., .1), (124, 'steps', -16., .3), (140, 'steps', -17., .4),
    (163, 'heave', -14., -.2), (190, 'squeak', -15., -.2), (213, 'thud', -10., -.2), (228, 'slide', -13., 0.), (240, 'slide', -13., 0.), (249, 'slide', -13., 0.), (269, 'hmph', -15., .2), (281, 'steam', -15., .2), (299, 'boing', -13., .2),
    (328, 'chop', -11., .1), (333, 'chop', -11., .1), (338, 'chop', -11., .1), (343, 'chop', -11., .1), (348, 'chop', -11., .1), (353, 'chop', -11., .1), (358, 'chop', -11., .1), (363, 'chop', -11., .1), (369, 'swish', -15., .1), (384, 'sizzle', -14., .2), (393, 'sizzle', -14., .2), (400, 'clunk', -15., .1), (404, 'swish', -14., .1), (412, 'patter', -13., 0.),
    (424, 'shake', -13., 0.), (433, 'shake', -13., 0.), (442, 'shake', -14., 0.), (456, 'whoosh_in', -14., 0.), (467, 'slam', -5., -.1), (476, 'slide', -15., -.1), (511, 'crunch', -8., -.2), (516, 'sparkle', -13., -.2), (520, 'tada', -18., 0.), (527, 'shrink', -16., .2), (541, 'curtain', -12., 0.),
    (563, 'steps', -16., -.3), (576, 'steps', -16., -.1), (589, 'curtain', -13., 0.), (613, 'swish', -16., -.2), (630, 'claps', -17., .1), (642, 'tiny_ting', -14., -.2), (656, 'tiny_ting', -14., .2), (668, 'claps', -18., .1), (683, 'whoosh_in', -14., 0.),
    (699, 'page', -12., 0.), (716, 'tok', -14., -.2), (735, 'tok', -14., .1), (742, 'swish', -16., .1), (759, 'soft_ding', -14., 0.), (804, 'flaps', -15., -.2), (813, 'flaps', -13., -.2), (822, 'flaps', -12., -.1), (832, 'thump', -12., 0.), (840, 'uh_oh', -11., .1),
    (871, 'nope', -14., -.1), (888, 'nope', -15., -.1), (912, 'boop', -14., -.3), (929, 'pop1', -14., 0.), (934, 'steam', -16., 0.), (945, 'pop2', -14., .3), (944, 'soft_ding', -17., .3), (957, 'giggle', -17., .3),
    (973, 'whoosh_in', -17., 0.), (1004, 'crunch', -15., 0.), (1020, 'crunch', -14., 0.), (1036, 'crunch', -9., 0.), (1052, 'crunch', -12., 0.), (1068, 'crunch', -12., 0.), (1078, 'unroll', -13., 0.), (1084, 'crunch', -10., 0.), (1100, 'crunch', -10., 0.), (1116, 'crunch', -12., 0.),
    (1142, 'fallw', -16., 0.), (1156, 'bagland', -6., 0.), (1168, 'patter', -14., 0.), (1199, 'rustle', -13., 0.), (1212, 'sparkle', -14., 0.), (1220, 'crunch', -9., 0.), (1227, 'rustle', -10., -.2), (1232, 'rustle', -10., .2), (1237, 'rustle', -11., -.1), (1242, 'crunch', -12., .2), (1248, 'whoosh_in', -14., .2),
    (1261, 'pop1', -15., 0.), (1277, 'steam', -16., 0.), (1287, 'soft_ding', -14., 0.), (1298, 'rustle', -16., 0.), (1312, 'bigcrunch', -3., 0.), (1328, 'bigcrunch', -1.5, 0.), (1329, 'vanish', -13., 0.), (1335, 'whoosh_in', -13., 0.), (1349, 'swish', -15., 0.)]
MUSIC_DIPS = [(33, 60, -7.), (464, 474, -6.), (836, 850, -7.), (1154, 1162, -6.), (1204, 1222, -7.), (1310, 1318, -9.), (1326, 1345, -9.)]""" + S[k2:]
a = S.index("# ---- iron lid sounds")
S = S[:a] + '''# ---- chip sounds
def crunch(r): return add((0, 1, snap(900, 4200, .007, r)), (.0, .7, wood(620, r, .05)), *[(.016 + .017 * i + r.uniform(0, .006), .75 * .84 ** i, snap(700 + 160 * (i % 4), 3600, .005, r)) for i in range(8)])
def bigcrunch(r): return add((0, 1, body(.28, 210, 70, .06, r, 1.)), (0, 1., snap(500, 4000, .016, r)), (.0, .6, wood(420, r)), *[(.02 + .022 * i + r.uniform(0, .010), .85 * .88 ** i, snap(500 + 180 * (i % 5), 3600, .008, r)) for i in range(16)])
def crack(r): return add((0, 1, body(.22, 190, 75, .05, r, .9)), (0, .9, snap(700, 3800, .010, r)), (.012, .7, wood(880, r, .06)), *[(.03 + .025 * i, .5 * .8 ** i, snap(900, 3600, .005, r)) for i in range(6)])
def chop(r): return add((0, 1, wood(760, r, .06)), (0, .5, body(.07, 200, 130, .014, r, .5)), (.02, .25, bp(sweep(.12, 900, 2400, r, 1.1, .4), 500, 3400)))
def sizzle(r): n = ns(.34); return bp(r.standard_normal(n), 2200, 5200) * swell(.34, .2) * (.6 + .4 * np.sin(phase(np.linspace(28, 46, n))) ** 2)
def shake(r): return add(*[(.095 * i, 1 - .15 * i, bp(r.standard_normal(ns(.05)), 2500, 6000) * swell(.05, .3)) for i in range(3)])
def rustle(r): return add(*[(.036 * i + r.uniform(0, .012), r.uniform(.4, 1), snap(1200, 4800, .009, r)) for i in range(7)])
def bagland(r): return add((0, 1, body(.18, 170, 85, .04, r, .8)), (0, .7, snap(800, 4200, .018, r)), *[(.03 + .03 * i, .55 * .85 ** i, snap(1200, 4600, .008, r)) for i in range(7)])
''' + S[a:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''BAR = 1363 / 21
CH = dict(Ab=(44, [56, 60, 63]), Eb=(39, [55, 58, 61]), Db=(37, [56, 61, 65]), Fm=(41, [56, 60, 65]), C7=(36, [55, 58, 64]), Bb7=(46, [56, 58, 62]), F7=(41, [57, 60, 63]), Bbm=(46, [58, 61, 65]), Do=(38, [56, 59, 65]))
# (lead, chord of the first half, chord of the second half, eight swung eighths; . = rest)
TUNE = [('stomp', 'Fm', 'C7', '65 . 68 67 65 . 60 .'), ('stomp', 'Fm', 'C7', '. 65 68 72 70 68 67 .'), ('cla', 'Ab', 'F7', '72 . 75 80 . 77 75 72'), ('cla', 'Bb7', 'Eb', '74 77 . 80 79 . 75 .'), ('stomp', 'Fm', 'Do', '77 . 75 . 72 . 68 71'),
    ('stomp', 'Fm', 'C7', '72 72 . 68 67 67 . 64'), ('stomp', 'Bbm', 'C7', '73 70 . 65 64 67 70 73'), ('banj', 'Db', 'Ab', '77 . 80 84 . 80 75 .'), ('cla', 'Ab', 'Eb', '72 . . 70 68 . 63 .'),
    ('cla', 'Db', 'Ab', '65 68 73 . 72 . 68 .'), ('box', 'Ab', 'Eb', '80 . 84 . 82 79 75 .'), ('box', 'Db', 'Eb', '77 80 85 . 84 82 79 .'), ('box', 'Ab', 'Do', '75 . 80 . 77 . 74 .'), ('cla', 'Fm', 'Bb7', '. 68 . 72 . 70 . 65'),
    ('piz', 'Fm', 'C7', '. 65 . 67 . 68 . 64'), ('banj', 'Ab', 'Db', '75 80 84 . 85 . 84 80'), ('banj', 'Bb7', 'Eb', '82 . 80 77 79 . 75 .'), ('cla', 'Ab', 'F7', '80 . 75 72 . 75 77 .'),
    ('banj', 'Bb7', 'Eb', '74 77 80 82 . 79 77 75'), ('banj', 'Db', 'Ab', '80 . 77 . 75 . 72 .'), ('stomp', 'Bbm', 'C7', '. . 65 . 67 70 73 76')]
def music():
    r = rng(1817); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), max(0., t - 2.5 / 30)); q = T(BAR) / 4; at = lambda i: q * (i // 2 + (.64 if i % 2 else 0))
    for k, (lead, c0, c1, tune) in enumerate(TUNE):
        t = T(k * BAR); soft = lead in ('box', 'piz')
        for h, c in ((0, c0), (1, c1)):
            root, tri = CH[c]; P(pluck(m2f(root), .46, r, .42, .3), t + 2 * h * q)
            if not soft: P(pluck(m2f(root + 7 if root < 42 else root - 5), .36, r, .34, .3), t + (2 * h + 1) * q)
            if lead == 'stomp': P(pluck(m2f(root + 12), .22, r, .16, .6), t + (2 * h + .64) * q, -.1)
            for b_ in ((1,) if soft else (1, 1.64)):
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .12 if b_ == 1 else .06, r, .13, .55), t + (2 * h + b_) * q + .008 * j, -.35 + .14 * j)
        if not soft: [P(tap(.040 if i in (2, 6) else .020, r), t + at(i), .32) for i in (0, 2, 3, 4, 6, 7)]
        n = [0 if x == '.' else int(x) for x in tune.split()]
        for i, nn in enumerate(n):
            if not nn: continue
            d = next((j for j in range(i + 1, 8) if n[j]), 8); L = at(d) - at(i) if d < 8 else 4 * q - at(i)
            if lead == 'cla': P(clarinet(nn, min(L * .85, .66), .085, r), t + at(i), .15)
            elif lead == 'stomp': P(clarinet(nn - 12, min(L * .6, .3), .085, r), t + at(i), .12); P(pluck(m2f(nn - 12), .22, r, .20, .7), t + at(i), .2)
            elif lead == 'piz': P(pluck(m2f(nn), .32, r, .34, .5), t + at(i), .2); P(marimba(nn, .07, r), t + at(i), .2)
            elif lead == 'banj': P(pluck(m2f(nn), .30, r, .22, .75), t + at(i), .2); P(pluck(m2f(nn - 12), .13, r, .20, .6), t + at(i) + .012, .1)
            else: P(marimba(nn, .15, r), t + at(i), .2); P(pluck(m2f(nn), .16, r, .40, .35), t + at(i), .05)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio"))
for q in ("voice.wav", "words.json"): n = "os.path.join(HERE, '../voice/%s')" % q; assert n in S, n; S = S.replace(n, repr(os.path.join(H, "../potatochip/voice", q)))
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 7.0).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

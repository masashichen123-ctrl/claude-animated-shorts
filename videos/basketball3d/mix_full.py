# sound of the full Short "basketball" (1361 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues and its own tune,
# a syncopated gym-hall rag in B flat (2/4 feel, 30 bars of 45.37 frames, 159 bpm).   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1361; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (4, 'whoosh_in', -16., 0.), (31, 'tick_', -14., .3), (47, 'ridges', -18., .3), (55, 'thunk', -9., 0.), (59, 'swish', -14., 0.), (67, 'bounce_', -13., -.1), (71, 'pop_in', -13., 0.), (79, 'bounce_', -15., -.2), (84, 'flip', -13., .1),
    (101, 'whoosh_in', -14., 0.), (146, 'low_pop', -16., 0.), (171, 'flump', -12., .2), (186, 'giggle', -18., -.2),
    (208, 'groan', -14., -.1), (226, 'clocky', -15., .2), (242, 'clocky', -16., .2), (256, 'steps', -17., 0.), (280, 'steps', -17., .1), (300, 'steps', -18., .1), (322, 'steps', -18., 0.), (344, 'clocky', -13., .2), (361, 'board_slam', -12., 0.),
    (384, 'boop', -17., 0.), (410, 'nope', -14., .1), (436, 'hmph', -17., .1), (462, 'nope', -12., .1), (484, 'creak', -14., .2), (487, 'crash', -13., .2), (496, 'pots', -17., .2), (512, 'pop_in', -12., 0.), (520, 'pats', -14., 0.), (528, 'pats', -16., .1), (536, 'rolls_', -17., .1),
    (555, 'stake', -9., 0.), (563, 'stake', -9., 0.), (571, 'stake', -9., 0.), (578, 'stake', -9., 0.), (586, 'stake', -8., 0.), (621, 'whoosh_in', -14., .1), (636, 'web_snap', -13., .1), (649, 'tick_', -13., .1), (662, 'idea_ding', -13., 0.),
    (683, 'catch', -12., 0.), (721, 'heave', -14., 0.), (730, 'pock', -12., -.2), (737, 'pock', -13., .3), (743, 'pock', -13., -.3), (749, 'pock', -13., .3), (756, 'pock', -13., -.2), (761, 'catch', -12., 0.), (768, 'heave2', -13., 0.), (774, 'fallw', -17., .1), (791, 'thunk', -9., 0.), (797, 'claps', -16., -.2), (822, 'flip', -15., .2), (827, 'board_slam', -10., .2), (832, 'claps', -14., -.3), (838, 'tada', -12., 0.), (843, 'claps', -14., .3),
    (893, 'uh_oh', -14., 0.), (924, 'whoosh_in', -17., 0.), (944, 'tok', -10., 0.), (952, 'tok', -8., 0.), (957, 'bounce_', -13., 0.),
    (985, 'ladd', -14., .2), (999, 'heave', -17., .2), (1003, 'catch', -13., -.1), (1005, 'swish', -15., -.1), (1012, 'thunk', -11., 0.), (1015, 'ladd', -14., .2), (1027, 'catch', -13., -.1), (1033, 'thunk', -11., 0.), (1035, 'ladd', -13., .2), (1045, 'catch', -13., -.1), (1049, 'thunk', -17., 0.), (1051, 'ladd', -13., .2), (1066, 'groan', -12., .2),
    (1081, 'saw_s', -15., 0.), (1093, 'saw_s', -15., 0.), (1105, 'saw_s', -15., 0.), (1118, 'low_pop', -9., 0.), (1129, 'clunk', -15., .3), (1132, 'bonk', -8., 0.), (1144, 'catch', -14., -.2), (1148, 'tada', -10., 0.), (1153, 'claps', -15., .3), (1158, 'claps', -15., -.3),
    (1174, 'swish', -15., 0.), (1190, 'thunk', -11., 0.), (1200, 'bounce_', -14., 0.), (1212, 'tick_', -14., .2), (1238, 'flip', -12., 0.), (1248, 'pop_in', -14., 0.), (1258, 'bounce_', -13., -.1), (1270, 'bounce_', -13., -.1),
    (1295, 'heave', -15., 0.), (1301, 'swish', -14., 0.), (1311, 'pock', -9., -.3), (1325, 'bounce_', -12., -.2), (1331, 'whist', -14., .1), (1334, 'bounce_', -14., -.1), (1351, 'whoosh_in', -16., 0.)]
MUSIC_DIPS = [(356, 366, -5.), (853, 938, -13.), (938, 960, -9.), (1060, 1078, -7.), (1117, 1134, -14.), (1305, 1318, -4.)]""" + S[k2:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''def clocky(r): return add((0, 1, wood(980, r, .05)), (.27, .8, wood(760, r, .05)))
def ladd(r): return add(*[(.07 * i, .7 + .06 * i, wood(480 + 45 * i, r, .06)) for i in range(5)])
def rolls_(r): return add(*[(.07 * i, 1 - .13 * i, body(.08, 170 - 8 * i, 110, .018, r, .5)) for i in range(5)])
def saw_s(r):      # one push and one pull of a hand saw
    n = ns(.15); s_ = lambda a, b: bp(r.standard_normal(n) * (.5 + .5 * np.sin(phase(np.linspace(a, b, n)))), 600, 3000) * swell(.15, .5); return add((0, 1, s_(95, 120)), (.18, .7, s_(120, 90)))
def whist(r):      # an innocent little whistle from the balcony
    y = []; t = 0
    for m, d in ((86, .13), (89, .13), (91, .22), (89, .11), (86, .2)):
        n = ns(d); u = np.arange(n) / SR; y.append((t, .8, (np.sin(phase(np.full(n, m2f(m)) * (1 + .006 * np.sin(TAU * 6 * u)))) + .03 * r.standard_normal(n)) * swell(d, .25))); t += d + .02
    return lp(add(*y), 5000)
BAR = 1361 / 30
CH = dict(Bb=(46, [58, 62, 65]), G7=(43, [59, 62, 65]), C7=(36, [58, 60, 64]), F7=(41, [57, 60, 63]), Eb=(39, [58, 63, 67]), Edim=(40, [58, 61, 67]), Gm=(43, [58, 62, 67]), D7=(38, [57, 60, 66]), Cm=(36, [60, 63, 67]), Bbm=(46, [58, 61, 65]), Gb=(42, [58, 61, 66]))
# (first bar, lead, chords, melody: one string per bar, eight eighths, . = rest, numbers = notes)
PARTS = [
    (0,  'reed',  'Bb G7',             ['82 . 77 82 . 77 74 .', '83 . 79 . 77 74 . 71']),
    (2,  'box',   'Gm Gb Gm D7',       ['74 . . 70 . . 67 .', '73 . . 70 . . 66 .', '67 70 74 . 79 . 74 .', '78 . 74 . 72 . . .']),
    (6,  'tuba',  'Gm D7',             ['67 . 66 67 . 70 . .', '66 . 69 . 74 . . .']),
    (8,  'pizz',  'Eb Edim Bb G7',     ['79 . 75 79 . 75 70 .', '79 . 76 79 . 82 . .', '77 . 74 77 . 74 70 .', '71 . 74 . 77 . 79 .']),
    (12, 'reed',  'C7 F7 Bb',          ['76 . 72 76 . 79 82 .', '81 . 79 77 . 75 72 .', '74 77 . 82 . 77 74 .']),
    (15, 'pizz',  'Bb G7 C7 F7',       ['74 70 74 77 . 82 . 77', '79 74 79 83 . 86 . 83', '84 . 82 79 . 76 72 .', '75 . 77 79 81 . 84 .']),
    (19, 'tuba',  'Bbm Gb',            ['70 . . . 73 . . .', '66 . . . . . . .']),
    (21, 'pizz',  'Cm F7 Bb G7 C7',    ['75 . 72 75 . 79 75 .', '77 . 72 75 . 69 . .', '74 77 82 . 74 77 82 .', '74 79 83 . 74 79 83 .', '76 79 82 84 . 82 79 .']),
    (26, 'reed',  'F7 Bb G7 C7', ['81 . 77 75 . 72 69 .', '70 . 74 77 . 82 86 .', '83 . 79 . 77 74 . .', '76 . 79 82 . 84 . 81'])]
def music():
    r = rng(1891); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 8
    box = lambda n, v: modal(.6, [(m2f(n), 1, .20), (m2f(n) * 2.01, .28, .09), (m2f(n) * 5.4, .10, .022)], r) * np.minimum(1, np.arange(ns(.6)) / 70) * v
    for b0, lead, chs, tune in PARTS:
        for k, (c, bar) in enumerate(zip(chs.split(), tune)):
            t = T((b0 + k) * BAR); root, tri = CH[c]; low = root - 5 if root > 41 else root + 7; soft_ = lead in ('box', 'tuba')
            for o, nn in ((0, root), (4, low)): P(pluck(m2f(nn), .42, r, .34, .3), t + o * e)
            for o in (2, 6):       # the oom-pah of the left hand
                for j, nn in enumerate(tri): P(pluck(m2f(nn), .08 if soft_ else .13, r, .15, .4), t + o * e + .005 * j, -.35 + .14 * j)
                if not soft_: P(tap(.045, r), t + o * e, -.3)
            if not soft_: [P(tap(.024, r), t + o * e, .3) for o in (3, 7)]
            q = [0 if x == '.' else int(x) for x in bar.split()]
            for i, nn in enumerate(q):
                if not nn: continue
                d = next((j for j in range(i + 1, 8) if q[j]), 8) - i
                if lead == 'reed': P(clarinet(nn, min(d * e * .85, .5), .075, r), t + i * e, .15); P(marimba(nn, .07, r), t + i * e, .2)
                elif lead == 'pizz': P(marimba(nn, .16, r), t + i * e, .2); P(pluck(m2f(nn), .20, r, .25, .5), t + i * e, .1)
                elif lead == 'tuba': P(clarinet(nn - 12, min(d * e * .7, .4), .085, r), t + i * e, .1)
                else: P(box(nn, .19), t + i * e, .2); P(box(nn + 12, .05), t + i * e, .25)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")).replace("'../voice/", "'../../basketball/voice/")
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 5.5).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

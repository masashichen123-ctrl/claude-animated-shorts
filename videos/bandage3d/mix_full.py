# sound of the full Short "bandage" (1493 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues and its own tune,
# a skipping kitchen jig in D (6/8, one bar = 40 frames, 90 dotted quarters a minute).   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1493; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (2, 'boop', -17., 0.), (22, 'pats', -16., .1), (40, 'idea_ding', -16., .1), (66, 'whoosh_in', -16., 0.), (80, 'pots', -14., .2), (94, 'clang', -11., 0.), (122, 'swish', -15., .1), (160, 'tada', -14., 0.), (176, 'tick_', -14., -.1), (186, 'steam', -16., .3),
    (203, 'chomp', -11., 0.), (208, 'chomp', -10., 0.), (217, 'yowl', -11., 0.), (219, 'bonk', -9., 0.), (236, 'steam', -14., .2), (245, 'tin_clang', -12., .2), (265, 'yowl', -11., .1), (267, 'bonk', -9., .1), (284, 'pats', -15., 0.), (312, 'nope', -14., 0.),
    (337, 'whoosh_in', -16., 0.), (360, 'tada', -13., 0.), (384, 'steps', -17., 0.), (411, 'unroll', -13., .1), (433, 'uh_oh', -13., 0.), (451, 'flump', -10., 0.), (473, 'swish', -15., -.2), (481, 'unroll', -13., 0.), (492, 'swish', -14., .2), (505, 'swish', -14., -.2), (520, 'groan', -14., 0.), (539, 'meow', -13., .2), (547, 'curtain', -14., 0.),
    (574, 'unroll', -13., -.1), (598, 'slide', -15., .1), (613, 'pock', -12., 0.), (632, 'pop1', -13., -.3), (637, 'pop2', -13., -.15), (642, 'pop3', -13., 0.), (647, 'pop1', -13., .15), (652, 'pop2', -13., .3), (669, 'tiptoe', -16., .2), (703, 'web_snap', -9., 0.), (714, 'rub', -14., 0.), (719, 'pock', -9., 0.), (737, 'tada', -11., 0.),
    (757, 'whoosh_in', -16., .1), (768, 'catch', -13., 0.), (785, 'pock', -8., .1), (792, 'tada', -12., .1), (800, 'swish', -14., -.2), (806, 'swish', -14., 0.), (813, 'swish', -14., .2), (829, 'flump', -12., 0.),
    (846, 'boop', -16., 0.), (864, 'swish', -17., -.4), (872, 'softbump', -13., -.2), (882, 'softbump', -13., 0.), (892, 'softbump', -14., .2), (886, 'steps', -18., .4), (906, 'boop', -15., .2), (915, 'nope', -13., .2), (924, 'steps', -17., .3), (938, 'steps', -17., -.2), (959, 'pop_in', -14., .1), (967, 'unroll', -13., .1), (979, 'unroll', -14., .2), (991, 'unroll', -15., .3), (1003, 'groan', -14., .3), (1022, 'slide', -14., 0.), (1036, 'creak', -14., .1), (1048, 'board_slam', -8., .1), (1052, 'flutter', -14., .1), (1066, 'flump', -12., 0.),
    (1083, 'gear_clonk', -14., -.1), (1088, 'pop1', -13., 0.), (1094, 'pop3', -13., .1), (1100, 'pop2', -13., .2), (1106, 'pop1', -13., .2), (1111, 'clunk', -11., 0.), (1125, 'pop_in', -12., -.3), (1132, 'pop_in', -12., 0.), (1140, 'pop_in', -12., .3), (1152, 'pock', -10., .4), (1160, 'pock', -10., -.4), (1172, 'arrow', -13., .1), (1188, 'pock', -10., .1), (1190, 'sparkle', -14., .1),
    (1204, 'swish', -15., 0.), (1212, 'clunk', -12., .1), (1215, 'flutter', -13., 0.), (1222, 'pats', -8., 0.), (1225, 'tada', -13., 0.), (1240, 'flump', -12., 0.), (1262, 'crank', -14., 0.), (1268, 'whoosh_in', -14., 0.), (1282, 'tada', -10., 0.), (1300, 'sparkle', -17., .2),
    (1344, 'yowl', -13., .3), (1346, 'pots', -13., .3), (1354, 'tin_clang', -12., .3), (1366, 'smash', -9., .3), (1367, 'yowl', -13., .3), (1368, 'dash', -15., .1), (1379, 'catch', -13., 0.), (1385, 'knob', -13., .2), (1389, 'steam', -13., 0.), (1400, 'whoosh_in', -17., 0.), (1418, 'tick_', -14., -.1), (1427, 'boop', -14., 0.), (1448, 'sparkle', -13., 0.), (1471, 'pats', -15., 0.)]
MUSIC_DIPS = [(215, 224, -6.), (263, 272, -6.), (449, 462, -5.), (700, 708, -7.), (860, 900, -8.), (1044, 1054, -9.), (1218, 1230, -4.), (1340, 1374, -6.)]""" + S[k2:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''BAR = 40.
CH = dict(D=(38, [57, 62, 66]), A7=(45, [61, 64, 67]), G=(43, [59, 62, 67]), Bm=(47, [59, 62, 66]), Em=(40, [59, 64, 67]), E7=(40, [59, 62, 68]), Fs=(42, [58, 61, 66]), Gm=(43, [58, 62, 67]), Dm=(38, [57, 62, 65]), Bb=(46, [58, 62, 65]))
# (first bar, lead, chords, melody: one string per bar, six eighths, . = rest, numbers = notes)
PARTS = [
    (0,  'pizz', 'D D G A7',          ['74 . 78 81 . 78', '81 . 86 81 . 78', '79 . 83 86 . 83', '85 . 81 76 . .']),
    (4,  'pizz', 'D Bm E7 A7',        ['78 76 74 78 . 81', '83 . 78 74 . 71', '76 . 80 83 . 80', '81 79 76 73 . .']),
    (8,  'reed', 'D G A7 D G Gm',     ['66 . 69 74 . .', '71 . 74 79 . .', '76 . 73 69 . 73', '74 . 78 74 . 69', '71 74 79 83 . 79', '82 . 79 74 . 70']),
    (14, 'box',  'Bm G Em A7 D',      ['78 . 74 71 . .', '79 . 74 71 . .', '76 . 79 83 . 79', '81 . 76 73 . 76', '78 81 86 90 . .']),
    (19, 'reed', 'G A7',              ['71 . 74 79 . 83', '81 . 76 73 . 69']),
    (21, 'box',  'Dm Gm',             ['74 . . 69 . .', '70 . . 67 . .']),
    (23, 'reed', 'D G E7 A7',         ['66 69 74 78 . 74', '79 . 74 71 74 79', '80 . 76 71 . 76', '73 76 79 81 . .']),
    (27, 'pizz', 'D G',               ['86 81 78 74 78 81', '83 79 74 71 74 79']),
    (29, 'box',  'Bm',                ['83 . 78 86 . 90']),
    (30, 'pizz', 'A7',                ['88 85 81 76 81 85']),
    (31, 'reed', 'D G D E7 A7',       ['74 . 78 81 . .', '83 . 79 74 . 79', '78 . 74 69 . 74', '71 . 76 80 . 76', '73 . 69 64 . .']),
    (36, 'box',  'G',                 ['79 . 83 86 . 83'])]
def music():
    r = rng(1920); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 6
    box = lambda n, v: modal(.6, [(m2f(n), 1, .22), (m2f(n) * 2.01, .26, .10), (m2f(n) * 5.4, .08, .022)], r) * np.minimum(1, np.arange(ns(.6)) / 70) * v
    for b0, lead, chs, tune in PARTS:
        for k, (c, bar) in enumerate(zip(chs.split(), tune)):
            t = T((b0 + k) * BAR); root, tri = CH[c]; low = root - 5 if root > 41 else root + 7; calm = lead == 'box'
            for o, nn in ((0, root), (3, low)): P(pluck(m2f(nn), .44, r, .36, .3), t + o * e)
            if not calm: [P(tap(.040, r), t + o * e, -.3) for o in (2, 5)]
            for j, nn in enumerate(tri):
                for o in ((3,) if calm else (1, 2, 4, 5) if lead == 'reed' else (2, 5)): P(pluck(m2f(nn), .12 if o in (2, 5) else .07, r, .15, .4), t + o * e + .006 * j, -.35 + .14 * j)
            q = [0 if x == '.' else int(x) for x in bar.split()]
            for i, nn in enumerate(q):
                if not nn: continue
                d = next((j for j in range(i + 1, 6) if q[j]), 6) - i
                if lead == 'reed': P(clarinet(nn, min(d * e * .88, .7), .078, r), t + i * e, .15)
                elif lead == 'pizz': P(pluck(m2f(nn), .32, r, .34, .5), t + i * e, .2); P(marimba(nn, .11, r), t + i * e, .2)
                else: P(box(nn, .19), t + i * e, .2); P(box(nn - 12, .07), t + i * e, .1)
    for j, nn in enumerate((45, 57, 61, 64, 67)): P(pluck(m2f(nn), .24 if j else .36, r, .22, .45), T(1480) + .012 * j, -.3 + .15 * j)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")).replace("'../voice/", "'../../bandage/voice/")
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 7.1).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

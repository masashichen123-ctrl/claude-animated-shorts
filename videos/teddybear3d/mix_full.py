# sound of the full Short "teddybear" (1201 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues and its own tune,
# a small music-box waltz in F (3/4, one bar = 1170/33 frames, 169 bpm).   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1201; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (14, 'boop', -17., -.2), (38, 'boop', -13., .1), (49, 'tick_', -13., .4), (54, 'tick_', -13., .4), (61, 'creak', -13., .4), (63, 'whoosh_in', -13., .4), (79, 'swish', -14., .3), (91, 'gotcha', -8., .3), (111, 'whoosh_in', -11., .2),
    (134, 'steps', -18., 0.), (168, 'steps', -18., 0.), (206, 'page', -13., .2), (234, 'swish', -13., -.2), (256, 'steps', -17., 0.), (297, 'pop_in', -13., -.3), (304, 'pop_in', -15., .3), (311, 'boop', -12., .1), (342, 'softbump', -8., 0.), (351, 'boop', -16., .3),
    (376, 'steps', -18., -.2), (394, 'whoosh_in', -13., 0.), (408, 'groan', -14., .1), (430, 'swish', -13., -.2), (449, 'pop_in', -13., 0.), (475, 'pats', -13., -.2), (502, 'boop', -15., .1), (518, 'thump', -7., -.1), (531, 'tick_', -17., .2), (559, 'thud', -8., -.1), (572, 'swish', -16., 0.),
    (590, 'whoosh_in', -17., 0.), (610, 'scratch', -13., .2), (622, 'scratch', -14., .2), (638, 'steps', -14., -.2), (655, 'flutter', -13., 0.), (672, 'flutter', -17., .2), (686, 'shrink', -16., .2), (708, 'pop_in', -14., .2), (721, 'sparkle', -11., .1), (738, 'whoosh_in', -18., 0.),
    (762, 'page', -15., -.2), (787, 'coins', -17., .1), (803, 'idea_ding', -13., 0.), (815, 'sparkle', -14., 0.), (836, 'rub', -15., .1), (846, 'rub', -15., .1), (850, 'pock', -15., 0.), (854, 'pock', -15., 0.), (857, 'tada', -12., 0.), (871, 'whoosh_in', -14., 0.), (884, 'softbump', -12., 0.),
    (906, 'creak', -16., .1), (919, 'clunk', -11., 0.), (951, 'steps', -13., -.4), (957, 'steps', -13., .4), (976, 'giggle', -15., -.2), (1003, 'whoosh_in', -16., 0.), (1012, 'pop_in', -13., 0.), (1018, 'flutter', -14., -.2), (1024, 'flutter', -15., .2), (1036, 'bite', -14., -.2), (1046, 'swish', -13., 0.),
    (1059, 'whoosh_in', -18., 0.), (1080, 'softbump', -12., -.1), (1094, 'steps', -17., -.3), (1097, 'thump', -13., .2), (1101, 'boop', -17., -.1), (1115, 'boop', -18., -.1), (1112, 'hmph', -13., .2), (1126, 'boop', -17., -.2), (1133, 'boop', -17., .2), (1138, 'swish', -12., 0.), (1141, 'softbump', -8., .1), (1146, 'giggle', -14., -.1), (1155, 'whoosh_in', -18., 0.), (1180, 'tiny_ting', -14., .1)]
MUSIC_DIPS = [(89, 108, -14.), (340, 350, -4.), (516, 532, -6.), (557, 566, -5.), (1137, 1146, -4.)]""" + S[k2:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''BAR = 1170 / 33
CH = dict(F=(41, [57, 60, 65]), C7=(36, [58, 60, 64]), Dm=(38, [57, 62, 65]), Gm=(43, [58, 62, 67]), A7=(45, [57, 61, 67]), Bb=(46, [58, 62, 65]), F7=(41, [57, 63, 65]), D7=(38, [57, 60, 66]), Am=(45, [57, 60, 64]))
# bars: (first bar, lead, chords, melody as one string per bar; six eighths, . = rest, numbers = notes)
PARTS = [
    (0,  'box',  'F C7 F', ['81 . 77 . 72 .', '76 . . 79 77 76', '77 . . . . .']),
    (3,  'pizz', 'Dm Gm C7 F Dm', ['74 . 77 . 81 .', '79 . 74 . 70 .', '72 . 76 . 79 .', '77 . . 72 74 76', '74 . . . 69 .']),
    (8,  'reed', 'Dm Gm A7 Dm Gm', ['69 . . . 74 .', '70 . . . 67 .', '69 . . . 73 .', '74 . . . . .', '70 . 67 . 62 .']),
    (13, 'pizz', 'C7 A7 F', ['72 . . . 76 .', '73 . . . . .', '77 . . 81 . 84']),
    (16, 'reed', 'Bb F Gm C7 F', ['74 . 77 . 82 .', '81 . . . 77 .', '79 . 74 . 70 .', '72 . 74 . 76 .', '77 . . . 81 .']),
    (21, 'box',  'F Dm Gm C7 F F7 Bb C7', ['84 . 81 . 77 .', '81 . 77 . 74 .', '79 . 82 . 86 .', '84 . . 82 79 76', '81 . 84 . 89 .', '87 . 84 . 81 .', '82 . 86 . 89 .', '88 . 84 . 79 .']),
    (29, 'reed', 'Dm A7 D7', ['62 . 65 . 69 .', '67 . 64 . 61 .', '62 . 66 . 69 .']),
    (32, 'box',  'C7', ['79 . 76 . 72 .'])]
def music():
    r = rng(1902); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 6
    box = lambda n, v: modal(.7, [(m2f(n), 1, .22), (m2f(n) * 2.01, .28, .10), (m2f(n) * 5.4, .10, .025)], r) * np.minimum(1, np.arange(ns(.7)) / 70) * v
    for b0, lead, chs, tune in PARTS:
        for k, (c, bar) in enumerate(zip(chs.split(), tune)):
            t = T((b0 + k) * BAR); root, tri = CH[c]; root += 12 if root < 40 else 0
            P(pluck(m2f(root), .50, r, .42, .3), t); P(tap(.05, r), t + 3 * e, -.3)
            for j, nn in enumerate(tri):
                for o, v in ((2, .15), (4, .12)): P(pluck(m2f(nn), v, r, .18, .4), t + o * e + .006 * j, -.35 + .14 * j)
            q = [0 if x == '.' else int(x) for x in bar.split()]
            for i, nn in enumerate(q):
                if not nn: continue
                d = next((j for j in range(i + 1, 6) if q[j]), 6) - i
                if lead == 'reed': P(clarinet(nn, min(d * e * .9, .7), .085, r), t + i * e, .15)
                elif lead == 'pizz': P(pluck(m2f(nn), .36, r, .4, .5), t + i * e, .2); P(marimba(nn, .10, r), t + i * e, .2)
                else: P(box(nn, .20), t + i * e, .2); P(box(nn - 12, .07), t + i * e, .1)
    for j, nn in enumerate((41, 53, 60, 65, 69)): P(pluck(m2f(nn), .26 if j else .40, r, .3, .45), T(1170) + .02 * j, -.3 + .15 * j)
    P(box(77, .16), T(1170) + .1, .2)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")).replace("'../voice/", "'../../teddybear/voice/")
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 6.0).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

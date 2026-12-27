# sound of the full Short "velcro" (1325 frames): the coin mixer (levels, effects, checks) with this film's voice, its own cues and its own tune,
# a hopping mountain polka in G (4/4, one bar = 48 frames, 150 bpm).   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3; k = S.index("MUSIC_DIPS = ["); k2 = S.index("\n", k)
S = S[:i] + """FRAMES = 1325; C = {'shave2': 0}; A2 = A3 = A4 = A5 = 0
CUES = [
    (3, 'boop', -17., -.1), (24, 'tick_', -16., .3), (46, 'tada', -12., 0.), (60, 'swish', -15., .2), (74, 'boop', -17., 0.), (92, 'swish', -14., .2), (104, 'nope', -14., .1), (110, 'whoosh_in', -14., 0.),
    (132, 'steps', -17., 0.), (150, 'steps', -18., 0.), (168, 'steps', -18., 0.), (186, 'steps', -18., 0.), (199, 'dash', -13., .2), (209, 'flump', -10., .2), (225, 'pop_in', -12., .2), (247, 'flutter', -13., 0.),
    (265, 'clunk', -10., 0.), (279, 'steps', -16., .1), (293, 'swish', -15., .1), (307, 'boop', -16., .2), (328, 'tiny_ting', -14., .1), (347, 'pock', -10., .1), (361, 'flutter', -13., 0.), (376, 'pock', -11., -.2), (382, 'pock', -11., .1), (388, 'pock', -11., .2), (392, 'pock', -11., 0.), (408, 'scratch', -16., -.1), (437, 'groan', -13., 0.), (455, 'whoosh_in', -15., .1), (471, 'thunk', -10., .1), (486, 'tick_', -14., .1), (497, 'whoosh_in', -14., 0.),
    (509, 'patter', -16., 0.), (543, 'idea_ding', -12., 0.), (570, 'swish', -15., .1), (584, 'pock', -9., .1), (613, 'web_snap', -9., 0.), (622, 'giggle', -16., 0.), (636, 'pock', -11., 0.), (655, 'pock', -11., .1), (673, 'pock', -11., 0.), (684, 'swish', -13., 0.),
    (700, 'steps', -17., 0.), (716, 'rub', -15., 0.), (740, 'sparkle', -14., -.2), (769, 'sparkle', -14., .2), (790, 'pock', -11., 0.), (796, 'uh_oh', -13., 0.), (802, 'giggle', -13., -.3), (814, 'giggle', -13., .3), (836, 'page', -15., 0.), (850, 'page', -16., 0.), (862, 'groan', -17., 0.), (884, 'rubber1', -14., 0.), (905, 'bigrip', -7., 0.), (927, 'tada', -10., 0.), (945, 'whoosh_in', -14., 0.),
    (965, 'boop', -14., -.2), (981, 'boop', -14., .2), (995, 'rubber1', -16., 0.), (1004, 'softbump', -8., 0.), (1032, 'swish', -14., -.3), (1049, 'tiny_ting', -12., .3), (1062, 'whoosh_in', -15., .2), (1088, 'pock', -9., .1), (1103, 'swish', -15., 0.), (1111, 'pock', -9., 0.), (1116, 'whoosh_in', -14., 0.),
    (1136, 'boop', -17., 0.), (1146, 'pock', -9., 0.), (1149, 'sparkle', -16., 0.), (1158, 'whoosh_in', -17., 0.), (1200, 'flutter', -15., .1), (1213, 'tada', -13., .2), (1230, 'low_pop', -12., .2), (1240, 'tiptoe', -20., 0.), (1262, 'boop', -15., .2), (1277, 'bite', -10., -.1), (1284, 'gulp', -14., -.1), (1286, 'swish', -14., 0.), (1302, 'boop', -17., 0.)]
MUSIC_DIPS = [(435, 447, -8.), (610, 622, -5.), (870, 903, -9.), (903, 924, -16.), (1164, 1182, -4.), (1230, 1262, -4.)]""" + S[k2:]
a = S.index("def music():"); b = S.index("# ------------------------------------------------------------------ assembly")
S = S[:a] + '''def rubber1(r): return lp(add((0, 1, rubber(.34, 200, 470))), 2200)
def bigrip(r):      # the long fabric rip of a hook-and-loop strap: a run of tiny snaps that gets faster
    n = ns(.42); u = np.linspace(0, 1, n); k = np.maximum(0, np.sin(phase(48 + 70 * u))) ** 3; return add((0, 1, bp(r.standard_normal(n) * (.25 + k), 700, 4200) * swell(.42, .75)), (.40, .7, body(.10, 260, 150, .02, r, .6)))
BAR = 48.
CH = dict(G=(43, [59, 62, 67]), D7=(38, [57, 60, 66]), C=(36, [60, 64, 67]), Em=(40, [59, 64, 67]), Am=(45, [60, 64, 69]), B7=(47, [57, 63, 66]), A7=(45, [61, 64, 67]), D=(38, [57, 62, 66]), Eb=(39, [58, 63, 67]), Cm=(36, [60, 63, 67]))
# (first bar, lead, chords, melody: one string per bar, eight eighths, . = rest, numbers = notes)
PARTS = [
    (0,  'pizz', 'G D7',          ['67 71 74 79 . 78 79 .', '81 . 78 . 74 . 72 .']),
    (2,  'reed', 'G C G',         ['71 74 79 . 83 . 79 .', '84 . 79 . 76 . 72 .', '74 79 83 . 79 . 74 .']),
    (5,  'pizz', 'C A7 D7 G Em',  ['76 . 79 . 84 . 79 .', '73 . 76 . 81 . 79 .', '78 . 74 . 72 . 69 .', '71 . . 67 71 74 79 .', '76 . 71 . 67 . . .']),
    (10, 'box',  'Am D7 G B7',    ['81 . 84 . 88 . 84 .', '86 . 81 . 78 . 74 .', '79 . 83 . 86 . 83 .', '87 . 83 . 81 . 78 .']),
    (14, 'pizz', 'Em A7 D7 Am',   ['76 . 79 . 83 . . .', '81 79 76 . 73 . . .', '74 . 78 . 81 . 84 .', '72 . 69 . 64 . 69 .']),
    (18, 'reed', 'D7 G C G D7 G', ['66 . 69 . 72 . . .', '79 . 83 79 86 . 83 .', '84 . 88 . 84 79 76 .', '83 . 79 . 74 . 71 .', '72 74 76 . 78 . 81 .', '79 . 74 . 71 . 67 .']),
    (24, 'reed', 'Em Cm',         ['64 . . . 67 . 71 .', '67 . . . 63 . 60 .']),
    (26, 'pizz', 'G',             ['74 . 71 74 79 . 83 .'])]
def music():
    r = rng(2207); m = np.zeros((2, N)); P = lambda y, t, p=0.: place(m, pan(y, p), t); e = T(BAR) / 8
    box = lambda n, v: modal(.6, [(m2f(n), 1, .20), (m2f(n) * 2.01, .28, .09), (m2f(n) * 5.4, .10, .022)], r) * np.minimum(1, np.arange(ns(.6)) / 70) * v
    for b0, lead, chs, tune in PARTS:
        for k, (c, bar) in enumerate(zip(chs.split(), tune)):
            t = T((b0 + k) * BAR); root, tri = CH[c]; low = root - 5 if root > 41 else root + 7; soft_ = c in ('Cm',) or (b0 + k) == 24
            for o, nn in ((0, root), (4, low)): P(pluck(m2f(nn), .46, r, .36, .3), t + o * e)
            if not soft_: [P(tap(.045, r), t + o * e, -.3) for o in (2, 6)]
            for j, nn in enumerate(tri):
                for o in ((2, 6) if soft_ else (2, 3, 6, 7) if lead == 'reed' else (2, 6)): P(pluck(m2f(nn), .13 if o in (2, 6) else .08, r, .15, .4), t + o * e + .006 * j, -.35 + .14 * j)
            q = [0 if x == '.' else int(x) for x in bar.split()]
            for i, nn in enumerate(q):
                if not nn: continue
                d = next((j for j in range(i + 1, 8) if q[j]), 8) - i
                if lead == 'reed': P(clarinet(nn, min(d * e * .9, .7), .080, r), t + i * e, .15)
                elif lead == 'pizz': P(pluck(m2f(nn), .34, r, .36, .5), t + i * e, .2); P(marimba(nn, .10, r), t + i * e, .2)
                else: P(box(nn, .19), t + i * e, .2); P(box(nn - 12, .07), t + i * e, .1)
    for j, nn in enumerate((43, 55, 62, 67, 71)): P(pluck(m2f(nn), .26 if j else .40, r, .3, .45), T(27 * BAR) + .02 * j, -.3 + .15 * j)
    for j, nn in enumerate((62, 66, 69)): P(pluck(m2f(nn), .24, r, .2, .5), T(27 * BAR) + (2 + j) * e, .1)
    return m

''' + S[b:]
S = S.split("if __name__")[0].replace("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")).replace("'../voice/", "'../../velcro/voice/")
S = S.replace("VOICE_GAIN_DB = 0.6", "VOICE_GAIN_DB = %r" % 7.1).replace("VOICE_CEILING_DB = -1.1", "VOICE_CEILING_DB = -1.7")
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

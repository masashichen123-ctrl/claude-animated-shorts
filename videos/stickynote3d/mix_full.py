# Needs numpy + scipy. Sound of the full Short (1189 frames): the coin mixer (effects, ducking, loudness) with this film's voice, new cues and a new tune.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
def sub(a, b, n=1):
    global S
    assert S.count(a) == n, (S.count(a), a); S = S.replace(a, b)
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3
S = S[:i] + """FRAMES = 1189
CUES = [
    (4, 'peel', -17., 0.), (12, 'swish', -17., -.1), (34, 'flick', -15., 0.), (51, 'slam', -8., -.1), (68, 'peel', -16., 0.), (72, 'swish', -17., 0.), (90, 'boop', -15., .1), (102, 'peel', -17., .3),
    (116, 'peel', -13., -.2), (119, 'flump', -8., 0.), (121, 'flutter', -13., .2), (127, 'flutter', -14., -.3), (134, 'page', -16., .1), (143, 'whoosh_in', -15., 0.),
    (166, 'steps', -17., .4), (182, 'steps', -17., .2), (219, 'pop_in', -13., -.2), (233, 'boing', -14., -.2), (262, 'groan', -17., -.2), (273, 'fallw', -17., -.2), (281, 'softbump', -8., -.1), (283, 'squeak', -16., -.1),
    (308, 'splat', -11., 0.), (320, 'putt', -16., 0.), (334, 'peel', -12., 0.), (341, 'drip', -11., 0.), (346, 'catch', -11., 0.), (362, 'splat', -11., 0.), (380, 'peel', -13., 0.), (388, 'dull', -7., 0.), (391, 'giggle', -18., 0.), (410, 'whoosh_in', -15., 0.),
    (424, 'steps', -16., 0.), (440, 'steps', -16., 0.), (454, 'hey', -15., .2), (460, 'steps', -17., 0.), (476, 'steps', -17., .1), (490, 'steps', -16., .1), (514, 'claps', -16., 0.), (536, 'peel', -12., 0.), (538, 'uh_oh', -15., 0.), (547, 'tin_clang', -9., 0.), (551, 'bounce_', -15., 0.), (561, 'whoosh_in', -14., 0.),
    (584, 'cork', -9., 0.), (593, 'boing', -15., 0.), (603, 'aah', -14., -.2), (622, 'aah', -15., .2), (652, 'page', -15., 0.), (676, 'flick', -13., 0.), (684, 'flutter', -14., -.1), (696, 'flutter', -15., .1),
    (714, 'board', -13., 0.), (717, 'flutter', -14., -.2), (732, 'board', -13., 0.), (735, 'flutter', -14., .2), (742, 'gulp', -12., -.3), (751, 'board', -12., 0.), (754, 'flutter', -13., 0.),
    (780, 'fallw', -19., .2), (786, 'bonk', -4., 0.), (793, 'tiny_ting', -13., 0.), (797, 'idea_ding', -13., 0.), (802, 'whoosh_in', -15., 0.),
    (827, 'drip', -13., .1), (843, 'pat_pat', -10., 0.), (849, 'swish', -14., 0.), (856, 'swish', -14., 0.), (863, 'rattle', -17., 0.), (873, 'peel', -11., 0.), (883, 'pop2', -12., 0.), (886, 'sparkle', -13., 0.), (898, 'boop', -15., 0.), (914, 'clack', -14., 0.),
    (920, 'steps', -15., 0.), (934, 'steps', -15., .1), (944, 'steps', -16., 0.), (955, 'hmph', -16., .3), (970, 'heave', -16., .3), (981, 'thud', -7., 0.), (983, 'knees', -14., 0.), (1011, 'tok', -12., 0.), (1027, 'nope', -15., .2), (1046, 'whoosh_in', -14., 0.),
    (1062, 'rub', -16., 0.), (1077, 'rub', -16., 0.), (1093, 'peel', -14., 0.), (1108, 'slam', -8., -.1), (1120, 'tada', -14., 0.), (1138, 'peel', -14., 0.), (1145, 'swish', -16., 0.), (1155, 'flick', -15., 0.), (1161, 'softbump', -8., 0.),
]
""" + S[j:]
i = S.index("MUSIC_DIPS = ["); k = S.index("\n", i)
S = S[:i] + "MUSIC_DIPS = [(115, 128, -5.), (278, 286, -4.), (384, 396, -6.), (533, 552, -7.), (712, 719, -3.), (730, 737, -3.), (749, 757, -5.), (783, 796, -7.), (978, 990, -5.), (1008, 1020, -5.), (1136, 1150, -4.)]" + S[k:]
i = S.index("VOICE_GAIN_DB ="); k = S.index("\n", i); S = S[:i] + "VOICE_GAIN_DB = 6.7    # one constant gain for the whole voice" + S[k:]
i = S.index("# (from, to, lead, one chord per bar"); j = S.index("\ndef music():", i); k = S.index("\n# ------", j)
S = S[:i] + '''# a cheerful office polka in G major that slips into E minor when things fall off: root-fifth bass, off-beat chords, a held chorale for the choir
G_, C_, D7, Em, Am, B7 = (43, [59, 62, 67, 71]), (48, [60, 64, 67, 72]), (38, [57, 60, 66, 69]), (40, [59, 64, 67, 71]), (45, [60, 64, 69, 72]), (47, [57, 63, 66, 69])
SECTIONS = [
    (0,    144,  'pluck', [G_, Em, D7], [79, 83, 0, 79, 76, 0, 79, 76, 78, 74, 0, 0]),
    (144,  281,  'vibes', [G_, C_, G_], [71, 74, 79, 0, 76, 79, 84, 0, 83, 79, 86, 0]),
    (281,  413,  'pluck', [Em, Am, B7], [76, 0, 79, 76, 72, 0, 76, 0, 75, 78, 0, 71]),
    (413,  564,  'reed',  [G_, G_, C_, D7], [67, 71, 74, 71, 79, 0, 74, 0, 76, 72, 67, 72, 74, 0, 78, 0]),
    (564,  666,  'choir', [G_, C_, D7], [74, 0, 79, 0, 76, 0, 79, 0, 78, 0, 81, 0]),
    (666,  805,  'pluck', [Em, C_, Am, B7], [71, 0, 76, 0, 72, 0, 67, 0, 69, 0, 72, 0, 71, 0, 75, 0]),
    (805,  917,  'vibes', [G_, Em, C_], [83, 79, 0, 83, 79, 76, 0, 71, 72, 76, 79, 0]),
    (917,  1049, 'reed',  [D7, G_, C_], [69, 72, 74, 78, 79, 0, 74, 0, 76, 74, 72, 0]),
    (1049, END,  'pluck', [G_, C_, D7], [71, 74, 79, 83, 84, 0, 79, 76, 78, 81, 0, 78]),
]
def music():
    r = rng(1974); m = np.zeros((2, N))
    P = lambda y, t, p=0.: place(m, pan(y, p), t)
    for f0, f1, lead, chords, tune in SECTIONS:
        q = T(f1 - f0) / len(chords); assert len(tune) == 4 * len(chords), (f0, len(tune)); at = lambda i: T(f0) + i * q / 4
        for k, (root, tri) in enumerate(chords):
            t = at(4 * k); lo = lambda x: x if x > 40 else x + 12
            for i, (st_, v) in enumerate(((0, .46), (0, 0), (7, .38), (0, 0))): P(pluck(m2f(lo(root) + st_), v, r, .26, .25) if v else np.zeros(9), t + i * q / 4)        # two-beat bass
            for i in range(4): P(tap(.045 + .035 * (i % 2), r), t + (i + .5) * q / 4, -.35)                                                           # brush dots
            for o in (.5,): P(wood(760, r, .04) * .055, t + o * q, .35)
            for o, v in ((.25, .13), (.75, .15), (.875, .07)):
                for j, nn in enumerate(tri): P(pluck(m2f(nn), v, r, .13, .45), t + o * q + .004 * j, -.35 + .14 * j)
        for i, nn in enumerate(tune):
            if not nn: continue
            j = next((j for j in range(i + 1, min(i + 4, len(tune))) if tune[j]), min(i + 4, len(tune))); d = at(j) - at(i); t = at(i) 
            if lead == 'reed': P(clarinet(nn, min(d * .7, .45), .08, r), t, .15); P(marimba(nn - 12, .07, r), t, -.1)
            elif lead == 'choir': [P(clarinet(nn - o, min(d * .92, 1.2), v, r), t, p) for o, v, p in ((0, .07, .1), (12, .06, -.2), (5 if i % 8 else 7, .04, .3))]
            elif lead == 'vibes': P(marimba(nn, .30, r), t, .2); P(soft(modal(.5, [(m2f(nn), 1, .18)], r), .004) * .09, t, .2)
            else: P(pluck(m2f(nn), .32, r, .30, .5), t, .2); P(marimba(nn + 12, .06, r), t, .25)
    for j, nn in enumerate((43, 55, 59, 62, 67)): P(pluck(m2f(nn), .30 if j else .46, r, .3, .45), T(END) + .007 * j, -.3 + .15 * j)
    return m
''' + S[k:]
S = S.split("if __name__")[0]; sub("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")); V_ = os.path.join(H, "../stickynote/voice")
sub("os.path.join(HERE, '../voice/voice.wav')", repr(os.path.join(V_, "voice.wav"))); sub("os.path.join(HERE, '../voice/words.json')", repr(os.path.join(V_, "words.json")))
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)

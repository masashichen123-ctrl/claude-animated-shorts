# Needs numpy + scipy. Sound of the full Short (1135 frames): the coin mixer (effects, ducking, loudness) with this film's voice, new cues and a new tune.   python3 mix_full.py -> full_mix.wav
import os
H = os.path.dirname(os.path.abspath(__file__)); S = open(os.path.join(H, "../coins/audio/mix.py")).read()
def sub(a, b, n=1):
    global S
    assert S.count(a) == n, (S.count(a), a); S = S.replace(a, b)
i = S.index("_c = open("); j = S.index("\n]\n", S.index("CUES = [")) + 3
S = S[:i] + """FRAMES = 1135
CUES = [
    (3, 'sparkle', -17., -.1), (20, 'drip', -14., 0.), (36, 'drip', -14., .1), (49, 'flump', -12., 0.), (57, 'boing', -13., 0.), (72, 'drip', -15., 0.),
    (83, 'whoosh_in', -17., 0.), (104, 'creak', -19., .1), (120, 'ratchet', -17., -.2), (147, 'hey', -15., .2), (183, 'ratchet', -17., -.2), (207, 'glowup', -15., -.2),
    (245, 'boop', -14., .1), (262, 'uh_oh', -14., .1), (286, 'drip', -15., .1), (318, 'rub', -16., 0.), (331, 'peel', -12., 0.), (347, 'fallw', -17., 0.), (354, 'splat', -5., -.1), (369, 'steps', -17., .4), (379, 'steps', -17., .3),
    (395, 'swish', -15., .2), (417, 'idea_ding', -11., 0.), (429, 'dash', -12., .3), (447, 'dash', -14., .4), (458, 'tada', -14., 0.), (476, 'steps', -17., .1),
    (490, 'grains', -13., -.1), (500, 'grains', -14., -.1), (515, 'softbump', -13., 0.), (522, 'glowup', -15., -.3), (537, 'pop1', -4., 0.),
    (549, 'pop2', -11., -.1), (553, 'pop3', -12., .2), (557, 'pop1', -12., -.3), (561, 'pop2', -12., .3), (564, 'pop3', -13., 0.), (568, 'pop1', -13., -.2), (572, 'pop3', -13., .2), (576, 'pop2', -13., -.1), (581, 'pop1', -14., .3), (585, 'pop3', -14., -.3), (590, 'patter', -14., 0.), (597, 'whoosh_in', -14., 0.),
    (616, 'creak', -13., 0.), (621, 'rollc', -14., 0.), (637, 'clunk', -10., 0.), (657, 'pop_in', -15., -.3), (665, 'rise', -15., -.3), (681, 'hops', -17., .3), (708, 'tiny_ting', -12., -.3), (723, 'unroll', -17., -.3),
    (741, 'heave', -14., -.1), (752, 'heave2', -14., .1), (765, 'slam', -2., 0.), (768, 'crash', -13., 0.), (782, 'steps', -14., .4), (793, 'steps', -15., .2), (806, 'unroll', -16., .1), (822, 'unroll', -15., .1), (842, 'tick_', -13., .1), (856, 'boing', -9., .1), (869, 'pat_pat', -13., .1),
    (875, 'squeak', -16., 0.), (888, 'creak', -16., 0.), (900, 'softbump', -11., 0.), (903, 'creak', -12., 0.), (908, 'crash', -6., 0.), (909, 'thud', -9., 0.), (922, 'bounce_', -15., .2),
    (930, 'page', -14., .2), (933, 'page', -14., .1), (936, 'page', -14., .1), (939, 'page', -14., 0.), (942, 'page', -14., 0.), (936, 'whoosh_in', -18., 0.), (959, 'tada', -11., 0.), (979, 'whoosh_in', -17., 0.),
    (999, 'soft_ding', -11., -.2), (1002, 'lamp_click', -14., -.2), (1012, 'slide', -17., 0.), (1035, 'chomp', -13., 0.), (1041, 'bite', -16., 0.), (1057, 'tok', -13., 0.), (1070, 'tiny_ting', -9., 0.), (1081, 'freeze', -9., 0.),
    (1091, 'relay', -17., .1), (1099, 'lamp_click', -14., -.2), (1104, 'pop_in', -13., 0.), (1108, 'giggle', -16., 0.), (1122, 'sparkle', -14., 0.),
]
""" + S[j:]
i = S.index("MUSIC_DIPS = ["); k = S.index("\n", i)
S = S[:i] + "MUSIC_DIPS = [(56, 66, -4.), (345, 362, -7.), (416, 424, -4.), (526, 547, -8.), (762, 780, -7.), (854, 864, -5.), (904, 918, -7.), (1066, 1088, -6.)]" + S[k:]
i = S.index("VOICE_GAIN_DB ="); k = S.index("\n", i); S = S[:i] + "VOICE_GAIN_DB = 6.0    # one constant gain for the whole voice" + S[k:]
# new effects: corn running on to a plate, the tube warming up, ice
i = S.index("# (from, to, lead, one chord per bar"); j = S.index("\ndef music():", i); k = S.index("\n# ------", j)
S = S[:i] + '''def grains(r):
    return add(*[(.012 + .30 * (q / 15) + .008 * r.random(), .30 + .25 * r.random(), soft(modal(.05, [(2100 + 900 * r.random(), 1, .010), (3900 + 700 * r.random(), .4, .006)], r), .0008)) for q in range(16)])
def glowup(r):
    n = ns(.42); t = np.arange(n) / SR; y = np.sin(phase(170 + 150 * (t / .42) ** 1.4)) + .3 * np.sin(2 * phase(170 + 150 * (t / .42) ** 1.4)); return y * np.sin(np.pi * t / .42) ** 1.2 * (1 + .25 * np.sin(TAU * 11 * t))
def freeze(r):
    return add(*[(.045 * q, .9 - .10 * q, soft(modal(.30, [(m, 1, .07), (m * 2.76, .35, .035), (m * 5.4, .12, .015)], r), .001)) for q, m in enumerate((2637, 2349, 1975, 1760, 1568, 1318))])
# a sly little walking tune in D minor with a bright turn to F: muted bass on every beat, off-beat chords, mallets and reed
Dm, Gm, A7, Bb, FF, C7 = (38, [62, 65, 69, 72]), (43, [58, 62, 65, 70]), (45, [57, 61, 64, 67]), (46, [58, 62, 65, 69]), (41, [57, 60, 65, 69]), (36, [58, 60, 64, 67])
SECTIONS = [
    (0,    84,   'vibes', [Dm, A7], [74, 0, 77, 76, 73, 0, 69, 0]),
    (84,   299,  'reed',  [Dm, Gm, A7, Dm, Bb], [69, 0, 74, 77, 79, 77, 74, 0, 76, 0, 73, 69, 74, 0, 69, 0, 70, 74, 0, 77]),
    (299,  430,  'pluck', [Gm, A7, Dm], [82, 0, 79, 77, 76, 0, 73, 0, 74, 77, 0, 0]),
    (430,  605,  'vibes', [FF, C7, Bb, C7], [77, 81, 0, 84, 82, 0, 79, 0, 74, 77, 82, 0, 81, 79, 76, 0]),
    (605,  733,  'reed',  [FF, Bb, C7], [72, 0, 77, 81, 82, 0, 77, 0, 79, 0, 76, 72]),
    (733,  874,  'pluck', [Dm, Gm, A7], [74, 0, 69, 0, 70, 0, 67, 0, 69, 73, 76, 0]),
    (874,  960,  'reed',  [Bb, C7], [74, 77, 0, 82, 79, 0, 76, 0]),
    (960,  1050, 'vibes', [FF, C7], [81, 0, 84, 81, 79, 0, 76, 72]),
    (1050, END,  'pluck', [Gm, A7], [82, 0, 79, 0, 76, 0, 73, 0]),
]
def music():
    r = rng(1947); m = np.zeros((2, N))
    P = lambda y, t, p=0.: place(m, pan(y, p), t)
    for f0, f1, lead, chords, tune in SECTIONS:
        q = T(f1 - f0) / len(chords); assert len(tune) == 4 * len(chords), (f0, len(tune)); at = lambda i: T(f0) + i * q / 4
        for k, (root, tri) in enumerate(chords):
            t = at(4 * k); lo = lambda x: x if x > 40 else x + 12
            for i, (st_, v) in enumerate(((0, .46), (7, .30), (12, .36), (7, .28))): P(pluck(m2f(lo(root) + st_), v, r, .24, .25), t + i * q / 4)        # walking bass
            for i in range(4): P(tap(.045 + .035 * (i % 2), r), t + (i + .66) * q / 4, -.35)                                                           # swung brush dots
            for o in (.25, .75): P(wood(980, r, .04) * .055, t + o * q, .35)
            for o, v in ((.165, .13), (.665, .15)):
                for j, nn in enumerate(tri): P(pluck(m2f(nn), v, r, .13, .45), t + o * q + .004 * j, -.35 + .14 * j)
        for i, nn in enumerate(tune):
            if not nn: continue
            j = next((j for j in range(i + 1, min(i + 4, len(tune))) if tune[j]), min(i + 4, len(tune))); d = at(j) - at(i); t = at(i) + (q / 24 if i % 2 else 0)
            if lead == 'reed': P(clarinet(nn, min(d * .7, .45), .08, r), t, .15); P(marimba(nn - 12, .07, r), t, -.1)
            elif lead == 'vibes': P(marimba(nn, .30, r), t, .2); P(soft(modal(.5, [(m2f(nn), 1, .18)], r), .004) * .09, t, .2)
            else: P(pluck(m2f(nn), .32, r, .30, .5), t, .2); P(marimba(nn + 12, .06, r), t, .25)
    for j, nn in enumerate((38, 50, 57, 62, 65)): P(pluck(m2f(nn), .30 if j else .46, r, .3, .45), T(END) + .007 * j, -.3 + .15 * j)
    return m
''' + S[k:]
S = S.split("if __name__")[0]; sub("HERE = os.path.dirname(os.path.abspath(__file__))", "HERE = %r" % os.path.join(H, "../coins/audio")); V_ = os.path.join(H, "../microwave/voice")
sub("os.path.join(HERE, '../voice/voice.wav')", repr(os.path.join(V_, "voice.wav"))); sub("os.path.join(HERE, '../voice/words.json')", repr(os.path.join(V_, "words.json")))
g = {"__name__": "mixfull"}; exec(compile(S, "mix", "exec"), g); p = g["build"](); out = os.path.join(H, "full_mix.wav"); g["write_wav"](out, p[3]); g["check"](out, *p)
